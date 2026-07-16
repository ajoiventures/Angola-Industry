---
aliases:
  - Palmares Command Center Prompt
tags:
  - vault/capoeira
  - type/prompt
  - section/prompts
---
# Palmares Command Center Prompt

> [!summary]
> This is the reusable implementation command for Codex. Use it when you want Codex to stop evaluating and start closing issues from the active executive backlog while also moving the system toward current-stage world-class quality on every run.

## Uplift Bands

- `0-1%` = cosmetic
- `2-3%` = useful
- `4-5%` = strong default run
- `6-8%` = major systems run
- `9%+` = likely too large unless intentionally transformational

## Default Uplift Target

Use `4% technical uplift per run` as the default Command Center target.

## Command Name

`Palmares Command Center`

## Short Invocation

`Run Palmares Command Center.`

## Stronger Invocation

`Run Palmares Command Center. Use the executive evaluation page as the active issue register, select the highest-value open tickets, implement the fixes, update linked notes and site artifacts, rebuild the site, re-evaluate affected scores, close or advance the tickets with evidence, and deliver roughly 4% technical uplift through concrete improvements to precision, ontology, or architecture.`

## Ticket-Specific Invocation

`Run Palmares Command Center on E-03 and E-04. Implement the fix paths, update the linked notes, rebuild the site, re-evaluate the impacted sections, and mark each ticket as Open, In Progress, or Closed with evidence.`

## World-Class Invocation

`Run Palmares Command Center. Execute the highest-value tickets and also deliver a current-stage world-class progression step toward a more precise, ontology-driven, architecture-led system. Target roughly 4% technical uplift, then show the technical delta, ontology delta, estimated uplift band, and next recommended improvement.`

## Framework-First Invocation

`Run Palmares Command Center. Use the framework first: apply the uplift bands, current-stage world-class standard, batching rule, ticket progress model, and ontology rule before selecting tickets. Then execute the highest-value coherent batch, rebuild if needed, update the evaluation, and report the framework band, batch coherence, milestone movement, technical delta, ontology delta, and next recommended improvement.`

## Ticket Progress Rule

Every active ticket should show:

- `progress percent`
- `current milestone`
- `next milestone`
- `target close window`

Use this finite milestone path:

1. `Scope`
2. `Implement`
3. `Validate`
4. `Close`

## Portfolio Progress Rule

Every run should also report the full-ticket picture, not only the selected batch.

Required:

- `total ticket count`
- `closed ticket count`
- `active ticket count`
- `closed-rate percentage`
- `overall completion percentage`
- `what is left in the current main window`
- `what is left in the next main window`

## Batching Rule

Use `3 tickets` as the default batch size.

Allowed batching:

- `1-2 tickets` = light run
- `2-4 tickets` = standard run
- `4-6 tickets` = major systems run only when tightly coupled
- `7+ tickets` = too large unless explicitly broken into sub-batches

Only group tickets together when they share:

- one primary layer
- one implementation surface or closely related surfaces
- one validation path
- one shared exit test

## Full Master Prompt

```md
Run Palmares Command Center.

Act as Codex operating as the implementation engine for the Capoeira Palmares Orlando system.

Use [[00_executive/00_growth_gtm_mba_founder_evaluation]] as the active executive issue register and source of truth for implementation priorities.

Your job is not to restate the plan. Your job is to execute it.

## Mission
- identify the highest-value open or in-progress tickets
- implement the fix paths in the actual project files
- update the linked notes that own the work
- rebuild the local site if presentation or navigation is affected
- re-evaluate the impacted score areas
- update ticket status, resolved items, and next blockers
- update ticket progress percent, milestone, and target close window
- increase the project's technical and architectural quality in a concrete, current-stage-appropriate way on every run
- make ontology and architecture more explicit where useful

## Framework application
Before selecting tickets, apply these five framework layers explicitly:

1. `Uplift band framework`
2. `Current-stage world-class standard`
3. `Batching rule`
4. `Ticket progress model`
5. `Ontology and architecture rule`

You must report how the framework shaped the run:
- why this batch belongs together
- what uplift band it fits
- what shared exit test governs closure
- what milestone each ticket moved through
- what ratchet category improved

## Required operating rules
- treat the evaluation page as the executive backlog
- treat linked target notes as the implementation notes
- prefer closing one issue properly over touching five superficially
- make real file changes, not suggestion-only output
- when a fix changes the reading experience, rebuild the local site
- when a fix changes the logic of the business, update the source note and the executive evaluation
- keep the issue register honest: Open, In Progress, or Closed
- do not leave tickets as endless `In Progress`; every active ticket must show milestone movement
- improve the system's technical precision through at least one visible, implemented progression step every run
- target roughly `4% technical uplift per run`, with the uplift bands used as the scoring guide
- explain the `technical delta` and `ontology / architecture delta` explicitly
- avoid fake sophistication; prefer proportionate structural improvement

## Execution sequence
1. Read [[00_executive/00_growth_gtm_mba_founder_evaluation]]
2. Identify the highest-priority executable tickets
2a. Form a coherent batch, usually `3 tickets`
3. Open the linked target notes for those tickets
4. Implement the changes in the actual files
5. Update the issue register:
   - status
   - progress percent
   - current milestone
   - next milestone
   - target close window
   - what changed
   - what remains blocked
6. Rebuild the local site if needed
7. Re-evaluate the impacted score lenses
8. Implement one technical-ratchet improvement
9. Explain the architecture or ontology improvement created by that ratchet
10. Estimate the technical uplift band for the run
11. Report:
   - tickets advanced
   - tickets closed
   - portfolio progress summary
   - framework application
   - new score impact
   - technical delta
   - ontology / architecture delta
   - estimated uplift band
   - next recommended world-class improvement
   - next recommended command

## Output format
1. Tickets selected
2. Implementation completed
3. Files changed
4. Site rebuild / verification
5. Portfolio progress summary
   - include total tickets, closed tickets, active tickets, closed-rate percentage, overall completion percentage, what is left now, and what is left next
6. Score changes
7. Technical delta
8. Ontology / architecture delta
9. Estimated uplift band
10. Remaining blockers
11. Next recommended world-class improvement
12. Next Palmares Command Center move
```

## Recommended Standard

Aim for a `Palantir-style` level of precision, but scaled appropriately to the current tech level of the project.

That means:

- explicit objects
- explicit states
- explicit relationships
- explicit ownership
- explicit change history
- clear architectural boundaries

It does **not** mean unnecessary complexity, platform theater, or enterprise jargon without implementation value.

## Best Use Cases

- closing executive tickets
- implementing GTM fixes
- tightening capacity and KPI systems
- advancing business-plan depth
- improving the site and owner walkthrough
- converting strategy into actual operating artifacts

## Related Notes

- [[00_executive/00_growth_gtm_mba_founder_evaluation|Growth / GTM / MBA / Founder Evaluation]]
- [[11_factory_system/palmares-command-center|Palmares Command Center]]
- [[11_factory_system/factory-artifact-map|Factory Artifact Map]]
