const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");

const read = relative => fs.readFileSync(path.join(__dirname, "../..", relative), "utf8");

test("news ticker uses a measured CSS animation loop and duplicates content", () => {
  const ticker = read("layouts/partials/news-ticker.html");
  const css = read("assets/css/latest-articles-ticker.css");
  const script = read("assets/js/latest-articles-ticker.js");

  assert.equal((ticker.match(/class="home-news-group"/g) || []).length, 2);
  assert.match(ticker, /first 6 \.RegularPagesRecursive\.ByDate\.Reverse/);
  assert.match(ticker, /aria-hidden="true"/);
  assert.match(script, /fillGroup\(primaryGroup/);
  assert.match(script, /fillGroup\(duplicateGroup/);
  assert.match(script, /--ticker-duration/);
  assert.match(script, /ResizeObserver/);
  assert.match(script, /document.addEventListener\('visibilitychange', updateMotion\)/);
  assert.match(css, /@keyframes larache-news-ticker-scroll/);
  assert.match(css, /animation: larache-news-ticker-scroll/);
  assert.match(css, /translate3d\(var\(--ticker-offset, -50%\), 0, 0\)/);
  assert.match(css, /will-change:transform/);
  assert.match(css, /home-news-window[^}]*direction:ltr/);
  assert.match(css, /home-news-item[^}]*direction:rtl/);
  assert.match(css, /overflow:hidden/);
});
test("news ticker pauses on pointer hover and keyboard focus, then resumes", () => {
  const script = read("assets/js/latest-articles-ticker.js");
  const css = read("assets/css/latest-articles-ticker.css");

  assert.doesNotMatch(script, /addEventListener\('pointerenter'/);
  assert.doesNotMatch(script, /addEventListener\('pointerleave'/);
  assert.match(script, /addEventListener\('focusin'/);
  assert.match(script, /addEventListener\('focusout'/);
  assert.match(script, /ticker\.dataset\.tickerPaused/);
  assert.match(css, /:hover \.home-news-track/);
  assert.match(css, /:focus-within \.home-news-track/);
});
test("reduced-motion preference disables ticker animation without overriding normal playback state", () => {
  const css = read("assets/css/latest-articles-ticker.css");
  const script = read("assets/js/latest-articles-ticker.js");
  assert.match(css, /@media\(prefers-reduced-motion:reduce\)/);
  assert.match(css, /animation-play-state:paused!important/);
  assert.match(css, /transform:none!important/);
  assert.match(script, /prefers-reduced-motion: reduce/);
  assert.match(script, /motionQuery\.matches/);
});

test("ticker pauses only when the tab is hidden and avoids offscreen observer deadlocks", () => {
  const script = read("assets/js/latest-articles-ticker.js");
  assert.match(script, /ticker\.dataset\.tickerInitialized === 'true'/);
  assert.match(script, /document\.hidden/);
  assert.match(script, /visibilitychange/);
  assert.match(script, /ticker\.dataset\.tickerPaused/);
  assert.doesNotMatch(script, /IntersectionObserver/);
  assert.doesNotMatch(script, /!visible/);
});
test("ticker renders only when Hugo has published blog articles", () => {
  const ticker = read("layouts/partials/news-ticker.html");
  assert.ok(ticker.includes('site.GetPage "/blog"'));
  assert.ok(ticker.includes(".RegularPagesRecursive.ByDate.Reverse"));
  assert.ok(ticker.includes("with $latest"));
  assert.ok(ticker.includes('href="{{ .RelPermalink }}"'));
  assert.ok(ticker.includes('aria-hidden="true"'));
});

test("homepage and inner pages include the shared ticker in the correct layout positions", () => {
  const home = read("layouts/home.html");
  const base = read("layouts/_default/baseof.html");
  const scripts = read("layouts/partials/scripts.html");

  assert.match(home, /home-intro[\s\S]*?partial "news-ticker\.html"/);
  assert.match(base, /if not \.IsHome }}\{\{ partial "news-ticker\.html"/);
  assert.ok(scripts.includes("assets/js/latest-articles-ticker.js?v=20261223-4"));
  assert.ok(read("layouts/partials/head.html").includes("latest-articles-ticker.css?v=20261223-4"));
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
  assert.match(home, /first 1 \$category\.Page\.Pages\.ByDate\.Reverse/);
  assert.match(home, /partial "article-card\.html" \./);
  assert.doesNotMatch(home, /home-mosaic-item|home-mosaic-category/);
  assert.match(css, /\.home-category-grid\.home-featured-grid\.homepage-article-grid\s*\{[^}]*grid-template-columns:repeat\(3,minmax\(0,1fr\)\)/);
  assert.match(css, /@media\(max-width:560px\)/);
});

test("ticker animation duration follows the measured duplicated group width", () => {
  const script = read("assets/js/latest-articles-ticker.js");
  const css = read("assets/css/latest-articles-ticker.css");
  assert.match(script, /Math\.max\(22, groupWidth \/ 38\)/);\n  assert.match(script, /--ticker-offset/);\n  assert.match(script, /Math\.abs\(groupWidth - duplicateWidth\) > 1/);
  assert.match(script, /fillGroup\(primaryGroup/);
  assert.match(script, /fillGroup\(duplicateGroup/);
  assert.match(css, /animation: larache-news-ticker-scroll/);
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
