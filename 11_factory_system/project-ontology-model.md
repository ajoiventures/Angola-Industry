---
aliases:
  - Project Ontology Model
tags:
  - vault/capoeira
  - type/note
  - section/factory_system
---
# Project Ontology Model

> [!summary]
> This note defines the current object model for the Capoeira Palmares Orlando system. It makes the project's core entities, states, and dependencies more explicit so strategy, operations, site logic, and Command Center work use the same structure.

## Purpose

The project is now too large to rely on loose nouns.

This ontology defines the main objects the system uses, what they represent, and where they appear across the vault and local site.

## Core Object Families

| Object Family | Primary Objects | What They Represent |
|---|---|---|
| Customer system | lead, starter, student, advanced practitioner, disciple, assistant, instructor candidate | the member-development pipeline |
| Class system | class, session, schedule day, gate, unlock rule, exposure requirement | the weekly operating and progression structure |
| Business system | offer, CTA, funnel stage, conversion event, retention event, KPI, capacity rule | the acquisition and operating model |
| Knowledge system | note, MOC, source card, brief, appendix, page, surface | the information architecture |
| Delivery system | ticket, workstream, score lens, status, dependency, close criterion | the Command Center implementation model |

## State Model

### Customer pipeline states

`lead -> booked starter -> showed Monday -> returned -> unlocked Tuesday -> unlocked Thursday -> retained 90 days -> advanced practitioner / disciple path`

### Ticket states

`Open -> In Progress -> Blocked -> Closed`

### Page / note status states

`canonical -> draft -> deprecated -> source -> backend -> archive`

## Relationship Model

| Relationship | Meaning |
|---|---|
| offer -> CTA | every offer should have a defined entry instruction |
| CTA -> funnel stage | each public action should map to one funnel moment |
| class -> gate | every earned class should define its access rule |
| KPI -> ticket | weak KPI performance should produce an execution ticket |
| executive note -> target note | every high-level recommendation should point to an implementation surface |
| source card -> executive claim | evidence should support synthesis, not float separately |

## Where These Objects Live

| Object | Primary Home |
|---|---|
| offer / pricing / gating | [[02_offers/README|Offers MOC]] |
| class / schedule / unlock logic | [[04_classes/README|Classes MOC]] |
| KPI / cadence / capacity | [[07_operations/README|Operations MOC]] |
| disciple / assistant / instructor progression | [[08_growth/README|Growth MOC]] |
| executive ticket / score lens / progression board | [[00_executive/00_growth_gtm_mba_founder_evaluation|Growth / GTM / MBA / Founder Evaluation]] |
| prompt interface / execution logic | [[11_factory_system/palmares-command-center|Palmares Command Center]] |

## Current Ontology Gaps

- customer states are still stronger in strategy language than in explicit tracker architecture
- page and note types are clearer than business-object types
- dependencies between KPI movement and ticket creation are still not fully formalized
- public-site objects and internal-vault objects are linked conceptually, but not yet fully modeled as one system

## Recommended Next Ontology Moves

1. define the `customer-state model` in one note with entry and exit criteria
2. define the `ticket taxonomy` by workstream and severity
3. define the `page-surface model` for operator, showcase, reference, and QA use
4. define the `KPI-to-ticket escalation model` explicitly

## Related Notes

- [[11_factory_system/palmares-command-center|Palmares Command Center]]
- [[11_factory_system/technical-ratchet-model|Technical Ratchet Model]]
- [[00_executive/00_growth_gtm_mba_founder_evaluation|Growth / GTM / MBA / Founder Evaluation]]
- [[07_operations/gtm_kpi_dashboard_spec|GTM KPI Dashboard Spec]]
