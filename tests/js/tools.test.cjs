const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");

function loadTools() {
  const source = fs.readFileSync(path.join(__dirname, "../../assets/js/tools.js"), "utf8");
  const context = {
    document: { getElementById: () => null },
    window: {},
    URL,
    Blob,
    Map,
    Set,
    console
  };
  vm.runInNewContext(source, context, { filename: "assets/js/tools.js" });
  return context.window.LaracheTools;
}

test("tool bundle safely initializes on pages without tool widgets", () => {
  assert.doesNotThrow(() => loadTools());
});

test("validURL accepts HTTP and HTTPS and rejects unsafe schemes", () => {
  const tools = loadTools();
  assert.equal(tools.validURL("https://example.com/path"), true);
  assert.equal(tools.validURL("http://localhost:8080"), true);
  assert.equal(tools.validURL("javascript:alert(1)"), false);
  assert.equal(tools.validURL("data:text/html,hello"), false);
  assert.equal(tools.validURL("not a URL"), false);
});

test("parseCSV handles quoted commas, escaped quotes and newlines", () => {
  const tools = loadTools();
  const rows = tools.parseCSV('name,note\r\nAli,"hello, world"\r\nSara,"said ""yes"""');
  assert.deepEqual(JSON.parse(JSON.stringify(rows)), [
    ["name", "note"],
    ["Ali", "hello, world"],
    ["Sara", 'said "yes"']
  ]);
});

test("parseCSV rejects unclosed quoted fields", () => {
  const tools = loadTools();
  assert.throws(() => tools.parseCSV('name,note\nAli,"unfinished'), /اقتباس غير مغلقة/);
});

test("safeJSON prevents closing script tags while preserving valid JSON", () => {
  const tools = loadTools();
  const payload = { name: "</script><script>alert(1)</script>" };
  const serialized = tools.safeJSON(payload);
  assert.ok(serialized.includes("\\u003c/script>"));
  assert.deepEqual(JSON.parse(serialized), payload);
});

test("formatter parser registry exposes only supported local Prettier plugins", () => {
  const tools = loadTools();
  assert.deepEqual(Object.keys(tools.FORMATTER_PARSERS).sort(), [
    "babel", "css", "html", "less", "markdown", "scss", "typescript", "yaml"
  ]);
  for (const entry of Object.values(tools.FORMATTER_PARSERS)) {
    assert.ok(entry.file.endsWith(".js"));
    assert.ok(entry.plugin);
    assert.ok(entry.parser);
  }
});
