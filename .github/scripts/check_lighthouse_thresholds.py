#!/usr/bin/env python3
"""Fail CI when mobile or desktop Lighthouse scores miss agreed minimums."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

THRESHOLDS = {
    "mobile": {"performance": 65, "accessibility": 95, "best-practices": 95, "seo": 95},
    "desktop": {"performance": 80, "accessibility": 95, "best-practices": 95, "seo": 95},
}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--reports", type=Path, default=Path("lighthouse-reports"))
    args = parser.parse_args()
    failures: list[str] = []

    for device, thresholds in THRESHOLDS.items():
        report_path = args.reports / f"{device}.json"
        if not report_path.is_file():
            failures.append(f"{device}: missing Lighthouse report ({report_path})")
            continue
        try:
            report = json.loads(report_path.read_text(encoding="utf-8"))
        except (OSError, UnicodeError, json.JSONDecodeError) as exc:
            failures.append(f"{device}: cannot read Lighthouse report ({exc})")
            continue

        categories = report.get("categories", {})
        for category, minimum in thresholds.items():
            raw_score = categories.get(category, {}).get("score")
            if not isinstance(raw_score, (int, float)):
                failures.append(f"{device}: missing score for {category}")
                continue
            score = round(raw_score * 100)
            print(f"{device:7} {category:16} {score:3}/100 (minimum {minimum})")
            if score < minimum:
                failures.append(f"{device}: {category} score {score} is below minimum {minimum}")

    if failures:
        print("\nLighthouse threshold check failed:", file=sys.stderr)
        for failure in failures:
            print(f"- {failure}", file=sys.stderr)
        return 1

    print("\nAll mobile and desktop Lighthouse thresholds passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
