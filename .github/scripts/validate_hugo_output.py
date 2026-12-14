#!/usr/bin/env python3
"""Validate Hugo output against the legacy public URL inventory."""
from __future__ import annotations

import sys
import json
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
from datetime import datetime, timezone
from datetime import datetime, timezone
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[2]
PUBLIC = ROOT / "public"
BASE = "https://larache.xyz"


class OutputParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.canonicals: list[str] = []
        self.h1 = 0
        self.h1_text = ""
        self.in_h1 = False
        self.h2 = 0
        self.main = 0
        self.title = False
        self.title_text = ""
        self.refs: list[str] = []
        self.viewport = ""
        self.language = ""
        self.direction = ""
        self.description = ""
        self.robots = ""
        self.missing_image_alt = 0
        self.preloaded_stylesheets: set[str] = set()
        self.deferred_stylesheets: set[str] = set()
        self.inline_link_handlers = 0
        self.preconnects: set[str] = set()
        self.noscript_stylesheets: set[str] = set()
        self.in_noscript = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        data = dict(attrs)
        if tag == "h1":
            self.h1 += 1
            self.in_h1 = True
        if tag == "h2":
            self.h2 += 1
        if tag == "main":
            self.main += 1
        if tag == "title":
            self.title = True
        if tag == "html":
            self.language = data.get("lang") or ""
            self.direction = data.get("dir") or ""
        if tag == "noscript":
            self.in_noscript = True
        if tag == "link":
            rel = (data.get("rel") or "").lower()
            href = data.get("href") or ""
            if rel == "preload" and (data.get("as") or "").lower() == "style":
                self.preloaded_stylesheets.add(href)
            if "data-late-stylesheet" in data and data.get("media") == "print":
                self.deferred_stylesheets.add(href)
            if "onload" in data:
                self.inline_link_handlers += 1
            if rel == "preconnect":
                self.preconnects.add(href.rstrip("/"))
            if self.in_noscript and "stylesheet" in rel.split():
                self.noscript_stylesheets.add(href)
        if tag == "img" and "alt" not in data:
            self.missing_image_alt += 1
        if tag == "meta":
            name = (data.get("name") or "").lower()
            if name == "viewport":
                self.viewport = data.get("content") or ""
            elif name == "description":
                self.description = data.get("content") or ""
            elif name == "robots":
                self.robots = data.get("content") or ""
        if tag == "link" and "canonical" in (data.get("rel") or "").split():
            if data.get("href"):
                self.canonicals.append(data["href"])
        if tag in {"a", "img", "script", "link", "source"}:
            for key in ("href", "src"):
                value = data.get(key)
                if value:
                    self.refs.append(value)

    def handle_endtag(self, tag: str) -> None:
        if tag == "title":
            self.title = False
        if tag == "h1":
            self.in_h1 = False
        if tag == "noscript":
            self.in_noscript = False

    def handle_data(self, data: str) -> None:
        if self.title:
            self.title_text += data
        if self.in_h1:
            self.h1_text += data


def fail(message: str) -> None:
    errors.append(message)
    print("ERROR:", message)


def count_discovery_cards(section: str) -> int:
    """Count article cards by the exact discovery-card class token."""
    pattern = r'<article\b[^>]*\bclass="[^"]*(?<![\w-])discovery-card(?![\w-])[^"]*"[^>]*>'
    return len(re.findall(pattern, section))


errors: list[str] = []
if not PUBLIC.is_dir():
    print("ERROR: Hugo public/ output directory is missing.")
    sys.exit(1)

LEGACY = ROOT / "legacy"
source_html = sorted(LEGACY.rglob("*.html"))
expected_urls: set[str] = set()
article_sources = [p for p in source_html if p.relative_to(LEGACY).as_posix().startswith("blog/articles/")]
markdown_articles = sorted((ROOT / "content" / "blog" / "articles").glob("*.md"))
now_utc = datetime.now(timezone.utc)
future_article_urls: set[str] = set()
for article in markdown_articles:
    raw = article.read_text(encoding="utf-8")
    date_match = re.search(r'^date:\s*["\']?([^"\'\n]+)', raw, re.MULTILINE)
    url_match = re.search(r'^url:\s*["\']([^"\']+)["\']', raw, re.MULTILINE)
    if date_match and url_match:
        try:
            publication_date = datetime.fromisoformat(date_match.group(1).strip().replace("Z", "+00:00"))
            if publication_date.tzinfo is None:
                publication_date = publication_date.replace(tzinfo=timezone.utc)
            if publication_date > now_utc:
                future_article_urls.add(url_match.group(1))
        except ValueError:
            fail(f"{article.name}: invalid publication date")

for source in source_html:
    relative = source.relative_to(LEGACY)
    output = PUBLIC / relative
    legacy_url = f"/{relative.as_posix()}"
    if legacy_url in future_article_urls:
        continue
    if not output.is_file():
        fail(f"missing generated legacy route: /{relative.as_posix()}")
        continue
    if relative.as_posix() == "404.html":
        continue
    parser = OutputParser()
    try:
        parser.feed(output.read_text(encoding="utf-8"))
        parser.close()
    except (OSError, UnicodeError) as exc:
        fail(f"{relative.as_posix()}: cannot parse generated HTML ({exc})")
        continue
    expected = BASE + ("/" if relative.as_posix() == "index.html" else ("/blog/" if relative.as_posix() == "blog/index.html" else f"/{relative.as_posix()}"))
    expected_urls.add(expected)
    if parser.canonicals != [expected]:
        fail(f"{relative.as_posix()}: canonical mismatch; expected exactly {expected}")
    if parser.h1 != 1:
        fail(f"{relative.as_posix()}: expected exactly one h1, found {parser.h1}")
    elif not " ".join(parser.h1_text.split()):
        fail(f"{relative.as_posix()}: H1 element is empty; provide a visible, descriptive page heading")
    if parser.h2 < 1:
        fail(f"{relative.as_posix()}: missing meaningful h2 section headings")
    if parser.main != 1:
        fail(f"{relative.as_posix()}: expected exactly one main, found {parser.main}")
    if not parser.title_text.strip():
        fail(f"{relative.as_posix()}: missing title element")
    if parser.viewport.replace(" ", "") != "width=device-width,initial-scale=1":
        fail(f"{relative.as_posix()}: missing or invalid mobile viewport")
    if not parser.language.startswith("ar") or parser.direction != "rtl":
        fail(f"{relative.as_posix()}: expected Arabic RTL document language")
    if not parser.description.strip():
        fail(f"{relative.as_posix()}: missing meta description")
    if "noindex" in parser.robots.lower():
        fail(f"{relative.as_posix()}: published route is marked noindex")
    if parser.missing_image_alt:
        fail(f"{relative.as_posix()}: {parser.missing_image_alt} image(s) missing alt text")
    if "global-category-cloud" not in output.read_text(encoding="utf-8"):
        fail(f"{relative.as_posix()}: global category cloud is missing")
    for raw in parser.refs:
        parts = urlsplit(raw)
        if parts.scheme or raw.startswith("//") or not parts.path:
            continue
        target = PUBLIC / unquote(parts.path).lstrip("/")
        if parts.path.endswith("/") or not target.suffix:
            target = target / "index.html"
        if parts.path in future_article_urls:
            continue
        if not target.exists():
            fail(f"{relative.as_posix()}: broken generated local reference {raw}")

# The tools hub is generated from content/tools/_index.md rather than legacy HTML.
tools_hub_path = PUBLIC / "tools" / "index.html"
if tools_hub_path.is_file():
    tools_hub = OutputParser()
    tools_hub.feed(tools_hub_path.read_text(encoding="utf-8"))
    tools_hub.close()
    expected_tools_canonical = BASE + "/tools/"
    if tools_hub.canonicals != [expected_tools_canonical]:
        fail(f"tools/index.html: canonical mismatch; expected exactly {expected_tools_canonical}")
    if tools_hub.h1 != 1 or tools_hub.h2 < 1:
        fail(f"tools/index.html: expected one H1 and at least one H2; found H1={tools_hub.h1}, H2={tools_hub.h2}")
    elif not " ".join(tools_hub.h1_text.split()):
        fail("tools/index.html: H1 element is empty; provide a visible, descriptive page heading")
    expected_urls.add(expected_tools_canonical)

generated_articles = list((PUBLIC / "blog" / "articles").glob("*.html")) if (PUBLIC / "blog" / "articles").is_dir() else []
published_markdown_articles = [article for article in markdown_articles if f"/blog/articles/{article.stem}.html" not in future_article_urls]
if len(generated_articles) != len(published_markdown_articles):
    fail(
        f"article count mismatch: {len(published_markdown_articles)} currently published Markdown sources, "
        f"{len(generated_articles)} Hugo outputs"
    )

# Include published Hugo Markdown articles in the canonical URL inventory; future-dated
# articles remain intentionally absent from public output and the sitemap until publication.
for article in published_markdown_articles:
    expected_urls.add(f"{BASE}/blog/articles/{article.stem}.html")
 

for required in ("assets/css/style.css", "robots.txt", "ads.txt", "CNAME", "favicon.svg", "manifest.webmanifest", "404.html", "sitemap.xml", "admin/portal.html", "admin/index.html", "admin/portal.css", "admin/portal.js", "admin/supabase-config.js", "admin/site-stats.json", "llms.txt", "assets/css/tools.css", "assets/js/tools.js", "tools/index.html"):
    if not (PUBLIC / required).is_file():
        fail(f"missing required public file: {required}")

# Validate the editorial homepage category cloud and article discovery sections.
homepage_path = PUBLIC / "index.html"
if homepage_path.is_file():
    homepage_html = homepage_path.read_text(encoding="utf-8")
    expected_homepage_cards = min(6, len(markdown_articles))
    actual_homepage_cards = homepage_html.count('class="card article-card"')
    if actual_homepage_cards != expected_homepage_cards:
        fail(f"homepage: expected {expected_homepage_cards} rendered article cards, found {actual_homepage_cards}")
    if "assets/css/article-covers.css" not in homepage_html:
        fail("homepage: article cover stylesheet is missing")
    if 'class="btn btn-ghost homepage-articles-link" href="/blog/"' not in homepage_html:
        fail("homepage: article archive link to /blog/ is missing")
    if "global-category-cloud" not in homepage_html or "cloud-tag" not in homepage_html:
        fail("homepage: global category cloud is missing")
    if "استكشف مكتبة المقالات وابحث حسب التصنيف" in homepage_html:
        fail("homepage: replaced generic article-library button is still present")
    if 'class="ad-container"' in homepage_html or 'class="adsbygoogle"' in homepage_html:
        fail("homepage: AdSense ad unit container must be removed")
    if "adsbygoogle.js?client=ca-pub-6996931662051674" not in homepage_html:
        fail("homepage: AdSense loader was removed; preserve site-wide AdSense integration")
    homepage_parser = OutputParser()
    homepage_parser.feed(homepage_html)
    homepage_parser.close()
    homepage_cover_sources = [
        reference for reference in homepage_parser.refs
        if urlsplit(reference).path.startswith("/images/posts/")
    ]
    for source in homepage_cover_sources:
        cover_file = PUBLIC / unquote(urlsplit(source).path).lstrip("/")
        if not cover_file.is_file():
            fail(f"homepage: generated article cover is missing: {source}")
    if len(homepage_cover_sources) != expected_homepage_cards:
        fail(f"homepage: expected {expected_homepage_cards} article cover images, found {len(homepage_cover_sources)}")
    if not any("fonts.googleapis.com/css2?family=Tajawal" in href for href in homepage_parser.preloaded_stylesheets):
        fail("homepage: Tajawal stylesheet should be preloaded")
    if not any("cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.2/css/all.min.css" in href for href in homepage_parser.preloaded_stylesheets):
        fail("homepage: Font Awesome stylesheet should be preloaded")
    if "fonts.googleapis.com/css2?family=Tajawal" not in homepage_html or "display=optional" not in homepage_html:
        fail("homepage: Tajawal must use a stable font-display=optional stylesheet")
    if any("fonts.googleapis.com/css2?family=Tajawal" in href for href in homepage_parser.deferred_stylesheets):
        fail("homepage: Tajawal must not be activated after the initial render")
    if not any("cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.2/css/all.min.css" in href for href in homepage_parser.deferred_stylesheets):
        fail("homepage: Font Awesome stylesheet must remain media-gated and activated by external JavaScript")
    if homepage_parser.inline_link_handlers:
        fail("homepage: stylesheet links must not use inline event handlers blocked by CSP")
    if "https://cdnjs.cloudflare.com" not in homepage_parser.preconnects:
        fail("homepage: Font Awesome CDN preconnect is missing")
    if not any("cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.2/css/all.min.css" in href for href in homepage_parser.noscript_stylesheets):
        fail("homepage: Font Awesome fallback for no-JavaScript browsers is missing")

discovery_pages = 0
for article_path in generated_articles:
    article_html = article_path.read_text(encoding="utf-8")
    toc_match = re.search(r'<nav class="article-toc"[^>]*>(.*?)</nav>', article_html, re.DOTALL)
    if not toc_match:
        fail(f"{article_path.name}: article table of contents is missing")
    else:
        toc_ids = re.findall(r'href="#([^"]+)"', toc_match.group(1))
        heading_ids = set(re.findall(r'<h[2-4][^>]*\bid="([^"]+)"', article_html))
        if not toc_ids:
            fail(f"{article_path.name}: article table of contents has no section links")
        for toc_id in toc_ids:
            if toc_id not in heading_ids:
                fail(f"{article_path.name}: TOC link target #{toc_id} does not match a heading ID")
    if "global-category-cloud" not in article_html:
        fail(f"{article_path.name}: global category cloud is missing")
    if "recommended-title" in article_html and "related-title" in article_html:
        sections = re.findall(
            r'<section\b[^>]*class="[^"]*article-discovery[^"]*"[^>]*>(.*?)</section>',
            article_html,
            re.DOTALL,
        )
        if len(sections) != 2:
            fail(f"{article_path.name}: expected separate recommendation and related-content sections")
        for section in sections:
            card_count = count_discovery_cards(section)
            load_more_count = section.count("discovery-load-more")
            expected_controls = 1 if card_count > 4 else 0
            if load_more_count != expected_controls:
                fail(
                    f"{article_path.name}: discovery section with {card_count} cards "
                    f"must render {expected_controls} load-more control(s), found {load_more_count}"
                )
        if any(count_discovery_cards(section) < 4 for section in sections):
            fail(f"{article_path.name}: both discovery sections must render at least four cards each")
        discovery_pages += 1
if not discovery_pages:
    fail("blog articles: no page renders both recommendation and related-content sections")

# Catch regressions where a published tool route has no matching executable configuration.
tools_source = (ROOT / "assets" / "js" / "tools.js").read_text(encoding="utf-8")
if "'keyword-density-checker':" not in tools_source:
    fail("tools.js: keyword-density-checker route has no matching tool configuration")

# Validate generated dashboard statistics.
stats_path = PUBLIC / "admin" / "site-stats.json"
if stats_path.is_file():
    try:
        stats = json.loads(stats_path.read_text(encoding="utf-8"))
        for key in ("articleCount", "sectionCount", "contentCount"):
            if not isinstance(stats.get(key), int) or stats[key] < 0:
                fail(f"admin/site-stats.json: {key} must be a non-negative integer")
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        fail(f"admin/site-stats.json: invalid or unreadable ({exc})")

# /admin is the single canonical entry point and contains the Supabase login UI.
admin_index_path = PUBLIC / "admin" / "index.html"
if admin_index_path.is_file():
    admin_index = admin_index_path.read_text(encoding="utf-8")
    if 'id="githubLogin"' not in admin_index or 'id="emailLoginForm"' not in admin_index:
        fail("admin/index.html: canonical /admin entry point must contain the Supabase login UI")
    if 'rel="canonical" href="https://larache.xyz/admin"' not in admin_index:
        fail("admin/index.html: canonical URL must be https://larache.xyz/admin")
    if "sveltia-cms.js" in admin_index.lower():
        fail("admin/index.html: legacy token-based CMS entry point must not be published")

# The former /admin/portal.html URL remains only as a compatibility redirect.
legacy_portal_path = PUBLIC / "admin" / "portal.html"
if legacy_portal_path.is_file():
    legacy_portal = legacy_portal_path.read_text(encoding="utf-8")
    if 'window.location.replace("/admin")' not in legacy_portal:
        fail("admin/portal.html: legacy route must redirect to /admin")
    if 'href="https://larache.xyz/admin"' not in legacy_portal:
        fail("admin/portal.html: canonical URL must point to /admin")

# Validate the canonical admin HTML entry point and same-origin dependencies.
portal_path = admin_index_path
if portal_path.is_file():
    portal = OutputParser()
    try:
        portal_html = portal_path.read_text(encoding="utf-8")
        portal.feed(portal_html)
        portal.close()
        if not portal.title_text.strip():
            fail("admin/index.html: missing title element")
        if 'id="githubLogin"' not in portal_html:
            fail("admin/index.html: GitHub OAuth sign-in button is missing")
        if 'id="emailLoginForm"' not in portal_html or 'id="email"' not in portal_html or 'id="password"' not in portal_html:
            fail("admin/index.html: email/password sign-in form is missing")
        if 'type="email"' not in portal_html or 'autocomplete="current-password"' not in portal_html:
            fail("admin/index.html: email/password fields must use appropriate input types and autocomplete")
        portal_script = (PUBLIC / "admin" / "portal.js").read_text(encoding="utf-8")
        if 'provider: "github"' not in portal_script:
            fail("admin/portal.js: GitHub OAuth provider is not configured")
        if 'redirectTo: window.location.origin + "/admin"' not in portal_script:
            fail("admin/portal.js: GitHub OAuth must return to the canonical /admin route")
        if 'flowType: "pkce"' not in portal_script:
            fail("admin/portal.js: Supabase OAuth must use the PKCE authorization-code flow")
        if "signInWithPassword" not in portal_script:
            fail("admin/portal.js: Supabase email/password authentication is not configured")
        if "diagnoseAuthTransport" not in portal_script or "AuthRetryableFetchError" not in portal_script:
            fail("admin/portal.js: Supabase transport failures must trigger an actionable health diagnostic")
        if "await diagnoseAuthTransport(error)" not in portal_script:
            fail("admin/portal.js: resolved and thrown auth transport errors must use the health diagnostic")
        if "تعذر التحقق من صلاحيات الحساب" not in portal_script:
            fail("admin/portal.js: database membership errors must not be treated as unknown users")
        if "loadSiteStats" not in portal_script or 'id="articleCount"' not in portal_html:
            fail("admin portal: generated content statistics are missing")
        for raw in portal.refs:
            parts = urlsplit(raw)
            if parts.scheme or raw.startswith("//") or not parts.path:
                continue
            target = PUBLIC / unquote(parts.path).lstrip("/")
            if parts.path.endswith("/") or not target.suffix:
                target = target / "index.html"
            if not target.is_file():
                fail(f"admin/index.html: missing local dependency {raw}")
    except (OSError, UnicodeError) as exc:
        fail(f"admin/index.html: cannot parse admin HTML ({exc})")

# Validate the generated developer tools hub and all tool detail routes.
tools_index = PUBLIC / "tools" / "index.html"
if tools_index.is_file():
    tools_html = tools_index.read_text(encoding="utf-8")
    blog_index = PUBLIC / "blog" / "index.html"
    if not blog_index.is_file() or "articleSearch" not in blog_index.read_text(encoding="utf-8") or "articleSort" not in blog_index.read_text(encoding="utf-8"):
        fail("blog archive: search and sorting controls are missing")
    if (tools_html.count("<article class=tool-card") + tools_html.count('<article class="tool-card"')) != 17:
        fail("tools/index.html: expected exactly 17 tool cards")
    for slug in ("meta-generator", "serp-preview", "robots-generator", "sitemap-validator", "schema-generator", "json-formatter", "html-formatter", "css-formatter", "javascript-minifier", "word-counter", "seo-slug-generator", "blogger-cleaner", "open-graph-generator", "htaccess-generator", "json-csv-converter", "faq-schema-generator", "keyword-density-checker"):
        expected_urls.add(f"{BASE}/tools/{slug}/")
        route = PUBLIC / "tools" / slug / "index.html"
        if not route.is_file():
            fail(f"missing generated tool route: /tools/{slug}/")
        else:
            page = route.read_text(encoding="utf-8")
            if "global-category-cloud" not in page:
                fail(f"tools/{slug}/: global category cloud is missing")
            if not ('id="toolApp"' in page or "id=toolApp" in page) or not (f'data-tool="{slug}"' in page or f"data-tool={slug}" in page):
                fail(f"tools/{slug}/: tool application mount point is missing")


# Ensure the retired article TOC builder is not shipped; keep the shared app bundle.
app_script_path = PUBLIC / "assets" / "js" / "app.js"
if app_script_path.is_file():
    app_script = app_script_path.read_text(encoding="utf-8")
    if "tocNav.replaceChildren" in app_script or "data-article-toc" in app_script:
        fail("assets/js/app.js: retired article TOC code is still present")
else:
    fail("assets/js/app.js is missing from the generated site")

# The global navigation must expose every published tool and both grouped menus.
if tools_index.is_file():
    for slug in ("meta-generator", "serp-preview", "robots-generator", "sitemap-validator", "schema-generator", "json-formatter", "html-formatter", "css-formatter", "javascript-minifier", "word-counter", "seo-slug-generator", "blogger-cleaner", "open-graph-generator", "htaccess-generator", "json-csv-converter", "faq-schema-generator", "keyword-density-checker"):
        if homepage_html.count(f"/tools/{slug}/") < 2:
            fail(f"homepage navigation: tool route {slug} must appear in desktop and mobile dropdowns")
    if "nav-dropdown-panel" not in homepage_html or "pricing.html" not in homepage_html or "process.html" not in homepage_html:
        fail("homepage navigation: grouped tools/services menus or their links are missing")

try:
    sitemap = ET.parse(PUBLIC / "sitemap.xml")
    ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    sitemap_values = [(node.text or "").strip() for node in sitemap.findall(".//sm:loc", ns)]
    sitemap_urls = set(sitemap_values)
    if len(sitemap_values) != len(sitemap_urls):
        fail("sitemap.xml contains duplicate URL entries")
    missing = expected_urls - sitemap_urls
    extra = sitemap_urls - expected_urls
    if missing:
        fail(f"sitemap missing {len(missing)} canonical URL(s): {', '.join(sorted(missing)[:5])}")
    if extra:
        fail(f"sitemap contains {len(extra)} URL(s) without a matching published page: {', '.join(sorted(extra)[:5])}")
    for value in sitemap_urls:
        if not value.startswith(BASE + "/") and value != BASE:
            fail(f"sitemap.xml contains a URL outside the canonical host: {value}")
except (OSError, ET.ParseError) as exc:
    fail(f"invalid generated sitemap.xml ({exc})")

robots_path = PUBLIC / "robots.txt"
if robots_path.is_file():
    robots_text = robots_path.read_text(encoding="utf-8")
    if "Sitemap: https://larache.xyz/sitemap.xml" not in robots_text:
        fail("robots.txt must advertise the canonical sitemap URL")
else:
    fail("robots.txt is missing from the generated site")

if errors:
    print(f"Hugo output validation failed: {len(errors)} error(s).")
    sys.exit(1)

print(f"Hugo output validation passed: {len(source_html) - 1} legacy routes, {len(generated_articles)} articles, canonical URLs, local references, required assets and sitemap.")
