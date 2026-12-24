const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");

const read = relative => fs.readFileSync(path.join(__dirname, "../..", relative), "utf8");

test("homepage ticker is a dedicated Hugo component with measured seamless motion", () => {
  const home = read("layouts/home.html");
  const head = read("layouts/partials/head.html");
  const scripts = read("layouts/partials/scripts.html");
  const partial = read("layouts/partials/news-stream.html");
  const css = read("assets/css/news-stream.css");
  const js = read("assets/js/news-stream.js");
  assert.match(home, /partial "news-stream\.html"/);
  assert.match(head, /news-stream\.css/);
  assert.match(scripts, /news-stream\.js/);
  assert.match(partial, /\.RegularPagesRecursive/);
  assert.match(partial, /range first 12 \$articles/);
  assert.match(css, /@keyframes newsStreamTravel/);
  assert.match(css, /prefers-reduced-motion:reduce/);
  assert.match(js, /getBoundingClientRect\(\)\.width/);
  assert.match(js, /--news-stream-distance/);
  assert.match(js, /ResizeObserver/);
  assert.match(js, /prefers-reduced-motion: reduce/);
});
test("homepage article discovery reuses the standard article card and chronological Hugo order", () => {
  const home = read("layouts/home.html");
  assert.match(home, /\$featuredArticles := \.RegularPagesRecursive\.ByDate/);
  assert.match(home, /if lt \$index 8/);
  assert.match(home, /partial "article-card\.html" \$article/);
  assert.match(home, /class="discovery-load-more"/);
  assert.match(home, /id="home-featured-title">أحدث المقالات/);
  assert.match(home, /id="home-category-grid-title">مختارات متنوعة/);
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
  assert.match(home, /range first 4 \.RegularPagesRecursive\.ByDate\s*}}/);
  assert.ok(app.includes("fetch\('/search-index.json'"));
  assert.match(home, /home-side-social[\s\S]*?partial "social-links\.html"/);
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
  assert.ok(index.includes("site.RegularPages"));
  assert.ok(index.includes("site.Taxonomies"));
  assert.ok(index.includes(".Params.tags"));
  assert.ok(index.includes(".Params.keywords"));
});

test("homepage popular sidebar is oldest-first and category picks reuse standard responsive article cards", () => {
  const home = read("layouts/home.html");
  const css = read("assets/css/home.css");
  assert.match(home, /range first 4 \.RegularPagesRecursive\.ByDate\s*}}/);
  assert.match(home, /home-category-grid home-featured-grid homepage-article-grid/);
  assert.match(home, /\$blogCategoryPages := where \$category\.Page\.Pages "Section" "blog"/);
  assert.match(home, /first 1 \$blogCategoryPages\.ByDate\.Reverse/);
  assert.match(home, /partial "article-card\.html" \./);
  assert.doesNotMatch(home, /home-mosaic-item|home-mosaic-category/);
  assert.match(css, /\.home-category-grid\.home-featured-grid\.homepage-article-grid\s*\{[^}]*grid-template-columns:repeat\(3,minmax\(0,1fr\)\)/);
  assert.match(css, /@media\(max-width:560px\)/);
});

test("homepage load more reveals the next batch and scrolls it into view accessibly", () => {
  const app = read("assets/js/app.js");
  const home = read("layouts/home.html");
  const css = read("assets/css/home.css");
  assert.match(home, /class="discovery-load-more"/);
  assert.match(app, /scrollIntoView/);
  assert.match(app, /prefers-reduced-motion: reduce/);
  assert.match(css, /scroll-margin-top/);
});

test("gold filled buttons use white text in homepage and global styles", () => {
  const homeCss = read("assets/css/home.css");
  const globalCss = read("assets/css/style.css");
  assert.match(homeCss, /\.home-featured-actions \.discovery-load-more[\s\S]*?color:#fff!important/);
  assert.match(globalCss, /\.btn-primary,[\s\S]*?color:#fff!important/);
  assert.match(globalCss, /\.load-more-btn/);
});

test("homepage category picks render in a stable responsive CSS grid", () => {
  const home = read("layouts/home.html");
  const css = read("assets/css/home.css");
  assert.match(home, /home-category-grid home-featured-grid homepage-article-grid/);
  assert.match(css, /home-category-grid-section[\s\S]*?display:grid!important/);
  assert.match(css, /grid-template-columns:repeat\(3,minmax\(0,1fr\)\)!important/);
  assert.match(css, /@media\(max-width:980px\)[\s\S]*?grid-template-columns:repeat\(2,minmax\(0,1fr\)\)!important/);
  assert.match(css, /@media\(max-width:560px\)[\s\S]*?grid-template-columns:1fr!important/);
});

test("homepage sidebar and footer reuse the same accessible social links", () => {
  const home = read("layouts/home.html");
  const footer = read("layouts/partials/footer.html");
  const social = read("layouts/partials/social-links.html");
  assert.match(home, /home-side-social[\s\S]*?partial "social-links\.html"/);
  assert.match(footer, /partial "social-links\.html"/);
  for (const platform of ["social-whatsapp", "social-facebook", "social-github", "social-email"]) {
    assert.ok(social.includes(platform), "missing social platform " + platform);
  }
});

test("mobile tab bar links to the Books section instead of Guides", () => {
  const footer = read("layouts/partials/footer.html");
  assert.match(footer, /href=.*books.*data-page="books\/index\.html".*الكتب/);
  assert.doesNotMatch(footer, /data-page="guides\.html"/);
});
