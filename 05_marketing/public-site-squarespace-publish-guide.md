---
aliases:
  - Public Site Squarespace Publish Guide
tags:
  - vault/capoeira
  - type/note
  - section/marketing
---
# Public Site Squarespace Publish Guide

> [!summary]
> The live public site is confirmed to be Squarespace 7.1. This guide translates the final `E-03` handoff into a Squarespace-specific publish sequence.

## Evidence

The live site currently returns:

- `Server: Squarespace`
- `<!-- This is Squarespace. -->`
- `templateVersion: 7.1`

That means the final publish step should be treated as a Squarespace page-edit workflow, not as a generic web migration.

## What To Update

### Homepage

Replace the current broad brochure behavior with:

1. one Monday-first hero
2. one primary starter CTA
3. one `First 30 Days` progression block
4. one short trust / differentiation block
5. one final CTA

### Classes Page

Replace the flat schedule behavior with:

1. classes-as-progression hero
2. Monday-first ladder
3. weekly structure table or equivalent block
4. unlock logic FAQ
5. final CTA

## Squarespace 7.1 Publish Sequence

1. duplicate the current home page as a safety backup
2. duplicate the current classes page as a safety backup
3. open the live home page in edit mode
4. replace the hero section first
5. replace or add the middle progression sections
6. replace the bottom CTA
7. save without publishing until the classes page is also updated
8. open the classes page in edit mode
9. replace the top hero and schedule-first framing
10. add the progression ladder and FAQ
11. confirm CTA language matches the homepage
12. publish both pages

## Squarespace Block Mapping

Use these block types where possible:

- headline / text blocks for hero copy
- button blocks for CTA
- summary or stacked text-image sections for the path ladder
- accordion blocks for FAQ
- section backgrounds only where they support the path, not where they distract from it

## Do Not Do

- do not keep `2 week trial` as the dominant offer language
- do not leave Tuesday and Thursday looking like equal cold-entry classes
- do not publish the new homepage while leaving the old classes page intact
- do not let the final CTA drift away from the starter-path wording

## Pre-Publish Checks

- home page uses the starter-path offer
- classes page shows progression, not just schedule
- Monday is visibly the first step
- CTA wording is aligned across both pages
- mobile view is checked before publish

## Post-Publish Evidence

After publish, fill:

- [[05_marketing/public-site-launch-evidence-template|Public Site Launch Evidence Template]]

## Required Technical Companion Notes

Do not publish the page copy alone.

Use these two notes during the live update:

- [[05_marketing/public-site-analytics-implementation-guide|Public Site Analytics Implementation Guide]]
- [[05_marketing/public-site-booking-embed-spec|Public Site Booking Embed Spec]]

## Related Notes

- [[05_marketing/public-site-implementation-package|Public Site Implementation Package]]
- [[05_marketing/public-site-cms-paste-guide|Public Site CMS Paste Guide]]
- [[05_marketing/public-site-analytics-implementation-guide|Public Site Analytics Implementation Guide]]
- [[05_marketing/public-site-booking-embed-spec|Public Site Booking Embed Spec]]
- [[05_marketing/14_public-site-rollout-checklist|Public Site Rollout Checklist]]
