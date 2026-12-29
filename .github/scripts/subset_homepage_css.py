#!/usr/bin/env python3
"""Build a homepage-only first-party CSS bundle from generated HTML and scripts."""
from __future__ import annotations

from html.parser import HTMLParser
from pathlib import Path
import re
import sys
from urllib.parse import urlsplit

import tinycss2

PUBLIC = Path("public")
CSS_ROOT = PUBLIC / "assets" / "css"
HOMEPAGE = PUBLIC / "index.html"
SOURCE_STYLESHEETS = ("home.css", "news-tickers.css", "style.css", "custom-theme.css")
BUNDLE_HREF = "/assets/css/homepage.css?v=20261229-1"
NESTED_RULE_AT_RULES = {"media", "supports", "container", "layer", "document", "scope", "starting-style"}
CLASS_PATTERN = re.compile(r"\.([A-Za-z_][A-Za-z0-9_-]*)")
CLASS_ASSIGN_PATTERN = re.compile(r"""\bclassName?\s*[:=]\s*["']([^"']+)["']""", re.I)
SET_ATTRIBUTE_PATTERN = re.compile(r"""setAttribute\(\s*["']class["']\s*,\s*["']([^"']+)["']""", re.I)
CLASS_LIST_PATTERN = re.compile(r"""classList\.(?:add|remove|toggle|contains)\(([^)]*)\)""", re.I)
STRING_PATTERN = re.compile(r"""["']([^"']+)["']""")
TOKEN_PATTERN = re.compile(r"[A-Za-z_][A-Za-z0-9_-]*")
SCRIPT_PATTERN = re.compile(r"<script\b[^>]*>(.*?)</script\s*>", re.I | re.S)
SCRIPT_SRC_PATTERN = re.compile(r"""<script\b[^>]*\bsrc=["']([^"']+)["'][^>]*>""", re.I)
LINK_PATTERN = re.compile(r"<link\b[^>]*>", re.I)

SAFE_CLASSES = {
    "dark", "js", "open", "active", "visible", "hidden", "is-visible",
    "js-reveal", "scroll-controls", "scroll-control", "is-loading",
    "is-hidden", "is-open", "needs-choice", "cookie-lock", "is-error",
    "is-success", "is-active", "selected", "expanded", "collapsed",
    "modal-open", "no-scroll", "scrolled", "is-sticky", "is-expanded",
    "rainbow-hexagon", "rainbow-hexagon-inner",
}
SAFE_PREFIXES = ("is-", "has-", "js-", "state-", "theme-", "fa-")


class ClassCollector(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.classes: set[str] = set()

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        for name, value in attrs:
            if name.lower() == "class" and value:
                self.classes.update(value.split())


def collect_script_classes(source: str, classes: set[str]) -> None:
    for pattern in (CLASS_ASSIGN_PATTERN, SET_ATTRIBUTE_PATTERN):
        for match in pattern.finditer(source):
            classes.update(match.group(1).split())
    for match in CLASS_LIST_PATTERN.finditer(source):
        for literal in STRING_PATTERN.findall(match.group(1)):
            classes.update(TOKEN_PATTERN.findall(literal))


def collect_homepage_classes(homepage: Path, public_dir: Path) -> set[str]:
    source = homepage.read_text(encoding="utf-8")
    collector = ClassCollector()
    collector.feed(source)

    for inline_script in SCRIPT_PATTERN.findall(source):
        collect_script_classes(inline_script, collector.classes)

    script_paths: set[Path] = set()
    for raw_src in SCRIPT_SRC_PATTERN.findall(source):
        parsed = urlsplit(raw_src)
        if parsed.scheme or parsed.netloc or not parsed.path:
            continue
        candidate = public_dir / parsed.path.lstrip("/")
        if candidate.is_file():
            script_paths.add(candidate)

    for script_path in sorted(script_paths):
        collect_script_classes(
            script_path.read_text(encoding="utf-8", errors="replace"),
            collector.classes,
        )

    return collector.classes | SAFE_CLASSES


def filter_rules(rules: list, used_classes: set[str]) -> tuple[list, int]:
    kept = []
    removed = 0

    for rule in rules:
        if rule.type == "qualified-rule":
            selector = tinycss2.serialize(rule.prelude)
            selector_for_classes = re.sub(r"\[[^\]]*\]", "", selector)
            classes = set(CLASS_PATTERN.findall(selector_for_classes))
            if (
                classes
                and not classes.intersection(used_classes)
                and "\\" not in selector
                and not any(name.startswith(SAFE_PREFIXES) for name in classes)
                and ":not(" not in selector
                and ":has(" not in selector
            ):
                removed += 1
                continue
            kept.append(rule)
            continue

        if rule.type == "at-rule" and rule.content is not None and rule.lower_at_keyword in NESTED_RULE_AT_RULES:
            nested = tinycss2.parse_rule_list(rule.content, skip_comments=False, skip_whitespace=False)
            if any(item.type == "error" for item in nested):
                kept.append(rule)
                continue
            filtered, nested_removed = filter_rules(nested, used_classes)
            rule.content = tinycss2.parse_component_value_list(tinycss2.serialize(filtered))
            removed += nested_removed
            kept.append(rule)
            continue

        kept.append(rule)

    return kept, removed


def rewrite_homepage_stylesheets(homepage: Path) -> int:
    source = homepage.read_text(encoding="utf-8")
    counts = {name: 0 for name in SOURCE_STYLESHEETS}
    bundle_inserted = False

    def rewrite_link(match: re.Match[str]) -> str:
        nonlocal bundle_inserted
        tag = match.group(0)
        rel_match = re.search(r"""\brel=["']([^"']+)["']""", tag, re.I)
        href_match = re.search(r"""\bhref=["']([^"']+)["']""", tag, re.I)
        if not rel_match or "stylesheet" not in rel_match.group(1).lower() or not href_match:
            return tag

        stylesheet_path = Path(urlsplit(href_match.group(1)).path).name
        if stylesheet_path not in counts:
            return tag

        counts[stylesheet_path] += 1
        if stylesheet_path == "style.css" and not bundle_inserted:
            bundle_inserted = True
            return f'<link rel="stylesheet" href="{BUNDLE_HREF}">'
        return ""

    updated = LINK_PATTERN.sub(rewrite_link, source)
    invalid = {name: count for name, count in counts.items() if count != 1}
    if invalid:
        raise SystemExit(f"Expected exactly one homepage link per source stylesheet; found {invalid}.")
    if not bundle_inserted:
        raise SystemExit("Homepage CSS bundle link was not inserted.")

    homepage.write_text(updated, encoding="utf-8")
    return sum(counts.values())


def build_homepage_bundle(
    public_dir: Path = PUBLIC,
    css_root: Path = CSS_ROOT,
    homepage: Path = HOMEPAGE,
    minimum_bundle_bytes: int = 5_000,
) -> tuple[int, int, int]:
    if not homepage.is_file():
        raise SystemExit(f"Generated homepage is missing: {homepage}")

    used_classes = collect_homepage_classes(homepage, public_dir)
    bundle_parts: list[str] = []
    source_bytes = 0
    removed_rules = 0

    for name in SOURCE_STYLESHEETS:
        path = css_root / name
        if not path.is_file():
            raise SystemExit(f"Required homepage CSS source is missing: {path}")

        original = path.read_text(encoding="utf-8")
        source_bytes += len(original.encode("utf-8"))
        rules = tinycss2.parse_stylesheet(original, skip_comments=False, skip_whitespace=False)
        if any(rule.type == "error" for rule in rules):
            raise SystemExit(f"CSS parse errors in homepage source {path}.")

        filtered, removed = filter_rules(rules, used_classes)
        removed_rules += removed
        bundle_parts.append(tinycss2.serialize(filtered))

    bundle = "\n".join(part for part in bundle_parts if part.strip())
    bundle_bytes = len(bundle.encode("utf-8"))
    if bundle_bytes < minimum_bundle_bytes or bundle_bytes >= source_bytes:
        raise SystemExit(
            f"Unsafe homepage CSS bundle size: {bundle_bytes:,} bytes from {source_bytes:,} source bytes."
        )

    output = css_root / "homepage.css"
    output.write_text(bundle, encoding="utf-8")
    rewritten_links = rewrite_homepage_stylesheets(homepage)
    print(
        f"Homepage CSS bundle: {source_bytes:,} -> {bundle_bytes:,} bytes; "
        f"removed {removed_rules} rules; replaced {rewritten_links} stylesheet links; "
        f"retained {len(used_classes)} runtime classes."
    )
    return source_bytes, bundle_bytes, removed_rules


def main() -> int:
    try:
        build_homepage_bundle()
    except (OSError, UnicodeError, RuntimeError) as exc:
        print(f"Homepage CSS optimization failed: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
