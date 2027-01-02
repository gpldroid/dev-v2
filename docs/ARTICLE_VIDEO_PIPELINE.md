# Article video production plan

Video production is an optional, manual-only workflow. It is not part of the automatic article publishing lifecycle.

## Manual operation

- Open GitHub Actions → **Generate article explainer videos** → **Run workflow**.
- Choose the visual style (`animated_characters` or `classic`) and the batch limit.
- The workflow runs only after an explicit manual dispatch. It has no `schedule`, `push`, `pull_request`, or automatic article-publication trigger.
- A newly published article does not start video production.
- Keep video generation optional: operators may leave the workflow unused indefinitely.

## Assets and publishing

- The workflow continues to render Arabic narration, captions, poster, transcript, and MP4 for eligible articles.
- Video binaries remain in GitHub Releases; `data/article_videos.json` stores the published manifest.
- Hugo displays a video only when a successfully published manifest entry exists.
- Do not add video fields to article front matter or edit article Markdown to embed a player.
- A manual run is complete only after checking render/readcheck output, MP4/WebP/VTT/transcript assets, Release upload, and the manifest update.

## Separation from article automation

- The daily article workflow must never invoke this workflow.
- Article publication, article image generation, Hugo builds, and SEO checks do not trigger video production.
- Keep this workflow's `workflow_dispatch` input as the sole production trigger.
