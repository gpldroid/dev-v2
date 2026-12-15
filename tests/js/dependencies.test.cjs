const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");

const read = relative => fs.readFileSync(path.join(__dirname, "../..", relative), "utf8");
const exists = relative => fs.existsSync(path.join(__dirname, "../..", relative));

test("font dependencies are self-hosted with local font files and licenses", () => {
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

test("remaining external browser packages stay on explicit releases", () => {
  const tools = read("assets/js/tools.js");
  const cms = read("static/admin/index.html");
  assert.match(tools, /prettier@3\.6\.2/);
  assert.match(tools, /terser@5\.43\.1/);
  assert.match(cms, /decap-cms@3\.19\.0/);
});

test("third-party dependency URLs do not use floating latest tags", () => {
  const sources = [
    read("layouts/partials/head.html"),
    read("assets/js/tools.js"),
    read("static/admin/index.html")
  ];
  for (const source of sources) {
    assert.doesNotMatch(source, /(?:@latest|\/latest\/|@next)/i);
  }
});
