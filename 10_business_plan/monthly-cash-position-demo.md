---
aliases:
  - Monthly Cash Position Demo
tags:
  - vault/capoeira
  - type/business-plan-note
  - section/business_plan
---
# Monthly Cash Position Demo

> [!summary]
> This note adds the missing month-by-month cash view to the MVP finance stack. It is a demo cash-position layer built from the current provisional load so the model can show opening cash, operating cash flow, and closing cash across time.

## Purpose

Use this note to answer one operational question quickly:

How does cash move month by month if the current MVP assumptions hold?

## Demo Cash File

- `10_business_plan/monthly-cash-position-demo.csv`

## Reading Rule

This is demo cash logic.

It is strong enough to validate the model path for `C-19`.

It is not a substitute for later actual-history cash tracking.

## Cash Logic

For the current MVP read:

- `opening_cash` = prior month closing cash
- `operating_cash_flow` = revenue minus total operating costs minus founder draw
- `closing_cash` = opening cash plus operating cash flow

Starting assumption:

- initial opening cash = `$2,500`

## Why This Matters

The model is not decision-useful if it only shows monthly P&L.

It also needs to show:

- how much cash the school starts with
- how much cash it creates or burns each month
- whether the business is becoming safer or tighter over time

## Related Notes

- [[10_business_plan/financial-model-spec|Financial Model Spec]]
- [[10_business_plan/finance-model-build-packet|Finance Model Build Packet]]
- [[10_business_plan/finance-mvp-demo-load-2026-q2|Finance MVP Demo Load 2026 Q2]]
