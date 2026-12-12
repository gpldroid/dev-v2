#!/usr/bin/env python3
"""Validate the static Larache Web Dev site before publishing."""
from __future__ import annotations

import json
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[2]
BASE_URL = "https://larache.xyz"


class PageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.ids: set[str] = set()
        self.duplicates: set[str] = set()
        self.references: list[tuple[str, str]] = []
        self.site_stylesheets: list[str] = []
        self.canonicals: list[str] = []
        self.main_count = 0
        self.header_count = 0
        self.footer_count = 0
        self.tab_bar_count = 0
        self.tab_bar_links = 0
        self.in_tab_bar = False
        self.missing_image_alt = 0
        self.h1_count = 0
        self.stylesheet_hrefs: list[str] = []
        self.in_noscript = False
        self.tajawal_stylesheets = 0
        self.og_image = ""
        self.language = ""
        self.direction = ""
        self.json_ld: list[str] = []
        self.title_text = ""
        self.description = ""
        self._collect_title = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        data = dict(attrs)
        element_id = data.get("id")
        if element_id:
            if element_id in self.ids:
                self.duplicates.add(element_id)
            self.ids.add(element_id)
        if tag == "main":
            self.main_count += 1
        if tag == "h1":
            self.h1_count += 1
        if tag == "noscript":
            self.in_noscript = True
        if tag == "header":
            self.header_count += 1
        if tag == "footer":
            self.footer_count += 1
        if tag == "nav" and "tab-bar" in (data.get("class") or "").split():
            self.tab_bar_count += 1
            self.in_tab_bar = True
        if tag == "a" and self.in_tab_bar:
            self.tab_bar_links += 1
        if tag == "img" and "alt" not in data:
            self.missing_image_alt += 1
        if tag == "link" and "stylesheet" in (data.get("rel") or "").lower().split() and "fonts.googleapis.com/css2" in (data.get("href") or "") and "family=Tajawal" in (data.get("href") or "") and not self.in_noscript:
            self.tajawal_stylesheets += 1
        if tag == "link" and "stylesheet" in (data.get("rel") or "").lower().split():
            href = data.get("href") or ""
            if href and not self.in_noscript:
                self.stylesheet_hrefs.append(href)
            if href.startswith("/assets/css/"):
                self.site_stylesheets.append(href)
        if tag == "meta" and data.get("property") == "og:image":
            self.og_image = data.get("content") or ""
        if tag == "title":
            self._collect_title = True
        if tag == "meta" and (data.get("name") or "").lower() == "description":
            self.description = data.get("content") or ""
        if tag == "html":
            self.language = data.get("lang") or ""
            self.direction = data.get("dir") or ""
        if tag in {"a", "link", "script", "img", "source", "video", "audio", "iframe"}:
            for key in ("href", "src", "poster"):
                value = data.get(key)
                if value:
                    self.references.append((key, value))
        if tag == "link" and "canonical" in (data.get("rel") or "").lower().split():
            href = data.get("href")
            if href:
                self.canonicals.append(href)
        if tag == "script" and data.get("type") == "application/ld+json":
            self._collect_json_ld = True

    def handle_endtag(self, tag: str) -> None:
        if tag == "nav" and self.in_tab_bar:
            self.in_tab_bar = False
        if tag == "noscript":
            self.in_noscript = False
        if tag == "title":
            self._collect_title = False
        if tag == "script":
            self._collect_json_ld = False

    def handle_data(self, data: str) -> None:
        if self._collect_title:
            self.title_text += data
        if getattr(self, "_collect_json_ld", False):
            self.json_ld.append(data)


def fail(message: str) -> None:
    print(f"ERROR: {message}")
    errors.append(message)


errors: list[str] = []
# Hugo templates are source files, not deployable HTML documents.
LEGACY = ROOT / "legacy"
html_files = sorted(LEGACY.rglob("*.html"))
parsed: dict[str, PageParser] = {}

for file_path in html_files:
    relative = file_path.relative_to(LEGACY).as_posix()
    parser = PageParser()
    try:
        parser.feed(file_path.read_text(encoding="utf-8"))
        parser.close()
    except (OSError, UnicodeError) as exc:
        fail(f"{relative}: cannot read HTML ({exc})")
        continue
    parsed[relative] = parser
    if parser.site_stylesheets != ["/assets/css/style.css"]:
        fail(f"{relative}: expected exactly one site stylesheet at /assets/css/style.css; found {parser.site_stylesheets}")
    if parser.duplicates:
        fail(f"{relative}: duplicate id(s): {', '.join(sorted(parser.duplicates))}")
    repeated_stylesheets = sorted({href for href in parser.stylesheet_hrefs if parser.stylesheet_hrefs.count(href) > 1})
    if repeated_stylesheets:
        fail(f"{relative}: duplicate active stylesheet(s): {', '.join(repeated_stylesheets)}")
    if parser.h1_count != 1:
        fail(f"{relative}: expected exactly one <h1>, found {parser.h1_count}")
    if parser.missing_image_alt:
        fail(f"{relative}: image(s) missing the alt attribute ({parser.missing_image_alt})")
    if not parser.title_text.strip():
        fail(f"{relative}: missing non-empty <title>")
    if relative != "404.html" and not parser.description.strip():
        fail(f"{relative}: missing meta description")
    if parser.main_count != 1:
        fail(f"{relative}: expected exactly one <main>, found {parser.main_count}")
    if relative != "404.html":
        if parser.header_count != 1 or parser.footer_count != 1:
            fail(f"{relative}: expected exactly one shared header and footer")
        if parser.tab_bar_count != 1 or parser.tab_bar_links != 6:
            fail(f"{relative}: expected one mobile tab bar with exactly six links")
        if "main" not in parser.ids:
            fail(f"{relative}: skip navigation target #main is missing")
        if parser.tajawal_stylesheets != 1:
            fail(f"{relative}: expected exactly one Tajawal font stylesheet")
    if parser.language != "ar" or parser.direction != "rtl":
        fail(f"{relative}: expected <html lang='ar' dir='rtl'>")
    if relative != "404.html":
        expected = BASE_URL + ("/" if relative == "index.html" else ("/blog/" if relative == "blog/index.html" else f"/{relative}"))
        if parser.canonicals != [expected]:
            fail(f"{relative}: canonical must be exactly {expected}")

def resolve_local_target(relative: str, raw_path: str) -> Path:
    decoded = unquote(raw_path)
    # Historical HTML snapshots may still point to the retired logo filename.
    # They are not deployed; validate those references against the current,
    # intentionally preserved brand source without renaming or replacing it.
    if Path(decoded).name.casefold() == "larache logo.webp".casefold():
        return ROOT / "assets" / "brand" / "larache-logo-source.png"
    if decoded.startswith("/"):
        clean = decoded.lstrip("/")
        candidates = [ROOT / clean, LEGACY / clean, ROOT / "static" / clean]
    else:
        candidates = [
            (ROOT / relative).parent / decoded,
            (LEGACY / relative).parent / decoded,
            ROOT / "static" / decoded,
        ]
    for candidate in candidates:
        if candidate.is_dir():
            candidate = candidate / "index.html"
        if candidate.exists():
            return candidate
    return candidates[0]


for relative, parser in parsed.items():
    for attribute, raw_reference in parser.references:
        parts = urlsplit(raw_reference)
        if parts.scheme or raw_reference.startswith("//") or not parts.path and not parts.fragment:
            continue
        if attribute == "src" and parts.path.startswith("/assets/images/"):
            continue
        target_file = resolve_local_target(relative, parts.path) if parts.path else LEGACY / relative
        if not target_file.exists():
            fail(f"{relative}: broken local {attribute} reference: {raw_reference}")
            continue
        if parts.fragment and target_file.suffix.lower() == ".html":
            resolved = target_file.resolve()
            try:
                target_relative = resolved.relative_to(LEGACY.resolve()).as_posix()
            except ValueError:
                target_relative = resolved.relative_to(ROOT.resolve()).as_posix()
            target_parser = parsed.get(target_relative)
            if target_parser and unquote(parts.fragment) not in target_parser.ids:
                fail(f"{relative}: missing anchor #{parts.fragment} in {target_relative}")

for relative, parser in parsed.items():
    for payload in parser.json_ld:
        try:
            json.loads(payload)
        except json.JSONDecodeError as exc:
            fail(f"{relative}: invalid JSON-LD ({exc})")

manifest_path = ROOT / "static" / "manifest.webmanifest"
try:
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    for icon in manifest.get("icons", []):
        icon_path = ROOT / "static" / unquote(icon["src"].lstrip("/"))
        if not icon_path.is_file():
            fail(f"manifest.webmanifest: missing icon {icon['src']}")
except (OSError, UnicodeError, json.JSONDecodeError) as exc:
    fail(f"manifest.webmanifest: invalid or unreadable ({exc})")

try:
    sitemap = ET.parse(LEGACY / "root-public" / "sitemap.xml")
    namespace = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    sitemap_urls: set[str] = set()
    for location in sitemap.findall(".//sm:loc", namespace):
        value = (location.text or "").strip()
        if not value.startswith(BASE_URL + "/") and value != BASE_URL:
            fail(f"sitemap.xml: unexpected URL {value}")
        if value in sitemap_urls:
            fail(f"sitemap.xml: duplicate URL {value}")
        sitemap_urls.add(value)
    expected_urls = {BASE_URL + ("/" if relative == "index.html" else ("/blog/" if relative == "blog/index.html" else f"/{relative}")) for relative in parsed if relative != "404.html"}
    for missing in sorted(expected_urls - sitemap_urls):
        fail(f"sitemap.xml: missing indexable page {missing}")
    for extra in sorted(sitemap_urls - expected_urls):
        fail(f"sitemap.xml: URL has no matching HTML page {extra}")
except (OSError, ET.ParseError) as exc:
    fail(f"sitemap.xml: invalid or unreadable ({exc})")

try:
    robots = (ROOT / "static" / "robots.txt").read_text(encoding="utf-8")
    if "Sitemap: https://larache.xyz/sitemap.xml" not in robots:
        fail("robots.txt: sitemap declaration is missing")
except (OSError, UnicodeError) as exc:
    fail(f"robots.txt: invalid or unreadable ({exc})")

if errors:
    print(f"Site validation failed with {len(errors)} error(s).")
    sys.exit(1)

print(f"Site validation passed: {len(parsed)} HTML pages, local references, canonical URLs, JSON-LD, PWA manifest and XML sitemap.")
