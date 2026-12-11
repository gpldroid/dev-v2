# Hugo migration architecture and execution plan

## Current state

The repository contains the legacy static HTML site and a parallel Hugo implementation on the `refactor/hugo-foundation` branch. Production remains on `main`; no production publishing workflow has been switched.

## Target structure

```text
.
├── hugo.toml
├── archetypes/
├── content/
│   ├── _index.md
│   ├── blog/
│   │   ├── _index.md
│   │   └── articles/             # 47 migrated articles
│   ├── guides/                   # Guide index and guide pages
│   ├── services/                 # Service index and service pages
│   ├── platforms/                # Platform index and platform pages
│   └── pages/                    # Contact, FAQ, pricing, legal, support
├── layouts/
│   ├── _default/
│   └── partials/
├── assets/                       # Shared CSS, JS, fonts, images
├── static/                       # Public root files
├── docs/
└── .github/
    ├── scripts/
    └── workflows/
```

## Completed migration work

1. **Foundation:** Hugo configuration, archetype, shared base layout, SEO/head/header/footer/script partials, and content sections are in place.
2. **Blog import:** all 47 legacy article pages have been imported to `content/blog/articles/*.md`. Article body HTML is retained, with front matter for title, description, author, category, cover image, and the exact old `.html` URL.
3. **Page import:** homepage, blog index, guides, service pages, platform pages, contact, FAQ, instructions, pricing, process, sitemap, privacy, and terms content have been imported into their respective content sections.
4. **Shared shell:** navigation, mobile navigation, quick tab bar, WhatsApp contact, footer, and common scripts are rendered by shared partials.
5. **Public files and assets:** `static/` preserves CNAME, robots, ads, favicon, manifest, and 404. Existing `/assets/...` URLs are retained through the Hugo module mount.
6. **Validation:** a dedicated Hugo build workflow runs the build and validates generated legacy routes, canonical URLs, local references, required public files, article count, and sitemap. The legacy site-quality workflow remains enabled.

## URL preservation rules

- Keep the homepage at `/` and the blog index at `/blog/`.
- Preserve all 47 article paths as `/blog/articles/{slug}.html`.
- Preserve root page paths such as `/services.html`, `/contact.html`, and `/guide-wordpress-security.html` with explicit `url` front matter.
- Keep canonical, Open Graph, Twitter, and JSON-LD metadata in the Hugo output.
- Do not introduce pretty URLs or remove legacy HTML sources until route and SEO parity has been verified.

## HTML content safety

Imported first-party content contains semantic HTML that must survive the migration. Goldmark's `unsafe` renderer option is enabled for this trusted repository-authored content. Do not place untrusted user-generated HTML into these Markdown files without sanitization.

## Remaining release gates

1. Confirm Hugo build and generated-output validation pass on the current branch head.
2. Review representative pages visually at desktop and mobile widths, especially the homepage, article page, blog listing, service page, and contact page.
3. Verify forms, analytics/consent scripts, ad placements, and interactive controls in a browser preview.
4. Compare the generated sitemap and SEO metadata with the production site.
5. Open a pull request for review. Keep production deployment unchanged until the review and parity checks are accepted.
6. Only then plan the production workflow cutover and legacy-source cleanup as a separate, reversible release.

## Production safety boundary

Never deploy this branch directly to the production domain. Keep the current production HTML and its deployment workflow intact until all release gates pass and the change is explicitly approved.
