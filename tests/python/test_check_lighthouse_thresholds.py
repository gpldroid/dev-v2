from __future__ import annotations

import json
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / ".github" / "scripts"))
from check_lighthouse_thresholds import aggregate_scores, find_reports, print_performance_diagnostics


class LighthouseThresholdTests(unittest.TestCase):
    def write_report(self, directory: Path, name: str, scores: dict[str, float]) -> Path:
        path = directory / name
        path.write_text(
            json.dumps({"categories": {key: {"score": value} for key, value in scores.items()}}),
            encoding="utf-8",
        )
        return path

    def test_uses_median_for_three_mobile_runs(self) -> None:
        categories = ("performance", "accessibility", "best-practices", "seo")
        with tempfile.TemporaryDirectory() as temporary:
            directory = Path(temporary)
            reports = [
                self.write_report(directory, "mobile-1.json", {"performance": 0.64, "accessibility": 1, "best-practices": 1, "seo": 1}),
                self.write_report(directory, "mobile-2.json", {"performance": 0.76, "accessibility": 1, "best-practices": 1, "seo": 1}),
                self.write_report(directory, "mobile-3.json", {"performance": 0.80, "accessibility": 1, "best-practices": 1, "seo": 1}),
            ]
            self.assertEqual(aggregate_scores(reports, categories)["performance"], 76)
            self.assertEqual(aggregate_scores(reports, categories)["seo"], 100)

    def test_single_desktop_report_preserves_its_score(self) -> None:
        categories = ("performance", "accessibility", "best-practices", "seo")
        with tempfile.TemporaryDirectory() as temporary:
            directory = Path(temporary)
            report = self.write_report(directory, "desktop.json", {"performance": 0.98, "accessibility": 1, "best-practices": 1, "seo": 1})
            self.assertEqual(aggregate_scores([report], categories)["performance"], 98)
            self.assertEqual(find_reports(directory, "desktop"), [report])

    def test_missing_category_score_is_rejected(self) -> None:
        categories = ("performance", "accessibility", "best-practices", "seo")
        with tempfile.TemporaryDirectory() as temporary:
            directory = Path(temporary)
            report = self.write_report(directory, "mobile-1.json", {"performance": 0.8, "accessibility": 1, "best-practices": 1})
            with self.assertRaisesRegex(ValueError, "missing score for seo"):
                aggregate_scores([report], categories)

    def test_prints_core_metrics_and_top_opportunities(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            directory = Path(temporary)
            report = directory / "mobile-1.json"
            report.write_text(
                json.dumps({
                    "audits": {
                        "largest-contentful-paint": {"displayValue": "3.8 s"},
                        "first-contentful-paint": {"displayValue": "1.5 s"},
                        "total-blocking-time": {"displayValue": "120 ms"},
                        "cumulative-layout-shift": {"displayValue": "0"},
                        "speed-index": {"displayValue": "2.1 s"},
                        "largest-contentful-paint-element": {
                            "details": {"items": [{"node": {"nodeLabel": "main > h1"}}]}
                        },
                        "unused-css-rules": {
                            "score": 0.2,
                            "title": "Reduce unused CSS",
                            "details": {"overallSavingsMs": 240, "overallSavingsBytes": 12000},
                        },
                    }
                }),
                encoding="utf-8",
            )
            output = StringIO()
            with redirect_stdout(output):
                print_performance_diagnostics([report], "mobile")
            rendered = output.getvalue()
            self.assertIn("LCP: 3.8 s", rendered)
            self.assertIn("LCP element: main > h1", rendered)
            self.assertIn("Reduce unused CSS", rendered)
            self.assertIn("240 ms", rendered)


if __name__ == "__main__":
    unittest.main()
