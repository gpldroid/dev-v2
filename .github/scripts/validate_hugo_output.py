#!/usr/bin/env python3
"""Validate Hugo output against the legacy public URL inventory."""
from __future__ import annotations

import sys
import html
import json
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit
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
        self.stylesheets: set[str] = set()
        self.deferred_stylesheets: set[str] = set()
        self.inline_link_handlers = 0
        self.preconnects: set[str] = set()
        self.noscript_stylesheets: set[str] = set()
        self.in_noscript = False
        self.has_blog_article_grid = False
        self.article_card_count = 0

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        data = dict(attrs)
        class_tokens = (data.get("class") or "").split()
        if "blog-article-grid" in class_tokens:
            self.has_blog_article_grid = True
        if tag == "article" and "article-card" in class_tokens:
            self.article_card_count += 1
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
            if "stylesheet" in rel.split():
                self.stylesheets.add(href)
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
ARTICLE_SECTIONS = ("web-development", "artificial-intelligence", "digital-marketing", "productivity", "python")
markdown_articles = sorted(article for section in ARTICLE_SECTIONS for article in (ROOT / "content" / section).glob("*.md") if article.name != "_index.md")
now_utc = datetime.now(timezone.utc)
future_article_urls: set[str] = set()
alias_article_urls: set[str] = set()
for article in markdown_articles:
    raw = article.read_text(encoding="utf-8")
    aliases_match = re.search(r"(?ms)^aliases:\s*\n(.*?)(?=^[A-Za-z_][\w-]*:|\Z)", raw)
    if aliases_match:
        alias_article_urls.update(
            value.rstrip("/")
            for value in re.findall(r"""(?m)^\s*-\s*["']([^"']+)["']\s*$""", aliases_match.group(1))
        )
    date_match = re.search(r'^date:\s*["\']?([^"\'\n]+)', raw, re.MULTILINE)
    url_match = re.search(r'^url:\s*["\']([^"\']+)["\']', raw, re.MULTILINE)
    if date_match and url_match:
        try:
            publication_date = datetime.fromisoformat(date_match.group(1).strip().replace("Z", "+00:00"))
            if publication_date.tzinfo is None:
                publication_date = publication_date.replace(tzinfo=timezone.utc)
            if publication_date > now_utc:
                future_article_urls.add(url_match.group(1).rstrip('/'))
        except ValueError:
            fail(f"{article.name}: invalid publication date")

for source in source_html:
    relative = source.relative_to(LEGACY)
    output = PUBLIC / relative
    legacy_url = f"/{relative.as_posix()}"
    if legacy_url.rstrip('/') in future_article_urls:
        continue
    if not output.is_file():
        fail(f"missing generated legacy route: /{relative.as_posix()}")
        continue
    # Hugo aliases intentionally emit lightweight redirect documents, not full article pages.
    # Keep the legacy route available without applying canonical-page shell checks to it.
    if legacy_url.rstrip("/") in alias_article_urls:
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

def markdown_article_route(article: Path) -> str:
    raw = article.read_text(encoding="utf-8")
    match = re.search(r"^url:\s*[\"']?([^\"'\s]+)", raw, re.MULTILINE)
    if not match:
        fail(f"{article.name}: missing explicit article URL")
        return f"/blog/articles/{article.stem}.html"
    return match.group(1)


def generated_route_path(route: str) -> Path:
    route_path = unquote(urlsplit(route).path).lstrip("/")
    target = PUBLIC / route_path
    if route_path.endswith("/") or not target.suffix:
        return target / "index.html"
    return target


published_markdown_articles = [
    article for article in markdown_articles
    if markdown_article_route(article).rstrip("/") not in future_article_urls
]
generated_articles = [
    generated_route_path(markdown_article_route(article))
    for article in published_markdown_articles
    if generated_route_path(markdown_article_route(article)).is_file()
]
for article in published_markdown_articles:
    route = markdown_article_route(article)
    if not generated_route_path(route).is_file():
        fail(f"{article.name}: published Markdown article has no generated page at {route}")

# Python is a first-class learning archive: every lesson must be visible,
# indexable, and use their own generated social/Article image metadata.
# The homepage exposes exactly seven parent-category cards and links.
homepage_path = PUBLIC / "index.html"
if not homepage_path.is_file():
    fail("index.html: homepage output is missing")
else:
    homepage_html = homepage_path.read_text(encoding="utf-8")
    category_section = re.search(
        r'<section\b(?=[^>]*class="[^"]*\bhome-category-grid-section\b")[^>]*>(.*?)</section>',
        homepage_html,
        re.S,
    )
    if not category_section:
        fail("index.html: seven-parent category section is missing")
    else:
        parent_links = re.findall(r'href="/topics/([^/]+)/"', category_section.group(1))
        if len(set(parent_links)) != 7:
            fail(f"index.html: expected exactly seven parent category links, found {len(set(parent_links))}")

python_lessons = sorted((ROOT / "content" / "python").glob("*.md"))
python_lessons = [path for path in python_lessons if path.name != "_index.md"]
python_archive = PUBLIC / "python" / "index.html"
if not python_archive.is_file():
    fail("python/index.html: learning-series archive is missing")
else:
    archive_html = python_archive.read_text(encoding="utf-8")
    lesson_routes = [markdown_article_route(path) for path in python_lessons]
    missing_lessons = [route for route in lesson_routes if f'href="{route}"' not in archive_html]
    if missing_lessons:
        fail("python/index.html: learning archive does not link to every lesson: " + ", ".join(missing_lessons))
    archive_parser = OutputParser()
    archive_parser.feed(archive_html)
    archive_parser.close()
    if archive_parser.article_card_count < len(python_lessons):
        fail(f"python/index.html: expected {len(python_lessons)} visible lesson cards, found {archive_parser.article_card_count}")
for lesson in python_lessons:
    route = markdown_article_route(lesson)
    output = generated_route_path(route)
    if not output.is_file():
        continue
    lesson_html = output.read_text(encoding="utf-8")
    if 'property="og:type" content="article"' not in lesson_html:
        fail(f"{lesson.name}: Python lesson must emit Open Graph article metadata")
    expected_image = f"/images/posts/{lesson.stem}.webp"
    if f'property="og:image" content="{BASE}{expected_image}"' not in lesson_html:
        fail(f"{lesson.name}: social preview must use its own article cover, not the site logo")
    if '"@type":"Article"' not in lesson_html and '"@type": "Article"' not in lesson_html:
        fail(f"{lesson.name}: missing Article structured data")
if len(generated_articles) != len(published_markdown_articles):
    fail(
        f"article count mismatch: {len(published_markdown_articles)} currently published Markdown sources, "
        f"{len(generated_articles)} Hugo outputs"
    )

# Use the declared Hugo URL so directory routes and legacy .html routes match
# the canonical URL and sitemap entry generated by Hugo.
for article in published_markdown_articles:
    route = markdown_article_route(article)
    expected_urls.add(f"{BASE}{route if route.startswith('/') else '/' + route}")
 

for required in ("assets/css/style.css", "robots.txt", "ads.txt", "CNAME", "favicon.svg", "manifest.webmanifest", "404.html", "sitemap.xml", "admin/index.html", "admin/config.yml", "llms.txt", "assets/css/tools.css", "assets/js/tools.js", "tools/index.html"):
    if not (PUBLIC / required).is_file():
        fail(f"missing required public file: {required}")

# The 404 page must be generated by Hugo and inherit the shared site shell.
error_page_path = PUBLIC / "404.html"
if (ROOT / "static" / "404.html").exists():
    fail("static/404.html duplicates the shared Hugo shell; remove it and use layouts/404.html")
if error_page_path.is_file():
    error_html = error_page_path.read_text(encoding="utf-8")
    for marker, label in (
        ('<header class="header">', "shared header"),
        ('class="navlinks"', "desktop navigation"),
        ('id="mobileNav"', "mobile navigation"),
        ('class="nav-dropdown-panel', "shared dropdown navigation"),
        ('<footer class="footer">', "shared footer"),
        ('/assets/css/style.css', "shared stylesheet"),
        ('/assets/js/app.js', "shared site JavaScript"),
        ('name="robots" content="noindex,nofollow"', "noindex policy"),
    ):
        if marker not in error_html:
            fail(f"404.html: missing {label}")
    if 'dir="rtl"' not in error_html or 'lang="ar-MA"' not in error_html:
        fail("404.html: expected Arabic RTL document language")

# Legacy category/tag paths are redirect aliases; the canonical archives live under /topics/.
for legacy in ("categories", "tags"):
    redirect_page = PUBLIC / legacy / "index.html"
    if not redirect_page.is_file():
        fail(f"{legacy}/index.html: legacy directory redirect is missing")
        continue
    redirect_html = redirect_page.read_text(encoding="utf-8")
    if 'http-equiv="refresh"' not in redirect_html or "/topics/" not in redirect_html:
        fail(f"{legacy}/index.html: legacy directory must redirect to /topics/")

legacy_category_pages = sorted((PUBLIC / "categories").glob("*/index.html")) if (PUBLIC / "categories").is_dir() else []
if not legacy_category_pages:
    fail("categories/: no preserved legacy category aliases were generated")
for alias_page in legacy_category_pages:
    alias_html = alias_page.read_text(encoding="utf-8")
    if not re.search(r'<meta\b[^>]*http-equiv=["\']refresh["\']', alias_html, re.I):
        fail(f"{alias_page.relative_to(PUBLIC)}: old category path is not a redirect alias")
        continue
    destination = re.search(r"url\s*=\s*([^;\s\"'<>]+)", alias_html, re.I)
    if not destination:
        fail(f"{alias_page.relative_to(PUBLIC)}: redirect destination is missing")
        continue
    target_path = unquote(urlsplit(html.unescape(destination.group(1))).path).lstrip("/")
    target_file = PUBLIC / target_path
    if target_path.endswith("/") or not target_file.suffix:
        target_file = target_file / "index.html"
    if not target_file.is_file():
        fail(f"{alias_page.relative_to(PUBLIC)}: redirect target does not exist")

# Every new parent and child taxonomy page is canonical, indexable and in the sitemap.
topic_sources = sorted((ROOT / "content" / "topics").rglob("_index.md"))
for topic_source in topic_sources:
    relative = topic_source.relative_to(ROOT / "content" / "topics")
    route = "/topics/" if relative == Path("_index.md") else f"/topics/{relative.parent.as_posix().strip('/')}/"
    output = generated_route_path(route)
    if not output.is_file():
        fail(f"missing generated taxonomy page: {route}")
        continue
    parser = OutputParser()
    parser.feed(output.read_text(encoding="utf-8"))
    parser.close()
    expected = BASE + route
    if parser.canonicals != [expected]:
        fail(f"{route}: taxonomy canonical mismatch; expected {expected}")
    if parser.h1 != 1 or parser.h2 < 1:
        fail(f"{route}: taxonomy page must contain one H1 and at least one H2")
    if "noindex" in parser.robots.lower():
        fail(f"{route}: taxonomy page must be indexable")
    expected_urls.add(expected)

# Include canonical section landing pages in the expected sitemap inventory.
for section in ARTICLE_SECTIONS:
    section_path = PUBLIC / section / "index.html"
    if not section_path.is_file():
        fail(f"missing generated section landing page: /{section}/")
    else:
        section_parser = OutputParser()
        section_parser.feed(section_path.read_text(encoding="utf-8"))
        section_parser.close()
        expected_section = f"{BASE}/{section}/"
        if section_parser.canonicals != [expected_section]:
            fail(f"{section}/index.html: section canonical mismatch; expected {expected_section}")
        if section == "productivity":
            if "noindex" not in section_parser.robots.lower():
                fail("productivity section must remain noindex until it has substantive content")
        elif "noindex" in section_parser.robots.lower():
            fail(f"{section}/index.html: populated section must remain indexable")
        if "noindex" not in section_parser.robots.lower():
            expected_urls.add(expected_section)

# The explainer-video library is a first-class, indexable section page.
videos_path = PUBLIC / "videos" / "index.html"
if not videos_path.is_file():
    fail("missing generated video library page: /videos/")
else:
    videos_html = videos_path.read_text(encoding="utf-8")
    videos_parser = OutputParser()
    videos_parser.feed(videos_html)
    videos_parser.close()
    expected_videos = f"{BASE}/videos/"
    if videos_parser.canonicals != [expected_videos]:
        fail("videos/index.html: canonical URL must be /videos/")
    if videos_parser.h1 != 1 or videos_parser.h2 < 1:
        fail("videos/index.html: expected one H1 and at least one H2")
    if 'class="video-library-grid"' not in videos_html or "<video" not in videos_html:
        fail("videos/index.html: responsive video grid or playable video cards are missing")
    manifest_path = ROOT / "data" / "article_videos.json"
    try:
        video_manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        published_video_count = videos_html.count("<video ")
        if published_video_count != len(video_manifest):
            fail(
                f"videos/index.html: expected {len(video_manifest)} video cards, "
                f"found {published_video_count}"
            )
    except (OSError, json.JSONDecodeError) as exc:
        fail(f"videos/index.html: cannot validate the video manifest ({exc})")
    expected_urls.add(expected_videos)

# Validate the editorial homepage category cloud and article discovery sections.
homepage_path = PUBLIC / "index.html"
if homepage_path.is_file():
    homepage_html = homepage_path.read_text(encoding="utf-8")
    desktop_nav_match = re.search(r'<nav class="navlinks"[^>]*>(.*?)</nav>', homepage_html, re.S)
    mobile_nav_match = re.search(r'<nav class="mobile-nav[^"]*"[^>]*>(.*?)</nav>', homepage_html, re.S)
    if not desktop_nav_match or not mobile_nav_match:
        fail("homepage is missing desktop or mobile navigation")
    else:
        taxonomy_source = (ROOT / "data" / "taxonomy.yml").read_text(encoding="utf-8")
        parent_slugs = re.findall(r'^    slug: "([^"]+)"
    # Scope discovery-card counts to the chronological grid. The sidebar also
    # intentionally renders four article-card components under "مواضيع مميزة".
    grid_match = re.search(
        r'<div class="home-featured-grid homepage-article-grid">(.*?)</section>',
        homepage_html,
        re.DOTALL,
    )
    featured_grid_html = grid_match.group(1) if grid_match else ""
    featured_grid_cards = featured_grid_html.count('class="card article-card"')
    hidden_featured_cards = featured_grid_html.count('class="discovery-card is-hidden"')
    initially_visible_featured_cards = featured_grid_cards - hidden_featured_cards
    if initially_visible_featured_cards != 8:
        fail(f"homepage: expected exactly 8 initially visible chronological article cards; found {initially_visible_featured_cards}")
    if featured_grid_cards < 8:
        fail(f"homepage: expected at least 8 article cards in the full archive grid; found {featured_grid_cards}")
    if featured_grid_cards > 20:
        fail(f"homepage: limit pre-rendered discovery cards to 20 to protect mobile DOM and LCP; found {featured_grid_cards}")
    if featured_grid_cards > 8 and 'class="discovery-load-more"' not in homepage_html:
        fail("homepage: load-more button is missing although more than 8 articles are available")
    if 'class="news-stream"' in homepage_html or "news-stream" in homepage_html:
        fail("homepage: removed news-stream ticker is still present in generated HTML")
    if "مختارات حديثة" in homepage_html:
        fail("homepage: obsolete featured-section heading is still present")
    if "assets/css/article-covers.css" not in homepage_html:
        fail("homepage: topic-card cover stylesheet is missing")
    if "استكشف مكتبة المقالات وابحث حسب التصنيف" in homepage_html:
        fail("homepage: replaced generic article-library button is still present")
    if 'class="ad-container"' in homepage_html or 'class="adsbygoogle"' in homepage_html:
        fail("homepage: AdSense ad unit container must be removed")
    if 'name="adsense-loader" content="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-6996931662051674"' not in homepage_html:
        fail("homepage: deferred AdSense configuration was removed; preserve site-wide AdSense integration")
    if '<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js' in homepage_html:
        fail("homepage: AdSense must not execute from the critical head path")
    app_js = (PUBLIC / "assets" / "js" / "app.js").read_text(encoding="utf-8")
    if "scheduleAdsense" not in app_js or "setTimeout(loadAdsense,3000)" not in app_js:
        fail("homepage: AdSense must be scheduled after the initial page load")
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
            continue
        if cover_file.suffix.lower() == ".webp" and cover_file.parent.name == "posts":
            for width in (480, 768):
                variant = cover_file.with_name(f"{cover_file.stem}-{width}.webp")
                if not variant.is_file():
                    fail(f"homepage: responsive {width}px article cover is missing: {variant.relative_to(PUBLIC)}")
    if 'srcset="' not in homepage_html or "-480.webp 480w" not in homepage_html or "-768.webp 768w" not in homepage_html:
        fail("homepage: article cards must expose 480px and 768px responsive cover sources")
    expected_topic_covers = homepage_html.count('class="home-topic-cover-link"')
    popular_grid_start = homepage_html.find('<div class="home-popular-grid">')
    popular_grid_end = homepage_html.find("</section>", popular_grid_start)
    popular_grid_html = (
        homepage_html[popular_grid_start:popular_grid_end]
        if popular_grid_start >= 0 and popular_grid_end > popular_grid_start
        else ""
    )
    popular_grid_cards = popular_grid_html.count('class="card article-card"')
    category_grid_match = re.search(
        r'<div class="home-category-grid home-featured-grid homepage-article-grid">(.*?)</div>\s*</section>',
        homepage_html,
        re.DOTALL,
    )
    category_grid_html = category_grid_match.group(1) if category_grid_match else ""
    category_mosaic_cards = category_grid_html.count('class="card article-card"')
    expected_total_covers = expected_topic_covers + featured_grid_cards + popular_grid_cards + category_mosaic_cards
    if len(homepage_cover_sources) != expected_total_covers:
        fail(
            f"homepage: expected {expected_topic_covers} topic-card covers, "
            f"{featured_grid_cards} archive covers, {popular_grid_cards} sidebar covers "
            f"and {category_mosaic_cards} category mosaic covers "
            f"({expected_total_covers} total), "
            f"found {len(homepage_cover_sources)}"
        )
    tajawal_stylesheet = lambda href: urlsplit(href).path.endswith("/vendor/fonts/tajawal.css")
    fontawesome_stylesheet = lambda href: urlsplit(href).path.endswith("/vendor/fontawesome/css/all.min.css")
    if not any(tajawal_stylesheet(href) for href in homepage_parser.preloaded_stylesheets):
        fail("homepage: self-hosted Tajawal stylesheet should be preloaded")
    if any(fontawesome_stylesheet(href) for href in homepage_parser.preloaded_stylesheets):
        fail("homepage: Font Awesome should not be preloaded because its stylesheet is intentionally non-critical")
    if any(tajawal_stylesheet(href) for href in homepage_parser.deferred_stylesheets):
        fail("homepage: Tajawal must be available during the initial render")
    if not any(fontawesome_stylesheet(href) for href in homepage_parser.stylesheets):
        fail("homepage: Font Awesome must be loaded as a normal self-hosted stylesheet")
    if any(fontawesome_stylesheet(href) for href in homepage_parser.deferred_stylesheets):
        fail("homepage: Font Awesome must not depend on JavaScript to become visible")
    if homepage_parser.inline_link_handlers:
        fail("homepage: stylesheet links must not use inline event handlers blocked by CSP")
    tajawal_css_path = PUBLIC / "vendor" / "fonts" / "tajawal.css"
    fontawesome_css_path = PUBLIC / "vendor" / "fontawesome" / "css" / "all.min.css"
    if not tajawal_css_path.is_file() or "font-display:swap" not in tajawal_css_path.read_text(encoding="utf-8"):
        fail("homepage: self-hosted Tajawal font stylesheet or swap display declaration is missing")
    if not fontawesome_css_path.is_file():
        fail("homepage: self-hosted Font Awesome stylesheet is missing")
    else:
        if fontawesome_css_path.stat().st_size > 60000:
            fail("homepage: Font Awesome CSS was not subset to the icon classes used by the site")
        fontawesome_css = fontawesome_css_path.read_text(encoding="utf-8")
        required_fontawesome_fonts = (
            "fa-brands-400.woff2", "fa-regular-400.woff2",
            "fa-solid-900.woff2", "fa-v4compatibility.woff2",
        )
        if any(name not in fontawesome_css for name in required_fontawesome_fonts):
            fail("homepage: Font Awesome stylesheet is missing a required local font reference")
        for name in required_fontawesome_fonts:
            if not (PUBLIC / "vendor" / "fontawesome" / "webfonts" / name).is_file():
                fail(f"homepage: local Font Awesome font file is missing: {name}")
    required_browser_assets = (
        "pdfjs/pdf.mjs", "pdfjs/pdf.worker.mjs", "pdfjs/VERSION.txt",
        "prettier/standalone.js", "prettier/plugins/html.js",
        "prettier/plugins/postcss.js", "prettier/plugins/babel.js",
        "terser/bundle.min.js", "decap-cms.js", "DEPENDENCIES.txt",
    )
    for asset in required_browser_assets:
        asset_path = PUBLIC / "vendor" / "js" / asset
        minimum_size = 5 if asset.endswith("VERSION.txt") else (10 if asset.endswith(".txt") else 1000)
        if not asset_path.is_file() or asset_path.stat().st_size < minimum_size:
            fail(f"browser dependency is missing or incomplete: {asset}")
    for directory in ("pdfjs/standard_fonts", "pdfjs/cmaps", "pdfjs/wasm"):
        directory_path = PUBLIC / "vendor" / "js" / directory
        if not directory_path.is_dir() or not any(path.is_file() for path in directory_path.rglob("*")):
            fail(f"missing or empty browser dependency directory: {directory}")

    for name in ("Tajawal-Regular.ttf", "Tajawal-Medium.ttf", "Tajawal-Bold.ttf", "Tajawal-ExtraBold.ttf"):
        if not (PUBLIC / "vendor" / "fonts" / "tajawal" / name).is_file():
            fail(f"homepage: local Tajawal font file is missing: {name}")
    tajawal_css = tajawal_css_path.read_text(encoding="utf-8") if tajawal_css_path.is_file() else ""
    if any(name not in tajawal_css for name in ("Tajawal-Regular.ttf", "Tajawal-Medium.ttf", "Tajawal-Bold.ttf", "Tajawal-ExtraBold.ttf")):
        fail("homepage: Tajawal stylesheet is missing a required local font reference")
    if "fonts.googleapis.com" in homepage_html or "cdnjs.cloudflare.com/ajax/libs/font-awesome" in homepage_html:
        fail("homepage: font stylesheets must not rely on Google Fonts or cdnjs")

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

    if "related-title" in article_html:
        sections = re.findall(
            r'<section\b[^>]*class="[^"]*article-discovery[^"]*"[^>]*>(.*?)</section>',
            article_html,
            re.DOTALL,
        )
        if len(sections) != 1:
            fail(f"{article_path.name}: expected one title-derived related-content section")
        elif count_discovery_cards(sections[0]) < 4:
            fail(f"{article_path.name}: related-content section must render at least four cards")
        elif count_discovery_cards(sections[0]) > 4 and "discovery-load-more" not in sections[0]:
            fail(f"{article_path.name}: related-content section needs a show-more control")
        discovery_pages += 1
if not discovery_pages:
    fail("blog articles: no page renders the title-derived related-content section")

# Catch regressions where a published tool route has no matching executable configuration.
tools_source = (ROOT / "assets" / "js" / "tools.js").read_text(encoding="utf-8")
if "'keyword-density-checker':" not in tools_source:
    fail("tools.js: keyword-density-checker route has no matching tool configuration")

# Validate Decap CMS and its Git-backed editorial workflow.
admin_dir = PUBLIC / "admin"
admin_index_path = admin_dir / "index.html"
admin_config_path = admin_dir / "config.yml"
if not admin_index_path.is_file() or not admin_config_path.is_file():
    fail("Decap CMS: admin/index.html and admin/config.yml must be published")
else:
    admin_html = admin_index_path.read_text(encoding="utf-8")
    admin_config = admin_config_path.read_text(encoding="utf-8")
    admin_parser = OutputParser()
    try:
        admin_parser.feed(admin_html)
        admin_parser.close()
        if "/vendor/js/decap-cms.js" not in admin_html:
            fail("admin/index.html: locally hosted Decap CMS 3.20.0 script is missing")
        if not admin_parser.title_text.strip():
            fail("admin/index.html: missing title element")
        if "name: turbo-github" not in admin_config:
            fail("admin/config.yml: GitHub Turbo backend is required")
        site_id_match = re.search(r"(?m)^\s*turbo_site_id:\s*([0-9a-fA-F-]{36})\s*$", admin_config)
        if not site_id_match or not re.fullmatch(r"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[1-5][0-9a-fA-F]{3}-[89abAB][0-9a-fA-F]{3}-[0-9a-fA-F]{12}", site_id_match.group(1)):
            fail("admin/config.yml: turbo_site_id must be a valid Decap Turbo UUID")
        if "branch: main" not in admin_config:
            fail("admin/config.yml: backend must target main")
        if "publish_mode: editorial_workflow" not in admin_config:
            fail("admin/config.yml: editorial workflow must be enabled")
        if "media_folder: static/uploads" not in admin_config or "public_folder: /uploads/" not in admin_config:
            fail("admin/config.yml: media paths must use static/uploads and /uploads/")
        for collection in ("blog_articles", "guides", "services", "platforms", "site_pages", "tools", "site_indexes"):
            if f"name: {collection}" not in admin_config:
                fail(f"admin/config.yml: missing collection {collection}")
        for raw in admin_parser.refs:
            parts = urlsplit(raw)
            if parts.scheme or raw.startswith("//") or not parts.path:
                continue
            target = PUBLIC / unquote(parts.path).lstrip("/")
            if parts.path.endswith("/") or not target.suffix:
                target = target / "index.html"
            if not target.is_file():
                fail(f"admin/index.html: missing local dependency {raw}")
    except (OSError, UnicodeError) as exc:
        fail(f"admin/index.html: cannot parse Decap CMS HTML ({exc})")

# Validate the generated developer tools hub and all tool detail routes.
tools_index = PUBLIC / "tools" / "index.html"
if tools_index.is_file():
    tools_html = tools_index.read_text(encoding="utf-8")
    blog_index = PUBLIC / "blog" / "index.html"
    if not blog_index.is_file() or "articleSearch" not in blog_index.read_text(encoding="utf-8") or "articleSort" not in blog_index.read_text(encoding="utf-8"):
        fail("blog archive: search and sorting controls are missing")
    if (tools_html.count("<article class=tool-card") + tools_html.count('<article class="tool-card"')) != 21:
        fail("tools/index.html: expected exactly 21 tool cards")
    for slug in ("meta-generator", "serp-preview", "robots-generator", "sitemap-validator", "schema-generator", "json-formatter", "html-formatter", "css-formatter", "javascript-formatter", "typescript-formatter", "markdown-formatter", "yaml-formatter", "javascript-minifier", "word-counter", "seo-slug-generator", "blogger-cleaner", "open-graph-generator", "htaccess-generator", "json-csv-converter", "faq-schema-generator", "keyword-density-checker"):
        expected_urls.add(f"{BASE}/tools/{slug}/")
        route = PUBLIC / "tools" / slug / "index.html"
        if not route.is_file():
            fail(f"missing generated tool route: /tools/{slug}/")
        else:
            page = route.read_text(encoding="utf-8")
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
    for slug in ("meta-generator", "serp-preview", "robots-generator", "sitemap-validator", "schema-generator", "json-formatter", "html-formatter", "css-formatter", "javascript-formatter", "typescript-formatter", "markdown-formatter", "yaml-formatter", "javascript-minifier", "word-counter", "seo-slug-generator", "blogger-cleaner", "open-graph-generator", "htaccess-generator", "json-csv-converter", "faq-schema-generator", "keyword-density-checker"):
        if homepage_html.count(f"/tools/{slug}/") < 2:
            fail(f"homepage navigation: tool route {slug} must appear in desktop and mobile dropdowns")
    if "nav-dropdown-panel" not in homepage_html or "pricing.html" not in homepage_html or "process.html" not in homepage_html:
        fail("homepage navigation: grouped tools/services menus or their links are missing")

# Validate the books archive, detail pages, and local-only PDF policy.
books_index = PUBLIC / "books" / "index.html"
if not books_index.is_file():
    fail("books archive: missing generated /books/ route")
else:
    books_html = books_index.read_text(encoding="utf-8")
    books_parser = OutputParser()
    books_parser.feed(books_html)
    books_parser.close()
    if books_parser.canonicals != [f"{BASE}/books/"]:
        fail("books archive: canonical URL must be /books/")
    if books_parser.h1 != 1 or books_parser.h2 < 1:
        fail("books archive: expected one H1 and at least one H2")
    if "assets/css/books.css" not in books_html or "assets/js/books.js" not in books_html:
        fail("books archive: local books CSS or filtering script is missing")
    if "bookSearch" not in books_html or ("booksGrid" not in books_html and "books-empty-state" not in books_html):
        fail("books archive: search interface is missing")
    expected_urls.add(f"{BASE}/books/")

book_pages = sorted(path for path in (PUBLIC / "books").glob("*/index.html") if path.parent.name != "pdf" and path.parent.name != "covers")
for book_page in book_pages:
    book_html = book_page.read_text(encoding="utf-8")
    book_parser = OutputParser()
    book_parser.feed(book_html)
    book_parser.close()
    relative_route = book_page.parent.relative_to(PUBLIC).as_posix()
    expected_canonical = f"{BASE}/{relative_route}/"
    if book_parser.canonicals != [expected_canonical]:
        fail(f"{relative_route}: canonical URL mismatch")
    if book_parser.h1 != 1 or book_parser.h2 < 1:
        fail(f"{relative_route}: expected one H1 and at least one H2")
    if "bookReaderStart" not in book_html or "bookReaderCanvas" not in book_html or "data-book-pdf=" not in book_html:
        fail(f"{relative_route}: in-page PDF.js reader controls are missing")
    pdf_match = re.search(r'data-pdf-file="([^"]*)"', book_html)
    pdf_pending = 'data-pdf-pending="true"' in book_html
    if not pdf_match:
        fail(f"{relative_route}: local PDF metadata is missing")
    else:
        raw_pdf = html.unescape(pdf_match.group(1)).strip()
        if (not raw_pdf or raw_pdf == "pending") and pdf_pending:
            pass  # Online-first editorial edition; PDF generation is not yet published.
        else:
            parts = urlsplit(raw_pdf)
            if not raw_pdf or parts.scheme or parts.netloc or not parts.path.startswith("/books/pdf/") or ".." in parts.path.split("/"):
                fail(f"{relative_route}: PDF must be a local path under /books/pdf/")
            else:
                pdf_target = PUBLIC / unquote(parts.path).lstrip("/")
                if not pdf_target.is_file():
                    fail(f"{relative_route}: referenced local PDF does not exist: {raw_pdf}")
                elif not pdf_target.read_bytes().startswith(b"%PDF-"):
                    fail(f"{relative_route}: referenced file is not a valid PDF header: {raw_pdf}")
    for cover in re.findall(r'<img[^>]+src="([^"]+)"', book_html, re.IGNORECASE):
        cover_path = urlsplit(html.unescape(cover)).path
        if "/books/covers/" in cover_path and not (PUBLIC / unquote(cover_path).lstrip("/")).is_file():
            fail(f"{relative_route}: local book cover is missing: {cover}")
    expected_urls.add(expected_canonical)

# Include the published online-first book chapter section in the canonical sitemap inventory.
chapter_root = PUBLIC / "book-chapters"
if chapter_root.is_dir():
    for chapter_index in chapter_root.rglob("index.html"):
        relative_chapter = chapter_index.parent.relative_to(PUBLIC).as_posix()
        expected_urls.add(f"{BASE}/{relative_chapter}/")

# PDF links anywhere in generated HTML must never point to an external host.
for html_path in PUBLIC.rglob("*.html"):
    html_text = html_path.read_text(encoding="utf-8")
    for raw_pdf in re.findall(r'(?:href|src|data)="([^"]+\.pdf(?:[?#][^"]*)?)"', html_text, re.IGNORECASE):
        parts = urlsplit(html.unescape(raw_pdf))
        if parts.scheme or parts.netloc or not parts.path.startswith("/books/pdf/"):
            fail(f"{html_path.relative_to(PUBLIC).as_posix()}: external or non-library PDF reference is forbidden: {raw_pdf}")

# Include explicitly routed informational Markdown pages (for example, /about.html)
# in the expected canonical sitemap inventory, not only routes mirrored from legacy HTML.
for info_page in sorted((ROOT / "content" / "pages").glob("*.md")):
    raw = info_page.read_text(encoding="utf-8")
    if re.search(r"(?m)^draft:\s*true\s*$", raw, re.IGNORECASE):
        continue
    route_match = re.search(r"""(?m)^url:\s*["']([^"']+)["']\s*$""", raw)
    if not route_match:
        continue
    route = route_match.group(1)
    target = generated_route_path(route)
    if not target.is_file():
        fail(f"{info_page.name}: informational page route is not generated: {route}")
        continue
    expected_urls.add(f"{BASE}{route if route.startswith('/') else '/' + route}")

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
, taxonomy_source, re.M)
        if len(parent_slugs) != 7:
            fail(f"taxonomy.yml must define exactly seven parents; found {len(parent_slugs)}")
        for slug in parent_slugs:
            route = f'href="/topics/{slug}/"'
            if route not in desktop_nav_match.group(1):
                fail(f"desktop navigation is missing parent category /topics/{slug}/")
            if route not in mobile_nav_match.group(1):
                fail(f"mobile navigation is missing parent category /topics/{slug}/")
    # Scope discovery-card counts to the chronological grid. The sidebar also
    # intentionally renders four article-card components under "مواضيع مميزة".
    grid_match = re.search(
        r'<div class="home-featured-grid homepage-article-grid">(.*?)</section>',
        homepage_html,
        re.DOTALL,
    )
    featured_grid_html = grid_match.group(1) if grid_match else ""
    featured_grid_cards = featured_grid_html.count('class="card article-card"')
    hidden_featured_cards = featured_grid_html.count('class="discovery-card is-hidden"')
    initially_visible_featured_cards = featured_grid_cards - hidden_featured_cards
    if initially_visible_featured_cards != 8:
        fail(f"homepage: expected exactly 8 initially visible chronological article cards; found {initially_visible_featured_cards}")
    if featured_grid_cards < 8:
        fail(f"homepage: expected at least 8 article cards in the full archive grid; found {featured_grid_cards}")
    if featured_grid_cards > 20:
        fail(f"homepage: limit pre-rendered discovery cards to 20 to protect mobile DOM and LCP; found {featured_grid_cards}")
    if featured_grid_cards > 8 and 'class="discovery-load-more"' not in homepage_html:
        fail("homepage: load-more button is missing although more than 8 articles are available")
    if 'class="news-stream"' in homepage_html or "news-stream" in homepage_html:
        fail("homepage: removed news-stream ticker is still present in generated HTML")
    if "مختارات حديثة" in homepage_html:
        fail("homepage: obsolete featured-section heading is still present")
    if "assets/css/article-covers.css" not in homepage_html:
        fail("homepage: topic-card cover stylesheet is missing")
    if "استكشف مكتبة المقالات وابحث حسب التصنيف" in homepage_html:
        fail("homepage: replaced generic article-library button is still present")
    if 'class="ad-container"' in homepage_html or 'class="adsbygoogle"' in homepage_html:
        fail("homepage: AdSense ad unit container must be removed")
    if 'name="adsense-loader" content="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-6996931662051674"' not in homepage_html:
        fail("homepage: deferred AdSense configuration was removed; preserve site-wide AdSense integration")
    if '<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js' in homepage_html:
        fail("homepage: AdSense must not execute from the critical head path")
    app_js = (PUBLIC / "assets" / "js" / "app.js").read_text(encoding="utf-8")
    if "scheduleAdsense" not in app_js or "setTimeout(loadAdsense,3000)" not in app_js:
        fail("homepage: AdSense must be scheduled after the initial page load")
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
            continue
        if cover_file.suffix.lower() == ".webp" and cover_file.parent.name == "posts":
            for width in (480, 768):
                variant = cover_file.with_name(f"{cover_file.stem}-{width}.webp")
                if not variant.is_file():
                    fail(f"homepage: responsive {width}px article cover is missing: {variant.relative_to(PUBLIC)}")
    if 'srcset="' not in homepage_html or "-480.webp 480w" not in homepage_html or "-768.webp 768w" not in homepage_html:
        fail("homepage: article cards must expose 480px and 768px responsive cover sources")
    expected_topic_covers = homepage_html.count('class="home-topic-cover-link"')
    popular_grid_start = homepage_html.find('<div class="home-popular-grid">')
    popular_grid_end = homepage_html.find("</section>", popular_grid_start)
    popular_grid_html = (
        homepage_html[popular_grid_start:popular_grid_end]
        if popular_grid_start >= 0 and popular_grid_end > popular_grid_start
        else ""
    )
    popular_grid_cards = popular_grid_html.count('class="card article-card"')
    category_grid_match = re.search(
        r'<div class="home-category-grid home-featured-grid homepage-article-grid">(.*?)</div>\s*</section>',
        homepage_html,
        re.DOTALL,
    )
    category_grid_html = category_grid_match.group(1) if category_grid_match else ""
    category_mosaic_cards = category_grid_html.count('class="card article-card"')
    expected_total_covers = expected_topic_covers + featured_grid_cards + popular_grid_cards + category_mosaic_cards
    if len(homepage_cover_sources) != expected_total_covers:
        fail(
            f"homepage: expected {expected_topic_covers} topic-card covers, "
            f"{featured_grid_cards} archive covers, {popular_grid_cards} sidebar covers "
            f"and {category_mosaic_cards} category mosaic covers "
            f"({expected_total_covers} total), "
            f"found {len(homepage_cover_sources)}"
        )
    tajawal_stylesheet = lambda href: urlsplit(href).path.endswith("/vendor/fonts/tajawal.css")
    fontawesome_stylesheet = lambda href: urlsplit(href).path.endswith("/vendor/fontawesome/css/all.min.css")
    if not any(tajawal_stylesheet(href) for href in homepage_parser.preloaded_stylesheets):
        fail("homepage: self-hosted Tajawal stylesheet should be preloaded")
    if any(fontawesome_stylesheet(href) for href in homepage_parser.preloaded_stylesheets):
        fail("homepage: Font Awesome should not be preloaded because its stylesheet is intentionally non-critical")
    if any(tajawal_stylesheet(href) for href in homepage_parser.deferred_stylesheets):
        fail("homepage: Tajawal must be available during the initial render")
    if not any(fontawesome_stylesheet(href) for href in homepage_parser.stylesheets):
        fail("homepage: Font Awesome must be loaded as a normal self-hosted stylesheet")
    if any(fontawesome_stylesheet(href) for href in homepage_parser.deferred_stylesheets):
        fail("homepage: Font Awesome must not depend on JavaScript to become visible")
    if homepage_parser.inline_link_handlers:
        fail("homepage: stylesheet links must not use inline event handlers blocked by CSP")
    tajawal_css_path = PUBLIC / "vendor" / "fonts" / "tajawal.css"
    fontawesome_css_path = PUBLIC / "vendor" / "fontawesome" / "css" / "all.min.css"
    if not tajawal_css_path.is_file() or "font-display:swap" not in tajawal_css_path.read_text(encoding="utf-8"):
        fail("homepage: self-hosted Tajawal font stylesheet or swap display declaration is missing")
    if not fontawesome_css_path.is_file():
        fail("homepage: self-hosted Font Awesome stylesheet is missing")
    else:
        if fontawesome_css_path.stat().st_size > 60000:
            fail("homepage: Font Awesome CSS was not subset to the icon classes used by the site")
        fontawesome_css = fontawesome_css_path.read_text(encoding="utf-8")
        required_fontawesome_fonts = (
            "fa-brands-400.woff2", "fa-regular-400.woff2",
            "fa-solid-900.woff2", "fa-v4compatibility.woff2",
        )
        if any(name not in fontawesome_css for name in required_fontawesome_fonts):
            fail("homepage: Font Awesome stylesheet is missing a required local font reference")
        for name in required_fontawesome_fonts:
            if not (PUBLIC / "vendor" / "fontawesome" / "webfonts" / name).is_file():
                fail(f"homepage: local Font Awesome font file is missing: {name}")
    required_browser_assets = (
        "pdfjs/pdf.mjs", "pdfjs/pdf.worker.mjs", "pdfjs/VERSION.txt",
        "prettier/standalone.js", "prettier/plugins/html.js",
        "prettier/plugins/postcss.js", "prettier/plugins/babel.js",
        "terser/bundle.min.js", "decap-cms.js", "DEPENDENCIES.txt",
    )
    for asset in required_browser_assets:
        asset_path = PUBLIC / "vendor" / "js" / asset
        minimum_size = 5 if asset.endswith("VERSION.txt") else (10 if asset.endswith(".txt") else 1000)
        if not asset_path.is_file() or asset_path.stat().st_size < minimum_size:
            fail(f"browser dependency is missing or incomplete: {asset}")
    for directory in ("pdfjs/standard_fonts", "pdfjs/cmaps", "pdfjs/wasm"):
        directory_path = PUBLIC / "vendor" / "js" / directory
        if not directory_path.is_dir() or not any(path.is_file() for path in directory_path.rglob("*")):
            fail(f"missing or empty browser dependency directory: {directory}")

    for name in ("Tajawal-Regular.ttf", "Tajawal-Medium.ttf", "Tajawal-Bold.ttf", "Tajawal-ExtraBold.ttf"):
        if not (PUBLIC / "vendor" / "fonts" / "tajawal" / name).is_file():
            fail(f"homepage: local Tajawal font file is missing: {name}")
    tajawal_css = tajawal_css_path.read_text(encoding="utf-8") if tajawal_css_path.is_file() else ""
    if any(name not in tajawal_css for name in ("Tajawal-Regular.ttf", "Tajawal-Medium.ttf", "Tajawal-Bold.ttf", "Tajawal-ExtraBold.ttf")):
        fail("homepage: Tajawal stylesheet is missing a required local font reference")
    if "fonts.googleapis.com" in homepage_html or "cdnjs.cloudflare.com/ajax/libs/font-awesome" in homepage_html:
        fail("homepage: font stylesheets must not rely on Google Fonts or cdnjs")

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

# Validate Decap CMS and its Git-backed editorial workflow.
admin_dir = PUBLIC / "admin"
admin_index_path = admin_dir / "index.html"
admin_config_path = admin_dir / "config.yml"
if not admin_index_path.is_file() or not admin_config_path.is_file():
    fail("Decap CMS: admin/index.html and admin/config.yml must be published")
else:
    admin_html = admin_index_path.read_text(encoding="utf-8")
    admin_config = admin_config_path.read_text(encoding="utf-8")
    admin_parser = OutputParser()
    try:
        admin_parser.feed(admin_html)
        admin_parser.close()
        if "/vendor/js/decap-cms.js" not in admin_html:
            fail("admin/index.html: locally hosted Decap CMS 3.20.0 script is missing")
        if not admin_parser.title_text.strip():
            fail("admin/index.html: missing title element")
        if "name: turbo-github" not in admin_config:
            fail("admin/config.yml: GitHub Turbo backend is required")
        site_id_match = re.search(r"(?m)^\s*turbo_site_id:\s*([0-9a-fA-F-]{36})\s*$", admin_config)
        if not site_id_match or not re.fullmatch(r"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[1-5][0-9a-fA-F]{3}-[89abAB][0-9a-fA-F]{3}-[0-9a-fA-F]{12}", site_id_match.group(1)):
            fail("admin/config.yml: turbo_site_id must be a valid Decap Turbo UUID")
        if "branch: main" not in admin_config:
            fail("admin/config.yml: backend must target main")
        if "publish_mode: editorial_workflow" not in admin_config:
            fail("admin/config.yml: editorial workflow must be enabled")
        if "media_folder: static/uploads" not in admin_config or "public_folder: /uploads/" not in admin_config:
            fail("admin/config.yml: media paths must use static/uploads and /uploads/")
        for collection in ("blog_articles", "guides", "services", "platforms", "site_pages", "tools", "site_indexes"):
            if f"name: {collection}" not in admin_config:
                fail(f"admin/config.yml: missing collection {collection}")
        for raw in admin_parser.refs:
            parts = urlsplit(raw)
            if parts.scheme or raw.startswith("//") or not parts.path:
                continue
            target = PUBLIC / unquote(parts.path).lstrip("/")
            if parts.path.endswith("/") or not target.suffix:
                target = target / "index.html"
            if not target.is_file():
                fail(f"admin/index.html: missing local dependency {raw}")
    except (OSError, UnicodeError) as exc:
        fail(f"admin/index.html: cannot parse Decap CMS HTML ({exc})")

# Validate the generated developer tools hub and all tool detail routes.
tools_index = PUBLIC / "tools" / "index.html"
if tools_index.is_file():
    tools_html = tools_index.read_text(encoding="utf-8")
    blog_index = PUBLIC / "blog" / "index.html"
    if not blog_index.is_file() or "articleSearch" not in blog_index.read_text(encoding="utf-8") or "articleSort" not in blog_index.read_text(encoding="utf-8"):
        fail("blog archive: search and sorting controls are missing")
    if (tools_html.count("<article class=tool-card") + tools_html.count('<article class="tool-card"')) != 21:
        fail("tools/index.html: expected exactly 21 tool cards")
    for slug in ("meta-generator", "serp-preview", "robots-generator", "sitemap-validator", "schema-generator", "json-formatter", "html-formatter", "css-formatter", "javascript-formatter", "typescript-formatter", "markdown-formatter", "yaml-formatter", "javascript-minifier", "word-counter", "seo-slug-generator", "blogger-cleaner", "open-graph-generator", "htaccess-generator", "json-csv-converter", "faq-schema-generator", "keyword-density-checker"):
        expected_urls.add(f"{BASE}/tools/{slug}/")
        route = PUBLIC / "tools" / slug / "index.html"
        if not route.is_file():
            fail(f"missing generated tool route: /tools/{slug}/")
        else:
            page = route.read_text(encoding="utf-8")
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
    for slug in ("meta-generator", "serp-preview", "robots-generator", "sitemap-validator", "schema-generator", "json-formatter", "html-formatter", "css-formatter", "javascript-formatter", "typescript-formatter", "markdown-formatter", "yaml-formatter", "javascript-minifier", "word-counter", "seo-slug-generator", "blogger-cleaner", "open-graph-generator", "htaccess-generator", "json-csv-converter", "faq-schema-generator", "keyword-density-checker"):
        if homepage_html.count(f"/tools/{slug}/") < 2:
            fail(f"homepage navigation: tool route {slug} must appear in desktop and mobile dropdowns")
    if "nav-dropdown-panel" not in homepage_html or "pricing.html" not in homepage_html or "process.html" not in homepage_html:
        fail("homepage navigation: grouped tools/services menus or their links are missing")

# Validate the books archive, detail pages, and local-only PDF policy.
books_index = PUBLIC / "books" / "index.html"
if not books_index.is_file():
    fail("books archive: missing generated /books/ route")
else:
    books_html = books_index.read_text(encoding="utf-8")
    books_parser = OutputParser()
    books_parser.feed(books_html)
    books_parser.close()
    if books_parser.canonicals != [f"{BASE}/books/"]:
        fail("books archive: canonical URL must be /books/")
    if books_parser.h1 != 1 or books_parser.h2 < 1:
        fail("books archive: expected one H1 and at least one H2")
    if "assets/css/books.css" not in books_html or "assets/js/books.js" not in books_html:
        fail("books archive: local books CSS or filtering script is missing")
    if "bookSearch" not in books_html or ("booksGrid" not in books_html and "books-empty-state" not in books_html):
        fail("books archive: search interface is missing")
    expected_urls.add(f"{BASE}/books/")

book_pages = sorted(path for path in (PUBLIC / "books").glob("*/index.html") if path.parent.name != "pdf" and path.parent.name != "covers")
for book_page in book_pages:
    book_html = book_page.read_text(encoding="utf-8")
    book_parser = OutputParser()
    book_parser.feed(book_html)
    book_parser.close()
    relative_route = book_page.parent.relative_to(PUBLIC).as_posix()
    expected_canonical = f"{BASE}/{relative_route}/"
    if book_parser.canonicals != [expected_canonical]:
        fail(f"{relative_route}: canonical URL mismatch")
    if book_parser.h1 != 1 or book_parser.h2 < 1:
        fail(f"{relative_route}: expected one H1 and at least one H2")
    if "bookReaderStart" not in book_html or "bookReaderCanvas" not in book_html or "data-book-pdf=" not in book_html:
        fail(f"{relative_route}: in-page PDF.js reader controls are missing")
    pdf_match = re.search(r'data-pdf-file="([^"]*)"', book_html)
    pdf_pending = 'data-pdf-pending="true"' in book_html
    if not pdf_match:
        fail(f"{relative_route}: local PDF metadata is missing")
    else:
        raw_pdf = html.unescape(pdf_match.group(1)).strip()
        if (not raw_pdf or raw_pdf == "pending") and pdf_pending:
            pass  # Online-first editorial edition; PDF generation is not yet published.
        else:
            parts = urlsplit(raw_pdf)
            if not raw_pdf or parts.scheme or parts.netloc or not parts.path.startswith("/books/pdf/") or ".." in parts.path.split("/"):
                fail(f"{relative_route}: PDF must be a local path under /books/pdf/")
            else:
                pdf_target = PUBLIC / unquote(parts.path).lstrip("/")
                if not pdf_target.is_file():
                    fail(f"{relative_route}: referenced local PDF does not exist: {raw_pdf}")
                elif not pdf_target.read_bytes().startswith(b"%PDF-"):
                    fail(f"{relative_route}: referenced file is not a valid PDF header: {raw_pdf}")
    for cover in re.findall(r'<img[^>]+src="([^"]+)"', book_html, re.IGNORECASE):
        cover_path = urlsplit(html.unescape(cover)).path
        if "/books/covers/" in cover_path and not (PUBLIC / unquote(cover_path).lstrip("/")).is_file():
            fail(f"{relative_route}: local book cover is missing: {cover}")
    expected_urls.add(expected_canonical)

# Include the published online-first book chapter section in the canonical sitemap inventory.
chapter_root = PUBLIC / "book-chapters"
if chapter_root.is_dir():
    for chapter_index in chapter_root.rglob("index.html"):
        relative_chapter = chapter_index.parent.relative_to(PUBLIC).as_posix()
        expected_urls.add(f"{BASE}/{relative_chapter}/")

# PDF links anywhere in generated HTML must never point to an external host.
for html_path in PUBLIC.rglob("*.html"):
    html_text = html_path.read_text(encoding="utf-8")
    for raw_pdf in re.findall(r'(?:href|src|data)="([^"]+\.pdf(?:[?#][^"]*)?)"', html_text, re.IGNORECASE):
        parts = urlsplit(html.unescape(raw_pdf))
        if parts.scheme or parts.netloc or not parts.path.startswith("/books/pdf/"):
            fail(f"{html_path.relative_to(PUBLIC).as_posix()}: external or non-library PDF reference is forbidden: {raw_pdf}")

# Include explicitly routed informational Markdown pages (for example, /about.html)
# in the expected canonical sitemap inventory, not only routes mirrored from legacy HTML.
for info_page in sorted((ROOT / "content" / "pages").glob("*.md")):
    raw = info_page.read_text(encoding="utf-8")
    if re.search(r"(?m)^draft:\s*true\s*$", raw, re.IGNORECASE):
        continue
    route_match = re.search(r"""(?m)^url:\s*["']([^"']+)["']\s*$""", raw)
    if not route_match:
        continue
    route = route_match.group(1)
    target = generated_route_path(route)
    if not target.is_file():
        fail(f"{info_page.name}: informational page route is not generated: {route}")
        continue
    expected_urls.add(f"{BASE}{route if route.startswith('/') else '/' + route}")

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
