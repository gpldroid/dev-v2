#!/usr/bin/env python3
"""Remove image elements from rendered pages after the project image cleanup."""
from pathlib import Path
import re

PUBLIC = Path(__file__).resolve().parents[1] / "public"
IMAGE_ONLY_LINK = re.compile(r"(?is)<a\b[^>]*>\s*(?:<img\b[^>]*>\s*)+</a>")
IMAGE_FIGURE = re.compile(r"(?is)<figure\b[^>]*>.*?</figure>")
IMAGE_TAG = re.compile(r"(?is)<img\b[^>]*>")
PICTURE_TAG = re.compile(r"(?is)</?picture\b[^>]*>")
SOURCE_TAG = re.compile(r"(?is)<source\b[^>]*>")

def clean(html: str) -> str:
    html = IMAGE_ONLY_LINK.sub("", html)
    html = IMAGE_FIGURE.sub(lambda match: "" if IMAGE_TAG.search(match.group(0)) else match.group(0), html)
    html = IMAGE_TAG.sub("", html)
    html = SOURCE_TAG.sub("", html)
    return PICTURE_TAG.sub("", html)

def main() -> None:
    if not PUBLIC.is_dir():
        raise SystemExit(f"Missing generated site directory: {PUBLIC}")
    count = 0
    for page in PUBLIC.rglob("*.html"):
        original = page.read_text(encoding="utf-8")
        updated = clean(original)
        if updated != original:
            page.write_text(updated, encoding="utf-8")
            count += 1
    print(f"Removed embedded image markup from {count} generated HTML pages.")

if __name__ == "__main__":
    main()
