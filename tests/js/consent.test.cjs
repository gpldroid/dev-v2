const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");

function loadConsent(storedValue) {
  const values = new Map();
  if (storedValue !== undefined) values.set("larache_cookie_consent_v1", storedValue);
  const window = { addEventListener() {} };
  const document = {
    readyState: "loading",
    getElementById: () => null,
    addEventListener() {}
  };
  const context = {
    window,
    document,
    localStorage: {
      getItem: key => values.get(key) ?? null,
      setItem: (key, value) => values.set(key, value)
    },
    CustomEvent: class CustomEvent {
      constructor(type, options) { this.type = type; this.detail = options.detail; }
    },
    Date,
    JSON
  };
  const source = fs.readFileSync(path.join(__dirname, "../../assets/js/consent.js"), "utf8");
  vm.runInNewContext(source, context, { filename: "assets/js/consent.js" });
  return window.LaracheConsent;
}

test("consent defaults to no saved choice", () => {
  assert.equal(loadConsent().get(), null);
});

test("consent reads stored category choices", () => {
  const consent = loadConsent(JSON.stringify({ necessary: true, analytics: true, marketing: false }));
  assert.deepEqual(JSON.parse(JSON.stringify(consent.get())), {
    necessary: true,
    analytics: true,
    marketing: false
  });
});

test("consent safely ignores malformed stored JSON", () => {
  assert.equal(loadConsent("{invalid").get(), null);
});
