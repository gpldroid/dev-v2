#!/usr/bin/env python3
"""Migrate all editorial articles to the approved eight-parent/29-child taxonomy.
This operation is idempotent and preserves legacy tag routes separately."""
from __future__ import annotations
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CONTENT = ROOT / "content"
DATA = ROOT / "data"

def front_matter(source: str):
    match = re.match(r"^---\r?\n([\s\S]*?)\r?\n---([\s\S]*)$", source)
    if not match:
        raise ValueError("Missing YAML front matter")
    return match.group(1).splitlines(), match.group(2)

def list_field(lines, key):
    for index, line in enumerate(lines):
        match = re.match(rf"^{re.escape(key)}:\s*(.*?)\s*$", line)
        if not match:
            continue
        value = match.group(1).strip()
        if value.startswith("["):
            try:
                parsed = json.loads(value)
            except json.JSONDecodeError:
                parsed = [part.strip().strip("'\"") for part in value[1:-1].split(",") if part.strip()]
            return [str(item).strip() for item in parsed if str(item).strip()]
        if value:
            return [value.strip("'\"")]
        result = []
        for following in lines[index + 1:]:
            if following and not following[0].isspace():
                break
            item = re.match(r"^\s+-\s+(.+?)\s*$", following)
            if item:
                result.append(item.group(1).strip("'\""))
        return result
    return []

def set_list(lines, key, values):
    result, replaced, index = [], False, 0
    while index < len(lines):
        line = lines[index]
        match = re.match(rf"^{re.escape(key)}:\s*(.*?)\s*$", line)
        if not match:
            result.append(line)
            index += 1
            continue
        if not replaced:
            result.append(f"{key}: " + json.dumps(values, ensure_ascii=False))
            replaced = True
        index += 1
        if not match.group(1).strip():
            while index < len(lines) and lines[index].startswith((" ", "\t")):
                index += 1
    if not replaced:
        result.append(f"{key}: " + json.dumps(values, ensure_ascii=False))
    return result

def main():
    # First execution snapshots old tag destinations; subsequent executions reuse that snapshot.
    subprocess.run([sys.executable, str(ROOT / ".github/scripts/generate_article_taxonomy.py")], cwd=ROOT, check=True)
    payload = json.loads((DATA / "article_taxonomy.json").read_text(encoding="utf-8"))
    assignments = payload.get("articles", {})
    if payload.get("article_count", 0) < 243 or payload.get("parent_count") != 8:
        raise SystemExit("Expected at least the 243-article baseline and eight parent categories.")
    if len(payload.get("counts", {}).get("children", {})) != 29:
        raise SystemExit("Expected exactly 29 populated child categories.")
    redirects = DATA / "legacy_tag_redirects.json"
    if not redirects.is_file():
        raise SystemExit("Historical tag redirects were not preserved.")
    changed = 0
    for relative, assignment in assignments.items():
        path = CONTENT / relative
        if not path.is_file():
            raise SystemExit(f"Mapped article is missing: {relative}")
        lines, body = front_matter(path.read_text(encoding="utf-8"))
        parent, child = assignment.get("parent"), assignment.get("child")
        if not parent or not child:
            raise SystemExit(f"Incomplete taxonomy assignment: {relative}")
        old_categories, old_tags = list_field(lines, "categories"), list_field(lines, "tags")
        new_lines = set_list(lines, "categories", [parent])
        new_lines = set_list(new_lines, "tags", [child])
        if old_categories != [parent] or old_tags != [child]:
            path.write_text("---\n" + "\n".join(new_lines) + "\n---" + body, encoding="utf-8")
            changed += 1
    for relative, assignment in assignments.items():
        lines, _ = front_matter((CONTENT / relative).read_text(encoding="utf-8"))
        if list_field(lines, "categories") != [assignment["parent"]]:
            raise SystemExit(f"Parent category mismatch: {relative}")
        if list_field(lines, "tags") != [assignment["child"]]:
            raise SystemExit(f"Child category mismatch: {relative}")
    print(f"Taxonomy migration complete: {len(assignments)} checked, {changed} updated, 8 parents, 29 child categories.")
    print(f"Historical tag redirects preserved: {len(json.loads(redirects.read_text(encoding='utf-8')))}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
