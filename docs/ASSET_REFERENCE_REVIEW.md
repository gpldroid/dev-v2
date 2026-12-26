# Asset reference review

## Scope
Read-only review of the tracked tree and selected Hugo templates. No assets removed. A missing literal reference is not proof of non-use: Hugo resource pipelines, CSS URLs, content, CMS, external links and dynamic paths must also be checked.

## Confirmed references
- `assets/brand/larache-logo-source.png`: Apple touch icon in `layouts/partials/head.html`; also configured as default image in `hugo.toml`.
- `static/vendor/fonts/tajawal/Tajawal-Regular.ttf` and `Tajawal-ExtraBold.ttf`: preloaded on home; all four Tajawal weights are referenced by `static/vendor/fonts/tajawal.css`.
- `static/vendor/fontawesome/css/all.min.css` and `fa-solid-900.woff2`: loaded or preloaded by the head partial.
- `assets/css/article-audio.css`, `article-covers.css`, `news-tickers.css`: referenced conditionally in the head partial.

## Further investigation (not deletion candidates yet)
- `assets/fonts/NotoSansArabic-VF.ttf` and its license: check Hugo resource pipelines, CSS and generated output.
- `static/vendor/fontawesome/webfonts/fa-v4compatibility.woff2`: inspect Font Awesome CSS and compatibility needs.
- `assets/brand/larache-logo.svg`: check templates, manifests, generated pages and external links.

## Guardrails
Preserve `legacy/`, public URLs, books and licenses. Check CSS and JS references, Hugo output, and external consumers before removing any file. Compare baseline and candidate output with the workflow introduced in PR #295 and run site quality and deployment checks. A successful path comparison alone does not prove visual or runtime equivalence.
