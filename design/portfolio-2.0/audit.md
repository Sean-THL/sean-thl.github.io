# Phase 1 — repository and website audit

Audit date: 28 December 2026. Checkout: `sean-thl.github.io`. Baseline: `2c65086a7b4137236d1e128143d59308a0a49961`.

## Findings that shape the redesign

The content already supports a substantial engineering portfolio. The presentation currently gives a long list of projects nearly equal weight, while evidence, individual roles, and project status are harder to scan. Portfolio 2.0 should improve selection and reading order rather than add more introductory prose.

The live homepage was retrieved successfully and matched the checked-out HTML byte for byte. Remote `main` matched the baseline commit. Browser automation was unavailable, so this is a source, content, asset, and HTTP audit rather than a completed visual or Lighthouse audit.

## Architecture to retain

| Component | Current implementation | Reuse decision |
| --- | --- | --- |
| Content | `content.json`, including projects, publications, experience, education, news, personal interests, and three résumés | Keep as the editorial source of truth; extend additively |
| Build | `build.py`, Python standard library only | Keep static generation and GitHub Pages compatibility |
| Rendering | Shared helpers for navigation, project cards, galleries, reports, and technical tables | Retain behavior; refactor into small template functions after design approval |
| Styling | `style.css`, 22.5 KB uncompressed | Replace accumulated overrides with scoped tokens and components during implementation |
| Interaction | `script.js`, 1.2 KB uncompressed | Reuse theme persistence and local category filtering |
| Deployment | `.github/workflows/pages.yml`, builds on pushes to `main`; manual dispatch also exists | Leave untouched; do not dispatch a workflow from this branch |
| Documents and demonstrations | Existing `assets/` and `videos/` | Preserve originals and download URLs; create optimized display derivatives only when implementing |

The current build writes generated pages directly into the repository root. Do not run a redesigned build against production paths until Phase 3. No framework, package manager, backend, analytics system, or hosted platform migration is needed.

## Content and asset inventory

- 28 HTML pages: homepage, About Me, project archive, 23 project pages, and two company pages.
- 11 homepage selected projects; the brief calls for six, including the new ORBITS 001 project.
- Five entries under Research & Publications: one arXiv preprint, one manuscript in preparation, and three research-project entries. These are different statuses and should remain visibly distinct.
- Two industry experiences, four research experiences, two education entries, and three résumé downloads.
- 96 asset files totaling approximately 90.4 MB, plus 10 videos totaling 22.1 MB. These are repository totals, not initial page-transfer measurements.
- Nine project pages already have report-linked technical sections. Others use research-question/contribution/status sections or prose overviews.

The complete URL, asset, document, and proposed category inventory is in `content-inventory.json`. No project is removed. With ORBITS 001, the planned archive will contain 24 projects.

## What works

The site already has descriptive image alternatives, a skip link, keyboard focus styles, responsive breakpoints, local theme persistence, and filter buttons with pressed state. The archive and case-study URLs are stable. The report-backed pages distinguish important evaluation scopes, including simulation validation versus physical testing.

All local navigation, asset paths, report links, and HTML anchors across the 28 pages resolved in the static audit. This does not establish that every third-party URL remains reachable.

## Issues and proposed priorities

| Priority | Observed issue | Proposed response |
| --- | --- | --- |
| High | Sidebar identity, biography, news, and publications precede the featured work; 11 projects produce a long reading path | Introduce a concise hero and six ordered projects immediately below it |
| High | Project visuals are constrained to roughly 280 px columns; many concept images include their own oversized titles | Use larger media, external HTML titles, and actual experiment figures where available |
| High | Detail pages show galleries before problem, contribution, and evidence | Put a concise role/status/results summary near the top, then a technical narrative |
| High | Publication list mixes papers, in-preparation work, and ongoing projects | Separate Published & Preprints, Manuscripts in Preparation, and Ongoing Research within one section |
| High | GNN page remains an early-stage description; featured individual/team roles are not equally documented | Reconcile with approved public presentation evidence in Phase 4; do not invent outcomes or individual ownership |
| Medium | CSS contains repeated layout/type rules, desktop `white-space:nowrap`, and global `zoom:.9` | Consolidate components; replace zoom with deliberate dimensions and wrapping while retaining the preferred visual density |
| Medium | Four homepage videos autoplay, including below-fold projects | Use posters on overview cards; play on request or only when visible, with reduced-motion and data-saving fallbacks |
| Medium | 20 of 21 homepage images lack explicit HTML width and height | Supply dimensions/aspect ratios to reduce layout shift; reserve hero media space |
| Medium | Large PNGs and PDFs; a 2.97 MB SVG embeds raster images as base64 | Keep source files, use responsive image derivatives, and avoid unnecessary data-URI duplication |
| Medium | All pages share one meta description; no canonical, Open Graph metadata, sitemap, or robots file found | Add per-page titles/descriptions, verified social images, canonical URLs, sitemap, and robots metadata in implementation |
| Medium | Google Fonts loads through CSS `@import` | Use a system stack or one licensed, self-hosted font with a robust fallback; no multiple font families required |
| Medium | Contrast and touch-target sizes vary among small gray labels, captions, and controls | Use semantic tokens, test WCAG AA contrast, and maintain readable body text and accessible controls |

## Evidence and confidentiality boundaries

| Featured work | Reusable evidence | Boundary for the redesign |
| --- | --- | --- |
| SEAMLiS | Existing architecture/comparison graphics, preprint URL, team project/video link, ROS/Crazyflie contribution description | Attribute framework-wide results to the team. An external video link is not a locally available video |
| 3DGS Visual Autonomy | Public presentation, reconstruction and validation figures, flight-lab image; 90/100 simulation validation completions | State guards, split, and simulation scope; hardware transfer is future work |
| Cooperative Aerial Transport | Existing simulation clips/posters, final presentation, hierarchical controller timings | Simulation evidence; no rescue mission or physical payload deployment claim |
| Uncertainty-Aware DINO-WM | Final report, evaluated pipeline, two separate benchmark studies | Preserve sample sizes and the success/contact-duration tradeoff; do not collapse the two protocols |
| GNN-Based r-Robustness | Existing concept illustrations, current research description, relevant public presentation | Concept illustrations remain labeled. Reconcile exact experiments before promoting quantitative results |
| ORBITS 001 | User brief: independent urban airspace intelligence simulator in development | No supplied demo, performance data, hardware, customers, collaborators, funding, or publication |

Apple and Bellwether pages remain high-level. No new company documents, internal screenshots, model files, test recipes, dimensions, or unreleased product details should be imported. Existing aggregate metrics are already public but can be omitted from the hero; factual role labels are sufficient there.

## Delivery boundary

Only files under `design/portfolio-2.0/` are added for this review. `preservation-baseline.json` records SHA-256 hashes of all baseline tracked files so unchanged production content can be verified. There is no homepage replacement, source-data migration, asset recompression, URL rewrite, workflow run, or deployment in Phases 1–2.
