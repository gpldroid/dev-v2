#!/usr/bin/env python3
"""Validate native Hugo sections, category taxonomy, aliases and generated routes."""
from __future__ import annotations
import argparse
import ast
import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PUBLIC = ROOT / "public"
SECTION_CATEGORIES = {
    "web-development": {"أدوات المطورين", "أمن المواقع والتطبيقات", "إدارة المحتوى والمنصات", "الاستضافة والنطاقات والبنية التحتية"},
    "artificial-intelligence": {"وكلاء الذكاء الاصطناعي", "هندسة الأوامر والمخرجات", "نماذج وبنية الأنظمة اللغوية", "RAG والمساعدات المعرفية", "أتمتة سير العمل", "أمن وحوكمة الذكاء الاصطناعي", "تقييم ومراقبة أنظمة الذكاء الاصطناعي"},
    "digital-marketing": {"التجارة الإلكترونية", "التحليلات وقياس الأداء"},
    "productivity": {"التعلم الرقمي"},
}
EXPECTED_CATEGORIES = set().union(*SECTION_CATEGORIES.values())
EXPECTED_AI_CATEGORY_COUNTS = {
    "وكلاء الذكاء الاصطناعي": 4,
    "هندسة الأوامر والمخرجات": 1,
    "نماذج وبنية الأنظمة اللغوية": 1,
    "RAG والمساعدات المعرفية": 1,
    "أتمتة سير العمل": 1,
    "أمن وحوكمة الذكاء الاصطناعي": 3,
    "تقييم ومراقبة أنظمة الذكاء الاصطناعي": 2,
}

def front_matter(path: Path) -> str:
    raw = path.read_text(encoding="utf-8")
    match = re.match(r"^---\s*\n(.*?)\n---(?:\s*\n|$)", raw, re.S)
    if not match:
        raise ValueError(f"Missing or invalid Front Matter: {path.relative_to(ROOT)}")
    return match.group(1)

def scalar(fm: str, key: str) -> str:
    match = re.search(rf"^{re.escape(key)}:\s*(.*?)\s*$", fm, re.M)
    if not match:
        return ""
    value = match.group(1).strip()
    try:
        return str(ast.literal_eval(value))
    except (ValueError, SyntaxError):
        return value.strip("\"'")

def values(fm: str, key: str) -> list[str]:
    lines = fm.splitlines()
    for index, line in enumerate(lines):
        match = re.match(rf"^{re.escape(key)}:\s*(.*?)\s*$", line)
        if not match:
            continue
        value = match.group(1).strip()
        if value.startswith("["):
            parsed = ast.literal_eval(value)
            if not isinstance(parsed, (list, tuple)):
                raise ValueError(f"{key} must be a list")
            return [str(item).strip() for item in parsed if str(item).strip()]
        if value:
            return [value.strip("\"'")]
        result = []
        for following in lines[index + 1:]:
            if following and not following[0].isspace():
                break
            item = re.match(r"^\s+-\s+(.+?)\s*$", following)
            if item:
                result.append(item.group(1).strip("\"'"))
        return result
    return []

def route_file(root: Path, route: str) -> Path:
    relative = route.strip("/")
    candidate = root / relative
    if route.endswith("/") or not candidate.suffix:
        return candidate / "index.html"
    return candidate

def validate_source() -> tuple[list[Path], Counter[str]]:
    files = []
    counts: Counter[str] = Counter()
    for section, allowed in SECTION_CATEGORIES.items():
        directory = ROOT / "content" / section
        if not (directory / "_index.md").is_file():
            raise ValueError(f"Missing section landing page: content/{section}/_index.md")
        for article in sorted(directory.glob("*.md")):
            if article.name == "_index.md":
                continue
            fm = front_matter(article)
            if scalar(fm, "type") != "blog":
                raise ValueError(f"{article.relative_to(ROOT)}: expected type=blog")
            categories = values(fm, "categories")
            if len(categories) != 1 or categories[0] not in allowed:
                raise ValueError(f"{article.relative_to(ROOT)}: category {categories!r} is invalid for section {section}")
            url = scalar(fm, "url")
            if not url.startswith(f"/{section}/") or not url.endswith("/"):
                raise ValueError(f"{article.relative_to(ROOT)}: invalid canonical section URL {url!r}")
            aliases = values(fm, "aliases")
            legacy_aliases = [alias for alias in aliases if alias.startswith("/blog/articles/")]
            if not legacy_aliases:
                raise ValueError(f"{article.relative_to(ROOT)}: missing legacy /blog/articles/ alias")
            if url in aliases:
                raise ValueError(f"{article.relative_to(ROOT)}: canonical URL must not alias itself")
            counts[categories[0]] += 1
            files.append(article)
    if len(files) != 203:
        raise ValueError(f"Expected 203 migrated articles, found {len(files)}")
    if {name: counts[name] for name in EXPECTED_AI_CATEGORY_COUNTS} != EXPECTED_AI_CATEGORY_COUNTS:\n        raise ValueError(f"AI category counts mismatch: { {name: counts[name] for name in EXPECTED_AI_CATEGORY_COUNTS} }")\n    if set(counts) != EXPECTED_CATEGORIES - {"التعلم الرقمي"}:
        raise ValueError(f"Taxonomy coverage mismatch: {sorted(counts)}")
    if (ROOT / "content" / "blog" / "articles").exists() and any((ROOT / "content" / "blog" / "articles").glob("*.md")):
        raise ValueError("Legacy content/blog/articles must be empty after migration")
    category_indexes = list((ROOT / "content" / "categories").glob("*/_index.md"))
    titles = {scalar(front_matter(path), "title") for path in category_indexes}
    missing = EXPECTED_CATEGORIES - titles
    if missing:
        raise ValueError(f"Missing category term pages: {sorted(missing)}")
    if not (ROOT / "content" / "categories" / "_index.md").is_file():
        raise ValueError("Missing content/categories/_index.md")
    return files, counts

def validate_output(files: list[Path], counts: Counter[str], public: Path) -> None:
    errors = []
    archive_paths = [public / "blog" / "index.html", *sorted((public / "blog" / "page").glob("*/index.html"))]
    archive_text = "".join(p.read_text(encoding="utf-8") for p in archive_paths if p.is_file())
    if not archive_text:
        errors.append("Missing generated blog archive")
    sitemap_path = public / "sitemap.xml"
    try:
        root = ET.parse(sitemap_path).getroot()
        namespace = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
        sitemap_urls = {node.text or "" for node in root.findall(".//sm:loc", namespace)}
    except (OSError, ET.ParseError) as exc:
        raise ValueError(f"Invalid sitemap.xml: {exc}") from exc
    for article in files:
        fm = front_matter(article)
        url = scalar(fm, "url")
        aliases = values(fm, "aliases")
        output = route_file(public, url)
        if not output.is_file():
            errors.append(f"Missing canonical article output: {url}")
        else:
            html = output.read_text(encoding="utf-8")
            if f'<link rel="canonical" href="https://larache.xyz{url}">' not in html:
                errors.append(f"Canonical mismatch: {url}")
        if url not in archive_text:
            errors.append(f"Article not linked from /blog/: {url}")
        if f"https://larache.xyz{url}" not in sitemap_urls:
            errors.append(f"Article missing from sitemap.xml: {url}")
        for alias in aliases:
            alias_output = route_file(public, alias)
            if not alias_output.is_file() and alias_output.suffix:
                alias_output = alias_output / "index.html"
            if not alias_output.is_file():
                errors.append(f"Missing legacy alias output: {alias}")
            elif url not in alias_output.read_text(encoding="utf-8"):
                errors.append(f"Legacy alias does not redirect to canonical route: {alias}")
    for section in SECTION_CATEGORIES:
        page = public / section / "index.html"
        if not page.is_file():
            errors.append(f"Missing section landing page: /{section}/")
    if not (public / "robots.txt").is_file():
        errors.append("Missing generated robots.txt")
    if errors:
        raise ValueError("\n".join(errors))

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--public-dir", type=Path)
    args = parser.parse_args()
    try:
        files, counts = validate_source()
        if args.public_dir:
            public = args.public_dir if args.public_dir.is_absolute() else ROOT / args.public_dir
            validate_output(files, counts, public)
    except (OSError, ValueError, SyntaxError) as error:
        print(f"Article taxonomy validation failed: {error}", file=sys.stderr)
        return 1
    print(f"Validated {len(files)} articles across {len(counts)} categories and {len(SECTION_CATEGORIES)} native sections.")
    for category, count in sorted(counts.items()):
        print(f"- {category}: {count}")
    if args.public_dir:
        print("Validated canonical routes, all 203 legacy aliases, blog discovery, sitemap.xml and robots.txt.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
