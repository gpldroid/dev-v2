# Dependency inventory

This repository is a Hugo static site. Keep the build toolchain and browser-loaded
libraries explicit so CI and production do not silently move to newer releases.

## Build toolchain

| Component | Pinned version | Source of truth |
| --- | --- | --- |
| Runner image | Ubuntu 24.04 | `.github/workflows/*.yml` |
| Hugo Extended | 0.145.0 | `.github/workflows/hugo-build.yml` |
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
| Decap CMS | 3.19.0 | jsDelivr in `static/admin/index.html` |
| Font Awesome | 6.5.2 | cdnjs stylesheet in `layouts/partials/head.html` |
| Prettier | 3.6.2 | jsDelivr, loaded on demand by `assets/js/tools.js` |
| Terser | 5.43.1 | jsDelivr, loaded on demand by `assets/js/tools.js` |
| Tajawal | Google Fonts CSS API | Google Fonts stylesheet in `layouts/partials/head.html` |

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

> Note: the current browser libraries remain version-pinned external assets; this
> inventory does not claim that those third-party distributions have been vendored
> into the repository. The build-time Python dependencies are installed from the
> pinned requirements file during CI.
