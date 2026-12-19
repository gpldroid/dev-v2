from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / ".github" / "scripts"))
from check_lighthouse_thresholds import aggregate_scores, find_reports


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


if __name__ == "__main__":
    unittest.main()
