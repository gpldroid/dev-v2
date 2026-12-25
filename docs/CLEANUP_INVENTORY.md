# Cleanup inventory — v2.0.1

## Scope

Initial read-only audit of the tracked Git tree at the start of this branch.
The recursive tree response was not truncated and contained 670 blobs
(including non-source assets). This is not a count of unused files.

## Identical blobs

The following pairs have identical Git blob IDs. They are not automatically
safe to delete: the legacy directory may be retained as a historical archive.

| Archive | Current static asset |
| --- | --- |
| legacy/root-public/CNAME | static/CNAME |
| legacy/root-public/ads.txt | static/ads.txt |
| legacy/root-public/favicon.svg | static/favicon.svg |
| legacy/root-public/manifest.webmanifest | static/manifest.webmanifest |
| legacy/root-public/robots.txt | static/robots.txt |

Empty .gitkeep files also share a blob; they preserve distinct directories and
must not be removed solely because their contents match.

## Reproduce

From the repository root, run:

```sh
python3 .github/scripts/audit_duplicate_blobs.py
python3 .github/scripts/audit_duplicate_blobs.py --json
```

The script reads the Git index, not untracked files or working-tree edits.
It does not modify or delete anything. Identical content is not proof of
unused paths.

## Remaining work

- Trace references in Hugo templates, content front matter, CSS, JS, CMS
  configuration, manifests and generated output before proposing deletions.
- Preserve legacy archives, redirect destinations and public URLs unless
  their retention policy and compatibility have been verified.
- Review pinned build-time and browser dependencies against actual use;
  the JavaScript test runner uses Node built-ins, not npm dependencies.
- Compare Hugo output and run existing CI after any removal.
- Review release workflows for historical purpose before retiring any.

## Deployment and cleanup decisions

- GitHub Pages is the production deployment target. Cloudflare Workers Builds
  checks are external and are not a release gate for GitHub Pages.
- The newline-only `pages/1` file was removed as a stray artifact outside
  Hugo's source and static directories.
- Retain `legacy/` archives and redirect pages pending an explicit retention
  decision. Do not delete identical blobs based on content alone.

The original inventory change did not delete files.
