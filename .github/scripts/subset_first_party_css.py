#!/usr/bin/env python3
"""Conservatively remove first-party CSS rules unused by generated HTML or JS."""
from __future__ import annotations

from html.parser import HTMLParser
from pathlib import Path
import re
import sys
from urllib.parse import urlsplit

import tinycss2

PUBLIC = Path("public")
CSS_ROOT = PUBLIC / "assets" / "css"
NESTED_RULE_AT_RULES = {
    "media", "supports", "container", "layer", "document", "scope",
    "starting-style",
}
CLASS_PATTERN = re.compile(r"\.([A-Za-z_][A-Za-z0-9_-]*)")
CLASS_ATTR_PATTERN = re.compile(r"""\bclass\s*=\s*["'`]([^"'`]*)["'`]""", re.I)
CLASS_ASSIGN_PATTERN = re.compile(r"""\bclassName?\s*[:=]\s*["'`]([^"'`]*)["'`]""", re.I)
SET_ATTRIBUTE_PATTERN = re.compile(r"""setAttribute\(\s*["']class["']\s*,\s*["'`]([^"'`]*)["'`]""", re.I)
CLASS_LIST_PATTERN = re.compile(r"""classList\.(?:add|remove|toggle|contains)\(([^)]*)\)""", re.I)
STRING_PATTERN = re.compile(r"""["'`]([^"'`]+)["'`]""")
TOKEN_PATTERN = re.compile(r"[A-Za-z_][A-Za-z0-9_-]*")
SCRIPT_PATTERN = re.compile(r"<script\b[^>]*>(.*?)</script\s*>", re.I | re.S)
SCRIPT_SRC_PATTERN = re.compile(r"""<script\b[^>]*\bsrc=["\']([^"\']+)["\'][^>]*>""", re.I)
LINK_PATTERN = re.compile(r"<link\b[^>]*>", re.I)

# These state classes may be applied only after a user interaction or by runtime logic.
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
    for pattern in (CLASS_ATTR_PATTERN, CLASS_ASSIGN_PATTERN, SET_ATTRIBUTE_PATTERN):
        for match in pattern.finditer(source):
            classes.update(match.group(1).split())
    for match in CLASS_LIST_PATTERN.finditer(source):
        for literal in STRING_PATTERN.findall(match.group(1)):
            classes.update(TOKEN_PATTERN.findall(literal))


def collect_used_classes() -> set[str]:
    collector = ClassCollector()
    html_files = sorted(PUBLIC.rglob("*.html"))
    if not html_files:
        raise SystemExit("No generated HTML pages were found; refusing to purge CSS.")

    for path in html_files:
        try:
            source = path.read_text(encoding="utf-8")
            collector.feed(source)
            for script in SCRIPT_PATTERN.findall(source):
                collect_script_classes(script, collector.classes)
        except (OSError, UnicodeError) as exc:
            raise RuntimeError(f"Cannot scan generated HTML: {path}: {exc}") from exc

    # Scan every published script, including vendor bundles, so runtime class
    # names from third-party widgets are not accidentally purged.
    for path in sorted(PUBLIC.rglob("*.js")):
        if not path.is_file():
            continue
        source = path.read_text(encoding="utf-8", errors="replace")
        collect_script_classes(source, collector.classes)

    return collector.classes | SAFE_CLASSES


def collect_article_classes(article_pages: list[Path]) -> set[str]:
    collector = ClassCollector()
    script_paths: set[Path] = set()

    for page in article_pages:
        source = page.read_text(encoding="utf-8")
        collector.feed(source)
        for script in SCRIPT_PATTERN.findall(source):
            collect_script_classes(script, collector.classes)
        for src in SCRIPT_SRC_PATTERN.findall(source):
            local_path = urlsplit(src).path.lstrip("/")
            candidate = PUBLIC / local_path
            if candidate.is_file():
                script_paths.add(candidate)

    # Shared interaction and consent scripts are present on article pages.
    for name in ("app.js", "consent.js"):
        candidate = PUBLIC / "assets" / "js" / name
        if candidate.is_file():
            script_paths.add(candidate)

    for script_path in sorted(script_paths):
        collect_script_classes(
            script_path.read_text(encoding="utf-8", errors="replace"),
            collector.classes,
        )

    return collector.classes | SAFE_CLASSES


def rewrite_article_stylesheets(article_pages: list[Path]) -> tuple[int, int]:
    rewritten_pages = 0
    skipped_pages = 0

    for page in article_pages:
        source = page.read_text(encoding="utf-8")
        stylesheet_count = 0

        def rewrite_link(match: re.Match[str]) -> str:
            nonlocal stylesheet_count
            tag = match.group(0)
            rel_match = re.search(r"""\brel=["']([^"']+)["']""", tag, re.I)
            href_match = re.search(r"""\bhref=["']([^"']+)["']""", tag, re.I)
            if not rel_match or "stylesheet" not in rel_match.group(1).lower() or not href_match:
                return tag

            href = href_match.group(1)
            if "assets/css/style.css" in href:
                stylesheet_count += 1
                return re.sub(
                    r"""\bhref=(["'])[^"']*\1""",
                    'href="/assets/css/article.css?v=20261221-1"',
                    tag,
                    count=1,
                    flags=re.I,
                )
            if "assets/css/custom-theme.css" in href or "assets/css/article-covers.css" in href:
                return ""
            return tag

        updated = LINK_PATTERN.sub(rewrite_link, source)
        if stylesheet_count == 0:
            # Hugo aliases and redirect stubs do not load the shared site CSS.
            skipped_pages += 1
            continue
        if stylesheet_count != 1:
            raise SystemExit(
                f"Expected one shared style.css link in article page {page}, found {stylesheet_count}."
            )
        page.write_text(updated, encoding="utf-8")
        rewritten_pages += 1

    if rewritten_pages < len(article_pages) * 0.8:
        raise SystemExit(
            f"Only {rewritten_pages}/{len(article_pages)} article pages were rewritten; refusing to publish."
        )
    return rewritten_pages, skipped_pages


def build_article_bundle(article_pages: list[Path]) -> tuple[int, int]:
    article_classes = collect_article_classes(article_pages)
    source_names = ("style.css", "custom-theme.css", "article-covers.css")
    bundle_parts = []
    source_bytes = 0
    removed_rules = 0

    for name in source_names:
        path = CSS_ROOT / name
        if not path.is_file():
            raise SystemExit(f"Required article CSS source is missing: {path}")
        original = path.read_text(encoding="utf-8")
        source_bytes += len(original.encode("utf-8"))
        rules = tinycss2.parse_stylesheet(
            original, skip_comments=False, skip_whitespace=False
        )
        if any(rule.type == "error" for rule in rules):
            raise SystemExit(f"CSS parse errors in article source {path}.")
        filtered, removed, _ = filter_rules(rules, article_classes)
        removed_rules += removed
        bundle_parts.append(tinycss2.serialize(filtered))

    bundle = "\n".join(part for part in bundle_parts if part.strip())
    bundle_bytes = len(bundle.encode("utf-8"))
    if bundle_bytes < 5_000 or bundle_bytes >= source_bytes:
        raise SystemExit(
            f"Unsafe article CSS bundle size: {bundle_bytes:,} bytes from {source_bytes:,} source bytes."
        )

    output = CSS_ROOT / "article.css"
    output.write_text(bundle, encoding="utf-8")
    rewritten, skipped = rewrite_article_stylesheets(article_pages)
    print(
        f"Article CSS bundle: {source_bytes:,} -> {bundle_bytes:,} bytes; "
        f"removed {removed_rules} rules; rewrote {rewritten} article pages "
        f"and skipped {skipped} alias/redirect pages."
    )
    return source_bytes, bundle_bytes


def filter_rules(rules: list, used_classes: set[str]) -> tuple[list, int, int]:
    kept = []
    removed = 0
    examined = 0

    for rule in rules:
        if rule.type == "qualified-rule":
            examined += 1
            selector = tinycss2.serialize(rule.prelude)
            selector_for_classes = re.sub(r"\[[^\]]*\]", "", selector)
            classes = set(CLASS_PATTERN.findall(selector_for_classes))
            if (
                classes
                and not classes.intersection(used_classes)
                and "\\" not in selector
                and not any(selector_class.startswith(SAFE_PREFIXES) for selector_class in classes)
                and ":not(" not in selector
                and ":has(" not in selector
            ):
                removed += 1
                continue
            kept.append(rule)
            continue

        if rule.type == "at-rule" and rule.content is not None and rule.lower_at_keyword in NESTED_RULE_AT_RULES:
            nested = tinycss2.parse_rule_list(
                rule.content, skip_comments=False, skip_whitespace=False
            )
            if any(item.type == "error" for item in nested):
                kept.append(rule)
                continue
            filtered, nested_removed, nested_examined = filter_rules(nested, used_classes)
            rule.content = tinycss2.parse_component_value_list(tinycss2.serialize(filtered))
            removed += nested_removed
            examined += nested_examined
            kept.append(rule)
            continue

        kept.append(rule)

    return kept, removed, examined


def main() -> int:
    if not CSS_ROOT.is_dir():
        raise SystemExit(f"Generated first-party CSS directory not found: {CSS_ROOT}")

    used_classes = collect_used_classes()
    css_files = sorted(CSS_ROOT.rglob("*.css"))
    if not css_files:
        raise SystemExit("No first-party CSS files were found.")

    total_before = total_after = total_removed = total_examined = 0
    for path in css_files:
        original = path.read_text(encoding="utf-8")
        rules = tinycss2.parse_stylesheet(
            original, skip_comments=False, skip_whitespace=False
        )
        parse_errors = [rule for rule in rules if rule.type == "error"]
        if parse_errors:
            raise SystemExit(
                f"CSS parse errors in {path}: {len(parse_errors)}; refusing to rewrite."
            )

        filtered, removed, examined = filter_rules(rules, used_classes)
        optimized = tinycss2.serialize(filtered)
        if not optimized.strip():
            raise SystemExit(f"CSS filtering produced an empty file: {path}")

        before = len(original.encode("utf-8"))
        after = len(optimized.encode("utf-8"))
        total_before += before
        total_after += after
        total_removed += removed
        total_examined += examined
        path.write_text(optimized, encoding="utf-8")
        print(
            f"{path.relative_to(PUBLIC)}: {before:,} -> {after:,} bytes; "
            f"removed {removed}/{examined} qualified rules"
        )

    saved = total_before - total_after
    percent = (saved / total_before * 100) if total_before else 0
    print(
        f"First-party CSS: scanned {len(html_files := list(PUBLIC.rglob('*.html')))} HTML pages, "
        f"retained {len(used_classes)} runtime classes; removed {total_removed}/{total_examined} "
        f"qualified rules; saved {saved:,} bytes ({percent:.1f}%)."
    )
    if total_after < total_before * 0.25:
        raise SystemExit(
            "CSS reduction exceeded the conservative safety limit; refusing to publish."
        )

    article_sections = ("web-development", "artificial-intelligence", "digital-marketing", "productivity")
    article_pages = sorted(
        page
        for section in article_sections
        for page in (PUBLIC / section).rglob("*.html")
        if page.parent != PUBLIC / section
    )
    if not article_pages:
        raise SystemExit("No article pages were found; cannot build the article CSS bundle.")
    build_article_bundle(article_pages)
    return 0


if __name__ == "__main__":
    sys.exit(main())
