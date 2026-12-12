#!/usr/bin/env python3
"""Remove only broken local image markup; retain generated article covers."""
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

PUBLIC = Path(__file__).resolve().parents[2] / "public"

def local_image_exists(src: str) -> bool:
    parts = urlsplit(src)
    if parts.scheme or src.startswith("//"):
        return True
    if not parts.path:
        return False
    return (PUBLIC / unquote(parts.path).lstrip("/")).is_file()

def clean(html: str) -> str:
    pattern = re.compile(r"(?is)<img\b[^>]*>")
    def replace_image(match: re.Match[str]) -> str:
        tag = match.group(0)
        src = re.search(r"""(?is)\bsrc\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s>]+))""", tag)
        if not src:
            return ""
        value = next((part for part in src.groups() if part is not None), "")
        return tag if local_image_exists(value) else ""
    html = pattern.sub(replace_image, html)
    html = re.sub(r"(?is)<picture\b[^>]*>\s*(?:<source\b[^>]*>\s*)*</picture>", "", html)
    return re.sub(r"(?is)<a\b([^>]*)>\s*</a>", "", html)

def main() -> None:
    if not PUBLIC.is_dir():
        raise SystemExit(f"Missing generated site directory: {PUBLIC}")
    changed = removed = 0
    for page in PUBLIC.rglob("*.html"):
        original = page.read_text(encoding="utf-8")
        updated = clean(original)
        if updated != original:
            removed += len(re.findall(r"(?is)<img\b", original)) - len(re.findall(r"(?is)<img\b", updated))
            page.write_text(updated, encoding="utf-8")
            changed += 1
    print(f"Removed {removed} broken image elements from {changed} HTML pages; valid covers were retained.")

if __name__ == "__main__":
    main()
