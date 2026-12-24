#!/usr/bin/env python3
"""Validate specialist Arabic PDFs and render representative pages for review."""
from pathlib import Path
import re
import subprocess
import unicodedata
from PIL import Image, ImageStat

ROOT = Path(__file__).resolve().parents[2]
BOOKS = {
    "cinema-prompts.pdf": {
        "folder": "book-01-cinema-prompts",
        "chapter1": "الفصل الأول",
        "chapter2": "الفصل الثاني",
    },
    "photography-prompts.pdf": {
        "folder": "book-02-photography-prompts",
        "chapter1": "الفصل الأول",
        "chapter2": "الفصل الثاني",
    },
    "design-architecture-prompts.pdf": {
        "folder": "book-03-design-architecture-prompts",
        "chapter1": "الفصل الأول",
        "chapter2": "الفصل الثاني",
    },
}

def run(args):
    return subprocess.run(args, check=True, capture_output=True, text=True).stdout

def page_with_heading(path: Path, heading: str, page_count: int):
    # Skip cover and contents; find the actual chapter start in the body.
    for page in range(3, page_count + 1):
        extracted = run(["pdftotext", "-f", str(page), "-l", str(page), "-layout", str(path), "-"])
        normalized = unicodedata.normalize("NFKC", extracted)
        if heading in normalized or heading[::-1] in normalized:
            return page
    return None

def main():
    pdf_dir = ROOT / "static/books/pdf"
    for name, config in BOOKS.items():
        chapter_dir = ROOT / "content/book-chapters" / config["folder"]
        chapter_count = len(list(chapter_dir.glob("chapter-*.md")))
        if chapter_count != 7:
            raise SystemExit(f"Expected exactly seven chapters in {config['folder']}; found {chapter_count}")

        path = pdf_dir / name
        if not path.is_file() or path.stat().st_size < 12000:
            raise SystemExit(f"Missing or unexpectedly small PDF: {path}")

        info = run(["pdfinfo", str(path)])
        match = re.search(r"(?m)^Pages:\s+(\d+)", info)
        if not match or int(match.group(1)) < 14:
            raise SystemExit(f"Insufficient page count for {name}")
        if "A4" not in info:
            raise SystemExit(f"Unexpected page size for {name}")

        extracted = run(["pdftotext", "-layout", str(path), "-"])
        normalized = unicodedata.normalize("NFKC", extracted)
        arabic_count = len(re.findall(r"[\u0600-\u06FF\uFB50-\uFDFF\uFE70-\uFEFF]", normalized))
        if arabic_count < 6000 or len(normalized) < 10000:
            raise SystemExit(f"Insufficient Arabic manuscript text in {name}: {arabic_count} Arabic characters")
        if re.search(r"\[[^\]]+\]\(https?://[^)]+\)", normalized):
            raise SystemExit(f"Unrendered Markdown link syntax in {name}")

        pages = int(match.group(1))
        chapter1_page = page_with_heading(path, config["chapter1"], pages)
        chapter2_page = page_with_heading(path, config["chapter2"], pages)
        if not chapter1_page or chapter1_page < 3 or not chapter2_page or chapter2_page <= chapter1_page:
            raise SystemExit(
                f"Unexpected chapter pagination in {name}: "
                f"chapter1={chapter1_page}, chapter2={chapter2_page}"
            )
        contents_parts = [
            run(["pdftotext", "-f", str(page), "-l", str(page), "-layout", str(path), "-"])
            for page in range(2, chapter1_page)
        ]
        contents = unicodedata.normalize("NFKC", "\\n".join(contents_parts))
        if "الفصل السابع" not in contents:
            raise SystemExit(f"Detailed contents pages do not list all seven chapters in {name}")

        print(f"PASS {name}: {pages} pages, {path.stat().st_size} bytes, {arabic_count} Arabic characters")
        previews = [("cover", 1), ("contents", 2)]
        if chapter1_page > 3:
            previews.append(("contents-continuation", 3))
        previews.extend([("chapter1", chapter1_page), ("chapter2", chapter2_page), ("last", pages)])
        for label, page in previews:
            prefix = pdf_dir / f"{path.stem}-{label}"
            subprocess.run(
                ["pdftoppm", "-f", str(page), "-l", str(page), "-scale-to", "1200",
                 "-png", "-singlefile", str(path), str(prefix)],
                check=True,
                capture_output=True,
            )
            png = prefix.with_suffix(".png")
            with Image.open(png) as rendered:
                if rendered.width < 700 or rendered.height < 900:
                    raise SystemExit(f"Visual preview is undersized: {png.name}")
                deviation = max(ImageStat.Stat(rendered.convert("RGB")).stddev)
                if label == "contents-continuation":
                    page_text = unicodedata.normalize(
                        "NFKC",
                        run(["pdftotext", "-f", str(page), "-l", str(page), "-layout", str(path), "-"])
                    ).strip()
                    if len(page_text) < 20:
                        raise SystemExit(f"Contents continuation page is empty: {png.name}")
                elif deviation < 8:
                    raise SystemExit(f"Visual preview appears blank: {png.name}")
                print(f"  preview {png.name}: {rendered.width}x{rendered.height}, contrast spread {deviation:.1f}")

if __name__ == "__main__":
    main()
