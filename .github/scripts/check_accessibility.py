#!/usr/bin/env python3
"""Run practical, dependency-free accessibility checks against Hugo output."""
from __future__ import annotations

import re
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PUBLIC = ROOT / "public"


class AccessibilityParser(HTMLParser):
    def __init__(self, relative: str) -> None:
        super().__init__(convert_charrefs=True)
        self.relative = relative
        self.errors: list[str] = []
        self.html_seen = False
        self.language = ""
        self.direction = ""
        self.is_redirect = False
        self.redirect_target = ""
        self.main_count = 0
        self.h1_count = 0
        self.labels: set[str] = set()
        self.label_depth = 0
        self.controls: list[tuple[str, str, bool]] = []
        self.buttons: list[tuple[str, str, str]] = []
        self.links: list[tuple[str, str, str]] = []
        self.images: list[tuple[str, bool]] = []
        self._active_button: dict[str, str] | None = None
        self._active_link: dict[str, str | bool] | None = None

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        data = {key: value or "" for key, value in attrs}
        if tag == "html":
            self.html_seen = True
            self.language = data.get("lang", "").strip()
            self.direction = data.get("dir", "").strip()
        elif tag == "meta" and data.get("http-equiv", "").lower() == "refresh":
            self.is_redirect = True
            match = re.search(r'(?:^|;)\s*url\s*=\s*["\']?([^;"\']+)', data.get("content", ""), re.IGNORECASE)
            if match:
                self.redirect_target = match.group(1).strip()
        elif tag == "main":
            self.main_count += 1
        elif tag == "h1":
            self.h1_count += 1
        elif tag == "label":
            self.label_depth += 1
            if data.get("for"):
                self.labels.add(data["for"])
        elif tag in {"input", "select", "textarea"}:
            if data.get("type", "").lower() != "hidden":
                labelled = bool(data.get("aria-label", "").strip() or data.get("aria-labelledby", "").strip()) or self.label_depth > 0
                self.controls.append((tag, data.get("id", ""), labelled))
        elif tag == "img":
            self.images.append((data.get("alt", ""), "alt" in data))
            if self._active_link is not None and not self._active_link["name"]:
                self._active_link["name"] = data.get("alt", "").strip()
        elif tag == "svg" and self._active_link is not None and not self._active_link["name"]:
            self._active_link["name"] = data.get("aria-label", "").strip()
        elif tag == "button":
            self._active_button = {"name": data.get("aria-label", "").strip() or data.get("title", "").strip(), "id": data.get("id", "")}
        elif tag == "a" and data.get("href"):
            # Decorative image links are intentionally removed from keyboard and
            # accessibility navigation. They must not be reported as unnamed
            # interactive links; the adjacent visible title link is the control.
            decorative = data.get("aria-hidden", "").lower() == "true" or data.get("tabindex") == "-1"
            self._active_link = {
                "name": data.get("aria-label", "").strip() or data.get("title", "").strip(),
                "href": data["href"],
                "decorative": decorative,
            }

    def handle_data(self, data: str) -> None:
        if self._active_button is not None and not self._active_button["name"]:
            self._active_button["name"] += data.strip()
        if self._active_link is not None and not self._active_link["name"]:
            self._active_link["name"] += data.strip()

    def handle_endtag(self, tag: str) -> None:
        if tag == "label" and self.label_depth:
            self.label_depth -= 1
        elif tag == "button" and self._active_button is not None:
            self.buttons.append((self._active_button["name"], self._active_button["id"], self.relative))
            self._active_button = None
        elif tag == "a" and self._active_link is not None:
            if not self._active_link["decorative"]:
                self.links.append((str(self._active_link["name"]), str(self._active_link["href"]), self.relative))
            self._active_link = None

    def finish(self) -> list[str]:
        if not self.html_seen or not self.language:
            self.errors.append(f"{self.relative}: document language is missing")
        if self.is_redirect:
            if not self.redirect_target:
                self.errors.append(f"{self.relative}: refresh redirect has no target")
            elif not (self.redirect_target.startswith("/") or self.redirect_target.startswith("https://larache.xyz/")):
                self.errors.append(f"{self.relative}: refresh redirect target is outside the site")
            return self.errors
        if self.direction != "rtl":
            self.errors.append(f"{self.relative}: expected RTL document direction")
        if self.main_count != 1:
            self.errors.append(f"{self.relative}: expected exactly one main landmark, found {self.main_count}")
        if self.h1_count < 1:
            self.errors.append(f"{self.relative}: page has no primary heading")
        for alt, present in self.images:
            if not present:
                self.errors.append(f"{self.relative}: image is missing its alt attribute")
        for tag, element_id, labelled in self.controls:
            if not (labelled or (element_id and element_id in self.labels)):
                self.errors.append(f"{self.relative}: {tag}#{element_id or '(no id)'} has no programmatic label")
        for name, element_id, relative in self.buttons:
            if not name:
                self.errors.append(f"{relative}: button#{element_id or '(no id)'} has no accessible name")
        for name, href, relative in self.links:
            if not name and href not in {"#", ""}:
                self.errors.append(f"{relative}: link to {href} has no accessible name")
        return self.errors


def main() -> int:
    if not PUBLIC.is_dir():
        print(f"ERROR: Hugo output directory not found: {PUBLIC}", file=sys.stderr)
        return 1
    files = sorted(PUBLIC.rglob("*.html"))
    errors: list[str] = []
    checked = 0
    for file_path in files:
        relative = file_path.relative_to(PUBLIC).as_posix()
        if relative.startswith("admin/"):
            continue
        parser = AccessibilityParser(relative)
        try:
            parser.feed(file_path.read_text(encoding="utf-8"))
            parser.close()
            errors.extend(parser.finish())
            checked += 1
        except (OSError, UnicodeError) as exc:
            errors.append(f"{relative}: cannot parse HTML ({exc})")
    if errors:
        print(f"Accessibility check failed: {len(errors)} issue(s) across {checked} pages.")
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    print(f"Accessibility structural checks passed for {checked} generated HTML pages.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
