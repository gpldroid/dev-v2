#!/usr/bin/env python3
"""Build a title-only editorial taxonomy without editing article files."""
from __future__ import annotations

import argparse
import ast
import json
import re
import shutil
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SECTIONS = (
    "web-development",
    "artificial-intelligence",
    "digital-marketing",
    "python",
)

def front_matter_title(source: str, fallback: str) -> str:
    match = re.match(r"^---\s*\n(.*?)\n---\s*(?:\n|$)", source, re.S)
    block = match.group(1) if match else ""
    title = re.search(r"^title:\s*(.*?)\s*$", block, re.M)
    if not title:
        return fallback
    value = title.group(1).strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        value = value[1:-1]
    return value

def matches(title: str, *patterns: str) -> bool:
    return any(re.search(pattern, title, re.I) for pattern in patterns)

def title_keywords(title: str) -> list[str]:
    stopwords = {
        "كيف", "متى", "لماذا", "دون", "حول", "من", "إلى", "في", "على", "عن",
        "مع", "بين", "قبل", "بعد", "عند", "هذا", "هذه", "التي", "الذي",
        "بناء", "إعداد", "تطبيق", "تنفيذ", "إدارة", "تحسين", "تحليل", "مراجعة",
        "موقع", "الموقع", "المواقع", "المحتوى", "خطوة", "خطوات", "عملي", "عملية",
        "دليل", "أساسي", "أساسيات", "بطريقة", "آمنة", "آمن", "دون", "استخدام",
        "your", "with", "from", "how", "what", "when", "the", "and", "for",
        "using", "guide", "practical", "build", "setup", "secure", "website",
    }
    tokens = re.findall(r"[A-Za-z][A-Za-z0-9.+#-]{1,}|[\u0600-\u06FF]{3,}", title)
    result = []
    for token in tokens:
        normalized = token.strip(" .+-#").lower()
        if len(normalized) >= 3 and normalized not in stopwords and normalized not in result:
            result.append(normalized)
    return result[:10]


def front_matter_tags(source: str) -> list[str]:
    match = re.match(r"^---\s*\n(.*?)\n---\s*(?:\n|$)", source, re.S)
    if not match:
        return []
    lines = match.group(1).splitlines()
    for index, line in enumerate(lines):
        item = re.match(r"^tags:\s*(.*?)\s*$", line)
        if not item:
            continue
        value = item.group(1).strip()
        if value.startswith("["):
            try:
                parsed = ast.literal_eval(value)
                return [str(tag).strip() for tag in parsed if str(tag).strip()]
            except (SyntaxError, ValueError):
                return [part.strip().strip("\"'") for part in value.strip("[]").split(",") if part.strip()]
        tags = []
        for following in lines[index + 1:]:
            if following and not following[0].isspace():
                break
            entry = re.match(r"^\s+-\s+(.+?)\s*$", following)
            if entry:
                tags.append(entry.group(1).strip().strip("\"'"))
        return tags
    return []

def slugify_tag(tag: str) -> str:
    value = unicodedata.normalize("NFKC", tag).strip().lower()
    value = re.sub(r"[\s_]+", "-", value)
    value = re.sub(r"[^\w-]+", "", value, flags=re.UNICODE)
    return re.sub(r"-+", "-", value).strip("-")

def write_legacy_tag_redirects(tag_targets: dict[str, tuple[str, str]], root: Path) -> None:
    output_root = root / "static" / "tags"
    if output_root.exists():
        shutil.rmtree(output_root)
    output_root.mkdir(parents=True, exist_ok=True)
    root_redirect = """<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="robots" content="noindex,follow">
<link rel="canonical" href="https://larache.xyz/topics/">
<meta http-equiv="refresh" content="0;url=/topics/">
<title>تم نقل الوسوم</title>
</head>
<body><p>تم نقل صفحات الوسوم القديمة إلى <a href="/topics/">التصنيفات الجديدة</a>.</p></body>
</html>
"""
    (output_root / "index.html").write_text(root_redirect, encoding="utf-8")
    for slug, (parent, child) in tag_targets.items():
        if not slug:
            continue
        route = f"/topics/{parent}/{child}/" if parent and child else "/topics/"
        html = f"""<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="robots" content="noindex,follow">
<link rel="canonical" href="https://larache.xyz{route}">
<meta http-equiv="refresh" content="0;url={route}">
<title>تم نقل هذا الوسم</title>
</head>
<body><p>تم نقل صفحة الوسم إلى <a href="{route}">التصنيف الجديد</a>.</p></body>
</html>
"""
        target = output_root / slug / "index.html"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(html, encoding="utf-8")

def classify(section: str, title: str) -> tuple[str, str]:
    # Classification is driven by the article title, not its source folder.
    if matches(title, r"\bPython\b", r"بايثون", r"\bFastAPI\b", r"\bPydantic\b", r"\bPytest\b", r"\bDjango\b", r"\bFlask\b", r"\bAsyncio\b"):
        return "programming", "python-development"

    # Marketing/search/commerce terms take precedence over generic "AI search"
    # phrasing, while AI-specific terms route to the AI parent below.
    if matches(title, r"\bSEO\b", r"Search Console", r"محركات البحث", r"الفهرسة", r"الزحف", r"Sitemap", r"Canonical", r"hreflang", r"Schema", r"Robots", r"الروابط الداخلية", r"روابط داخلية", r"اكتشاف الموضوعات", r"الظهور", r"Keyword Research", r"الكلمات المفتاحية", r"\bGA4\b", r"Google Analytics", r"BigQuery", r"UTM", r"Attribution", r"التحليلات", r"قياس", r"الأحداث", r"التقارير", r"لوحة", r"DebugView", r"Measurement Protocol", r"Audience", r"Consent Mode", r"WooCommerce", r"التجارة الإلكترونية", r"متجر إلكتروني", r"المتجر", r"السلة", r"الطلبات", r"المنتجات", r"الشحن", r"الكوبونات", r"المخزون", r"Checkout", r"Merchant Center", r"التسويق", r"تسويق", r"استراتيجية تسويق", r"مشروع صغير", r"ميزانية محدودة", r"الحملات", r"الإعلانات", r"Email Marketing", r"Influencer", r"Landing Page", r"صفحات الهبوط", r"الاحتفاظ بالعملاء", r"WhatsApp", r"ROAS", r"ABM", r"Content Marketing", r"محتوى", r"خطة محتوى", r"جدول نشر", r"موقع شركة", r"استراتيجية المحتوى", r"خطة محتوى", r"جدول نشر", r"تقويم المحتوى", r"أسئلة العملاء", r"Google Business Profile", r"Google Maps", r"Local SEO", r"Local Search", r"السيو المحلي", r"الظهور المحلي", r"ملف النشاط التجاري", r"Social Media", r"وسائل التواصل", r"TikTok", r"Instagram", r"YouTube", r"Pinterest", r"البريد التسويقي", r"الإعلانات الممولة", r"\bPPC\b", r"\bCPC\b", r"\bCRO\b", r"Conversion Rate", r"A/B Testing"):
        if matches(title, r"WooCommerce", r"التجارة الإلكترونية", r"متجر إلكتروني", r"المتجر", r"السلة", r"الطلبات", r"المنتجات", r"الشحن", r"الكوبونات", r"المخزون", r"Checkout", r"Merchant Center"):
            return "digital-marketing", "ecommerce-woocommerce"
        if matches(title, r"\bSEO\b", r"Search Console", r"محركات البحث", r"الفهرسة", r"الزحف", r"Sitemap", r"Canonical", r"hreflang", r"Schema", r"Robots", r"الروابط الداخلية", r"روابط داخلية", r"الظهور", r"Keyword Research", r"الكلمات المفتاحية"):
            return "digital-marketing", "seo-search-visibility"
        if matches(title, r"\bGA4\b", r"Google Analytics", r"BigQuery", r"UTM", r"Attribution", r"التحليلات", r"قياس", r"الأحداث", r"التقارير", r"لوحة", r"DebugView", r"Measurement Protocol", r"Audience", r"Consent Mode"):
            return "digital-marketing", "analytics-measurement"
        if matches(title, r"المحتوى", r"محتوى", r"Content", r"الروابط الداخلية", r"روابط داخلية", r"روابط داخلية", r"اكتشاف الموضوعات", r"صفحات الهبوط", r"Landing Page"):
            return "digital-marketing", "content-internal-linking"
        return "digital-marketing", "marketing-strategy-campaigns"

    if matches(title, r"وكلاء", r"\bA2A\b", r"\bAI\b", r"ذكاء اصطناعي", r"الذكاء الاصطناعي", r"LLM", r"\bRAG\b", r"\bGPT\b", r"Prompt", r"OpenAI", r"Claude", r"Gemini", r"نماذج لغوية", r"النماذج اللغوية", r"Model Router", r"توجيه طلبات النماذج", r"Model Context Protocol", r"\bMCP\b", r"Function Calling", r"Embeddings", r"Vector", r"الاستدلال", r"حقن الأوامر"):
        if matches(title, r"وكلاء", r"\bA2A\b", r"\bAI Agents?\b", r"وكلاء البرمجة"):
            return "artificial-intelligence", "ai-agents"
        if matches(title, r"\bRAG\b", r"مساعد معرفة"):
            return "artificial-intelligence", "rag-knowledge-assistants"
        if matches(title, r"أتمتة", r"سير عمل"):
            return "artificial-intelligence", "ai-workflow-automation"
        if matches(title, r"حماية", r"خصوصية", r"أمن", r"حوكمة", r"Injection", r"Red Team", r"حقن الأوامر"):
            return "artificial-intelligence", "ai-security-governance"
        if matches(title, r"مراقبة", r"تقييم", r"جودة", r"Observability", r"Monitoring"):
            return "artificial-intelligence", "ai-evaluation-observability"
        return "artificial-intelligence", "llm-prompt-engineering"

    if section != "web-development":
        raise ValueError(f"Title does not identify a taxonomy category: {title!r} ({section})")

    # Web development: classify by the primary subject in the title. Security,
    # infrastructure and developer tooling take precedence over platform names.
    if matches(title, r"حماية", r"أمن", r"الأمان", r"آمن", r"تأمين", r"ثغرات", r"CSRF", r"SSRF", r"IDOR", r"\bWAF\b", r"\bCSP\b", r"المصادقة", r"الصلاحيات", r"Passkeys", r"WebAuthn", r"Supply Chain", r"رفع الملفات", r"SPF", r"DKIM", r"DMARC", r"BIMI", r"أسرار الموقع", r"مفاتيح API", r"OIDC", r"Application Passwords"):
        if matches(title, r"البريد", r"SPF", r"DKIM", r"DMARC", r"BIMI", r"خصوصية"):
            return "web-security", "privacy-email-security"
        if matches(title, r"المصادقة", r"الصلاحيات", r"Passkeys", r"WebAuthn", r"جلسات PHP", r"OIDC", r"Application Passwords"):
            return "web-security", "identity-authentication"
        return "web-security", "application-api-security"

    if matches(title, r"DNS", r"النطاق", r"الدومين", r"استضافة", r"Hosting", r"Cloudflare", r"GitHub Pages", r"\bTLS\b", r"\bSSL\b", r"HTTPS", r"الشهادات", r"QUIC", r"CDN", r"النسخ الاحتياطي", r"نسخ احتياطي", r"Backup", r"استعادة", r"التعافي", r"Disaster Recovery", r"ترحيل", r"الانقطاع", r"التوفر", r"Cache-Control", r"CAA", r"DNSSEC", r"LCP", r"Core Web Vitals", r"\bCLS\b", r"\bINP\b", r"\bFCP\b", r"\bTTFB\b", r"تحميل الصور", r"تحسين الصور", r"التحميل"):
        if matches(title, r"DNS", r"النطاق", r"الدومين"):
            return "hosting-infrastructure", "dns-domains"
        if matches(title, r"Cloudflare"):
            return "hosting-infrastructure", "cloudflare-cdn"
        if matches(title, r"\bTLS\b", r"\bSSL\b", r"HTTPS", r"الشهادات", r"CAA"):
            return "hosting-infrastructure", "https-tls"
        if matches(title, r"أداء", r"سرعة", r"Cache-Control", r"QUIC", r"الموثوقية", r"التوفر", r"LCP", r"Core Web Vitals", r"\bCLS\b", r"\bINP\b", r"\bFCP\b", r"\bTTFB\b", r"تحميل الصور", r"تحسين الصور", r"التحميل"):
            return "hosting-infrastructure", "web-performance-reliability"
        return "hosting-infrastructure", "hosting-deployment"

    if matches(title, r"Chrome DevTools", r"Playwright", r"Lighthouse", r"GitHub Actions", r"axe-core", r"أدوات المطورين", r"Network Waterfall", r"Heap Snapshots", r"Source Maps", r"Coverage", r"Performance Monitor", r"Recorder", r"Rendering", r"اختبار", r"تشخيص", r"Profiler", r"Breakpoints", r"تسرب الذاكرة"):
        if matches(title, r"Playwright", r"axe-core", r"اختبار", r"اختبارات"):
            return "developer-tools", "automated-testing"
        if matches(title, r"GitHub Actions", r"Lighthouse CI"):
            return "developer-tools", "ci-cd-quality"
        return "developer-tools", "chrome-devtools"

    if matches(title, r"WordPress", r"Blogger", r"إدارة المحتوى", r"نظام إدارة محتوى", r"قالب Blogger", r"مدونة Blogger", r"Taxonomies", r"Gutenberg", r"WP-Cron", r"إضافات WordPress", r"تصنيفات", r"مجموعات محتوى", r"بنية المحتوى", r"Content Model", r"Taxonomy", r"سير عمل لتحديث المقالات", r"الأرشيف", r"إدارة المقالات", r"المقالات القديمة", r"سير عمل المحتوى"):
        return "content-management", "wordpress" if matches(title, r"WordPress") else ("blogger" if matches(title, r"Blogger") else "content-architecture")

    if matches(title, r"حماية", r"أمن", r"تأمين", r"ثغرات", r"CSRF", r"SSRF", r"IDOR", r"\bWAF\b", r"\bCSP\b", r"المصادقة", r"الصلاحيات", r"Passkeys", r"WebAuthn", r"Supply Chain", r"رفع الملفات", r"SPF", r"DKIM", r"DMARC", r"BIMI", r"أسرار الموقع", r"مفاتيح API"):
        if matches(title, r"البريد", r"SPF", r"DKIM", r"DMARC", r"BIMI", r"خصوصية"):
            return "web-security", "privacy-email-security"
        if matches(title, r"المصادقة", r"الصلاحيات", r"Passkeys", r"WebAuthn", r"جلسات PHP"):
            return "web-security", "identity-authentication"
        return "web-security", "application-api-security"

    if matches(title, r"DNS", r"النطاق", r"الدومين", r"استضافة", r"Hosting", r"Cloudflare", r"GitHub Pages", r"\bTLS\b", r"\bSSL\b", r"HTTPS", r"الشهادات", r"QUIC", r"CDN", r"النسخ الاحتياطي", r"ترحيل", r"الانقطاع", r"التوفر", r"Cache-Control", r"CAA", r"DNSSEC"):
        if matches(title, r"DNS", r"النطاق", r"الدومين"):
            return "hosting-infrastructure", "dns-domains"
        if matches(title, r"Cloudflare"):
            return "hosting-infrastructure", "cloudflare-cdn"
        if matches(title, r"\bTLS\b", r"\bSSL\b", r"HTTPS", r"الشهادات", r"CAA"):
            return "hosting-infrastructure", "https-tls"
        if matches(title, r"أداء", r"سرعة", r"Cache-Control", r"QUIC", r"الموثوقية"):
            return "hosting-infrastructure", "web-performance-reliability"
        return "hosting-infrastructure", "hosting-deployment"

    if matches(title, r"Chrome DevTools", r"Playwright", r"Lighthouse", r"GitHub Actions", r"axe-core", r"أدوات المطورين", r"Network Waterfall", r"Heap Snapshots", r"Source Maps", r"Coverage", r"Performance Monitor", r"Recorder", r"Rendering", r"اختبار", r"تشخيص", r"Profiler", r"Breakpoints", r"تسرب الذاكرة"):
        if matches(title, r"Playwright", r"axe-core", r"اختبار", r"اختبارات"):
            return "developer-tools", "automated-testing"
        if matches(title, r"GitHub Actions", r"Lighthouse CI"):
            return "developer-tools", "ci-cd-quality"
        return "developer-tools", "chrome-devtools"

    if matches(title, r"\bCSS\b", r"\bJavaScript\b", r"\bNode\.?js\b", r"\bPHP\b", r"\bMySQL\b", r"\bAPI\b", r"\bREST\b", r"Web Components", r"View Transitions", r"نماذج المواقع", r"النماذج", r"التحقق من المدخلات", r"سهولة الاستخدام", r"إمكانية الوصول", r"برمجة", r"تطوير", r"قواعد البيانات", r"واجهات"):
        if matches(title, r"\bCSS\b", r"واجهات", r"Responsive", r"View Transitions", r"Web Components", r"نماذج المواقع", r"النماذج", r"التحقق من المدخلات", r"سهولة الاستخدام", r"إمكانية الوصول"):
            return "web-development", "frontend-development"
        if matches(title, r"\bAPI\b", r"\bREST\b", r"\bMySQL\b", r"قواعد البيانات", r"الخلفيات"):
            return "web-development", "backend-apis-databases"
        return "programming", "programming-languages"

    # Broad development concepts are accepted only when the title itself
    # identifies a web/software subject; otherwise fail for editorial review.
    if matches(title, r"\bweb\b", r"موقع", r"تطوير", r"برمجة", r"واجهة", r"قواعد", r"خادم", r"متصفح", r"تطبيق", r"HTTP", r"HTML", r"React", r"Vue", r"Angular", r"Next\.js", r"Vite", r"أداء", r"سرعة", r"مكتبة", r"مكونات", r"بنية", r"نشر", r"استضافة"):
        return "programming", "programming-languages"
    raise ValueError(f"Title does not identify a taxonomy category: {title!r} ({section})")

# Editorial corrections for titles whose broad keywords are ambiguous. These
# explicit assignments take precedence over the general title rules.
ARTICLE_OVERRIDES = {
    "web-development/2026-12-14-website-performance-checklist.md": ("hosting-infrastructure", "web-performance-reliability"),
    "web-development/2026-12-18-content-security-policy-csp-report-only-nonce.md": ("web-security", "application-api-security"),
    "web-development/2026-12-21-browser-extension-security-review.md": ("web-security", "application-api-security"),
    "web-development/2026-12-21-nodejs-heap-profiling-production-memory.md": ("developer-tools", "chrome-devtools"),
    "web-development/mobile-first-website-review.md": ("web-development", "frontend-development"),
    "web-development/website-maintenance-schedule.md": ("hosting-infrastructure", "hosting-deployment"),
    "web-development/2026-12-14-web-hosting-selection.md": ("hosting-infrastructure", "hosting-deployment"),
    "web-development/2026-12-14-wordpress-staging-release-rollback.md": ("content-management", "wordpress"),
    "web-development/2026-12-14-blogger-template-backup-safe-update.md": ("content-management", "blogger"),
    "web-development/cloudflare-cache-rules-practical.md": ("hosting-infrastructure", "cloudflare-cdn"),
    "web-development/2026-12-19-http-cache-control-etag-validation.md": ("hosting-infrastructure", "web-performance-reliability"),
    "web-development/mixed-content-https-cleanup.md": ("hosting-infrastructure", "https-tls"),
    "web-development/2026-12-14-static-site-or-cms.md": ("content-management", "content-architecture"),
    "web-development/choose-content-management-system.md": ("content-management", "content-architecture"),
    "web-development/content-taxonomy-editorial-structure.md": ("content-management", "content-architecture"),
    "web-development/website-content-migration-without-url-loss.md": ("content-management", "content-architecture"),
    "web-development/website-information-architecture.md": ("content-management", "content-architecture"),
    "web-development/wordpress-performance-diagnostics.md": ("content-management", "wordpress"),
    "web-development/website-security-update-backup-routine.md": ("web-security", "application-api-security"),
    "digital-marketing/landing-page-analytics-analysis.md": ("digital-marketing", "analytics-measurement"),
    "digital-marketing/2026-12-21-influencer-marketing-campaigns.md": ("digital-marketing", "marketing-strategy-campaigns"),
    "digital-marketing/2026-12-21-paid-advertising-roas-guide.md": ("digital-marketing", "marketing-strategy-campaigns"),
    "digital-marketing/ga4-ecommerce-events-purchase-refund-tracking.md": ("digital-marketing", "analytics-measurement"),
    "artificial-intelligence/2026-12-21-ai-observability-monitoring.md": ("artificial-intelligence", "ai-evaluation-observability"),
    "web-development/2026-12-18-rest-api-security-auth-cors-rate-limiting.md": ("web-security", "application-api-security"),
    "web-development/2026-12-19-nodejs-graceful-shutdown.md": ("web-development", "backend-apis-databases"),
    "artificial-intelligence/2026-12-21-llm-structured-outputs-json-schema.md": ("artificial-intelligence", "llm-prompt-engineering"),
    "artificial-intelligence/2026-12-21-ai-prompt-injection-defense.md": ("artificial-intelligence", "ai-security-governance"),
    "artificial-intelligence/2026-12-21-llm-model-routing-fallback-architecture.md": ("artificial-intelligence", "llm-prompt-engineering"),
}

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--output", type=Path, default=ROOT / "data" / "article_taxonomy.json")
    args = parser.parse_args()

    assignments = {}
    counts: Counter[str] = Counter()
    child_counts: Counter[str] = Counter()
    tag_targets: dict[str, Counter[tuple[str, str]]] = defaultdict(Counter)
    for section in SECTIONS:
        directory = args.root / "content" / section
        for path in sorted(directory.glob("*.md")):
            if path.name == "_index.md":
                continue
            relative = path.relative_to(args.root / "content").as_posix()
            source = path.read_text(encoding="utf-8")
            title = front_matter_title(source, path.stem)
            if relative in ARTICLE_OVERRIDES:
                parent, child = ARTICLE_OVERRIDES[relative]
            else:
                parent, child = classify(section, title)
            assignments[relative] = {"title": title, "parent": parent, "child": child, "keywords": title_keywords(title)}
            counts[parent] += 1
            child_counts[f"{parent}/{child}"] += 1

    unused_overrides = sorted(set(ARTICLE_OVERRIDES) - set(assignments))
    if unused_overrides:
        raise SystemExit(f"Editorial overrides reference missing articles: {unused_overrides}")

    if len(counts) != 8:
        raise SystemExit(f"Expected exactly eight parent categories to be populated; found {len(counts)}: {dict(counts)}")

    # Preserve historical tag URLs separately from active article metadata.
    legacy_path = args.root / "data" / "legacy_tag_redirects.json"
    if legacy_path.is_file():
        legacy = json.loads(legacy_path.read_text(encoding="utf-8"))
        tag_routes = {slug: (target.get("parent", ""), target.get("child", "")) for slug, target in legacy.items()}
    else:
        for path in (args.root / "content").rglob("*.md"):
            source = path.read_text(encoding="utf-8")
            relative = path.relative_to(args.root / "content").as_posix()
            assignment = assignments.get(relative)
            for tag in front_matter_tags(source):
                slug = slugify_tag(tag)
                if not slug:
                    continue
                if assignment:
                    tag_targets[slug][(assignment["parent"], assignment["child"])] += 1
                else:
                    tag_targets[slug][("", "")] += 1
        tag_routes = {}
        for slug, counter in tag_targets.items():
            mapped = Counter({key: count for key, count in counter.items() if key[0]})
            tag_routes[slug] = mapped.most_common(1)[0][0] if mapped else ("", "")
        legacy_payload = {slug: {"parent": parent, "child": child} for slug, (parent, child) in sorted(tag_routes.items())}
        legacy_path.parent.mkdir(parents=True, exist_ok=True)
        legacy_path.write_text(json.dumps(legacy_payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # Build a compact internal-link graph from title keywords and taxonomy proximity.
    paths = list(assignments)
    for path in paths:
        current = assignments[path]
        scored = []
        current_keywords = set(current["keywords"])
        for candidate_path in paths:
            if candidate_path == path:
                continue
            candidate = assignments[candidate_path]
            overlap = len(current_keywords.intersection(candidate["keywords"]))
            score = overlap * 2
            if candidate["parent"] == current["parent"]:
                score += 2
            if candidate["child"] == current["child"]:
                score += 4
            if score > 0:
                scored.append((score, candidate_path))
        current["related"] = [candidate for _, candidate in sorted(scored, key=lambda item: (-item[0], item[1]))[:6]]

    payload = {
        "article_count": len(assignments),
        "parent_count": len(counts),
        "articles": assignments,
        "counts": {"parents": dict(sorted(counts.items())), "children": dict(sorted(child_counts.items()))},
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    write_legacy_tag_redirects(tag_routes, args.root)
    print(f"Generated title-based taxonomy for {len(assignments)} articles across {len(counts)} parent categories.")
    print(f"Generated {len(tag_routes)} legacy tag redirects (not tag archives).")
    for parent, count in sorted(counts.items()):
        print(f"{parent}: {count}")
    print("Child category counts:")
    for child, count in sorted(child_counts.items()):
        print(f"{child}: {count}")
    print("Article mapping detail:")
    for relative, assignment in sorted(assignments.items()):
        record = {
            "path": relative,
            "title": assignment["title"],
            "parent": assignment["parent"],
            "child": assignment["child"],
        }
        print("ARTICLE_MAPPING_JSON: " + json.dumps(record, ensure_ascii=False))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
