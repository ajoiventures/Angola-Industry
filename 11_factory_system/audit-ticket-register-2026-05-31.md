---
aliases:
  - Audit Ticket Register 2026 05 31
tags:
  - vault/capoeira
  - type/note
  - section/factory_system
---
# Audit Ticket Register - 2026-05-31

> [!summary]
> Implementation tickets from the full McKinsey/MBA-level audit conducted 2026-05-31. Two waves of public-site fixes are complete. The strategy and executive-document wave is now closed internally. Six items remain blocked on founder-provided real-world data.

## Ticket Status Key

- `Open` - not yet started
- `Partial` - some work done, not yet fully closed
- `Done` - implemented and verified
- `Blocked` - waiting on external input

---

## Wave 1 - Public Site HTML/CSS (All Done)

| Ticket | Issue | Fix | Status |
|---|---|---|---|
| A-01 | "What not to do" internal card on public classes page | Removed; replaced with customer-facing "How progression works" card | Done |
| A-02 | Hero headline used "should show" - uncertainty signal | Changed to "The week shows you how capoeira opens." | Done |
| A-03 | "Public CTA" eyebrow is internal label | Changed to "Ready to begin" | Done |
| A-04 | FAQ answer used internal strategy language | Rewritten in customer voice | Done |
| A-05 | No instructor identity on either page | Added Professor Peixe, Mestre No lineage, cord 2025, teaching since 2017 | Done |
| A-06 | No social proof on homepage | 3-card testimonials section added - founder must replace placeholders | Done |
| A-07 | No pricing signal | "$99/month" anchor in hero lead plus explicit pricing FAQ item | Done |
| A-08 | No real booking CTA - site looped between two pages | `#book` section plus nav "Book Monday" button on both pages | Done |
| A-09 | head missing meta description, OG tags, canonical URL | Full SEO/OG head block on both pages | Done |
| A-10 | No footer | Site footer: school name, lineage, nav links, contact placeholders, copyright | Done |
| A-11 | Mobile nav had no collapse | CSS-only hamburger toggle implemented | Done |
| A-12 | Fragile cross-page anchors | Fixed to `homepage.html#book` and `homepage.html#path` consistently | Done |

---

## Wave 2 - Public Site Refinements (All Done)

| Ticket | Issue | Fix | Status |
|---|---|---|---|
| A-09b | Missing og:image and Twitter card tags | Added `og:image`, `twitter:card`, `twitter:title`, `twitter:description`, and `twitter:image` to both pages | Done |
| A-11b | `h3` had no responsive sizing | `clamp(1.05rem, 2vw, 1.25rem)` added | Done |
| A-11c | No smooth scroll | `html { scroll-behavior: smooth }` added | Done |
| A-11d | Inline style in `classes.html` nav | Removed; `.button-sm` class added to CSS | Done |
| A-11e | "What this page does" is internal language | Changed to "How to read this" | Done |
| A-11f | Hyphens used where em-dashes needed | Public-site package punctuation normalized | Done |

---

## Strategy & Executive Documents

| Ticket | Issue | Fix | Status | Priority |
|---|---|---|---|---|
| A-13 | Changelog noise in GTM evaluation doc | Already condensed; full history in version-history note | Done | P2 |
| A-14 | No competitive landscape table | 7-category Orlando competitive table added to market model with price ranges, differentiation logic, and maintenance rules | Done | P2 |
| A-15 | Finance model had no cost stack or breakeven | Full model built from live research: 14 sources cited, cost stack, ARPU derivation, 4 breakeven scenarios, 12-month projection, and sensitivity analysis | Done | P1 |
| A-16 | Planning assumptions had no cited source | Value Creation Model baseline assumptions table now carries source / rationale attribution for every driver | Done | P2 |
| A-17 | "Angola field benchmark" paragraph repeated in 7+ docs | Canonical benchmark reading now lives in Value Creation Model; duplicate interpretations replaced with cross-links in executive, business-plan, growth, and lineage notes | Done | P3 |
| A-18 | Passive voice in executive documents | CEO Recommendation and GTM Strategy now use stronger claim-first, action-led prose and explicit close standards | Done | P3 |

---

## Founder Inputs - Live Close vs MVP State

| Ticket | What is needed for live close | Current MVP state | Status |
|---|---|---|---|
| B-01 | Real booking URL to wire into both pages | booking CTA now works through a mailto fallback to `info@capoeirapalmaresorlando.com` | Partial |
| B-02 | 2-3 real student testimonials (duration plus outcome) | placeholder quotes remain and should be replaced before live publish | Blocked |
| B-03 | Instagram handle URL for footer | footer social link is still generic until the real handle is provided | Blocked |
| B-04 | Physical address or neighborhood | neighborhood anchor now shows `College Park / Edgewater / Orlando, Florida` | Partial |
| B-05 | Real contact email | MVP contact email now displays as `info@capoeirapalmaresorlando.com` | Partial |
| B-07 | final social-share and favicon assets | `og-image.jpg` and `favicon.png` now exist in the package; final live-platform upload still remains | Partial |

---

## Progress Summary

| Category | Total | Done | Partial | Open | Blocked |
|---|---|---|---|---|---|
| Public site Wave 1 | 12 | 12 | 0 | 0 | 0 |
| Public site Wave 2 | 6 | 6 | 0 | 0 | 0 |
| Strategy / docs | 6 | 6 | 0 | 0 | 0 |
| Founder inputs | 6 | 0 | 4 | 0 | 2 |
| **Total** | **30** | **24** | **4** | **0** | **2** |

---

## Related Notes

- [[11_factory_system/palmares-command-center|Palmares Command Center]]
- [[00_executive/00_growth_gtm_mba_founder_evaluation|Growth / GTM / MBA / Founder Evaluation]]
- [[10_business_plan/cost-stack-and-breakeven|Cost Stack and Breakeven]]
- [[00_executive/00_market_model_tam_sam_som|Market Model TAM SAM SOM]]
