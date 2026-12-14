const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");

const read = relative => fs.readFileSync(path.join(__dirname, "../..", relative), "utf8");

test("browser dependencies stay on explicit release URLs", () => {
  const head = read("layouts/partials/head.html");
  const tools = read("assets/js/tools.js");
  const cms = read("static/admin/index.html");

  assert.match(head, /font-awesome\/6\.5\.2/);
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
