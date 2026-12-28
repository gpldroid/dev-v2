# Article explainer video pipeline

## What happens

Published Hugo articles are processed automatically without editing their Markdown or front matter.

1. The GitHub Actions worker discovers published articles in the four article sections.
2. It extracts the title, description, introduction, and key section summaries while excluding the conclusion.
3. It creates an Arabic narration script and a deterministic animated scene from those article-specific points.
4. Explainer Video generates a neural Arabic voice track, aligned subtitles, a poster, and a 1080p MP4.
5. The worker runs the engine's visual readcheck before rendering.
6. MP4, poster, captions, and narration are uploaded as assets to a versioned GitHub Release. The generated metadata is written to data/article_videos.json.
7. Hugo reads that manifest and inserts the video immediately before the article's conclusion heading or highlighted conclusion paragraph.

No article Markdown, front matter, or Decap CMS fields are modified.

## Initial batch and ongoing processing

The first successful run processes up to three most recently dated published articles. Later runs process up to three articles whose source content hash is new or changed. A daily scheduled run drains the backlog gradually; a content push starts a new batch. The workflow can also be started manually with a configurable batch size.

## Hosting and access

Video binaries are not committed to the Git repository or placed in the Hugo static directory. They are stored as downloadable assets in versioned GitHub Releases, while the small JSON manifest remains in the repository. This avoids requiring public-site secrets or a separate object-storage account. The repository must allow the workflow token to create releases and push the manifest commit.

## Runtime requirements

The worker checks out the public Explainer Video engine, installs Node.js dependencies, Chromium, FFmpeg, Python imaging libraries, and Edge TTS. Arabic narration uses the Microsoft Edge neural voice configured in the workflow. A generation is rejected if the engine's visual readcheck or rendering step fails.

## Failure and retry behavior

The manifest is updated only after a video has rendered successfully and the release assets have been uploaded. Failed or pending renders are not shown on the site. Re-running the workflow safely skips articles whose content hash already matches the manifest; changed content is regenerated.

## Placement

Hugo injects the player immediately before a conclusion heading or a highlighted conclusion paragraph beginning with الخلاصة, الخاتمة, Conclusion, or Summary. Articles without a recognizable conclusion marker are not given a misplaced player. The generated player includes native controls, an Arabic captions track, and a transcript link.

## Engine

The renderer is based on https://github.com/doorlessai/explainer-video. The engine is a local Node.js rendering toolkit, not a hosted Markdown-to-video API. This repository supplies the article extraction, Arabic narration, scene generation, batch orchestration, and Hugo integration around that renderer.
