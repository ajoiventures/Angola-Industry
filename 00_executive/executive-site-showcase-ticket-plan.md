---
aliases:
  - Executive Site Showcase Ticket Plan
tags:
  - vault/capoeira
  - type/executive-note
  - section/executive
---
# Executive Site Showcase Ticket Plan

> [!summary]
> This note converts the site-quality critique into a delivery program. The first internal showcase wave is now closed: the site is credible for owner review, dean-level presentation, executive-team review, and hiring-showcase use.

## Mandate

The site is no longer failing because of missing strategy. It is now limited by presentation execution.

The delivery goal is not "make it prettier." The goal is to make the site:

- trustworthy at first glance
- legible under executive time pressure
- distinctive enough to feel like Capoeira Palmares
- polished enough to support hiring, partnership, and leadership review

## Program Progress

Use this block to read total showcase-ticket progress at a glance after each Command Center run.

| Metric | Current |
|---|---:|
| Total showcase tickets | 21 |
| Closed showcase tickets | 21 |
| Active showcase tickets | 0 |
| Closed-rate | 100% |
| Overall completion | 100% |
| Active-ticket completion | 100% |

## Main Left In Showcase Program

| Phase | Tickets left | What remains |
|---|---:|---|
| Structural cleanup | 0 | the spacing, sidebar, mobile, navigation, support-artifact, and table-rendering wave is now closed internally |
| Brand layer | 0 | first-wave shell identity, heading system, and typography rules are now closed internally |
| Editorial upgrade | 0 | executive editing-rule validation is now closed internally |
| Showcase packaging | 0 | first showcase route and packaging wave closed internally |
| Final QA | 0 | signoff and gate model closed for this internal wave |

## Program Structure

| Workstream | Objective | Why It Matters | Primary Owner | Progress | Current Milestone | Next Milestone | Current Status |
|---|---|---|---|---:|---|---|---|
| WS-01 Layout Rhythm | Remove random whitespace, uneven density, and broken content framing. | Visual inconsistency makes even strong thinking feel unfinished. | Site system / design | 100% | Close | Monitor only and carry later refinements through ordinary shell evolution | Closed |
| WS-02 Brand System | Build a restrained Capoeira Angola identity into the shell. | The site should feel executive and culturally grounded, not like a premium default template. | Site system / brand | 100% | Close | Monitor only and carry later refinements through ordinary shell evolution | Closed |
| WS-03 Executive Writing | Rewrite owner-facing pages to board-grade clarity. | Serious readers judge the thinking through the writing. | Executive edit pass | 100% | Close | Monitor only and carry later refinements through ordinary note evolution | Closed |
| WS-04 Showcase Mode | Package the site for dean, hiring, and executive walkthroughs. | Internal usefulness is not the same as external showcase quality. | Executive + site system | 100% | Close | Monitor only and extend later if the external public-site layer catches up | Closed |
| WS-05 Acceptance QA | Define close criteria and review gates. | Without explicit acceptance tests, polish work drifts and never really closes. | Executive + QA | 100% | Close | Monitor only | Closed |

## Ticket Breakdown

| Ticket | Workstream | Issue | Deliverable | Progress | Current Milestone | Next Milestone | Target Close Window | Close Criteria | Dependencies | Status |
|---|---|---|---|---:|---|---|---|---|---|---|
| S-01 | WS-01 | Briefing-band composition still creates uneven top-of-page density on executive notes. | Normalize summary, score, decision, and chapter spacing across `00_executive` and `10_business_plan`. | 100% | Close | Monitor only and carry later refinements through ordinary shell evolution | Closed | No obvious dead zones above the first major section on the top fifteen notes. | local site builder | Closed |
| S-02 | WS-01 | Section spacing varies too much page to page. | Create one spacing scale for page headers, `h2`, `h3`, lists, tables, and appendix blocks. | 100% | Close | Monitor only and carry mobile refinements under later QA tickets | Closed | Core notes read as one system instead of individually tuned pages. | local site builder | Closed |
| S-03 | WS-01 | Sidebar density and item rhythm still feel slightly mechanical. | Tighten sidebar typography, item spacing, active states, and section grouping. | 100% | Close | Monitor only and carry later refinements through ordinary shell evolution | Closed | Navigation feels premium and intentional instead of utility-first. | local site builder | Closed |
| S-04 | WS-01 | Table rendering is brittle when notes include aliased wiki-links or dense cells. | Harden markdown table parsing and table presentation rules. | 100% | Close | Monitor only | Closed | No broken cells on executive backlog or business-plan tables. | local site builder | Closed |
| S-05 | WS-01 | Mobile and narrower-frame reading rhythm are not yet polished enough. | Add smaller-screen spacing, sticky-rail behavior, and table-overflow rules. | 100% | Close | Monitor only and carry later refinements through ordinary shell evolution | Closed | Executive notes remain readable on narrower widths without awkward gaps. | local site builder | Closed |
| S-06 | WS-02 | Current color and heading system is too generic. | Define a restrained Capoeira Angola palette: executive navy, warm paper, muted gold, deep green, limited terracotta. | 100% | Close | Monitor only | Closed | The site has a recognizable identity without losing seriousness. | local site builder | Closed |
| S-07 | WS-02 | Heading treatment did not yet carry enough cultural signature. | Upgrade title, eyebrow, and section-heading treatments with a disciplined brand hierarchy. | 100% | Close | Monitor only | Closed | Headings feel authored and distinctive, not default. | S-06 | Closed |
| S-08 | WS-02 | Typography was credible but not yet signature-level. | Define a stronger editorial typography stack and note-by-note use rules. | 100% | Close | Monitor only | Closed | Executive notes feel like a briefing book, not a docs export. | S-06 | Closed |
| S-09 | WS-03 | The first owner-facing notes still read like strong working memos rather than white-shoe briefings. | Rewrite the first fifteen notes for sharper claims, cleaner summaries, and tighter narrative control. | 100% | Close | Monitor only and let later improvements happen through normal note evolution | Closed | A dean or executive can skim the first paragraph of each note and understand the decision. | executive layer | Closed |
| S-10 | WS-03 | Summary blocks are inconsistent in force and usefulness. | Standardize summary callouts, verdict blocks, and chapter-brief intros. | 100% | Close | Monitor only and carry later refinements through ordinary note evolution | Closed | Every top-tier note opens with a decisive, high-value summary. | S-09 | Closed |
| S-11 | WS-03 | Some notes still over-explain instead of leading with judgment. | Add executive editing rules for claim-first writing, supporting proof, and next action. | 100% | Close | Monitor only and carry later refinements through ordinary note evolution | Closed | Pages sound more like recommendations than analysis dumps. | S-09 | Closed |
| S-12 | WS-04 | The site lacks a dedicated external showcase route. | Create `Dean / Executive / Hiring` reading path with a purpose-built landing experience. | 100% | Close | Monitor only | Closed | A first-time executive visitor knows exactly what to read and why. | executive layer + local site builder | Closed |
| S-13 | WS-04 | The home page is strong as a workspace guide but not yet a high-stakes showcase. | Add an alternate or elevated landing path for showcase use. | 100% | Close | Monitor only | Closed | The home experience can support both operator use and showcase use without confusion. | S-12 | Closed |
| S-14 | WS-04 | There is no explicit packaging for job, dean, or executive-team use. | Add a review mode with a clearer promise, reading sequence, and close-out artifacts. | 100% | Close | Monitor only | Closed | The site can be sent as a deliberate executive asset, not just a shared workspace. | S-12 | Closed |
| S-15 | WS-05 | No single acceptance checklist governs polish completion. | Create a review checklist for layout, writing, branding, navigation, and executive clarity. | 100% | Close | Monitor only | Closed | Tickets close against shared criteria, not taste. | all prior workstreams | Closed |
| S-16 | WS-05 | Owner review and external-review readiness are not separated clearly enough. | Define internal-review gate and external-showcase gate. | 100% | Close | Monitor only | Closed | We know when a note is owner-ready versus dean-ready. | S-15 | Closed |
| S-17 | WS-01 | Page-to-page navigation only appears at the bottom of notes, which weakens scanability and makes long pages harder to move through. | Add previous/next navigation to both the top and bottom of note pages with consistent placement and styling. | 100% | Close | Monitor only | Closed | A reader can move forward or backward from the opening screen or the closing screen of every note. | local site builder | Closed |
| S-18 | WS-01 | Page-to-page navigation order does not consistently match the sidebar reading order. | Rebuild pager sequencing from the same ordered navigation model used by the sidebar instead of relying on a looser global published sequence. | 100% | Close | Monitor only | Closed | Previous/next navigation always follows the same reading order the sidebar presents. | local site builder | Closed |
| S-19 | WS-01 | Spreadsheet and CSV support artifacts are surfacing in navigation like primary reading notes. | Reclassify load templates, fieldwork sheets, spreadsheet wrappers, and similar support artifacts so they do not appear in the main browse path or pager flow. | 100% | Close | Monitor only and keep future support-file wrappers unpublished by default | Closed | Executive and business-plan navigation no longer treats support artifacts like briefing chapters. | local site builder | Closed |
| S-20 | WS-01 | Reader-facing pages still expose support artifacts through ordinary links when those files should stay demoted. | Remove or demote direct reader-facing links to raw CSV, Excel, and similar support files so they stay in appendix, admin, or operator-only contexts. | 100% | Close | Monitor only and keep future support-file references demoted by default | Closed | A normal reader does not encounter raw support-file links in the main reading path. | local site builder | Closed |
| S-21 | WS-01 | The Issue Register table is not fully readable in the page layout. | Improve executive-table rendering so the full Issue Register can be scanned without clipped columns, awkward overflow, or unusable horizontal behavior. | 100% | Close | Monitor only and keep the wide-table wrapper pattern as the default for dense executive tables | Closed | The Issue Register is fully readable on the evaluation page without hiding critical columns. | local site builder | Closed |

## Phase Plan

| Phase | Scope | Tickets | Output | Exit Test |
|---|---|---|---|---|
| Phase 1 | Structural cleanup | S-01, S-02, S-03, S-04, S-05, S-17, S-18, S-19, S-20, S-21 | consistent page system, stable note navigation, demoted support artifacts, and readable executive tables | The site feels visually stable, support files stay out of the main reading path, and no page undermines trust with obvious layout or navigation defects. |
| Phase 2 | Brand layer | S-06, S-07, S-08 | restrained Capoeira Angola design system | A reviewer can sense a distinct institutional identity within five seconds. |
| Phase 3 | Editorial upgrade | S-09, S-10, S-11 | rewritten executive and top business-plan notes | The first fifteen notes read like a high-level institutional briefing. |
| Phase 4 | Showcase packaging | S-12, S-13, S-14 | dean / hiring / executive review path | The site can be sent externally without apology or heavy verbal setup. |
| Phase 5 | Final QA | S-15, S-16 | acceptance gate and signoff checklist | The project has an explicit standard for "done" instead of endless polish. |

## Development Path Rule

This program should not run as endless polish.

Every ticket must move through:

1. `Scope`
2. `Implement`
3. `Validate`
4. `Close`

If a ticket stays in the same milestone for more than two Command Center runs, it should be split, re-scoped, or deprioritized.

## Close Standard

The program is complete when all of the following are true:

- no top-tier page contains distracting whitespace drift
- page-to-page navigation appears where readers expect it and follows the same logic as the sidebar
- the executive notes feel like one designed system
- the writing is concise, directional, and decision-led
- the visual identity feels distinctly Capoeira Palmares and still executive
- an external reviewer can navigate the site without oral guidance

## Related Notes

- [[00_executive/00_growth_gtm_mba_founder_evaluation|Growth / GTM / MBA / Founder Evaluation]]
- [[00_executive/executive-writing-rules|Executive Writing Rules]]
- [[00_executive/deck-spine|Deck Spine]]
- [[00_executive/README|Executive MOC]]
- [[local_site/README|Local Site Builder]]
