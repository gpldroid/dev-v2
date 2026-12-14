const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");

const read = relative => fs.readFileSync(path.join(__dirname, "../..", relative), "utf8");
const exists = relative => fs.existsSync(path.join(__dirname, "../..", relative));

test("font dependencies are served locally with their licenses", () => {
  const head = read("layouts/partials/head.html");
  assert.match(head, /vendor\/fontawesome\.css/);
  assert.match(head, /vendor\/tajawal\.css/);
  assert.doesNotMatch(head, /fonts\.googleapis\.com|cdnjs\.cloudflare\.com/);
  assert.ok(exists("static/vendor/fontawesome.css"));
  assert.ok(exists("static/vendor/tajawal.css"));
  assert.ok(exists("static/vendor/Font-Awesome-LICENSE.txt"));
  assert.ok(exists("static/vendor/Tajawal-OFL.txt"));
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
