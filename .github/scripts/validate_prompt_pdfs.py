#!/usr/bin/env python3
"""Validate specialist Arabic PDFs and render key pages for visual review."""
from pathlib import Path
import re
import subprocess
import unicodedata
from PIL import Image, ImageStat

ROOT = Path(__file__).resolve().parents[2]
FILES = {
    "cinema-prompts.pdf": 14,
    "photography-prompts.pdf": 14,
    "design-architecture-prompts.pdf": 14,
}

def run(args):
    return subprocess.run(args, check=True, capture_output=True, text=True).stdout

def main():
    pdf_dir = ROOT / "static/books/pdf"
    folders = ("book-01-cinema-prompts", "book-02-photography-prompts", "book-03-design-architecture-prompts")
    for folder in folders:
        chapter_count = len(list((ROOT / "content/book-chapters" / folder).glob("chapter-*.md")))
        if chapter_count != 7:
            raise SystemExit(f"Expected seven chapters in {folder}, found {chapter_count}")
    for name, min_pages in FILES.items():
        path = pdf_dir / name
        if not path.is_file() or path.stat().st_size < 12000:
            raise SystemExit(f"Missing or unexpectedly small PDF: {path}")
        info = run(["pdfinfo", str(path)])
        match = re.search(r"(?m)^Pages:\s+(\d+)", info)
        if not match or int(match.group(1)) < min_pages:
            raise SystemExit(f"Insufficient page count for {name}")
        if "A4" not in info:
            raise SystemExit(f"Unexpected page size for {name}")
        extracted = run(["pdftotext", "-layout", str(path), "-"])
        normalized = unicodedata.normalize("NFKC", extracted)
        arabic_count = len(re.findall(r"[\u0600-\u06FF\uFB50-\uFDFF\uFE70-\uFEFF]", normalized))
        if arabic_count < 6000 or len(normalized) < 10000:
            raise SystemExit(f"Insufficient Arabic manuscript text in {name}: {arabic_count} Arabic characters")
        if re.search(r"\[[^\]]+\]\(https?://", normalized):
            raise SystemExit(f"Unrendered Markdown link syntax in {name}")
        if normalized.count("الفصل") < 7:
            raise SystemExit(f"Expected seven chapter headings in {name}")
        pages = int(match.group(1))
        print(f"PASS {name}: {pages} pages, {path.stat().st_size} bytes, {arabic_count} Arabic characters")
        for label, page in (("cover", 1), ("contents", 2), ("chapter1", 3), ("chapter2", 4), ("last", pages)):
            prefix = pdf_dir / f"{path.stem}-{label}"
            subprocess.run(["pdftoppm", "-f", str(page), "-l", str(page), "-scale-to", "1200", "-png", "-singlefile", str(path), str(prefix)], check=True, capture_output=True)
            png = prefix.with_suffix(".png")
            with Image.open(png) as rendered:
                if rendered.width < 700 or rendered.height < 900:
                    raise SystemExit(f"Visual preview is undersized: {png.name}")
                deviation = max(ImageStat.Stat(rendered.convert("RGB")).stddev)
                if deviation < 8:
                    raise SystemExit(f"Visual preview appears blank: {png.name}")
                print(f"  preview {png.name}: {rendered.width}x{rendered.height}, contrast spread {deviation:.1f}")

if __name__ == "__main__":
    main()
