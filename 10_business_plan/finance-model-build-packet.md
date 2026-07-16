---
aliases:
  - Finance Model Build Packet
tags:
  - vault/capoeira
  - type/business-plan-note
  - section/business_plan
---
# Finance Model Build Packet

> [!summary]
> This packet turns the finance note into an execution instrument. It defines exactly what the spreadsheet must contain, what data has to be loaded, what formulas matter, and what evidence would be strong enough to call the flagship finance-grade at the current project stage.

## Purpose

Use this packet when the founder or analyst is ready to build the real finance model rather than only discuss it.

This note exists to answer:

- what tabs the spreadsheet needs
- what rows and formulas each tab should contain
- what real inputs are still missing
- what must be true before `E-01` can close honestly

## Required Workbook Tabs

| Tab | What it does | Minimum contents |
|---|---|---|
| `assumptions` | holds editable operating assumptions | prices, conversion rates, retention rates, founder-pay assumption, fixed-cost assumptions |
| `funnel` | translates leads into members | leads, booking rate, show rate, third-Monday retention, starter-to-student conversion, 90-day retention |
| `member_mix` | converts active members into MRR | student tier, full-system tier, ARPU, upgrade mix |
| `monthly_pnl` | shows monthly economic reality | revenue, fixed costs, semi-variable costs, variable costs, operating result |
| `cash_position` | shows month-by-month liquidity movement | opening cash, operating cash flow, closing cash |
| `founder_comp` | separates labor from owner surplus | founder teaching value, founder draw, surplus after founder compensation |
| `capacity` | keeps economics tied to actual room constraints | Monday seats, protected starter seats, returning-member seats, utilization pressure |
| `expansion_triggers` | shows when a second session or second site is justified | utilization threshold, demand overflow threshold, assistant-bench threshold |

## Current Workbook Artifact

The first executable workbook template now exists at:

- `10_business_plan/finance-model-template.xlsx`
- `10_business_plan/finance-history-load-template.csv`

It began as a template, not proof of completion.

It already includes:

- assumptions
- funnel
- member mix
- monthly P&L
- founder compensation
- capacity
- expansion triggers
- one monthly history-load template for actual inputs
- one provisional six-month estimated load now documented for current-stage planning
- one companion MVP cash-position layer documented in [[10_business_plan/monthly-cash-position-demo|Monthly Cash Position Demo]]

`E-01` should not close because the workbook exists alone.

It can close for current-stage planning when either of these is true:

1. a provisional estimated load is accepted and founder-reviewed for planning use
2. real monthly inputs are loaded and the workbook can withstand founder review on actuals

## Load Sequence

Use the artifacts in this order:

1. load either a provisional estimated history or real monthly history into `10_business_plan/finance-history-load-template.csv`
2. move those values into `10_business_plan/finance-model-template.xlsx`
3. test downside, base, strong, and expansion-pressure cases inside the workbook
4. hold one founder review using the questions below and write the decision into [[10_business_plan/financial-model-spec|Financial Model Spec]]

The CSV exists to make the first load easier than opening the workbook and improvising field names.

## Minimum Input Fields

### Commercial inputs

- starter-path price
- student membership price
- full-system membership price
- monthly leads by channel
- booking rate
- show rate
- third-Monday retention
- starter-to-student conversion
- 90-day retention
- referral rate

### Cost inputs

- rent or site-access cost
- insurance
- CRM / software stack
- communications / internet
- marketing spend
- assistant stipend or labor-support cost
- equipment replacement allowance
- payment-processing rate

### Founder economics inputs

- founder teaching-hours assumption
- implied founder labor value
- target founder draw
- minimum acceptable founder-compensated operating result

## Core Formula Chain

Use these as the non-negotiable core formulas:

1. `booked_starters = leads * booking_rate`
2. `starter_shows = booked_starters * show_rate`
3. `third_monday_survivors = starter_shows * third_monday_retention`
4. `new_members = third_monday_survivors * starter_to_student_conversion`
5. `stable_members = prior_members * retention + new_members`
6. `mrr = (student_members * 99) + (full_system_members * 150)`
7. `founder_comp_result = mrr - total_operating_cost - founder_comp_assumption`

If the spreadsheet does not expose those formulas clearly, it is too opaque for serious review.

## Scenario Table Standard

The workbook should always display these four scenario levels side by side:

| Scenario | Core question |
|---|---|
| Downside | does the flagship remain operational if growth underperforms? |
| Base | does the flagship become credibly viable with disciplined execution? |
| Strong | does the flagship become financially attractive before strain becomes dangerous? |
| Expansion pressure | when does success create enough seat pressure to change the operating model? |

## Real Data Still Needed

The strongest close still uses real history, but the workbook is now good enough to close the planning batch with a provisional estimated load. Real-history replacement remains the preferred next finance-proof upgrade.

## Real Data Still Needed For Later Upgrade

The workbook is now planning-usable, but the following are still needed for later actual-proof upgrade:

- actual monthly revenue history
- actual monthly spend history
- actual founder-pay assumption
- actual payment-failure / refund behavior
- actual seat-utilization observations

## Required Artifact Bundle

Before `E-01` can close, the finance layer should be able to point to all four of the following:

1. `10_business_plan/finance-model-template.xlsx`
2. `10_business_plan/finance-history-load-template.csv`
3. one updated founder-review read inside [[10_business_plan/financial-model-spec|Financial Model Spec]]
4. one month-by-month cash-position view

## Founder Review Questions

The first live spreadsheet should let the founder answer these questions in under ten minutes:

1. what member count covers the true cost base?
2. what member mix creates healthy ARPU?
3. what happens if lead flow weakens for sixty days?
4. when does founder pay become real instead of implied?
5. when does the next step become second session, not just more hope?

## Companion Interpretation Notes

Use these alongside the workbook when the finance case needs to be explained quickly:

- [[10_business_plan/investor-ready-finance-summary|Investor-Ready Finance Summary]]
- [[10_business_plan/finance-sensitivity-tornado|Finance Sensitivity Tornado]]
- [[10_business_plan/cash-preservation-protocol|Cash Preservation Protocol]]
- [[10_business_plan/monthly-cash-position-demo|Monthly Cash Position Demo]]

## Close Rule For E-01

`E-01` should close for current-stage planning when:

- the workbook exists
- one coherent six-month history layer is loaded, even if estimated
- founder compensation is separated from business surplus
- downside, base, strong, and expansion-pressure views are visible
- the founder can explain the breakeven logic without oral reconstruction

`E-01` should close for actual-proof finance rigor when:

- the workbook exists
- real monthly cost and revenue history are loaded
- founder compensation is separated from business surplus
- downside, base, strong, and expansion-pressure views are visible
- the founder can explain the breakeven logic without oral reconstruction

## Related Notes

- [[10_business_plan/financial-model-spec|Financial Model Spec]]
- [[10_business_plan/investor-ready-finance-summary|Investor-Ready Finance Summary]]
- [[10_business_plan/finance-sensitivity-tornado|Finance Sensitivity Tornado]]
- [[10_business_plan/cash-preservation-protocol|Cash Preservation Protocol]]
- [[00_executive/00_unit_economics_and_capacity|Unit Economics and Capacity]]
- [[07_operations/gtm_kpi_dashboard_spec|GTM KPI Dashboard Spec]]
- [[00_executive/00_growth_gtm_mba_founder_evaluation|Growth / GTM / MBA / Founder Evaluation]]
