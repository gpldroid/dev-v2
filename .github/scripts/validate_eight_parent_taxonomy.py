#!/usr/bin/env python3
"""Validate the eight-parent, title-derived taxonomy and generated SEO routes."""
from __future__ import annotations

import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PUBLIC = ROOT / "public"
SECTIONS = ("web-development", "artificial-intelligence", "digital-marketing", "python")

def front_matter(path: Path) -> dict[str, str]:
    raw = path.read_text(encoding="utf-8")
    match = re.match(r"^---\s*\n(.*?)\n---\s*(?:\n|$)", raw, re.S)
    if not match:
        raise ValueError(f"Missing Front Matter: {path.relative_to(ROOT)}")
    values = {}
    for line in match.group(1).splitlines():
        item = re.match(r"^([A-Za-z0-9_-]+):\s*(.*?)\s*$", line)
        if item:
            values[item.group(1)] = item.group(2).strip().strip("\"'")
    return values

def front_matter_list(path: Path, key: str) -> list[str]:
    raw = path.read_text(encoding="utf-8")
    match = re.match(r"^---\s*\n(.*?)\n---\s*(?:\n|$)", raw, re.S)
    if not match:
        return []
    lines = match.group(1).splitlines()
    for index, line in enumerate(lines):
        item = re.match(rf"^{re.escape(key)}:\s*(.*?)\s*$", line)
        if not item:
            continue
        value = item.group(1).strip()
        if value.startswith("["):
            return [part.strip().strip("\"'") for part in value.strip("[]").split(",") if part.strip()]
        values = []
        for following in lines[index + 1:]:
            if following and not following[0].isspace():
                break
            entry = re.match(r"^\s+-\s+(.+?)\s*$", following)
            if entry:
                values.append(entry.group(1).strip().strip("\"'"))
        return values
    return []

def route_file(root: Path, route: str) -> Path:
    relative = route.strip("/")
    candidate = root / relative
    if route.endswith("/") or not candidate.suffix:
        return candidate / "index.html"
    return candidate

def article_route(path: Path, fm: dict[str, str]) -> str:
    slug = fm.get("slug") or re.sub(r"^\d{4}-\d{2}-\d{2}-", "", path.stem)
    return fm.get("url") or f"/{path.parent.name}/{slug}/"

def main() -> int:
    data_path = ROOT / "data" / "article_taxonomy.json"
    if not data_path.is_file():
        raise SystemExit("Missing generated data/article_taxonomy.json; run generate_article_taxonomy.py first.")
    payload = json.loads(data_path.read_text(encoding="utf-8"))
    assignments = payload.get("articles", {})
    parent_counts = payload.get("counts", {}).get("parents", {})
    if payload.get("parent_count") != 8 or len(parent_counts) != 8:
        raise SystemExit("The taxonomy must contain exactly eight populated parent categories.")

    article_files = {}
    for section in SECTIONS:
        for path in sorted((ROOT / "content" / section).glob("*.md")):
            if path.name == "_index.md":
                continue
            relative = path.relative_to(ROOT / "content").as_posix()
            article_files[relative] = path
    if len(article_files) < 243:
        raise SystemExit(f"Expected at least the 243-article editorial baseline; found {len(article_files)}.")
    if set(assignments) != set(article_files):
        missing = sorted(set(article_files) - set(assignments))
        extra = sorted(set(assignments) - set(article_files))
        raise SystemExit(f"Article mapping coverage mismatch. Missing={missing[:10]} extra={extra[:10]}")

    legacy_category_pages = list((ROOT / "content" / "categories").rglob("_index.md"))
    if legacy_category_pages:
        paths = [p.relative_to(ROOT).as_posix() for p in legacy_category_pages]
        raise SystemExit("Obsolete category landing pages remain: " + str(paths))
    legacy_category_routes = (
        "/categories/ecommerce/",
        "/categories/المتاجر-الإلكترونية/",
        "/categories/woocommerce/",
    )
    for route in legacy_category_routes:
        redirect = route_file(PUBLIC, route)
        if not redirect.is_file() or "/topics/digital-marketing/ecommerce-woocommerce/" not in redirect.read_text(encoding="utf-8"):
            raise SystemExit("Missing or invalid legacy category redirect: " + route)
    if (ROOT / "content" / "productivity" / "_index.md").exists():
        raise SystemExit("Obsolete productivity section landing page remains.")
    productivity_redirect = route_file(PUBLIC, "/productivity/")
    if not productivity_redirect.is_file() or "/topics/" not in productivity_redirect.read_text(encoding="utf-8"):
        raise SystemExit("Missing legacy productivity section redirect to /topics/.")

    parent_slugs = set()
    child_slugs = set()
    topic_pages = sorted((ROOT / "content" / "topics").rglob("_index.md"))
    for path in topic_pages:
        relative = path.relative_to(ROOT / "content" / "topics")
        if relative == Path("_index.md"):
            route = "/topics/"
        else:
            fm = front_matter(path)
            parent = fm.get("taxonomy_parent", "")
            child = fm.get("taxonomy_child", "")
            if parent:
                parent_slugs.add(parent)
            if child:
                child_slugs.add(f"{parent}/{child}")
            route = "/topics/" + relative.parent.as_posix().strip("/") + "/"
        if not route_file(PUBLIC, route).is_file():
            raise SystemExit(f"Missing generated taxonomy archive: {route}")
        target = route
        for alias in front_matter_list(path, "aliases"):
            alias_output = route_file(PUBLIC, alias)
            if not alias_output.is_file():
                raise SystemExit(f"Missing legacy taxonomy alias: {alias}")
            if target not in alias_output.read_text(encoding="utf-8"):
                raise SystemExit(f"Legacy taxonomy alias {alias} does not redirect to {target}")

    if len(parent_slugs) != 8 or len(child_slugs) != 29:
        raise SystemExit(f"Expected 8 parents and 29 children; found {len(parent_slugs)} parents and {len(child_slugs)} children.")

    child_counts = payload.get("counts", {}).get("children", {})
    empty_children = sorted(child for child in child_slugs if child_counts.get(child, 0) < 1)
    if empty_children:
        raise SystemExit(f"Empty child categories are not allowed: {empty_children}")

    sitemap = PUBLIC / "sitemap.xml"
    try:
        root = ET.parse(sitemap).getroot()
        namespace = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
        sitemap_urls = {node.text or "" for node in root.findall(".//sm:loc", namespace)}
    except (OSError, ET.ParseError) as error:
        raise SystemExit(f"Invalid sitemap.xml: {error}")

    # Verify that every taxonomy archive actually links to its assigned articles.
    # Route existence alone is insufficient: a broken Hugo template/data lookup can
    # render empty category pages while all archive URLs still return HTTP 200.
    archive_articles: dict[str, set[str]] = {}
    for key in child_slugs:
        parent, child = key.split("/", 1)
        route = f"/topics/{parent}/{child}/"
        archive = route_file(PUBLIC, route)
        if not archive.is_file():
            raise SystemExit(f"Missing child archive while checking article links: {route}")
        archive_articles[key] = set()
        archive_html = archive.read_text(encoding="utf-8")
        for relative, article_path in article_files.items():
            assignment = assignments[relative]
            if f"/{article_path.parent.name}/{(front_matter(article_path).get('slug') or re.sub(r'^\\d{4}-\\d{2}-\\d{2}-', '', article_path.stem))}/" in archive_html:
                if assignment.get("parent") == parent and assignment.get("child") == child:
                    archive_articles[key].add(relative)

    for relative, path in article_files.items():
        fm = front_matter(path)
        assignment = assignments[relative]
        child_key = f"{assignment.get('parent')}/{assignment.get('child')}"
        expected_route = article_route(path, fm)
        child_html = route_file(PUBLIC, f"/topics/{child_key}/").read_text(encoding="utf-8")
        parent_html = route_file(PUBLIC, f"/topics/{assignment.get('parent')}/").read_text(encoding="utf-8")
        if expected_route not in child_html:
            raise SystemExit(f"Article is not linked from its child topic archive: {relative} -> {child_key}")
        if expected_route not in parent_html:
            raise SystemExit(f"Article is not linked from its parent topic archive: {relative} -> {assignment.get('parent')}")
    for relative, path in article_files.items():
        fm = front_matter(path)
        assignment = assignments[relative]
        if assignment.get("title") != fm.get("title", "").strip().strip("\"'"):
            raise SystemExit(f"Title mismatch in generated mapping for {relative}")
        if front_matter_list(path, "categories") != [assignment.get("parent")]:
            raise SystemExit(f"Parent category metadata mismatch for {relative}")
        if front_matter_list(path, "tags") != [assignment.get("child")]:
            raise SystemExit(f"Child category metadata mismatch for {relative}")
        key = f"{assignment.get('parent')}/{assignment.get('child')}"
        if assignment.get("parent") not in parent_slugs or key not in child_slugs:
            raise SystemExit(f"Unknown parent/child assignment {key} for {relative}")
        if not assignment.get("keywords"):
            raise SystemExit(f"Missing title-derived keywords for {relative}")
        for related in assignment.get("related", []):
            if related not in article_files:
                raise SystemExit(f"Broken related-article reference {related} in {relative}")

        route = article_route(path, fm)
        output = route_file(PUBLIC, route)
        if not output.is_file():
            raise SystemExit(f"Article route missing from Hugo output: {relative} -> {route}")
        html = output.read_text(encoding="utf-8")
        if f'<link rel="canonical" href="https://larache.xyz{route}">' not in html:
            raise SystemExit(f"Canonical URL mismatch for {relative}: {route}")
        if f"https://larache.xyz{route}" not in sitemap_urls:
            raise SystemExit(f"Article missing from sitemap.xml: {relative} -> {route}")
        for alias in front_matter_list(path, "aliases"):
            alias_output = route_file(PUBLIC, alias)
            if not alias_output.is_file():
                raise SystemExit(f"Missing preserved article alias {alias} for {relative}")
            if route not in alias_output.read_text(encoding="utf-8"):
                raise SystemExit(f"Article alias {alias} does not redirect to {route}")

    for legacy in ("categories", "tags"):
        redirect = PUBLIC / legacy / "index.html"
        if not redirect.is_file():
            raise SystemExit(f"Missing legacy {legacy} redirect to the new taxonomy directory.")
        html = redirect.read_text(encoding="utf-8")
        if 'http-equiv="refresh"' not in html or "/topics/" not in html:
            raise SystemExit(f"Legacy /{legacy}/ is not a redirect to /topics/.")

    tag_redirects = sorted((PUBLIC / "tags").glob("*/index.html"))
    if not tag_redirects:
        raise SystemExit("No individual legacy tag redirects were generated.")
    for redirect in tag_redirects:
        html = redirect.read_text(encoding="utf-8")
        if 'http-equiv="refresh"' not in html or "/topics/" not in html:
            raise SystemExit(f"Legacy tag URL is not redirected to a topic: {redirect.relative_to(PUBLIC)}")

    print(f"Validated {len(article_files)} unchanged editorial article files.")
    print(f"Validated exactly {len(parent_slugs)} parent categories and {len(child_slugs)} child categories.")
    print("Validated title-derived keywords, related links, canonical URLs, aliases, and sitemap entries.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
