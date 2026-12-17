#!/usr/bin/env python3
"""Remove unused Font Awesome icon selectors from the generated site CSS."""
from __future__ import annotations

from html.parser import HTMLParser
from pathlib import Path
import re
import sys

import tinycss2

PUBLIC = Path("public")
CSS_PATH = PUBLIC / "vendor" / "fontawesome" / "css" / "all.min.css"
BASE_CLASSES = {
    "fa", "fa-brands", "fa-classic", "fa-regular", "fa-solid",
    "fab", "far", "fas",
}
CLASS_PATTERN = re.compile(r"\.([a-zA-Z_][a-zA-Z0-9_-]*)")


class ClassCollector(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.classes: set[str] = set()

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        for name, value in attrs:
            if name.lower() == "class" and value:
                self.classes.update(value.split())


def collect_used_classes() -> set[str]:
    collector = ClassCollector()
    for path in PUBLIC.rglob("*.html"):
        try:
            collector.feed(path.read_text(encoding="utf-8"))
        except (OSError, UnicodeError) as exc:
            raise RuntimeError(f"Cannot scan HTML for icon usage: {path}: {exc}") from exc

    # Include classes assembled or referenced by first-party JavaScript.
    for path in (PUBLIC / "assets" / "js").rglob("*.js"):
        source = path.read_text(encoding="utf-8", errors="replace")
        collector.classes.update(re.findall(r"\bfa-[a-z0-9-]+\b", source))
    return {name for name in collector.classes if name.startswith("fa-") or name in {"fab", "far", "fas"}}


def main() -> int:
    if not CSS_PATH.is_file():
        raise SystemExit(f"Font Awesome stylesheet not found: {CSS_PATH}")

    original = CSS_PATH.read_text(encoding="utf-8")
    used = collect_used_classes() | BASE_CLASSES
    used_icons = {name for name in used if name.startswith("fa-") and name not in BASE_CLASSES}
    if not used_icons:
        raise SystemExit("No Font Awesome icon classes were detected; refusing to empty the stylesheet.")

    rules = tinycss2.parse_stylesheet(original, skip_comments=False, skip_whitespace=False)
    parse_errors = [rule for rule in rules if rule.type == "error"]
    if parse_errors:
        raise SystemExit(f"Font Awesome CSS has {len(parse_errors)} parse error(s); refusing to rewrite it.")

    kept = []
    for rule in rules:
        if rule.type in {"comment", "whitespace", "at-rule"}:
            kept.append(rule)
            continue
        if rule.type != "qualified-rule":
            kept.append(rule)
            continue
        selector = tinycss2.serialize(rule.prelude)
        selector_classes = set(CLASS_PATTERN.findall(selector))
        if not selector_classes or selector_classes.intersection(used):
            kept.append(rule)

    subset = tinycss2.serialize(kept)
    subset_classes = set(CLASS_PATTERN.findall(subset))
    missing = sorted(used_icons - subset_classes)
    if missing:
        raise SystemExit("Font Awesome subset would remove used icons: " + ", ".join(missing))

    old_size = len(original.encode("utf-8"))
    new_size = len(subset.encode("utf-8"))
    if new_size >= old_size or new_size > 60000:
        raise SystemExit(
            f"Font Awesome CSS reduction is insufficient ({old_size} -> {new_size} bytes); "
            "refusing to publish an unoptimized stylesheet."
        )

    CSS_PATH.write_text(subset, encoding="utf-8")
    saved = old_size - new_size
    print(
        f"Font Awesome: retained {len(used_icons)} used icon classes; "
        f"CSS {old_size:,} -> {new_size:,} bytes "
        f"({saved:,} bytes / {saved / old_size:.1%} saved)."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
