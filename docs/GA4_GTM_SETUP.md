# GA4 and Google Tag Manager setup

The site loads the GTM container `GTM-NZ3WCC77` from the shared Hugo head partial. The container bootstrap emits the standard `gtm.js` initialization event and sets Google Consent Mode v2 defaults before loading the container.

## Consent behavior

The site's existing privacy banner remains the source of consent choices:

- Analytics defaults to denied until the visitor opts in.
- Advertising storage, ad user data, and ad personalization default to denied.
- Accepting analytics updates `analytics_storage` to granted.
- Accepting marketing updates the three advertising consent signals to granted.
- Rejecting optional cookies keeps all optional consent signals denied.
- Existing saved choices are restored when the consent script initializes.

Configure analytics tags in GTM to require `analytics_storage`. Configure advertising tags to require the relevant advertising consent types. Do not override consent from a tag or custom HTML snippet.

## Article video events

On pages with a generated explainer video, the player pushes these events to `dataLayer`:

| Event | When it fires | Extra parameter |
| --- | --- | --- |
| `article_video_start` | First playback start per page load | Article title/path and video duration |
| `article_video_pause` | Playback is paused before ending | Current playback time |
| `article_video_progress` | Playback first reaches 25%, 50%, 75%, or 90% | `video_progress` |
| `article_video_complete` | Playback reaches the end | `video_progress: 100` |

Every video event includes `article_title`, `article_path`, `video_current_time`, and `video_duration`.

## Required GTM workspace configuration

The repository can publish the container loader, consent signals, and dataLayer events. It cannot publish container tags or obtain the GA4 Measurement ID without authorized access to the Google Tag Manager and GA4 accounts.

In GTM, create and publish:

1. A Google tag using the site's GA4 Measurement ID, triggered on Initialization - All Pages. Keep its analytics consent requirement enabled.
2. Four GA4 Event tags for `article_video_start`, `article_video_pause`, `article_video_progress`, and `article_video_complete`, each triggered by a matching Custom Event trigger.
3. Pass `article_title`, `article_path`, `video_current_time`, `video_duration`, and `video_progress` as event parameters where applicable.
4. Register the parameters as event-scoped custom dimensions/metrics in GA4 if they need to be available in standard reports.

## Validation checklist

- Use GTM Preview / Tag Assistant to confirm the container initializes on the homepage and article pages.
- With analytics consent denied, confirm GA4 analytics tags do not fire.
- Grant analytics consent and confirm the Google tag fires once per page view.
- Play a video and confirm the four event types fire at the expected milestones.
- Reject optional consent and confirm analytics tags remain blocked.
- Verify events in GA4 DebugView before publishing the GTM workspace.
