#!/usr/bin/env python3
"""Minify first-party CSS assets in the generated Hugo site."""
from __future__ import annotations

from pathlib import Path
from rcssmin import cssmin

ROOT = Path(__file__).resolve().parents[2]
CSS_ROOT = ROOT / "public" / "assets" / "css"


def main() -> int:
    if not CSS_ROOT.is_dir():
        raise SystemExit(f"Generated CSS directory not found: {CSS_ROOT}")
    files = sorted(CSS_ROOT.rglob("*.css"))
    if not files:
        raise SystemExit("No first-party CSS files were found to minify.")

    original_total = 0
    minified_total = 0
    for path in files:
        original = path.read_text(encoding="utf-8")
        optimized = cssmin(original)
        original_size = len(original.encode("utf-8"))
        optimized_size = len(optimized.encode("utf-8"))
        if not optimized.strip():
            raise SystemExit(f"CSS minification produced an empty file: {path}")
        path.write_text(optimized, encoding="utf-8")
        original_total += original_size
        minified_total += optimized_size
        print(f"{path.relative_to(ROOT)}: {original_size:,} -> {optimized_size:,} bytes")

    saved = original_total - minified_total
    percent = (saved / original_total * 100) if original_total else 0
    print(f"Minified {len(files)} first-party CSS files: saved {saved:,} bytes ({percent:.1f}%).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
