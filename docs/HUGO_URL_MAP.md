# Hugo URL and content migration map

The Hugo migration keeps the public URLs currently used by Larache Web Dev. Each imported page has explicit `url` front matter, so the content tree can be reorganized without changing published links.

| Existing public route | Hugo content destination | Status |
|---|---|---|
| `/` | `content/_index.md` | Imported |
| `/blog/` | `content/blog/_index.md` | Imported; Hugo section listing |
| `/blog/articles/{slug}.html` | `content/blog/articles/{slug}.md` | All 47 articles imported |
| `/guides.html` | `content/guides/guides.md` | Imported |
| `/guide-{slug}.html` | `content/guides/guide-{slug}.md` | All guide pages imported |
| `/services.html` | `content/services/services.md` | Imported |
| `/service-{slug}.html` | `content/services/service-{slug}.md` | All service pages imported |
| `/platforms.html` | `content/platforms/platforms.md` | Imported |
| `/platform-{slug}.html` | `content/platforms/platform-{slug}.md` | All platform pages imported |
| `/process.html`, `/pricing.html`, `/faq.html`, `/contact.html`, legal and support pages | `content/pages/{slug}.md` | Imported |
| `/404.html` | `static/404.html` | Preserved as a static public file |

## Import rules

- Page bodies are extracted from the original `<main>` element and rendered inside the shared Hugo shell.
- Article bodies are retained as authored HTML inside Markdown content files, with title, description, author, category, cover image, and exact legacy URL in front matter.
- The Goldmark renderer allows trusted repository-authored HTML so imported semantic markup is not stripped. Do not use this setting for untrusted user-generated content.
- Existing `/assets/...` paths are preserved by the Hugo module mount from `assets/` to `static/assets/`.
- Root-level public files such as `robots.txt`, `ads.txt`, `favicon.svg`, `manifest.webmanifest`, and `CNAME` are served from `static/`.

## URL change policy

Do not replace old article or page routes with pretty URLs unless redirects are configured and canonical URLs, internal links, sitemap coverage, and search indexing are updated together.
