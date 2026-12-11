# Hugo URL and content migration map

This map deliberately preserves the currently published public paths. New Hugo content must set explicit `url` front matter where the legacy route is not the desired Hugo default.

| Existing public route | Hugo content destination | Required front matter URL |
|---|---|---|
| `/` | `content/_index.md` | `/` |
| `/blog/` | `content/blog/_index.md` | `/blog/` |
| `/blog/articles/{slug}.html` | `content/blog/articles/{slug}.md` | `/blog/articles/{slug}.html` |
| `/guides.html` | `content/guides/_index.md` | `/guides.html` |
| `/guide-{slug}.html` | `content/guides/{slug}.md` | exact legacy path |
| `/services.html` | `content/services/_index.md` | `/services.html` |
| `/service-{slug}.html` | `content/services/{slug}.md` | exact legacy path |
| `/platforms.html` | `content/platforms/_index.md` | `/platforms.html` |
| `/platform-{slug}.html` | `content/platforms/{slug}.md` | exact legacy path |
| `/process.html`, `/pricing.html`, `/faq.html`, `/contact.html`, legal pages | `content/pages/{slug}.md` | exact legacy path |
| `/404.html` | `layouts/404.html` | Hugo 404 output |

## Front matter example for a legacy article

```yaml
---
title: "عنوان المقال"
description: "وصف المقال"
date: 2026-01-01
url: "/blog/articles/example-article.html"
image: "/assets/images/blog/articles/example-article.svg"
categories: ["SEO"]
tags: ["تقني"]
draft: false
---
```

Do not replace old article routes with `/blog/{slug}/` unless redirects are configured and the canonical URL, internal links, sitemap, and search indexing plan are updated together.
