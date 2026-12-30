const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");

const read = relative => fs.readFileSync(path.join(__dirname, "../..", relative), "utf8");
const exists = relative => fs.existsSync(path.join(__dirname, "../..", relative));

test("core font dependencies are self-hosted with local files and licenses", () => {
  const head = read("layouts/partials/head.html");
  assert.match(head, /vendor\/fontawesome\/css\/all\.min\.css/);
  assert.match(head, /vendor\/fonts\/tajawal\.css/);
  assert.doesNotMatch(head, /fonts\.googleapis\.com|cdnjs\.cloudflare\.com/);
  for (const file of [
    "static/vendor/fontawesome/css/all.min.css",
    "static/vendor/fontawesome/webfonts/fa-brands-400.woff2",
    "static/vendor/fontawesome/webfonts/fa-regular-400.woff2",
    "static/vendor/fontawesome/webfonts/fa-solid-900.woff2",
    "static/vendor/fontawesome/webfonts/fa-v4compatibility.woff2",
    "static/vendor/fonts/tajawal.css",
    "static/vendor/fonts/tajawal/Tajawal-Regular.ttf",
    "static/vendor/fonts/tajawal/Tajawal-Medium.ttf",
    "static/vendor/fonts/tajawal/Tajawal-Bold.ttf",
    "static/vendor/fonts/tajawal/Tajawal-ExtraBold.ttf",
    "static/vendor/Font-Awesome-LICENSE.txt",
    "static/vendor/Tajawal-OFL.txt"
  ]) assert.ok(exists(file), `Missing vendored dependency: ${file}`);
});

test("browser libraries use pinned local assets installed by the build", () => {
  const tools = read("assets/js/tools.js");
  const reader = read("assets/js/book-reader.js");
  const cms = read("static/admin/index.html");
  const installer = read(".github/scripts/install_browser_dependencies.sh");
  const iconOptimizer = read(".github/scripts/subset_fontawesome_css.py");
  const toolImageBuilder = read(".github/scripts/brand_tool_covers.py");
  assert.match(tools, /\/vendor\/js\/prettier\/standalone\.js/);
  for (const plugin of ["html", "postcss", "babel", "estree", "typescript", "markdown", "yaml"]) {
    assert.ok(installer.includes("plugins/" + plugin + ".js"), "Missing pinned Prettier plugin: " + plugin);
  }
  assert.match(tools, /\/vendor\/js\/terser\/bundle\.min\.js/);
  assert.match(reader, /\/vendor\/js\/pdfjs\//);
  assert.match(reader, /expectedPdfJsVersion = '6\\.5\\.438'/);
  assert.match(reader, /pdf\\.worker\\.mjs/);
  assert.match(installer, /legacy\\/build\\/pdf\\.mjs/);
  assert.match(installer, /standard_fonts/);
  assert.match(installer, /cmaps/);
  assert.match(installer, /wasm/);
  assert.match(cms, /\/vendor\/js\/decap-cms\.js/);
  assert.match(iconOptimizer, /tinycss2\.parse_stylesheet/);
  assert.match(iconOptimizer, /used_icons/);
  assert.match(toolImageBuilder, /larache-logo\.svg/);
  assert.match(toolImageBuilder, /larache-logo-source\.png/);
  assert.match(toolImageBuilder, /WEBP/);
  for (const version of ["6.5.438", "3.10.3", "5.43.1", "3.20.0"]) {
    assert.ok(installer.includes(version), `Missing pinned browser dependency version: ${version}`);
  }
});

test("runtime browser code does not load dependencies from public CDNs", () => {
  const sources = [
    read("assets/js/tools.js"),
    read("assets/js/book-reader.js"),
    read("static/admin/index.html")
  ];
  for (const source of sources) {
    assert.doesNotMatch(source, /(?:cdn\.jsdelivr\.net|cdnjs\.cloudflare\.com)/i);
    assert.doesNotMatch(source, /(?:@latest|\/latest\/|@next)/i);
  }
});
