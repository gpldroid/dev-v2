# Dependency inventory

This repository is a Hugo static site. Keep the build toolchain and browser-loaded
libraries explicit so CI and production do not silently move to newer releases.

## Build toolchain

| Component | Pinned version | Source of truth |
| --- | --- | --- |
| Runner image | Ubuntu 24.04 | `.github/workflows/*.yml` |
| Hugo Extended | 0.170.1 | `.github/workflows/hugo-build.yml` |
| Python | 3.12.8 | `.github/workflows/*.yml` |
| pip | 25.0.1 | `.github/workflows/hugo-build.yml` |
| Pillow | 11.1.0 | `requirements-build.txt` |
| PyYAML | 6.0.2 | `requirements-build.txt` |
| arabic-reshaper | 3.0.0 | `requirements-build.txt` |
| python-bidi | 0.6.6 | `requirements-build.txt` |
| Node.js | 22.14.0 | `.github/workflows/*.yml` |
| Lighthouse CLI | 12.6.1 | `.github/workflows/hugo-build.yml` |

## Browser-loaded third-party libraries

| Library | Pinned release | Current delivery |
| --- | --- | --- |
| Font Awesome Free | 6.5.2 | Self-hosted CSS and WOFF2 files under `static/vendor/fontawesome/`; MIT/OFL/CC BY notices in `static/vendor/Font-Awesome-LICENSE.txt` |
| Tajawal | Google Fonts upstream | Self-hosted TTF weights and CSS under `static/vendor/fonts/`; SIL OFL 1.1 notice in `static/vendor/Tajawal-OFL.txt` |
| Decap CMS | 3.20.0 | Self-hosted bundle under `static/vendor/js/decap-cms.js` |
| Prettier | 3.10.3 | Self-hosted build artifacts under `static/vendor/js/prettier/`, loaded on demand by `assets/js/tools.js` |
| Terser | 5.43.1 | Self-hosted build artifact under `static/vendor/js/terser/`, loaded on demand by `assets/js/tools.js` |

Font Awesome and Tajawal no longer require Google Fonts or cdnjs requests.
Font files are separate static assets, allowing the browser and GitHub Pages to
cache them independently from their stylesheets. Upstream license notices are
included alongside the vendored distributions.

Decap CMS remains an explicitly version-pinned application bundle. Prettier and Terser are fetched from exact package versions during CI, then served locally from the site's own origin. These packages are not copied from source repositories because their published browser bundles are generated release artifacts; copying source modules in their place would not be a compatible substitute for the browser bundles.

The JavaScript utilities in this repository intentionally use Node's built-in test
runner and have no npm runtime or development dependencies. This keeps the test
suite install-free and avoids an unnecessary dependency tree.

## Update policy

1. Update a dependency version explicitly in its source of truth above.
2. Review the upstream release notes and license before updating.
3. Run the Hugo build, Python validators, JavaScript tests, accessibility audit,
   and both Lighthouse profiles.
4. Keep exact version numbers in CDN URLs; do not use `latest`, floating major
   tags, or unversioned package URLs.
5. Prefer adding a library to the repository's static assets when its license,
   distribution size, and update process permit reliable self-hosting. Do not
   copy minified third-party code without recording its upstream version and
   license.

 > Note: Decap CMS is pinned as an application bundle; Prettier and Terser are pinned build-time downloads and served as local static assets.
> The font libraries are fully self-hosted in independently cacheable files.


## Formatting tools

Prettier 3.10.3 is pinned in `.github/scripts/install_browser_dependencies.sh`. The build downloads the standalone runtime and the HTML, PostCSS, Babel, ESTree, TypeScript, Markdown, and YAML plugins into `static/vendor/js/prettier/`. The formatter loads only the parser needed by the current tool. Do not use floating CDN tags or execute user code on a remote service.
