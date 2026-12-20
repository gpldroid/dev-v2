#!/usr/bin/env python3
"""Fail CI when median Lighthouse scores miss agreed minimums and report key diagnostics."""
from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path
from statistics import median
from typing import Any

THRESHOLDS = {
    "mobile": {"performance": 65, "accessibility": 95, "best-practices": 95, "seo": 95},
    "desktop": {"performance": 80, "accessibility": 95, "best-practices": 95, "seo": 95},
}
METRICS = (
    ("first-contentful-paint", "FCP"),
    ("largest-contentful-paint", "LCP"),
    ("total-blocking-time", "TBT"),
    ("cumulative-layout-shift", "CLS"),
    ("speed-index", "Speed Index"),
)


def load_report(report_path: Path) -> dict[str, Any]:
    try:
        report = json.loads(report_path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise ValueError(f"cannot read Lighthouse report {report_path}: {exc}") from exc
    if not isinstance(report, dict):
        raise ValueError(f"{report_path}: report root must be a JSON object")
    return report


def load_report_scores(report_path: Path, categories: tuple[str, ...]) -> dict[str, float]:
    report = load_report(report_path)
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


def print_performance_diagnostics(report_paths: list[Path], device: str) -> None:
    for report_path in report_paths:
        report = load_report(report_path)
        audits = report.get("audits", {})
        print(f"{device} diagnostics ({report_path.name}):")

        for audit_id, label in METRICS:
            audit = audits.get(audit_id, {})
            display = audit.get("displayValue")
            numeric = audit.get("numericValue")
            if display is not None:
                print(f"  {label}: {display}")
            elif isinstance(numeric, (int, float)):
                print(f"  {label}: {numeric:g}")

        lcp_element = audits.get("largest-contentful-paint-element", {}).get("details", {}).get("items", [])
        if lcp_element and isinstance(lcp_element[0], dict):
            node = lcp_element[0].get("node", {})
            node_label = node.get("nodeLabel") or node.get("snippet")
            if node_label:
                print(f"  LCP element: {str(node_label)[:240]}")

        opportunities: list[tuple[float, float, str]] = []
        for audit in audits.values():
            if not isinstance(audit, dict) or audit.get("score") is None:
                continue
            details = audit.get("details", {})
            if not isinstance(details, dict):
                continue
            savings_ms = details.get("overallSavingsMs", 0)
            savings_bytes = details.get("overallSavingsBytes", 0)
            if not isinstance(savings_ms, (int, float)) or not isinstance(savings_bytes, (int, float)):
                continue
            if savings_ms > 0 or savings_bytes > 0:
                opportunities.append((float(savings_ms), float(savings_bytes), str(audit.get("title", "Untitled audit"))))

        opportunities.sort(key=lambda item: (item[0], item[1]), reverse=True)
        for savings_ms, savings_bytes, title in opportunities[:5]:
            savings = []
            if savings_ms:
                savings.append(f"{savings_ms:.0f} ms")
            if savings_bytes:
                savings.append(f"{savings_bytes / 1024:.1f} KiB")
            print(f"  Opportunity: {title} ({', '.join(savings)})")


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
            print_performance_diagnostics(report_paths, device)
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
