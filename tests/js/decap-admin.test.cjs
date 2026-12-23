'use strict';

const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');

const root = path.resolve(__dirname, '../..');
const read = (file) => fs.readFileSync(path.join(root, file), 'utf8');

test('Decap admin loads a pinned local bundle and registers local previews', () => {
  const html = read('static/admin/index.html');
  const installer = read('.github/scripts/install_browser_dependencies.sh');
  assert.match(html, /\/vendor\/js\/decap-cms\.js/);
  assert.match(html, /\/admin\/preview\.js/);
  assert.match(installer, /decap-cms@3\.20\.0\/dist\/decap-cms\.js/);
  assert.doesNotMatch(html, /cdn\.jsdelivr\.net|cdnjs\.cloudflare\.com|@latest/);
});

test('Decap configuration preserves Turbo GitHub and editorial workflow', () => {
  const yaml = read('static/admin/config.yml');
  assert.match(yaml, /name: turbo-github/);
  assert.match(yaml, /turbo_site_id:/);
  assert.match(yaml, /publish_mode: editorial_workflow/);
  assert.match(yaml, /media_folder: static\/uploads/);
});

test('preview templates cover every editorial collection configured in the admin', () => {
  const yaml = read('static/admin/config.yml');
  const preview = read('static/admin/preview.js');
  const names = Array.from(yaml.matchAll(/^  - name: ([a-z_]+)$/gm), (match) => match[1]);
  for (const name of names) {
    assert.ok(preview.includes("'" + name + "'"), 'Missing preview template for ' + name);
  }
});
