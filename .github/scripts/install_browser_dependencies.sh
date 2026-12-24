#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
DEST="${ROOT}/static/vendor/js"
mkdir -p "${DEST}/pdfjs" "${DEST}/prettier/plugins" "${DEST}/terser"
fetch() {
  local url="$1" target="$2" min_bytes="${3:-1024}"
  echo "Installing ${url##*/} -> ${target#"$ROOT"/}"
  curl --fail --location --silent --show-error --retry 4 --retry-all-errors --retry-delay 2 "$url" -o "$target"
  local bytes
  bytes="$(wc -c < "$target")"
  if [ "$bytes" -lt "$min_bytes" ]; then
    echo "Downloaded dependency is unexpectedly small: $target ($bytes bytes)" >&2
    exit 1
  fi
}
# PDF.js 3.11.174 — loaded only after a visitor opens a book.
fetch "https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.min.js" "${DEST}/pdfjs/pdf.min.js" 50000
fetch "https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.worker.min.js" "${DEST}/pdfjs/pdf.worker.min.js" 50000
# Prettier 3.10.3 — pinned standalone browser build and parsers used by the tools.
fetch "https://cdn.jsdelivr.net/npm/prettier@3.10.3/standalone.js" "${DEST}/prettier/standalone.js" 50000
fetch "https://cdn.jsdelivr.net/npm/prettier@3.10.3/plugins/html.js" "${DEST}/prettier/plugins/html.js" 10000
fetch "https://cdn.jsdelivr.net/npm/prettier@3.10.3/plugins/postcss.js" "${DEST}/prettier/plugins/postcss.js" 10000
fetch "https://cdn.jsdelivr.net/npm/prettier@3.10.3/plugins/babel.js" "${DEST}/prettier/plugins/babel.js" 10000
fetch "https://cdn.jsdelivr.net/npm/prettier@3.10.3/plugins/estree.js" "${DEST}/prettier/plugins/estree.js" 10000
fetch "https://cdn.jsdelivr.net/npm/prettier@3.10.3/plugins/typescript.js" "${DEST}/prettier/plugins/typescript.js" 10000
fetch "https://cdn.jsdelivr.net/npm/prettier@3.10.3/plugins/markdown.js" "${DEST}/prettier/plugins/markdown.js" 10000
fetch "https://cdn.jsdelivr.net/npm/prettier@3.10.3/plugins/yaml.js" "${DEST}/prettier/plugins/yaml.js" 10000
# Terser 5.43.1 — JavaScript minifier used by the browser tool.
fetch "https://cdn.jsdelivr.net/npm/terser@5.43.1/dist/bundle.min.js" "${DEST}/terser/bundle.min.js" 50000
# Decap CMS 3.20.0 — admin interface bundle.
fetch "https://cdn.jsdelivr.net/npm/decap-cms@3.20.0/dist/decap-cms.js" "${DEST}/decap-cms.js" 100000
cat > "${DEST}/DEPENDENCIES.txt" <<'LOCK'
PDF.js 3.11.174
Prettier 3.10.3 (standalone, html, postcss, babel, estree, typescript, markdown, yaml plugins)
Terser 5.43.1
Decap CMS 3.20.0
Browser libraries are downloaded at build time and served locally.
LOCK
echo "Installed all pinned browser dependencies into static/vendor/js."
