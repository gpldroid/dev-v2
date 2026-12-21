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

test("reduced-motion preference slows the ticker without freezing it", () => {
  const css = read("assets/css/home.css");
  const reducedMotion = css.match(/@media\(prefers-reduced-motion:reduce\)\{([^}]*(?:\}[^}]*)?)\}/)?.[0] || "";

  assert.match(reducedMotion, /\.home-news-track\{animation-duration:90s!important\}/);
  assert.doesNotMatch(reducedMotion, /animation:\s*none|transform:\s*none/);
});
