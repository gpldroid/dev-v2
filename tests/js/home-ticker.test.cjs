const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");

const read = relative => fs.readFileSync(path.join(__dirname, "../..", relative), "utf8");

test("news tickers appear on articles, books, homepage, tools, and services", () => {
  const list = read("layouts/_default/list.html");
  const single = read("layouts/_default/single.html");
  const books = read("layouts/books/list.html");
  const home = read("layouts/home.html");
  const partial = read("layouts/partials/news-tickers.html");
  assert.match(list, /eq \.Section "blog"[\s\S]*?news-tickers\.html/);
  assert.match(single, /eq \.Section "services"[\s\S]*?news-tickers\.html/);
  assert.match(books, /news-tickers\.html/);
  assert.match(home, /home-featured-section[\s\S]*?news-tickers\.html/);
  assert.match(partial, /\.IsHome/);
  assert.match(partial, /eq \$section "tools"/);
  assert.match(partial, /eq \$section "services"/);
  assert.match(read("data/news-tickers.yaml"), /services:[\s\S]*?section: "services"/);
  assert.match(read("layouts/tools/list.html"), /partial "news-tickers\.html"/);
  assert.match(read("layouts/partials/head.html"), /news-tickers\.css/);
});

test("book search submits without navigation and filters as the user types", () => {
  const template = read("layouts/books/list.html");
  const script = read("assets/js/books.js");
  const css = read("assets/css/books.css");
  assert.match(template, /id="booksSearchForm"/);
  assert.match(template, /class="books-search-button"/);
  assert.match(script, /addEventListener\("input", filterBooks\)/);
  assert.match(script, /form\?\.addEventListener\("submit"/);
  assert.match(css, /\.books-search-control/);
});

test("homepage sidebar search uses one accessible input label and an icon-only action", () => {
  const home = read("layouts/home.html");
  const sidebar = read("layouts/partials/home-sidebar.html");
  assert.match(home, /partial "home-sidebar\.html"/);
  assert.match(sidebar, /aria-label="البحث في الموقع"/);
  assert.match(sidebar, /aria-label="اكتب كلمة البحث"/);
  assert.doesNotMatch(sidebar, /<h2 id="home-side-search-title">بحث<\/h2>/);
  assert.doesNotMatch(sidebar, /visually-hidden[^>]*>إبحث/);
});

test("book pages expose their cover as visible artwork and share metadata", () => {
  const single = read("layouts/books/single.html");
  const seo = read("layouts/partials/seo.html");
  const header = read("layouts/partials/header.html");
  assert.match(single, /\.Params\.cover\s*\|\s*default\s*\.Params\.image/);
  assert.match(seo, /"@type" "Book"/);
  assert.match(seo, /"image" \$bookImage/);
  assert.match(seo, /"@type" "Organization"/);
  assert.match(seo, /"logo" \(dict "@type" "ImageObject"/);
  assert.match(seo, /summary_large_image/);
  assert.doesNotMatch(header, /brand-name|<span>\{\{ site\.Title \}\}<\/span>/);
});

test("homepage article discovery reuses the standard article card and chronological Hugo order", () => {
  const home = read("layouts/home.html");
  assert.match(home, /\$featuredArticles := slice/);
  assert.match(home, /if eq \.Type "blog"/);
  assert.match(home, /sort \$featuredArticles "Date" "desc"/);
  assert.match(home, /if lt \$index 8/);
  assert.match(home, /partial "article-card\.html" \$article/);
  assert.match(home, /class="discovery-load-more"/);
  assert.doesNotMatch(home, /أحدث المقالات|اقرأ أحدث الشروحات والأدلة العملية/);
  assert.doesNotMatch(home, /home-category-grid-section|اكتشف حسب المجال|مختارات متنوعة/);
  assert.match(read("layouts/partials/home-sidebar.html"), /أقسام الموقع/);
  assert.doesNotMatch(home, /home-featured-card|home-featured-cover/);
});

test("homepage sidebar search uses global index and article picks cover each category", () => {
  const home = read("layouts/home.html");
  const sidebar = read("layouts/partials/home-sidebar.html");
  const app = read("assets/js/app.js");
  const css = read("assets/css/home.css");
  assert.match(home, /partial "home-sidebar\.html"/);
  assert.ok(sidebar.includes("home-sidebar-search-form"));
  assert.match(sidebar, /name="q"/);
  assert.match(sidebar, /home-side-popular/);
  assert.match(sidebar, /range site\.RegularPages/);
  assert.match(sidebar, /\$latestSidebarArticles := last 1 \$sidebarBlogArticles/);
  assert.match(sidebar, /\$aiSidebarArticles = last 1 \$aiSidebarArticles/);
  assert.match(sidebar, /\$seoSidebarArticles = last 1 \$seoSidebarArticles/);
  assert.match(sidebar, /\$webSidebarArticles = last 1 \$webSidebarArticles/);
  assert.match(sidebar, /Set \.RelPermalink true/);
  assert.match(sidebar, /Get \.RelPermalink/);
  for (const heading of ["أحدث المقالات", "مقالات مميزة", "الأكثر مشاهدة", "تطوير المواقع"]) {
    assert.ok(sidebar.includes(heading), "missing sidebar section " + heading);
  }
  assert.ok(app.includes("fetch\('/search-index.json'"));
  assert.match(sidebar, /home-side-social[\s\S]*?partial "social-links\.html"/);
  assert.match(css, /home-sidebar-search-form button[^}]*linear-gradient/);
});

test("gold homepage search indexes all site pages and taxonomy terms", () => {
  const home = read("layouts/home.html");
  const sidebar = read("layouts/partials/home-sidebar.html");
  const app = read("assets/js/app.js");
  const config = read("hugo.toml");
  const index = read("layouts/index.searchindex.json");
  assert.match(home, /partial "home-sidebar\.html"/);
  assert.match(sidebar, /home-sidebar-search-form.*action/);
  assert.match(sidebar, /home-global-search-results/);
  assert.ok(app.includes("search-index.json"));
  assert.match(app, /home-global-search-results/);
  assert.match(config, /SearchIndex/);
  assert.doesNotMatch(config, /keyword\s*=\s*"keywords"/);
  assert.ok(index.includes("site.RegularPages"));
  assert.ok(index.includes("site.Data.article_taxonomy"));
  assert.ok(index.includes(".keywords"));
  assert.doesNotMatch(index, /site\.Taxonomies|Params\.tags|Params\.categories/);
});

test("homepage sidebar retains the eight-parent taxonomy without the removed category discovery section", () => {
  const home = read("layouts/home.html");
  const sidebar = read("layouts/partials/home-sidebar.html");
  const css = read("assets/css/home.css");
  const taxonomy = read("data/taxonomy.yml");
  assert.match(home, /partial "home-sidebar\.html"/);
  assert.match(sidebar, /\$latestSidebarArticles := last 1 \$sidebarBlogArticles/);
  assert.match(sidebar, /\$aiSidebarArticles = last 1 \$aiSidebarArticles/);
  assert.match(sidebar, /\$seoSidebarArticles = last 1 \$seoSidebarArticles/);
  assert.match(sidebar, /\$webSidebarArticles = last 1 \$webSidebarArticles/);
  assert.match(sidebar, /Set \.RelPermalink true/);
  assert.match(sidebar, /Get \.RelPermalink/);
  for (const heading of ["أحدث المقالات", "مقالات مميزة", "الأكثر مشاهدة", "تطوير المواقع"]) {
    assert.ok(sidebar.includes(heading), "missing sidebar section " + heading);
  }
  assert.doesNotMatch(sidebar, /home-category-grid-section|home-category-grid home-featured-grid/);
  assert.match(sidebar, /range site\.Data\.taxonomy\.parents/);
  assert.doesNotMatch(sidebar, /range \$parent\.children/);
  assert.doesNotMatch(sidebar, /class="topics-child"/);
  assert.match(home, /class="discovery-card is-hidden"/);
  assert.doesNotMatch(home, /<span>بحث<\/span>/);
  assert.doesNotMatch(home, /الإنتاجية/);
  assert.equal((taxonomy.match(/^  - name:/gm) || []).length, 8);
  const header = read("layouts/partials/header.html");
  assert.match(header, /range site\.Data\.taxonomy\.parents/);
  assert.match(home, /partial "article-card\.html" \$article/);
  assert.doesNotMatch(home, /home-mosaic-item|home-mosaic-category/);
  assert.match(css, /@media\(max-width:560px\)/);
});

test("homepage sidebar exposes the eight parent categories without a duplicate category showcase", () => {
  const home = read("layouts/home.html");
  const sidebar = read("layouts/partials/home-sidebar.html");
  const taxonomy = read("data/taxonomy.yml");
  assert.match(home, /partial "home-sidebar\.html"/);
  assert.match(sidebar, /range site\.Data\.taxonomy\.parents/);
  assert.doesNotMatch(sidebar, /range \$parent\.children/);
  assert.doesNotMatch(sidebar, /topics-child|\/topics\/%s\/%s/);
  assert.equal((taxonomy.match(/^  - name:/gm) || []).length, 8);
  assert.match(taxonomy, /children:/);
});

test("gold filled buttons use white text in homepage and global styles", () => {
  const homeCss = read("assets/css/home.css");
  const globalCss = read("assets/css/style.css");
  assert.match(homeCss, /\.home-featured-actions \.discovery-load-more[\s\S]*?color:#fff!important/);
  assert.match(globalCss, /\.btn-primary,[\s\S]*?color:#fff!important/);
  assert.match(globalCss, /\.load-more-btn/);
});

test("homepage tool cards render in a stable responsive grid with branded action links", () => {
  const home = read("layouts/home.html");
  const css = read("assets/css/style.css");
  assert.match(home, /home-tools-grid/);
  assert.match(home, /partial "homepage-tool-card\.html"/);
  const card = read("layouts/partials/homepage-tool-card.html");
  assert.match(card, /استخدم الأداة/);
  assert.match(css, /home-tools-grid[\s\S]*?grid-template-columns:repeat\(3,minmax\(0,1fr\)\)/);
  assert.match(css, /@media\(max-width:980px\)[\s\S]*?grid-template-columns:repeat\(2,minmax\(0,1fr\)\)/);
  assert.match(css, /@media\(max-width:560px\)[\s\S]*?grid-template-columns:1fr/);
  assert.match(card, /home-tool-brand/);
  assert.match(card, /assets\/brand\/larache-logo\.svg/);
});

test("homepage sidebar and footer reuse the same accessible social links", () => {
  const home = read("layouts/home.html");
  const sidebar = read("layouts/partials/home-sidebar.html");
  const footer = read("layouts/partials/footer.html");
  const social = read("layouts/partials/social-links.html");
  assert.match(home, /partial "home-sidebar\.html"/);
  assert.match(sidebar, /home-side-social[\s\S]*?partial "social-links\.html"/);
  assert.match(footer, /partial "social-links\.html"/);
  assert.ok(footer.indexOf("footer-bottom") > footer.indexOf("footer-grid"));
  assert.match(footer, /footer-bottom[\s\S]*?© \{\{ now\.Year \}\}/);
  for (const platform of ["social-whatsapp", "social-facebook", "social-email"]) {
    assert.ok(social.includes(platform), "missing social platform " + platform);
  }
  assert.doesNotMatch(social, /social-github|fa-github/);
});

test("primary navigation exposes Books without a duplicate mobile tab bar", () => {
  const header = read("layouts/partials/header.html");
  const footer = read("layouts/partials/footer.html");
  assert.match(header, /href=.*books.*كتب/);
  assert.doesNotMatch(footer, /class="tab-bar"|data-page=/);
});

test("video library uses a responsive grid and only lists videos from the manifest", () => {
  const videos = read("layouts/videos/list.html");
  const css = read("assets/css/videos.css");
  const base = read("layouts/_default/baseof.html");
  assert.match(videos, /index site\.Data\.article_videos \$article\.RelPermalink/);
  assert.match(videos, /class="video-library-grid"/);
  assert.match(css, /grid-template-columns: repeat\(3, minmax\(0, 1fr\)\)/);
  assert.match(css, /@media \(max-width: 980px\)/);
  assert.match(css, /@media \(max-width: 640px\)/);
  assert.match(base, /partial "footer\.html"/);
  assert.match(base, /partial "category-cloud\.html"/);
});

test("navigation category and service dropdowns are vertically scrollable", () => {
  const header = read("layouts/partials/header.html");
  const css = read("assets/css/style.css");
  assert.match(header, /nav-dropdown-panel nav-scroll-list service-dropdown-panel categories-dropdown-panel/);
  assert.match(header, /nav-dropdown-panel nav-scroll-list service-dropdown-panel/);
  assert.ok(css.includes(".header .nav-dropdown-panel.nav-scroll-list") && css.includes("overflow-y: auto"));
  assert.match(css, /overscroll-behavior: contain/);
});

test("video library progressively reveals six cards and has an accessible show-more control", () => {
  const videos = read("layouts/videos/list.html");
  const app = read("assets/js/app.js");
  const css = read("assets/css/videos.css");
  assert.ok(videos.includes("range $index, $entry := $videoPages"));
  assert.ok(videos.includes("ge $index 6"));
  assert.match(videos, /data-video-load-more/);
  assert.match(videos, /مشاهدة المزيد/);
  assert.match(app, /data-video-hidden=/);
  assert.ok(app.includes("slice(0,6)"));
  assert.ok(css.includes(".video-library-card[hidden]"));
});

test("homepage sidebar no longer displays the all-articles shortcut", () => {
  const sidebar = read("layouts/partials/home-sidebar.html");
  assert.doesNotMatch(sidebar, /home-side-archive|جميع المقالات/);
});


test("article ticker uses the canonical blog section and resolves article pages by blog type", () => {
  const config = read("data/news-tickers.yaml");
  const ticker = read("layouts/partials/news-ticker.html");
  const dispatch = read("layouts/partials/news-tickers.html");
  assert.ok(config.includes('section: "blog"'));
  assert.ok(ticker.includes('eq $config.section "blog"'));
  assert.ok(ticker.includes('eq .Type "blog"'));
  assert.ok(ticker.includes('href="{{ .RelPermalink }}"'));
  assert.ok(dispatch.includes('eq $section "blog"'));
});

test("global category cloud sits immediately above the structured footer", () => {
  const base = read("layouts/_default/baseof.html");
  const cloud = read("layouts/partials/category-cloud.html");
  const footer = read("layouts/partials/footer.html");
  const css = read("assets/css/style.css");
  assert.ok(base.indexOf('partial "category-cloud.html"') < base.indexOf('partial "footer.html"'));
  assert.ok(footer.includes('class="footer-nav-grid"'));
  assert.ok(cloud.includes("site.Data.taxonomy.parents"));
  assert.ok(cloud.includes("range $parent.children"));
  assert.ok(css.includes(".category-cloud-grid"));
  assert.ok(css.includes(".footer-nav-grid"));
});

test("cookie settings control uses a text label instead of a gear icon", () => {
  const consent = read("assets/js/consent.js");
  const css = read("assets/css/style.css");
  assert.ok(consent.includes('title="إعدادات الخصوصية">إعدادات الخصوصية</button>'));
  assert.doesNotMatch(consent, /class="cookie-manage"[^>]*>⚙/);
  assert.ok(css.includes(".cookie-manage") && css.includes("width: auto"));
});

test("article video no longer exposes a transcript reading link", () => {
  const video = read("layouts/partials/article-video.html");
  assert.doesNotMatch(video, /قراءة نص التعليق الصوتي/);
  assert.doesNotMatch(video, /article-video__transcript/);
});


test("news ticker moves left-to-right while keeping Arabic headline text RTL", () => {
  const css = read("assets/css/news-tickers.css");
  const partial = read("layouts/partials/news-ticker.html");
  assert.match(css, /\.home-news-ticker__viewport\{[^}]*direction:ltr/);
  assert.match(css, /\.home-news-ticker__track\{[^}]*direction:ltr/);
  assert.match(css, /\.home-news-ticker__item\{[^}]*direction:rtl/);
  assert.match(css, /@keyframes home-news-ticker-marquee\{from\{transform:translate3d\(-50%,0,0\)\}to\{transform:translate3d\(0,0,0\)\}\}/);
  assert.match(partial, /range \(slice 1 2\)[\s\S]*?home-news-ticker__group/);
  assert.match(partial, /aria-hidden="true" inert/);
  assert.match(css, /\.home-news-ticker__track\{[^}]*gap:0/);
  assert.match(css, /\.home-news-ticker__group\{[^}]*padding:0 30px 0 0/);
});

test("original English source books are discoverable with descriptions, authors, covers and PDF links", () => {
  const books = [
    ["content/books/book-07-introduction-artificial-intelligence.md", "Wolfgang Ertel", "/books/pdf/introduction-to-artificial-intelligence-wolfgang-ertel.pdf", "book-07-introduction-ai-original.svg"],
    ["content/books/book-08-data-science-design-manual.md", "Steven S. Skiena", "/books/pdf/the-data-science-design-manual-steven-skiena.pdf", "book-08-data-science-design-original.svg"],
    ["content/books/book-09-machine-learning-for-dummies.md", "John Paul Mueller", "/books/pdf/machine-learning-for-dummies-john-paul-mueller.pdf", "book-09-machine-learning-dummies-original.svg"]
  ];
  for (const [path, author, pdf, cover] of books) {
    const page = read(path);
    assert.match(page, /draft: false/);
    assert.match(page, /allow_download: true/);
    assert.match(page, /allow_embed: true/);
    assert.ok(page.includes(author));
    assert.ok(page.includes(pdf));
    assert.ok(page.includes(cover));
    assert.match(page, /## عن هذا الكتاب/);
    assert.match(page, /## لمن يناسب\\?|## ما الذي ستستفيده\\?|## لمن هذا الكتاب\\?/);
  }
});


test("all nine catalogue books expose local PDF links and reading and download actions", () => {
  const books = [
    ["agentic-ai-for-engineers.md", "agentic-ai-for-engineers.pdf"],
    ["agentic-ai-for-procurement.md", "agentic-ai-for-procurement.pdf"],
    ["ai-agents-secure-software-defined-networking.md", "ai-agents-secure-software-defined-networking.pdf"],
    ["ai-assisted-drug-design.md", "ai-assisted-drug-design.pdf"],
    ["ai-identities.md", "ai-identities.pdf"],
    ["architecting-intelligent-agents-azure.md", "architecting-intelligent-agents-azure.pdf"],
    ["book-07-introduction-artificial-intelligence.md", "introduction-to-artificial-intelligence-wolfgang-ertel.pdf"],
    ["book-08-data-science-design-manual.md", "the-data-science-design-manual-steven-skiena.pdf"],
    ["book-09-machine-learning-for-dummies.md", "machine-learning-for-dummies-john-paul-mueller.pdf"]
  ];
  const template = read("layouts/books/list.html");
  const single = read("layouts/books/single.html");
  assert.doesNotMatch(template, /book-download-link|تحميل الكتاب/);
  assert.match(template, /قراءة الكتاب/);
  assert.match(single, /تحميل الكتاب/);
  assert.match(single, /قراءة الكتاب/);
  for (const [record, pdf] of books) {
    const content = read("content/books/" + record);
    assert.ok(content.includes('pdf_file: "/books/pdf/' + pdf + '"'), "wrong PDF URL in " + record);
    assert.match(content, /allow_download: true/);
    assert.match(content, /allow_embed: true/);
  }
});

test("article archive keeps search and removes sorting and loaded-count controls", () => {
  const list = read("layouts/_default/list.html");
  assert.match(list, /id="articleSearch"/);
  assert.doesNotMatch(list, /articleSort|articleFilterStatus|ترتيب المقالات|الأحدث أولاً|الأقدم أولاً|العنوان: أ–ي/);
});

test("the standalone 404 document includes shared site navigation and footer", () => {
  const page = read("layouts/404.html");
  assert.match(page, /<!doctype html>/i);
  assert.match(page, /partial "header\.html"/);
  assert.match(page, /partial "tab-bar\.html"/);
  assert.match(page, /partial "footer\.html"/);
  assert.match(page, /<main id="main">/);
  assert.match(page, /aria-labelledby="not-found-title"/);
});
