---
aliases:
  - Folder And File Architecture
tags:
  - vault/capoeira
  - type/note
  - section/factory_system
---
# Folder and File Architecture

> [!summary]
> This note defines a factory-model file architecture so the Capoeira system can scale from founder notes into a maintainable institutional repository.

## Architectural Rule

Separate these layers:

1. `Doctrine and strategy`
2. `Operational specs`
3. `Execution assets`
4. `Evidence and source support`
5. `Prompts and agent instructions`
6. `Archive`

## Recommended Structure

### Doctrine and strategy

- `00_executive`
- `01_strategy`
- `10_business_plan`

### Operating model

- `02_offers`
- `03_curriculum`
- `04_classes`
- `06_sales`
- `07_operations`
- `08_growth`
- `09_franchise`
- `11_factory_system`

### Growth and public-facing assets

- `05_marketing`
- `local_site`

### Prompt and orchestration layer

- `98_prompts`

### Evidence layer

- `99_research`

### Inactive but preserved material

- `97_archive`

## Naming Rule

- executive notes stay short and decision-oriented
- strategy notes explain models and choices
- operating notes define repeatable behavior
- prompt notes define reusable instruction sets
- archive notes are never part of the primary reading path

## Scale Rule

When the system grows, do not add more top-level chaos.

Add depth inside the correct module first.

## Related Notes

- [[Home]]
- [[11_factory_system/README|Factory System MOC]]
- [[local_site/README|Local Site Builder]]
