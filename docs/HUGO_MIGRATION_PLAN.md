# Hugo migration architecture

## Current state

The production site is a multi-page static HTML website. Pages live at the repository root, the blog index is `blog/index.html`, and 47 article documents live under `blog/articles/`. Guides, service pages, and platform pages are individual root HTML files. Shared presentation and behavior live in `assets/css/style.css` and `assets/js/`.

## Target structure

```text
.
├── hugo.toml
├── archetypes/
│   └── default.md
├── content/
│   ├── _index.md
│   ├── blog/
│   │   ├── _index.md
│   │   └── articles/
│   ├── guides/
│   ├── services/
│   ├── platforms/
│   └── pages/
├── layouts/
│   ├── _default/
│   │   ├── baseof.html
│   │   ├── single.html
│   │   └── list.html
│   └── partials/
│       ├── head.html
│       ├── seo.html
│       ├── header.html
│       ├── footer.html
│       └── scripts.html
├── assets/                 # Existing source assets; mounted to static/assets
├── static/                 # Root-level public files and generated static assets
├── cloudflare/              # Deployment/security source; not public site content
└── .github/
```

## URL preservation rules

- Keep the homepage at `/`.
- Keep `/blog/` for the blog index.
- Preserve existing article URLs during import using explicit front matter `url` values where the old path ends in `.html`. Do not silently change these to pretty URLs.
- Preserve root-page URLs such as `/services.html`, `/contact.html`, and `/guide-wordpress-security.html` using explicit `url` front matter or aliases.
- Preserve canonical URLs, Open Graph images, Article/ProfessionalService JSON-LD, and sitemap coverage.
- Any URL change must have a deliberate 301 redirect/alias plan and sitemap update.

## Asset path rules

- Existing references use root-absolute paths such as `/assets/css/style.css`. The Hugo module mount in `hugo.toml` maps the existing repository `assets/` directory to published `/assets/`, so these URLs remain valid.
- Root public files (`favicon.svg`, `robots.txt`, `ads.txt`, `manifest.webmanifest`, and `CNAME`) will be moved/copied into `static/` in the content migration phase.
- Keep Cloudflare Worker source and deployment configuration outside `static/`; these are infrastructure source files, not public assets.

## Migration phases

1. **Foundation (this branch):** add Hugo configuration, shared base templates, SEO partials, archetype, content root, and migration documentation. Keep the current production HTML untouched.
2. **Content inventory/import:** convert each existing HTML page into Markdown/front matter or a page bundle. Preserve original slugs/URLs, metadata, structured data, and image references.
3. **Template parity:** port the current home, blog, guide, service, platform, legal, and utility-page layouts into Hugo templates and partials. Avoid duplicating the header/footer.
4. **Path and SEO verification:** validate every internal link, asset, canonical, social image, JSON-LD block, robots rule, and sitemap entry against the generated `public/` output.
5. **Build and deployment:** add Hugo build checks and a separate preview deployment. Switch production publishing only after parity checks pass.

## Important safety boundary

Do not remove or rename the legacy HTML pages, replace the current GitHub Pages workflow, or change the production branch until all routes and content have been imported and verified. The scaffold is intentionally not a production replacement yet.
