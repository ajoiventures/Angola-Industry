---
aliases:
  - Onboarding Automation Spec
tags:
  - vault/capoeira
  - type/note
  - section/operations
---
# Onboarding Automation Spec

> [!summary]
> This note defines the onboarding automation spec within the operations moc of the Capoeira Palmares Orlando workspace.

This file defines the automation-first workflow for turning a new lead into a tracked starter, a returning student, and a retained member.

## Principle

No part of the first-30-days journey should rely on memory alone.

## Funnel State Machine

- `lead_new`
- `starter_booked`
- `starter_waiver_complete`
- `monday_1_showed`
- `monday_2_showed`
- `monday_3_showed`
- `readiness_pending`
- `student_membership_offered`
- `student_member_active`
- `tuesday_unlocked`
- `thursday_candidate`
- `thursday_unlocked`
- `at_risk`
- `reactivated`

## Workflow

### 1. Lead Capture

- capture name, phone, email, lead source, and preferred first visit
- tag the lead by source, segment, and funnel stage
- create one record of truth that can follow the student from starter to membership

### 2. Starter Booking

- send booking confirmation automatically
- send liability waiver automatically
- send calendar reminder and directions automatically
- move the lead to `starter_booked`

### 3. Pre-Class Reminder

- send day-before reminder
- send same-day reminder with what to wear, when to arrive, and how the first class works

### 4. On-Site Check-In

- use an on-site iPad or kiosk workflow for attendance check-in
- identify first-timers, active students, and unlock candidates
- update attendance and class counts automatically

### 5. Same-Night Follow-Up

- send thank-you message automatically
- include Saturday or Sunday support invitation automatically
- route no-show leads into a recovery sequence automatically
- include one orientation cue automatically: what progress looks like before the next class

### 6. Readiness Decision

- after the third Monday, automatically move the lead to `readiness_pending`
- the professor owns the readiness call
- service-level rule: readiness must be marked within 24 hours of the third Monday
- if readiness is approved, the system sends the student-membership offer automatically
- if readiness is not approved, the system automatically keeps the student in Monday-only nurture and sends the next-step coaching message
- if no decision is recorded within 24 hours, the system escalates once and defaults to Monday-only nurture until the decision is entered

### 7. Tuesday Unlock

- Tuesday unlock happens only after readiness is approved and student membership is active
- the unlock message should be sent automatically from the CRM state change

## Orientation Content Rules

The automation layer should not only handle reminders.

It should also reduce beginner confusion.

Minimum orientation content across the first-30-days sequence:

- what Monday is for
- why Tuesday is earned
- why Saturday matters
- why Sunday matters
- what a small first win looks like

## Required Data Fields

- full name
- phone
- email
- waiver complete
- lead source
- target segment
- current tier
- current level
- funnel stage
- readiness status
- Monday count
- Tuesday count
- Thursday count
- Saturday count
- Sunday count
- Zoom count

## Hardware And Software Requirements

- one on-site check-in device
- one attendance and CRM system
- one waiver system tied to student records
- one reminder and follow-up system across text, WhatsApp, or email

## Success Standard

- no new lead is untagged
- no starter attends without a follow-up path
- no Tuesday unlock depends on memory alone
- attendance and progression data are current enough to drive weekly decisions
## Related Notes

- [[Home]]
- [[07_operations/README|Operations MOC]]
- [[07_operations/gtm_kpi_dashboard_spec|GTM KPI Dashboard Spec]]
