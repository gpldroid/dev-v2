#!/usr/bin/env python3
"""Generate truthful dashboard counters from Hugo Markdown content."""
from __future__ import annotations
import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CONTENT = ROOT / "content"
OUTPUT = ROOT / "public" / "admin" / "site-stats.json"

def is_draft(path: Path) -> bool:
    try:
        source = path.read_text(encoding="utf-8")
    except (OSError, UnicodeError):
        return False
    match = re.match(r"\A(?:---|\+\+\+)\s*\n(.*?)\n(?:---|\+\+\+)\s*(?:\n|\Z)", source, re.S)
    front_matter = match.group(1) if match else ""
    return bool(re.search(r"(?im)^draft\s*[:=]\s*true\s*(?:#.*)?$", front_matter))

def published_markdown(paths: list[Path]) -> list[Path]:
    return [path for path in paths if path.name != "_index.md" and not is_draft(path)]

def main() -> None:
    if not CONTENT.is_dir():
        raise SystemExit("content/ directory is missing")
    articles = published_markdown(list((CONTENT / "blog" / "articles").glob("*.md")))
    all_pages = published_markdown(list(CONTENT.rglob("*.md")))
    sections = [d for d in CONTENT.iterdir() if d.is_dir() and (d / "_index.md").is_file()]
    stats = {
        "articleCount": len(articles),
        "sectionCount": len(sections),
        "contentCount": len(all_pages),
        "generatedAt": datetime.now(timezone.utc).isoformat(timespec="seconds"),
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(stats, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("Generated admin site stats:", json.dumps(stats, ensure_ascii=False))

if __name__ == "__main__":
    main()
