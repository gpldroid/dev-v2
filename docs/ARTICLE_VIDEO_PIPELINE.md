# Article explainer videos

This document describes the first integration layer between Larache Web Dev (Hugo) and the Explainer Video engine.

## What is integrated

- Hugo article pages render a native, responsive HTML5 video player when the article has a `video_url` front-matter value.
- An optional poster, Arabic WebVTT captions, and a transcript link can be supplied.
- Articles without video metadata remain unchanged.
- Legacy HTML pages are not modified by the player integration.
- The video binary is not committed to this repository.

## Article front matter

The four article collections in Decap CMS now expose these optional fields. Fill them in only after the MP4 and supporting assets have been produced and hosted; the same keys are stored in the article's YAML front matter:

```yaml
video_url: "https://media.example.com/articles/example-slug/video.mp4"
video_poster: "https://media.example.com/articles/example-slug/poster.webp"
video_captions: "https://media.example.com/articles/example-slug/captions.ar.vtt"
video_transcript: "https://media.example.com/articles/example-slug/transcript.txt"
```

Only `video_url` is required. The other fields are optional. Captions must be WebVTT (`.vtt`), not raw SRT. Use a stable HTTPS media URL. Do not place large MP4 files in Git or `static/uploads/`.

## Explainer Video engine

Engine repository: https://github.com/gpldroid/explainer-video

The engine currently exposes a Node.js CLI and local rendering server. Its renderer accepts a style ID or a local HTML scene as its target and produces MP4 output; it is not a hosted REST API. For article-specific explainers, the article must first be transformed into a deterministic scene/storyboard using the engine's `skills/explainer-video/SKILL.md` workflow. The CLI's `render` command is for a style or local scene, not a Markdown-to-video endpoint.

The engine runtime requires Node.js, Playwright/Chromium, FFmpeg, and Python imaging/audio dependencies for the full production workflow. Follow the engine repository's current installation instructions and verify its dual-aspect visual QA before publishing a video.

## Current phase boundary

This phase adds the display contract to Hugo only. It does not yet:
- automatically convert Markdown articles into scripts or scenes;
- run the renderer from GitHub Actions;
- upload MP4/poster/caption files to object storage;
- write video metadata back to article front matter;
- configure external storage credentials or a renderer host.

Those tasks belong to the next production-automation phase. The recommended design is a separate, authenticated rendering worker plus S3-compatible object storage (for example Cloudflare R2), with GitHub Actions acting only as a trigger. No renderer secrets or storage credentials should be placed in the public Hugo site or Decap CMS frontend.

## Accessibility and publishing checks

- Provide a meaningful poster image and Arabic WebVTT captions whenever available.
- Keep native controls enabled and test keyboard operation on desktop and mobile.
- Verify the media URL is publicly reachable over HTTPS before setting `video_url`.
- Publish only reviewed, article-specific videos. Do not expose a video while its render is pending or failed.
