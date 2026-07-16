---
aliases:
  - Booking System Integration Guide
tags:
  - vault/capoeira
  - type/note
  - section/operations
---
# Booking System Integration Guide

> [!summary]
> This is the canonical booking-system setup guide for the starter path. It defines the event structure, intake fields, reminder logic, and response automation so the founder can configure Acuity or an equivalent booking tool without improvising the funnel.

## Purpose

Turn the Monday-first offer into one working scheduling flow.

## Booking Principle

The system should present one main bookable action:

- `Book Monday Starter Path`

Everything else should support that action, not compete with it.

## Event Types

Configure the following booking objects.

### Event 1 - Monday Starter Path

Use for:

- all new students
- all cold traffic

Settings:

- visible publicly
- limited seats
- confirmation required

### Event 2 - Saturday Support Invitation

Use for:

- already-booked or already-attending starter-path students only

Settings:

- not the primary public CTA
- shared only in follow-up or student messaging

### Event 3 - Sunday Music Support Invitation

Use for:

- students already inside the path

Settings:

- support layer only
- never the first-touch booking destination

## Intake Form Fields

Keep only the fields that improve show rate or readiness.

Required:

- first name
- last name
- email
- phone
- have you trained capoeira before
- how did you hear about us

Optional:

- what made you interested in starting now

Do not ask for long narrative answers on the first booking step.

## Confirmation Sequence

### Immediate confirmation

Send automatically:

- booking confirmation
- date and time
- arrival guidance
- clothing guidance
- one line that Monday is the first step

### 24-hour reminder

Send automatically:

- class reminder
- how to arrive ready
- short reassurance for beginners

### Same-day reminder

Send automatically:

- quick confirmation
- one line of encouragement
- contact method if they are running late

## No-Show Recovery Rule

If a booked student does not attend:

- tag them `booked_no_show`
- send recovery message within 24 hours
- offer the next specific Monday

## CRM State Mapping

Tie booking states to the CRM:

- booked -> `starter_booked`
- attended first Monday -> `monday_1_showed`
- no-show -> retention alert `booked_no_show`
- completed 3 Mondays -> `readiness_pending`

## Auto-Reply Copy Rules

Every automated message should do one of three jobs:

- confirm the next step
- reduce uncertainty
- reinforce that Monday is the first entry point

Avoid:

- jargon
- multiple competing options
- generic "thanks for booking" language with no orientation

## Acuity Setup Checklist

1. create the Monday event type
2. set seat limit
3. add required intake fields
4. add confirmation email
5. add 24-hour reminder
6. add same-day reminder
7. map booked attendees into CRM
8. test one live booking flow end to end

## Close Rule

This ticket is complete when a founder can use this note to configure one real booking system without inventing the structure during setup.

## Related Notes

- [[05_marketing/public-site-booking-embed-spec|Public Site Booking Embed Spec]]
- [[07_operations/onboarding-automation-spec|Onboarding Automation Spec]]
- [[07_operations/crm-student-tracking-schema|CRM Student Tracking Schema]]
