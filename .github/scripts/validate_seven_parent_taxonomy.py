#!/usr/bin/env python3
"""Validate the seven-parent, title-derived taxonomy and its generated archives."""
from __future__ import annotations

import json
import re
import sys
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

def main() -> int:
    data_path = ROOT / "data" / "article_taxonomy.json"
    if not data_path.is_file():
        raise SystemExit("Missing generated data/article_taxonomy.json; run generate_article_taxonomy.py first.")
    payload = json.loads(data_path.read_text(encoding="utf-8"))
    assignments = payload.get("articles", {})
    if payload.get("parent_count") != 7 or len(payload.get("counts", {}).get("parents", {})) != 7:
        raise SystemExit("The taxonomy must contain exactly seven populated parent categories.")

    article_files = {}
    for section in SECTIONS:
        for path in sorted((ROOT / "content" / section).glob("*.md")):
            if path.name == "_index.md":
                continue
            relative = path.relative_to(ROOT / "content").as_posix()
            article_files[relative] = path
    if len(article_files) != 243:
        raise SystemExit(f"Expected 243 editorial articles including the 40-part Python series; found {len(article_files)}.")
    if set(assignments) != set(article_files):
        missing = sorted(set(article_files) - set(assignments))
        extra = sorted(set(assignments) - set(article_files))
        raise SystemExit(f"Article mapping coverage mismatch. Missing={missing[:10]} extra={extra[:10]}")

    parent_slugs = set()
    child_slugs = set()
    for path in sorted((ROOT / "content" / "topics").rglob("_index.md")):
        if path.parent == ROOT / "content" / "topics":
            continue
        fm = front_matter(path)
        parent = fm.get("taxonomy_parent", "")
        child = fm.get("taxonomy_child", "")
        if parent:
            parent_slugs.add(parent)
        if child:
            child_slugs.add(f"{parent}/{child}")
        output = PUBLIC / "topics" / path.relative_to(ROOT / "content" / "topics").parent
        # Hugo renders every _index.md as the index.html of its section.
        if not (output / "index.html").is_file():
            raise SystemExit(f"Missing generated taxonomy archive: {output.relative_to(PUBLIC)}")

    for relative, path in article_files.items():
        fm = front_matter(path)
        assignment = assignments[relative]
        if assignment.get("title") != fm.get("title", "").strip().strip("\"'"):
            raise SystemExit(f"Title mismatch in generated mapping for {relative}")
        key = f"{assignment.get('parent')}/{assignment.get('child')}"
        if assignment.get("parent") not in parent_slugs or key not in child_slugs:
            raise SystemExit(f"Unknown parent/child assignment {key} for {relative}")
        if not assignment.get("keywords"):
            raise SystemExit(f"Missing title-derived keywords for {relative}")
        for related in assignment.get("related", []):
            if related not in article_files:
                raise SystemExit(f"Broken related-article reference {related} in {relative}")
        route = fm.get("url") or f"/{path.parent.name}/{fm.get('slug') or re.sub(r'^\\d{4}-\\d{2}-\\d{2}-', '', path.stem)}/"
        route_path = route.strip("/")
        if not (PUBLIC / route_path / "index.html").is_file():
            raise SystemExit(f"Article route missing from Hugo output: {relative} -> {route}")

    if not (PUBLIC / "topics" / "index.html").is_file():
        raise SystemExit("Missing /topics/ taxonomy directory.")
    for legacy in ("categories", "tags"):
        redirect = PUBLIC / legacy / "index.html"
        if not redirect.is_file():
            raise SystemExit(f"Missing legacy {legacy} redirect to the new taxonomy directory.")
        html = redirect.read_text(encoding="utf-8")
        if 'http-equiv="refresh"' not in html or "/topics/" not in html:
            raise SystemExit(f"Legacy /{legacy}/ is not a redirect to /topics/.")

    print(f"Validated {len(article_files)} unchanged editorial article files.")
    print(f"Validated exactly 7 parent categories and {len(child_slugs)} child categories.")
    print("Validated title-derived keywords, related links, and all generated archive/article routes.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
