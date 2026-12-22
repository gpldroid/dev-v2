const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");

const read = relative => fs.readFileSync(path.join(__dirname, "../..", relative), "utf8");

test("latest-articles ticker loops using two groups and measured animation distance", () => {
  const ticker = read("layouts/partials/latest-articles-ticker.html");
  const css = read("assets/css/latest-articles-ticker.css");
  const app = read("assets/js/app.js");

  assert.equal((ticker.match(/class="home-news-group"/g) || []).length, 2);
  assert.match(css, /\.global-news-ticker \.home-news-track\s*\{[^}]*animation:homeTicker[^}]*\}/);
        assert.ok(css.includes("calc(-1 * var(--ticker-distance,50%))"));
  assert.doesNotMatch(app, /initNewsTicker|home-news-ready|home-ticker-shift/);
});

test("reduced-motion preference disables ticker animation", () => {
  const css = read("assets/css/latest-articles-ticker.css");
  const reducedMotion = css.match(/@media\(prefers-reduced-motion:reduce\)\{([^}]*(?:\}[^}]*)?)\}/)?.[0] || "";

    assert.match(reducedMotion, /animation:none/);
  assert.match(reducedMotion, /transform:none/);
});

test("ticker never pauses when a link receives keyboard or touch focus", () => {
  const css = read("assets/css/latest-articles-ticker.css");
  assert.doesNotMatch(css, /\.global-news-ticker:focus-within\s+\.home-news-track\s*\{[^}]*animation-play-state\s*:\s*paused/);
  assert.match(css, /\.home-news-track\s*\{[^}]*animation-play-state\s*:\s*running/);
});

test("homepage article discovery reuses the standard article card and chronological Hugo order", () => {
  const home = read("layouts/home.html");
  assert.match(home, /\$featuredArticles := \.RegularPagesRecursive\.ByDate/);
  assert.match(home, /if lt \$index 8/);
  assert.match(home, /partial "article-card\.html" \$article/);
  assert.match(home, /class="discovery-load-more"/);
  assert.match(home, /اكتشف محتوى الموقع/);
  assert.match(home, /أقسام الموقع/);
  assert.doesNotMatch(home, /home-featured-card|home-featured-cover/);
});


test("homepage sidebar search uses global index and article picks cover each category", () => {
  const home = read("layouts/home.html");
  const app = read("assets/js/app.js");
  const css = read("assets/css/home.css");
    assert.ok(home.includes("home-sidebar-search-form"));
  assert.match(home, /name="q"/);
  assert.match(home, /home-side-popular/);
  assert.match(home, /first 1 \.Pages\.ByDate\.Reverse/);
  assert.match(app, /fetch\('\/search-index\.json'/);
  assert.match(css, /home-sidebar-search-form button[^}]*linear-gradient/);
});


test("gold homepage search indexes all site pages and taxonomy terms", () => {
  const home = read("layouts/home.html");
  const app = read("assets/js/app.js");
  const config = read("hugo.toml");
  const index = read("layouts/index.searchindex.json");
    assert.match(home, /home-sidebar-search-form.*action/);
  assert.match(home, /home-global-search-results/);
      assert.ok(app.includes("search-index.json"));
  assert.match(app, /home-global-search-results/);
    assert.match(config, /SearchIndex/);
    assert.doesNotMatch(config, /keyword\s*=\s*"keywords"/);
    assert.match(config, /disableKinds\s*=\s*\["taxonomy",\s*"term"\]/);
    assert.ok(index.includes("site.RegularPages"));
    assert.ok(index.includes("site.Taxonomies"));
    assert.ok(index.includes(".Params.tags"));
    assert.ok(index.includes(".Params.keywords"));
});
