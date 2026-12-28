# Review verification

## Completed for Phases 1–2

- Created local branch `2.0` from production commit `2c65086`.
- Confirmed remote `main` matched that commit and the fetched live homepage matched the local homepage byte for byte.
- Inspected the generator, source data, CSS, JavaScript, deployment workflow, page routes, document references, and asset sizes.
- Checked all local navigation, media, document paths, and HTML anchors across the 28 existing pages; no missing local targets were found.
- Inventoried all 23 existing projects and proposed six archive filters without changing their current categories or URLs.
- Documented a six-project homepage and a separate ORBITS initiative route, including development/evidence boundaries.
- Created three full desktop wireframes, three full mobile wireframes, and three mobile opening-screen excerpts in SVG.
- Exported and inspected six opening-view PNGs using the existing macOS Quick Look renderer. These PNGs show opening crops; the SVG files contain the complete layouts.
- Checked the concept board's local links, SVG syntax, tab/panel references, and JavaScript syntax. The board runs locally without dependencies or network access.
- Rechecked SHA-256 hashes against `preservation-baseline.json` to confirm existing tracked files remained unchanged.

## Limits

Browser access was unavailable, so the concept board has not been interactively tested in a browser. Native diagram rendering is not a substitute for responsive browser QA. No claim is made about current Lighthouse scores, Core Web Vitals, WCAG conformance, or external-link uptime.

A temporary Python raster-export attempt failed because of low disk space; macOS native rendering provided the preview exports instead. No rendering dependency was added to the website. No user files were deleted.

The remaining responsive, keyboard, screen-reader, contrast, reduced-motion, image/video loading, performance, and external-link checks are proposed acceptance work for Phase 5 after a design is approved and implemented.

## Branch and publication boundary

All additions are under `design/portfolio-2.0/`. Existing production content, build behavior, workflows, assets, reports, and routes are unchanged. No remote branch push, merge, manual workflow dispatch, or deployment has been performed. Approval of a design direction is required before Phase 3 begins; publishing remains a separate approval.
