---
aliases:
  - GTM KPI Dashboard Spec
tags:
  - vault/capoeira
  - type/note
  - section/operations
---
# GTM KPI Dashboard Spec

> [!summary]
> This is the canonical KPI control note for the operating system. It defines the weekly review rhythm, metric definitions, owners, exception rules, and the escalation path from signal to action.

## Implementation Status

This note is now the single operating source of truth for KPI management.

Implemented in this pass:

- defined weekly KPI review owner structure
- defined meeting cadence and agenda
- defined minimum report pack
- defined traffic-light exception rules
- defined ticket escalation path from KPI signal to operating action

## Objective

Track the few numbers that reveal whether the GTM system is working commercially as well as operationally.

## Definitions First

- `Qualified lead`: a real inbound person with valid contact info and clear intent to explore the starter path
- `Starter booking`: a booked 30-Day Starter Path entry, not a casual inquiry
- `Active paying member`: any student on a current paid monthly plan

## KPI Definitions

| KPI | Definition | Review cadence | Owner |
|---|---|---|---|
| Leads | all new inbound inquiries from social, site, referral, or partner channels | weekly | marketing |
| Qualified leads | inbound inquiries that meet the minimum contact and intent standard | weekly | marketing / ops |
| Cost per lead | total acquisition spend divided by all new leads | weekly | marketing |
| Cost per booked starter | total acquisition spend divided by starter bookings | weekly | marketing |
| Starter booking rate | booked starters divided by qualified leads | weekly | marketing / sales |
| Starter show rate | first Monday attendees divided by booked starters | weekly | ops |
| Second-visit rate | people who return after first Monday divided by first Monday attendees | weekly | ops |
| Third-Monday completion | people who complete three Mondays divided by first Monday attendees | weekly | ops |
| Starter-to-student conversion | new student memberships divided by completed starter-path students | weekly | sales / ops |
| Tuesday unlock rate | students who unlock Tuesday divided by new student members | weekly | instructor |
| Thursday unlock rate | students who unlock Thursday divided by Tuesday-active students | monthly | instructor |
| 90-day retention | students active at day 90 divided by new paid students | monthly | ops |
| Active paying members | students on live monthly memberships | monthly | ops |
| ARPU | total monthly recurring revenue divided by active paying members | monthly | strategy / ops |
| Referral rate | new leads sourced from referral divided by total new leads | monthly | marketing |
| Channel payback view | starter-to-student value generated versus channel spend by source | monthly | strategy |
| Disciple-candidate count | advanced practitioners in formal service or leadership development | quarterly | instructor |

## Target Bands

Use these planning targets until real data replaces them.

- starter booking rate: 40-50%
- starter show rate: 70-80%
- third-Monday completion: 60-70%
- starter-to-student conversion: 60-75%
- Tuesday unlock rate: 65-80%
- Thursday unlock rate: 40-60%
- 90-day retention: 65-75%
- referral rate: 20-30%

## Weekly Review Cadence

### Standard meeting

- frequency: `weekly`
- day: `every Friday`
- duration: `30 minutes`
- owner: `founder / professor`

### Required attendees

- founder / professor
- operations owner, if separate
- marketing support, if active that week

If the founder is still the only consistent operator, the review still happens. The point is to create rhythm before the team is large.

## Minimum Weekly Report Pack

Every weekly review should include the following numbers in one view:

- leads
- qualified leads
- starter bookings
- starter show rate
- second-visit rate
- third-Monday completion
- starter-to-student conversion
- Tuesday unlock count
- Monday utilization
- Monday waitlist count

### Monthly carryover metrics

Review these monthly, but keep them visible:

- 90-day retention
- active paying members
- ARPU
- referral rate
- channel payback view

## Traffic-Light Rules

### Green

- metric is inside target band
- no escalation needed

### Yellow

- metric is below target for `2 consecutive review periods`
- owner must name cause and next action

### Red

- metric is materially below target
- or below target for `3+ periods`
- or creates risk to capacity, conversion, or retention

Red metrics require a named intervention owner and a next review checkpoint.

## Weekly Review Agenda

1. Open with Monday intake and capacity
2. Review funnel conversion from lead to first Monday
3. Review early retention from first Monday to third Monday
4. Review unlock progression into Tuesday
5. Identify one intervention to improve the system next week

## Required Weekly Questions

- Did Monday serve as an intake engine or get absorbed by recurring attendance?
- Which channel produced the best qualified leads?
- Where did the most serious leak happen this week?
- Which students need a readiness, retention, or reactivation action?
- What one change next week most improves third-Monday completion?

## Exception Handling

### If starter show rate drops

- review booking confirmation process
- review reminder timing
- review offer clarity

### If third-Monday completion drops

- review Monday class experience
- review follow-up quality
- review whether Tuesday unlock expectations are clear

### If Tuesday unlock rate drops

- review readiness calls
- review whether students are being held in Monday too long
- review class coaching clarity

### If Monday utilization spikes

- review protected starter-seat usage
- review waitlist pressure
- review whether recurring students should be moved toward Tuesday-first attendance

## KPI To Ticket Logic

When a KPI remains yellow or red, it should create a management action, not just a note.

### Action outputs can include:

- update a class SOP
- change Monday seat allocation
- tighten sales follow-up
- change site or CTA language
- trigger a reactivation campaign
- escalate a ticket in [[00_executive/00_growth_gtm_mba_founder_evaluation|Growth / GTM / MBA / Founder Evaluation]]

## Weekly Review Questions

- Where did qualified leads come from?
- Which channel is cheapest and which one converts best?
- Which step leaked the most this week?
- Which student cohort is at risk right now?
- Which action this week most improves third-Monday completion?

## Dashboard Principle

If a KPI has no owner, no denominator, or no review cadence, it is not being managed.

If a KPI miss creates no action, it is not an operating system.
## Related Notes

- [[Home]]
- [[07_operations/README|Operations MOC]]
- [[00_executive/00_growth_gtm_mba_founder_evaluation|Growth / GTM / MBA / Founder Evaluation]]
- [[00_executive/00_unit_economics_and_capacity|Unit Economics and Capacity]]
