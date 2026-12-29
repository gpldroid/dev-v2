from __future__ import annotations

from pathlib import Path
import tempfile
import unittest
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / ".github" / "scripts"))
from subset_homepage_css import BUNDLE_HREF, build_homepage_bundle, collect_homepage_classes


class HomepageCssBundleTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.public = self.root / "public"
        self.css = self.public / "assets" / "css"
        self.js = self.public / "assets" / "js"
        self.css.mkdir(parents=True)
        self.js.mkdir(parents=True)

        self.homepage = self.public / "index.html"
        self.homepage.write_text(
            """<!doctype html>
<html><head>
<link rel="stylesheet" href="/assets/css/home.css">
<link rel="stylesheet" href="/assets/css/news-tickers.css">
<link rel="stylesheet" href="/assets/css/style.css">
<link rel="stylesheet" href="/assets/css/custom-theme.css">
</head><body class="home-page">
<section class="hero home-hero"><h1>Welcome</h1></section>
<div class="ticker"></div>
<script src="/assets/js/app.js" defer></script>
<script>document.body.classList.add('runtime-ready');</script>
</body></html>""",
            encoding="utf-8",
        )
        (self.js / "app.js").write_text(
            "document.body.classList.toggle('runtime-open');",
            encoding="utf-8",
        )

        styles = {
            "style.css": ".site-base{display:block}.unused-global{display:none}",
            "custom-theme.css": ".home-hero{color:white}.unused-theme{color:red}",
            "home.css": ".hero{padding:2rem}.unused-home{margin:0}",
            "news-tickers.css": ".ticker{overflow:hidden}.unused-ticker{display:none}",
        }
        for name, content in styles.items():
            (self.css / name).write_text(content, encoding="utf-8")

    def tearDown(self) -> None:
        self.temp.cleanup()

    def test_collects_html_inline_and_external_script_classes(self) -> None:
        classes = collect_homepage_classes(self.homepage, self.public)
        self.assertTrue({"home-page", "hero", "home-hero", "ticker", "runtime-ready", "runtime-open"} <= classes)

    def test_builds_page_specific_bundle_and_rewrites_stylesheets(self) -> None:
        source_bytes, bundle_bytes, removed = build_homepage_bundle(
            public_dir=self.public,
            css_root=self.css,
            homepage=self.homepage,
            minimum_bundle_bytes=1,
        )
        self.assertGreater(source_bytes, bundle_bytes)
        self.assertGreater(removed, 0)

        bundle = (self.css / "homepage.css").read_text(encoding="utf-8")
        self.assertIn(".home-hero", bundle)
        self.assertIn(".ticker", bundle)
        self.assertNotIn(".unused-global", bundle)
        self.assertNotIn(".unused-home", bundle)

        html = self.homepage.read_text(encoding="utf-8")
        self.assertEqual(html.count(BUNDLE_HREF), 1)
        for name in ("home.css", "news-tickers.css", "style.css", "custom-theme.css"):
            self.assertNotIn(f"/assets/css/{name}", html)


if __name__ == "__main__":
    unittest.main()
