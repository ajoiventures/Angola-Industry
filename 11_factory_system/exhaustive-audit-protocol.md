---
aliases:
  - Exhaustive Audit Protocol
tags:
  - vault/capoeira
  - type/note
  - section/factory_system
---
# Exhaustive Audit Protocol

> [!summary]
> This note defines the full-system audit protocol for the Capoeira Palmares Orlando project. It is designed for engineering-depth review of strategy, content architecture, ontology, rendering, operational logic, QA, and system integrity.

## Standard

An exhaustive audit is not a better summary.

It is a structured inspection of:

- every major folder
- every critical note family
- every system object
- every state model
- every dependency chain
- every presentation surface
- every operational assumption that could fail at scale

## Audit Scope Layers

| Layer | What Must Be Audited |
|---|---|
| Strategy layer | diagnosis, recommendation, market model, GTM, offer logic, risk logic |
| Operating layer | classes, sales, onboarding, KPIs, capacity, staffing, disciple path |
| Business-plan layer | market proof, finance, governance, expansion, business-case synthesis |
| Knowledge-system layer | note types, MOCs, frontmatter, links, duplication, archive separation |
| Site layer | page rendering, nav architecture, reading paths, QA surfaces, search, appendix behavior |
| Factory layer | prompts, artifact chains, audit rules, ticket flows, ratchet logic, ontology clarity |

## Required Audit Dimensions

Every exhaustive audit should score and comment on all of these:

1. folder architecture
2. file architecture
3. note-type discipline
4. ontology clarity
5. state-model clarity
6. dependency clarity
7. duplication risk
8. missing artifact risk
9. executive readability
10. operator usability
11. public-site readiness
12. QA and validation readiness
13. scale fragility
14. evidence traceability
15. implementation completeness

## Granularity Rule

The audit must go deeper than folder-level comments.

It should inspect:

- individual notes
- tables
- status models
- linked dependencies
- rendering patterns
- builder assumptions
- duplicated concepts with different names
- notes that are over-abstract versus under-specified

## Engineering-Depth Audit Questions

### Object model

- what objects exist
- where are they defined
- are names stable across the system
- do object states exist explicitly
- do transitions exist explicitly

### Architecture

- where is each object controlled
- where are dependencies implicit instead of explicit
- which notes are acting as source of truth
- which notes are shadows or summaries of other notes

### Rendering and site logic

- what page patterns exist
- which pages render badly even if the note is strong
- where does layout create trust loss
- where does the builder hide or distort structure

### Execution model

- what tickets map to which files
- what files drive which scores
- what improvements are blocked by missing architecture
- what changes are cosmetic versus structural

## Required Outputs

An exhaustive audit should always produce:

1. executive findings
2. issue register by severity
3. object-model findings
4. ontology gaps
5. note-system findings
6. site/render findings
7. architecture debt list
8. duplication map
9. missing-artifact map
10. score impacts
11. remediation sequence
12. close criteria

## Audit Severity Bands

| Severity | Meaning |
|---|---|
| S1 | trust-breaking, structurally misleading, or externally dangerous |
| S2 | materially weakens system quality or scale readiness |
| S3 | important but not blocking |
| S4 | polish, hygiene, or optimization |

## Best Use Cases

- before an executive walkthrough
- before external sharing
- before packaging the site for hiring or dean review
- before major restructuring
- before claiming the project is world-class

## Related Notes

- [[11_factory_system/palmares-command-center|Palmares Command Center]]
- [[11_factory_system/project-ontology-model|Project Ontology Model]]
- [[11_factory_system/technical-ratchet-model|Technical Ratchet Model]]
- [[98_prompts/business-plan-audit-prompt|Business Plan Audit Prompt]]
