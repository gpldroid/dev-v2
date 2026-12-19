#!/usr/bin/env python3
"""Validate the eight-pillar article taxonomy and generated legacy category routes."""
from __future__ import annotations

import argparse
import ast
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ARTICLE_DIR = ROOT / "content" / "blog" / "articles"
MAPPING_FILE = ROOT / "docs" / "ARTICLE_CATEGORY_MAPPING.md"
CATEGORY_DIR = ROOT / "content" / "categories"
EXPECTED_CATEGORIES = {
    "تطوير الويب والبرمجة": "web-development-programming",
    "أدوات المطورين": "developer-tools",
    "SEO وظهور المواقع": "seo-visibility",
    "الاستضافة والنطاقات والبنية التحتية": "hosting-domains-infrastructure",
    "أمن المواقع والتطبيقات": "website-application-security",
    "التجارة الإلكترونية": "ecommerce",
    "إدارة المحتوى والمنصات": "cms-platforms",
    "التحليلات وقياس الأداء": "analytics-measurement",
}


def read_front_matter(path: Path) -> str:
    content = path.read_text(encoding="utf-8")
    match = re.match(r"^---\s*\n(.*?)\n---(?:\s*\n|$)", content, re.S)
    if not match:
        raise ValueError(f"Missing or invalid front matter: {path.relative_to(ROOT)}")
    return match.group(1)


def parse_list(front_matter: str, key: str) -> list[str]:
    lines = front_matter.splitlines()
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
        values: list[str] = []
        for following in lines[index + 1:]:
            if following and not following[0].isspace():
                break
            item = re.match(r"^\s+-\s+(.+?)\s*$", following)
            if item:
                values.append(item.group(1).strip("\"'"))
        return values
    return []


def parse_scalar(front_matter: str, key: str) -> str:
    match = re.search(rf"^{re.escape(key)}:\s*(.*?)\s*$", front_matter, re.M)
    if not match:
        return ""
    value = match.group(1).strip()
    try:
        parsed = ast.literal_eval(value)
        return str(parsed)
    except (ValueError, SyntaxError):
        return value.strip("\"'")


def read_mapping() -> dict[str, str]:
    content = MAPPING_FILE.read_text(encoding="utf-8")
    return {
        match.group(1): match.group(2)
        for match in re.finditer(r"^\| `([^`]+\.md)` \| (.+) \|$", content, re.M)
    }


def validate_source() -> tuple[Counter[str], list[tuple[str, str]]]:
    files = sorted(ARTICLE_DIR.glob("*.md"))
    mapping = read_mapping()
    names = {path.name for path in files}
    errors: list[str] = []
    if len(files) != 99:
        errors.append(f"Expected 99 article files, found {len(files)}.")
    if names != set(mapping):
        errors.append(
            f"Mapping mismatch: missing={sorted(names - set(mapping))}, "
            f"extra={sorted(set(mapping) - names)}"
        )

    counts: Counter[str] = Counter()
    for path in files:
        front_matter = read_front_matter(path)
        categories = parse_list(front_matter, "categories")
        if len(categories) != 1:
            errors.append(f"{path.name}: expected exactly one category, found {categories}.")
            continue
        category = categories[0]
        if category not in EXPECTED_CATEGORIES:
            errors.append(f"{path.name}: unsupported category {category!r}.")
        if mapping.get(path.name) != category:
            errors.append(
                f"{path.name}: Front Matter category {category!r} "
                f"does not match mapping {mapping.get(path.name)!r}."
            )
        counts[category] += 1

    if set(counts) != set(EXPECTED_CATEGORIES):
        errors.append(f"Expected all eight categories; found {sorted(counts)}.")

    term_pages = sorted(path for path in CATEGORY_DIR.glob("*/_index.md"))
    page_titles = set()
    for path in term_pages:
        front_matter = read_front_matter(path)
        page_titles.add(parse_scalar(front_matter, "title"))
        url = parse_scalar(front_matter, "url")
        if not url.startswith("/categories/") or not url.endswith("/"):
            errors.append(f"{path.relative_to(ROOT)}: invalid explicit category URL {url!r}.")
    if page_titles != set(EXPECTED_CATEGORIES):
        errors.append(
            f"Category term pages mismatch: missing={sorted(set(EXPECTED_CATEGORIES) - page_titles)}, "
            f"extra={sorted(page_titles - set(EXPECTED_CATEGORIES))}"
        )

    root_index = CATEGORY_DIR / "_index.md"
    if not root_index.is_file():
        errors.append("Missing content/categories/_index.md.")
    else:
        read_front_matter(root_index)

    if errors:
        raise ValueError("\n".join(errors))
    return counts, files


def validate_public_output(public_dir: Path) -> None:
    category_pages = sorted(path for path in CATEGORY_DIR.glob("*/_index.md"))
    aliases: list[tuple[str, str]] = []
    for path in category_pages:
        front_matter = read_front_matter(path)
        target = parse_scalar(front_matter, "url")
        aliases.extend((alias, target) for alias in parse_list(front_matter, "aliases"))

    root_front_matter = read_front_matter(CATEGORY_DIR / "_index.md")
    aliases.extend(
        (alias, "/categories/")
        for alias in parse_list(root_front_matter, "aliases")
    )

    errors: list[str] = []
    for path in category_pages:
        url = parse_scalar(read_front_matter(path), "url")
        output = public_dir / url.strip("/") / "index.html"
        if not output.is_file():
            errors.append(f"Missing generated category page: {url}")
    for alias, target in aliases:
        output = public_dir / alias.strip("/") / "index.html"
        if not output.is_file():
            errors.append(f"Missing legacy category redirect: {alias}")
            continue
        if target.encode("utf-8") not in output.read_bytes():
            errors.append(f"Legacy redirect {alias} does not point to {target}.")

    if errors:
        raise ValueError("\n".join(errors))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--public-dir", type=Path)
    args = parser.parse_args()
    try:
        counts, files = validate_source()
        if args.public_dir:
            public_dir = args.public_dir if args.public_dir.is_absolute() else ROOT / args.public_dir
            validate_public_output(public_dir)
    except (OSError, ValueError, SyntaxError) as error:
        print(f"Article taxonomy validation failed: {error}", file=sys.stderr)
        return 1

    print(f"Validated {len(files)} articles across {len(counts)} editorial categories.")
    for category in EXPECTED_CATEGORIES:
        print(f"- {category}: {counts[category]}")
    if args.public_dir:
        print("Validated all category archives and legacy category redirects.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
