#!/usr/bin/env python3
"""Validate JSON-LD scripts in the generated Hugo site."""
from __future__ import annotations

import json
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PUBLIC = ROOT / "public"


class JSONLDParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=False)
        self.current_script: list[str] | None = None
        self.scripts: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag.lower() != "script":
            return
        attributes = {key.lower(): value or "" for key, value in attrs}
        if attributes.get("type", "").strip().lower() == "application/ld+json":
            self.current_script = []

    def handle_data(self, data: str) -> None:
        if self.current_script is not None:
            self.current_script.append(data)

    def handle_endtag(self, tag: str) -> None:
        if tag.lower() == "script" and self.current_script is not None:
            self.scripts.append("".join(self.current_script).strip())
            self.current_script = None


def main() -> int:
    if not PUBLIC.is_dir():
        print(f"ERROR: generated Hugo output directory is missing: {PUBLIC}")
        return 1

    errors: list[str] = []
    checked_files = 0
    checked_scripts = 0

    for html_file in sorted(PUBLIC.rglob("*.html")):
        try:
            source = html_file.read_text(encoding="utf-8")
            parser = JSONLDParser()
            parser.feed(source)
            parser.close()
        except (OSError, UnicodeError, ValueError) as exc:
            errors.append(f"{html_file.relative_to(PUBLIC)}: unable to parse HTML ({exc})")
            continue

        if not parser.scripts:
            continue

        checked_files += 1
        for index, payload in enumerate(parser.scripts, start=1):
            checked_scripts += 1
            relative = html_file.relative_to(PUBLIC).as_posix()
            if not payload:
                errors.append(f"{relative}: JSON-LD script #{index} is empty")
                continue

            try:
                data = json.loads(payload)
            except json.JSONDecodeError as exc:
                errors.append(
                    f"{relative}: JSON-LD script #{index} is invalid JSON "
                    f"(line {exc.lineno}, column {exc.colno}: {exc.msg})"
                )
                continue

            objects = data if isinstance(data, list) else [data]
            if not objects or any(not isinstance(item, dict) for item in objects):
                errors.append(
                    f"{relative}: JSON-LD script #{index} must contain a JSON object "
                    "or an array of JSON objects, not a top-level scalar/string"
                )

    if errors:
        print(f"JSON-LD validation failed with {len(errors)} error(s):")
        for error in errors:
            print(f"ERROR: {error}")
        return 1

    print(
        f"JSON-LD validation passed: {checked_scripts} script(s) "
        f"across {checked_files} HTML file(s)."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
