#!/usr/bin/env python3
"""Fail CI when median mobile or desktop Lighthouse scores miss agreed minimums."""
from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path
from statistics import median

THRESHOLDS = {
    "mobile": {"performance": 65, "accessibility": 95, "best-practices": 95, "seo": 95},
    "desktop": {"performance": 80, "accessibility": 95, "best-practices": 95, "seo": 95},
}


def load_report_scores(report_path: Path, categories: tuple[str, ...]) -> dict[str, float]:
    try:
        report = json.loads(report_path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise ValueError(f"cannot read Lighthouse report {report_path}: {exc}") from exc

    report_categories = report.get("categories", {})
    scores: dict[str, float] = {}
    for category in categories:
        raw_score = report_categories.get(category, {}).get("score")
        if not isinstance(raw_score, (int, float)):
            raise ValueError(f"{report_path}: missing score for {category}")
        scores[category] = float(raw_score) * 100
    return scores


def aggregate_scores(report_paths: list[Path], categories: tuple[str, ...]) -> dict[str, int]:
    if not report_paths:
        raise ValueError("no Lighthouse reports were supplied")
    per_report = [load_report_scores(path, categories) for path in report_paths]
    return {
        category: math.floor(median(report[category] for report in per_report) + 0.5)
        for category in categories
    }


def find_reports(reports_dir: Path, device: str) -> list[Path]:
    repeated = sorted(reports_dir.glob(f"{device}-*.json"))
    if repeated:
        return repeated
    legacy = reports_dir / f"{device}.json"
    return [legacy] if legacy.is_file() else []


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--reports", type=Path, default=Path("lighthouse-reports"))
    args = parser.parse_args()
    failures: list[str] = []

    for device, thresholds in THRESHOLDS.items():
        report_paths = find_reports(args.reports, device)
        if not report_paths:
            failures.append(f"{device}: missing Lighthouse report(s) in {args.reports}")
            continue

        categories = tuple(thresholds)
        try:
            scores = aggregate_scores(report_paths, categories)
        except ValueError as exc:
            failures.append(f"{device}: {exc}")
            continue

        print(f"{device}: aggregated {len(report_paths)} Lighthouse run(s)")
        for category, minimum in thresholds.items():
            score = scores[category]
            print(f"{device:7} {category:16} {score:3}/100 (minimum {minimum})")
            if score < minimum:
                failures.append(f"{device}: median {category} score {score} is below minimum {minimum}")

    if failures:
        print("\nLighthouse threshold check failed:", file=sys.stderr)
        for failure in failures:
            print(f"- {failure}", file=sys.stderr)
        return 1

    print("\nAll mobile and desktop median Lighthouse thresholds passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
