---
aliases:
  - Mvp Student Records Demo
tags:
  - vault/capoeira
  - type/note
  - section/operations
---
# MVP Student Records Demo

> [!summary]
> This is a clearly labeled demo dataset that proves the CRM schema can hold real operating states right now. It is for MVP testing, walkthroughs, and dashboard validation. It is not live production student data.

## Purpose

Use this file to test:

- lead capture states
- starter-path progression
- Tuesday and Thursday unlock logic
- disciple-watchlist flags
- retention and follow-up filters

## Demo Dataset

Primary file:

- `07_operations/mvp-student-records-demo.csv`

## What This Proves

The CRM system now has a working MVP layer for:

- at least one booked-but-not-yet-attended lead
- at least one starter-active student
- at least one standard student member
- at least one full-system member
- at least one disciple-watchlist candidate
- at least one assistant-watchlist candidate

## Honest Rule

This file is demo data.

It unblocks MVP testing for `D-08`.

It does not replace the later live-production requirement to enter real student records.

## Suggested First MVP Checks

1. filter all `booked_starter` records
2. filter all `tuesday_unlocked = yes`
3. filter all `disciple_watchlist_flag = yes`
4. filter all `assistant_watchlist_flag = yes`
5. verify that at least one row exists in each major operating state

## Related Notes

- [[07_operations/crm-student-tracking-schema|CRM Student Tracking Schema]]
- [[07_operations/kpi-dashboard-build|KPI Dashboard Build]]
- [[08_growth/disciple-candidate-profile-template|Disciple Candidate Profile Template]]
