# Proposed information architecture

This is a proposal for implementation after design approval. Existing routes and anchors remain valid.

## Visitor paths

- **Professor or admissions reviewer:** identity → selected research → paper/status → individual contribution → experiments → PhD CV.
- **Engineering recruiter:** identity and Apple experience → demonstrations → role and technical decisions → professional experience → robotics or mechanical CV.
- **Collaborator:** research themes → system architecture and limitations → code/report links → ORBITS initiative or contact.

## Navigation and routes

| Destination | Proposed label | URL policy |
| --- | --- | --- |
| Homepage featured work | Work | Preserve `/#projects` and `/index.html#projects` |
| Research & Publications | Research | Preserve `/#research` |
| Professional and research experience | Experience | Preserve `/#experience` |
| Independent initiative | ORBITS | Proposed new `/orbits/`; no page created yet |
| Personal interests and background | About Me | Preserve `/about/` |
| Three résumé choices | CV | Preserve `/#resume`; do not link to a single résumé by default |
| Full archive | All Projects | Preserve `/projects/` |
| Individual case studies | Project title | Preserve every `/projects/<existing-slug>/` |
| Industry work | Apple / Bellwether Industries | Preserve `/companies/apple/` and `/companies/bellwether-industries/` |
| Contact | Email | Keep visible `mailto:szlin@umich.edu`; no backend form needed |

Keep `#about`, `#news`, `#education`, and `#skills` as compatible anchors. Skills may become a compact capability line or footer section, but the existing destination must still resolve. New desktop navigation collapses to an accessible disclosure menu on small screens; CV and contact remain easy to find.

## Homepage sequence

1. **Hero.** Sean Lin; “Robotics & autonomous systems”; University of Michigan; previously Product Design Engineering at Apple. Draft introduction: “I work on safe planning, visual learning, and integrated robotic systems—from mathematical models to physical platforms.” Link CV, GitHub, LinkedIn, and email. Space robotics is an interest/independent exploration, not an implied completed deployment.
2. **Featured projects.** Exactly six, in the requested order: SEAMLiS; 3DGS Visual Autonomy; Cooperative Multi-Robot Aerial Transport; Uncertainty-Aware DINO World Models; GNN-Based r-Robustness; ORBITS 001. Each has a visual, concise problem/role statement, truthful status, and one sourced result when available. No category filters on the homepage. Link to the full archive.
3. **Research & Publications.** Compact bibliographic rows. Group preprints/publications separately from manuscripts in preparation and ongoing research. Preserve authors, status, links, and all five existing entries; do not present ORBITS as a publication.
4. **Experience.** Industry and research subsections, retaining all existing organizations and dates. Prioritize role, contribution, and linked work, with modest logos centered beside text. Protect company confidentiality.
5. **Education.** Michigan and Nottingham, including existing honours and scholarships.
6. **Selected news and contact.** Show a short current selection with access to all existing news. Place the three résumé downloads, contact details, and links nearby; retain About Me for sport and personal material.

The homepage ORBITS 001 card introduces the initiative briefly and links to its case study; `/orbits/` supplies the dedicated initiative overview. This gives ORBITS a distinct home without repeating its pitch across multiple homepage blocks.

## Case-study template

The first screen should answer: What is this? What did Sean do? What was demonstrated, and where?

1. Title, concise summary, dates/affiliation, individual role, evidence/status labels, and available resources.
2. Existing demonstration video or GIF with controls and a still-image fallback. When unavailable, use an actual architecture/result figure rather than fabricating a demo.
3. Key quantitative results with units, sample sizes, baseline, evaluation setting, source, and caveats. Do not force a metric into projects without verified quantitative evidence.
4. Research problem and motivation.
5. Individual contribution and explicit team context. Preserve the earlier TEG-SLAM preference: one combined overview/team-contribution paragraph rather than a standalone “My contribution” heading.
6. System architecture, using existing diagrams and captions.
7. Technical methodology and design tradeoffs.
8. Experimental results, with simulation and physical results separated.
9. Limitations and future work, distinct from demonstrated achievements.
10. Paper, repository, technical report, and related work links, only when available.

Use a compact in-page contents list on long case studies. Preserve original text and report links while rearranging it; lightweight archive projects may use a shorter version without empty headings.

### Additive content fields for Phase 4

Proposed optional fields: `short_title`, `status`, `evidence_types`, `individual_role`, `featured_order`, `resources`, and `key_results` (value, unit, scope, baseline, source). Existing `paragraphs`, `research_question`, `my_contribution`, `results_status`, `case_study`, `gallery`, and `documents` remain supported. A result source should identify its document explicitly rather than assume the first PDF is always the right source.

## Archive filters

Use multi-label membership rather than a single exclusive bucket:

- Planning and Control
- Perception and Robot Learning
- Multi-Robot Systems
- Mechanical Design
- Bio-Inspired Robotics
- Independent Projects

Keep an All view, visible result count with a polite screen-reader announcement, and native buttons. Use local filtering without a search service or client-side framework. Proposed membership for all 23 projects is in `content-inventory.json`; ORBITS 001 adds Independent Projects and Planning and Control. Category display names may change; slugs such as `yolov12-aerial-detection` remain unchanged even though the public title correctly says YOLOv8.

## ORBITS boundaries

**Initiative:** independent exploration of autonomous aerial and space systems.

**ORBITS 001:** urban airspace intelligence simulator, in development. This is a new entry, not a relabeling of a university project.

Dedicated page structure: current focus; proposed scope and architecture; development milestones; available code/demo when supplied; longer-term aerial/space interests. Suggested capabilities such as traffic scenarios, conflict analysis, or evaluation must be labeled planned until implemented and documented. Do not display invented maps, telemetry, quantitative results, or partner logos as evidence.

## Implementation and validation plan after approval

Retain Python/static HTML and existing Pages hosting. Refactor the generator into small render functions; introduce one token-based stylesheet rather than append another override layer. Scope mobile layouts at content-driven breakpoints, use intrinsic image sizes and responsive sources, and make media playback deliberate. Keep dark mode optional with contrast-tested tokens and a no-flash initial theme.

Phase 5 targets: no horizontal overflow at 320/390/768/1024/1440 px; keyboard-complete navigation and filter controls; reduced-motion support; body text at least 16 px; WCAG AA contrast; useful image alternatives and video labels; working local/external resource links; unique metadata and canonical URLs. Performance targets are LCP ≤2.5 s, CLS ≤0.1, and INP ≤200 ms under a documented test profile. These are acceptance targets, not current measured scores. Original PDFs remain available unchanged; display derivatives and on-demand media reduce initial loading.
