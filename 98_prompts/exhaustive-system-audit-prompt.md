---
aliases:
  - Exhaustive System Audit Prompt
tags:
  - vault/capoeira
  - type/prompt
  - section/prompts
---
# Exhaustive System Audit Prompt

> [!summary]
> This prompt is for engineering-depth review of the full Capoeira Palmares Orlando system. Use it when a normal strategic audit is not enough and you want object-level, architecture-level, and rendering-level findings.

## Invocation

`Run an exhaustive full-system audit. Go 100x more granular. Audit the project at strategy, operations, ontology, rendering, architecture, and dependency level.`

## Full Prompt

```md
Act as a world-class systems auditor, information architect, product architect, growth operator, and engineering design reviewer.

Audit this project as a full institutional system, not just as a strategy vault.

This audit must be exhaustive, highly granular, and engineering-deep.

## Audit Standard

Do not stop at folder-level or note-level impressions.

Audit:
- object models
- state models
- dependency chains
- note types
- duplicated concepts
- rendering logic
- page-shell patterns
- score systems
- ticket architecture
- QA logic
- business-plan completeness
- scale fragility

## Required Scope

You must inspect:
1. folder architecture
2. file architecture
3. note-type architecture
4. ontology clarity
5. state-model clarity
6. dependency clarity
7. duplication risk
8. missing artifact risk
9. executive readability
10. operator usability
11. site/render quality
12. QA and validation architecture
13. scale-readiness
14. evidence traceability
15. implementation completeness

## Required Output

Structure the audit in this order:

1. Executive findings
2. Severity-ranked issue register
3. Folder architecture findings
4. File architecture findings
5. Ontology findings
6. State-model findings
7. Dependency-map findings
8. Duplication map
9. Missing-artifact map
10. Site/render findings
11. QA / validation findings
12. Scale fragility findings
13. Recommended remediation sequence
14. Close criteria

## Severity Model

Use:
- `S1` = trust-breaking / externally dangerous / structurally misleading
- `S2` = materially weakens quality or scale-readiness
- `S3` = important but not blocking
- `S4` = polish / hygiene / optimization

## Output Rules

- Be specific and concrete
- Name the affected note, page, builder rule, or workstream
- Distinguish between conceptual weakness and implementation weakness
- Distinguish between content problems and rendering problems
- Distinguish between ontology problems and navigation problems
- Treat the project as if it may be reviewed by a dean, executive team, hiring panel, and future operators
- Do not compress the audit into a generic summary
```

## Related Notes

- [[11_factory_system/exhaustive-audit-protocol|Exhaustive Audit Protocol]]
- [[98_prompts/business-plan-audit-prompt|Business Plan Audit Prompt]]
- [[11_factory_system/palmares-command-center|Palmares Command Center]]
