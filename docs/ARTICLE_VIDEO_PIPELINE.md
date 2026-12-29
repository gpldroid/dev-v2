# Article explainer video production plan

This document is the operational source of truth for producing and publishing explainer videos alongside the editorial article pipeline.

## Editorial-to-video lifecycle

Every new or materially updated published article in the supported sections enters the same lifecycle. Video production is automatic and does not require Markdown edits, front-matter fields, or manual CMS metadata.

1. **Topic planning:** choose a distinct search intent after reviewing the article inventory and roadmap; define the reader problem, target audience, primary query, and supporting concepts.
2. **Research and outline:** validate current facts against primary documentation and authoritative sources; prepare a practical outline that supports a clear introduction, several explanatory sections, and a recognizable conclusion.
3. **Article production:** write and review the Markdown article using `docs/CONTENT_GUIDELINES.md`. Include valid front matter, useful examples or tables where appropriate, contextual internal links, reliable references, and an educational diagram or a reasoned exception.
4. **Editorial acceptance:** confirm accuracy, originality, readability, links, accessibility, image rights, and the conclusion marker. Add the article change to `CHANGELOG.md` in the same PR.
5. **Publish the article:** merge the reviewed content and wait for the Hugo build and GitHub Pages deployment to complete successfully.
6. **Video queue discovery:** the video workflow scans published Markdown articles in `content/web-development/`, `content/artificial-intelligence/`, `content/digital-marketing/`, and `content/productivity/`. It skips drafts, unsupported/incomplete articles, and entries whose source hash already matches `data/article_videos.json`.
7. **Script and storyboard:** extract the article title, description, introduction, and up to five key section summaries before the conclusion. Generate an Arabic narration and deterministic scene layout from those article-specific points. The renderer supports `classic` and `animated_characters`; the latter displays the supplied teacher portrait with subtle speaking animation while preserving the same article-derived narration.
8. **Render and quality gate:** synthesize Arabic speech and aligned captions, generate a poster and MP4, then run the Explainer Video visual readcheck. A failed readcheck or render must not be published.
9. **Release and manifest:** publish the MP4, WebP poster, Arabic VTT captions, and transcript as assets in a unique GitHub Release. Update `data/article_videos.json` only for successfully rendered assets.
10. **Site integration and verification:** Hugo places the native video player immediately before the conclusion heading or recognized highlighted conclusion paragraph. Verify the manifest entry, release asset URLs, captions, transcript, and rendered article page after deployment.

## Batch policy and cadence

- Standard batch size: **up to three articles per run**. The workflow accepts a manual `limit` input from 1 to 10; the normal scheduled and push-triggered default is three.
- Scheduled run: daily at **02:35 UTC** (`35 2 * * *`).
- Content trigger: a push to `main` that changes Markdown under one of the four supported article sections, or changes the video generator/workflow itself.
- Manual trigger: GitHub Actions → **Generate article explainer videos** → Run workflow; leave `limit` at 3 for the standard batch.
- Selection: newest eligible article dates first, then stable file-path order. The manifest source hash prevents unchanged articles from being regenerated.
- Backlog policy: each successful run processes the next eligible articles, up to the batch limit. A scheduled run drains the backlog gradually; it is not a promise that every article will have a video immediately after publication.
- Updated article policy: a changed source hash makes the article eligible for a replacement video. The previous manifest entry remains in place until the new render and release upload succeed.

## Animated characters mode

- `animated_characters` is the default for scheduled, push-triggered, and manual runs. Manual runs can select `classic` to retain the previous text-led layout.
- Teacher portrait: `static/images/article-video-teacher.svg`, an SVG wrapper embedding the supplied WebP portrait. The generator reads this local asset and embeds it into the rendered HTML; it is not fetched from an external service.
- The teacher remains visually consistent between scenes, with gentle vertical movement, a speaking-mouth visual cue, and a speech ring. Mouth movement is an animation cue, not phoneme-level lip synchronization.
- Arabic narration, captions, transcript, Readcheck, MP4/poster rendering, release upload, and manifest fields remain unchanged.
- Manual selection: GitHub Actions → Generate article explainer videos → Run workflow → choose `animated_characters` or `classic`.

## Assets, storage, and privacy

- Video binaries are not committed to Git and are not stored under `static/uploads/` or the Hugo output tree.
- Versioned GitHub Releases hold the MP4, poster, Arabic captions, and narration transcript. The repository stores only the compact manifest.
- The workflow needs repository contents write permission to create the release and commit the manifest.
- The generator reads article source locally in the GitHub Actions runner. Do not place secrets, private data, or copyrighted third-party media into narration or rendered scenes.
- The renderer is a local Node.js toolkit based on [Explainer Video](https://github.com/doorlessai/explainer-video), not a hosted Markdown-to-video REST API.

## Production quality checklist

- [ ] The source article is published, original, fact-checked, and has a recognizable conclusion.
- [ ] Narration accurately reflects the article and excludes the conclusion section.
- [ ] Arabic voice, pacing, spelling, and technical terminology are reviewed.
- [ ] Scene text is readable in landscape and portrait readcheck outputs.
- [ ] MP4 renders successfully and has a valid duration.
- [ ] Poster, VTT captions, and transcript exist and match the narration.
- [ ] All four release asset URLs are publicly reachable.
- [ ] Manifest source hash and article URL are correct; no duplicate/stale entry is introduced.
- [ ] The article page displays the player before the conclusion, with native controls and captions.
- [ ] The published page works on mobile and desktop; no article permalink or SEO metadata changes are introduced by video generation.

## Current production baseline — 2026-12-29

- Manifest snapshot: **9 article entries** in `data/article_videos.json`.
- Every entry currently contains all seven expected metadata fields: MP4 URL, WebP poster URL, Arabic VTT URL, transcript URL, source hash, release tag, and generation timestamp.
- The nine entries reference **3 published GitHub Release tags**. GitHub's release metadata reports **12 uploaded assets per release (36 total)**, covering the four expected asset types for each article. This verifies the release asset inventory and upload state, but is not an independent HTTP download test or a confirmation that every corresponding page has been re-verified after deployment.
- Standard batch capacity: **up to 3 articles per run**; the workflow's manual input allows 1–10.
- Scheduled cadence: daily at **02:35 UTC**; qualifying content or generator/workflow pushes to `main` can also trigger a run.
- Queue state and the latest workflow execution result must be checked in GitHub Actions before describing another batch as pending, running, or complete. Do not count queued or in-progress renders as published videos.

## Implementation references

- Workflow: `.github/workflows/article-video-batch.yml`
- Generator: `.github/scripts/article-video-batch.mjs`
- Published video manifest: `data/article_videos.json`
- Player and placement: `layouts/partials/article-video.html`, `layouts/_default/single.html`
- Analytics events and consent: `assets/js/article-video-tracking.js`, `docs/GA4_GTM_SETUP.md`
