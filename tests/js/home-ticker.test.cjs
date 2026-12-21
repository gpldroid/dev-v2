const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");

const read = relative => fs.readFileSync(path.join(__dirname, "../..", relative), "utf8");

test("latest-articles ticker loops with two identical groups using CSS only", () => {
  const ticker = read("layouts/partials/latest-articles-ticker.html");
  const css = read("assets/css/latest-articles-ticker.css");
  const app = read("assets/js/app.js");

  assert.equal((ticker.match(/class="home-news-group"/g) || []).length, 2);
  assert.match(css, /\.global-news-ticker \.home-news-track\s*\{[^}]*animation:homeTicker[^}]*\}/);
  assert.match(css, /@keyframes homeTicker\s*\{to\s*\{transform:translate3d\(-50%,0,0\)\}\}/);
  assert.doesNotMatch(app, /initNewsTicker|home-news-ready|home-ticker-shift/);
});

test("reduced-motion preference keeps the ticker moving at a slower pace", () => {
  const css = read("assets/css/latest-articles-ticker.css");
  const reducedMotion = css.match(/@media\(prefers-reduced-motion:reduce\)\{([^}]*(?:\}[^}]*)?)\}/)?.[0] || "";

  assert.match(reducedMotion, /\.home-news-track\{animation-duration:90s\}/);
  assert.doesNotMatch(reducedMotion, /animation:none|transform:none/);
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
