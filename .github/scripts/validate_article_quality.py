#!/usr/bin/env python3
"""Structural editorial checks for blog articles added or modified in a PR."""
from __future__ import annotations
import argparse
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[2]
ARTICLE_SECTIONS = ("web-development", "artificial-intelligence", "digital-marketing", "python")
ARTICLE_ROOT = ROOT / "content"
FRONT = re.compile(r"\A---\s*\n(.*?)\n---\s*\n", re.S)
URL = re.compile(r"^url:\s*[\"']?([^\"'\s]+)", re.M)
LINK = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")
PARENT_CHILDREN = {
    "programming": {"programming-languages", "python-development"},
    "web-development": {"frontend-development", "backend-apis-databases"},
    "developer-tools": {"chrome-devtools", "automated-testing", "ci-cd-quality"},
    "web-security": {"application-api-security", "identity-authentication", "privacy-email-security"},
    "hosting-infrastructure": {"dns-domains", "hosting-deployment", "cloudflare-cdn", "https-tls", "web-performance-reliability"},
    "content-management": {"wordpress", "blogger", "content-architecture"},
    "artificial-intelligence": {"ai-agents", "llm-prompt-engineering", "rag-knowledge-assistants", "ai-workflow-automation", "ai-security-governance", "ai-evaluation-observability"},
    "digital-marketing": {"seo-search-visibility", "analytics-measurement", "marketing-strategy-campaigns", "ecommerce-woocommerce", "content-internal-linking"},
}
ERRORS: list[str] = []

def fail(path: str, message: str) -> None:
    ERRORS.append(f"{path}: {message}")

def items(front: str, field: str) -> list[str]:
    match = re.search(rf"^{field}:\s*\[(.*?)\]", front, re.M)
    return [x.strip().strip("'\"") for x in match.group(1).split(",") if x.strip()] if match else []

def without_front_matter_field(content: str, field: str) -> str:
    """Remove one front-matter field for metadata-only change detection."""
    match = FRONT.match(content)
    if not match:
        return content
    lines = match.group(1).splitlines()
    index = next(
        (i for i, line in enumerate(lines) if re.match(rf"^{re.escape(field)}:\s*", line)),
        None,
    )
    if index is None:
        return content
    end = index + 1
    if re.match(rf"^{re.escape(field)}:\s*$", lines[index]):
        while end < len(lines) and lines[end].startswith((" ", "\t")):
            end += 1
    del lines[index:end]
    return "\n".join(lines) + "\n" + content[match.end():]


def category_only_change(path: Path, base: str, current: str) -> bool:
    relative = path.relative_to(ROOT).as_posix()
    candidates = [relative, f"content/blog/articles/{path.name}"]
    previous = None
    for candidate in candidates:
        try:
            previous = subprocess.run(
                ["git", "show", f"{base}:{candidate}"], cwd=ROOT, check=True,
                capture_output=True, text=True
            ).stdout
            break
        except subprocess.CalledProcessError:
            continue
    if previous is None:
        return False
    previous_match = FRONT.match(previous)
    current_match = FRONT.match(current)
    if not previous_match or not current_match:
        return False
    # A pure content move/taxonomy migration is metadata-only when the Markdown body is unchanged.
    return previous[previous_match.end():].lstrip() == current[current_match.end():].lstrip()


def main() -> int:
    cli = argparse.ArgumentParser()
    cli.add_argument("--base", default="origin/main")
    args = cli.parse_args()
    try:
        changed = subprocess.run(
            ["git", "diff", "--name-only", "--diff-filter=ACMR", f"{args.base}...HEAD"],
            cwd=ROOT, check=True, capture_output=True, text=True
        ).stdout.splitlines()
    except subprocess.CalledProcessError as exc:
        print(f"Cannot determine changed files: {exc.stderr}", file=sys.stderr)
        return 2
    paths = [ROOT / p for p in changed if any(p.startswith(f"content/{section}/") for section in ARTICLE_SECTIONS) and p.endswith(".md") and not p.endswith("/_index.md")]
    if not paths:
        print("Article quality check: no changed blog articles.")
        return 0

    known: set[str] = set()
    for section in ARTICLE_SECTIONS:
        for article in (ARTICLE_ROOT / section).rglob("*.md"):
            try:
                raw = article.read_text(encoding="utf-8")
                match = FRONT.match(raw)
                if not match:
                    continue
                url = URL.search(match.group(1))
                if url:
                    known.add(url.group(1).rstrip("/"))
                known.update(value.rstrip("/") for value in re.findall(r"""(?m)^\s*-\s*["']([^"']+)["']\s*$""", match.group(1)))
            except (OSError, UnicodeError):
                continue

    validated = 0
    skipped_metadata_only = 0
    for path in paths:
        if not path.is_file():
            continue
        name = path.relative_to(ROOT).as_posix()
        try:
            content = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            fail(name, f"cannot read article: {exc}")
            continue
        if category_only_change(path, args.base, content):
            skipped_metadata_only += 1
            continue
        validated += 1
        match = FRONT.match(content)
        if not match:
            fail(name, "missing valid YAML front matter")
            continue
        fm, body = match.group(1), content[match.end():]
        for field, pattern in (
            ("title", r"^title:\s*[\"']?.+\S"),
            ("description", r"^description:\s*[\"']?.+\S"),
            ("url", r"^url:\s*[\"']?/(?:web-development|artificial-intelligence|digital-marketing|python)/[^\"'\s]+"),
            ("draft", r"^draft:\s*(true|false)\s*$"),
        ):
            if not re.search(pattern, fm, re.M):
                fail(name, f"missing or invalid front matter field: {field}")
        if not items(fm, "authors"):
            fail(name, "authors must be a non-empty inline list")
        title_match = re.search(r"^title:\s*[\"\']?(.*?)[\"\']?\s*$", fm, re.M)
        description_match = re.search(r"^description:\s*[\"\']?(.*?)[\"\']?\s*$", fm, re.M)
        if title_match and len(title_match.group(1).strip()) > 65:
            fail(name, "title should be concise (65 characters maximum)")
        if description_match and not (80 <= len(description_match.group(1).strip()) <= 170):
            fail(name, "meta description should be between 80 and 170 characters")
        if re.search(r"(?m)^#\s+\S", body):
            fail(name, "do not add a Markdown H1 inside the article body; the Hugo template supplies the page H1")
        h2_count = len(re.findall(r"(?m)^##\s+\S", body))
        if h2_count < 4:
            fail(name, "article needs at least four meaningful H2 sections")
        fence_marker = chr(96) * 3
        fence_lines = [line.strip() for line in body.splitlines() if line.strip().startswith(fence_marker)]
        if any(index % 2 == 0 and line == fence_marker for index, line in enumerate(fence_lines)):
            fail(name, "every opening fenced code block must declare its language for readable syntax highlighting")
        categories, tags = items(fm, "categories"), items(fm, "tags")
        if len(categories) != 1 or categories[0] not in PARENT_CHILDREN:
            fail(name, "categories must contain exactly one approved parent slug")
        elif len(tags) != 1 or tags[0] not in PARENT_CHILDREN[categories[0]]:
            fail(name, "tags must contain exactly one child slug belonging to the selected parent")

        # A generated cover does not count as an educational visual inside the article.
        markdown_images = re.findall(r"!\[([^\]]*)\]\(([^)\s]+)", body)
        html_images = re.findall(r"<img\b[^>]*>", body, re.I | re.S)
        visual_exception = re.search(
            r"<!--\s*article-quality:\s*no-educational-image-needed\s*[—-]\s*[^>]{8,}-->",
            body,
        )
        if not markdown_images and not html_images and not visual_exception:
            fail(name, "add an educational image/diagram or a reasoned no-educational-image-needed exception")
        for alt, _src in markdown_images:
            if len(alt.strip()) < 8:
                fail(name, "every informative Markdown image needs a meaningful descriptive alt text")
        for image_tag in html_images:
            alt_match = re.search(r"""\balt\s*=\s*["']([^"']*)["']""", image_tag, re.I | re.S)
            if not alt_match or len(alt_match.group(1).strip()) < 8:
                fail(name, "every informative HTML img needs a meaningful descriptive alt attribute")

        lines = body.splitlines()
        tables = sum(
            1 for i in range(len(lines)-1)
            if "|" in lines[i] and re.search(r"\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)+\|?", lines[i+1])
        )
        exception = re.search(r"<!--\s*article-quality:\s*no-table-needed\s*[—-]\s*[^>]{8,}-->", body)
        if tables < 1 and not exception:
            fail(name, "add one useful Markdown table or a reasoned no-table-needed exception")

        links = [x.strip().split()[0].strip("<>") for x in LINK.findall(body)]
        internal: set[str] = set()
        external: set[str] = set()
        for link in links:
            parts = urlsplit(link)
            if parts.scheme in {"http", "https"}:
                external.add(link)
            elif not parts.scheme and not link.startswith("//") and (parts.path.startswith("/blog/articles/") or any(parts.path.startswith(f"/{section}/") for section in ARTICLE_SECTIONS)):
                internal.add(parts.path.rstrip("/"))
        if len(external) < 2:
            fail(name, f"found {len(external)} external sources; at least two required")
        broken = sorted(x for x in internal if x not in known)
        if broken:
            fail(name, "internal article route(s) not found: " + ", ".join(broken))
        internal_exception = re.search(
            r"<!--\s*article-quality:\s*internal-links-exception\s*[—-]\s*[^>]{8,}-->",
            body,
        )
        if len(internal) < 3 and not internal_exception:
            fail(name, f"found {len(internal)} unique internal article links; three required unless a reasoned availability exception is documented")
        if not re.search(r"(?i)(الكلمات المفتاحية|المفاهيم الدلالية|مصطلحات|Python|بايثون|Programming|البرمجة|SEO|CSS|JavaScript|PHP|WordPress|Cloudflare|npm|Node\.js|SBOM|Dependency|Supply Chain|CI/CD|Software Composition Analysis|GA4|Google Analytics|Looker Studio|Data API|Internal Traffic|cross-domain|UTM|Referral Traffic|Playwright|axe-core|WCAG|Accessibility Testing|Visual Regression|Screenshot Testing|WooCommerce|Merchant Center|Product Feed|Subscriptions|Recurring Payments|Order Management|Refunds|Chrome DevTools|Performance Panel|Flame Chart|Main Thread|Long Tasks|Rendering|Core Web Vitals|INP|Interaction to Next Paint|LCP|Largest Contentful Paint|CLS|Cumulative Layout Shift|fetchpriority|srcset|sizes|aspect-ratio|web-vitals|DNS|dig|nslookup|TTL|DNSSEC|Authoritative Nameserver|Recursive Resolver|OpenSSL|TLS|X\.509|Certificate Chain|Intermediate Certificate|SNI|Hostname Verification|Web Components|Custom Elements|Shadow DOM|Heap Profiling|Memory Leak|Multimodal Search|Image SEO|Video SEO|DMARC|SPF|DKIM|BIMI|Browser Extensions|Chrome Extensions|Manifest V3|Host Permissions|Checkout Blocks|Store API|AI Automation|Workflow Automation|RAG|Retrieval-Augmented Generation|Vector Search|Embeddings|Chunking|AI Agents|Agentic Workflow|Tool Calling|Handoffs|AI Evaluation|LLM Evals|Groundedness|Faithfulness|AI Privacy|Data Governance|Data Minimization|Digital Marketing|Small Business Marketing|Target Audience|Value Proposition|Email Marketing|Permission Marketing|Email Deliverability|Unsubscribe|Short Form Video|Video Marketing|Reels|YouTube Shorts|Video Hook|Audience Retention|Landing Page Optimization|Conversion Rate Optimization|Lead Generation|A/B Testing|Customer Retention|Customer Loyalty|Repeat Purchase|Churn Rate|Customer Lifecycle|Prompt Injection|LLM Security|AI Observability|LLM Monitoring|Distributed Tracing|Coding Agents|AI Coding|Paid Advertising|Google Ads|Meta Ads|ROAS|Influencer Marketing|Creator Marketing|Marketing Automation|Lead Nurturing|A2A Protocol|Agent2Agent|Agent Interoperability|AI Control Plane|Agent Registry|Runtime Governance|Retail Media|Commerce Media|Incrementality|Closed-Loop Measurement|First-Party Data|Privacy-First Marketing|Consent Management|LLM Routing|Model Router|Model Gateway|Fallback Routing|Structured Outputs|JSON Schema|Schema Validation|AI Red Teaming|Adversarial Testing|Threat Modeling|Account-Based Marketing|ABM|Buying Committee|WhatsApp Business|Conversational Marketing|Marketing Mix Modeling|Media Mix Modeling|MMM|Adstock|Saturation)", body):
            fail(name, "topic terminology/semantic coverage is not evident")

    if ERRORS:
        print("Article quality validation failed:")
        for error in ERRORS:
            print(" - " + error)
        return 1
    print(f"Article quality validation passed for {validated} content-changed article(s); skipped {skipped_metadata_only} category-only metadata change(s).")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
