---
aliases:
  - Finance History Load Template
tags:
  - vault/capoeira
  - type/business-plan-note
  - section/business_plan
---
# Finance History Load Template

> [!summary]
> This note describes the monthly finance-load file used to move `E-01` from a good model design into real operating proof.

## Purpose

Use `10_business_plan/finance-history-load-template.csv` as the raw monthly intake file for:

- revenue history
- cost history
- founder draw
- founder teaching-hours assumptions
- seat-utilization observations

## How To Use It

1. duplicate the CSV or begin filling the existing template month by month
2. keep one row per month
3. load the cleaned values into `10_business_plan/finance-model-template.xlsx`
4. summarize what changed in [[10_business_plan/financial-model-spec|Financial Model Spec]]

## Why It Exists

The workbook is for scenario logic.

The CSV is for raw monthly capture.

That separation keeps the first data load disciplined instead of improvisational.

## Related Notes

- [[10_business_plan/finance-model-build-packet|Finance Model Build Packet]]
- [[10_business_plan/financial-model-spec|Financial Model Spec]]

