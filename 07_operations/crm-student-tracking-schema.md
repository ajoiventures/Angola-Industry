---
aliases:
  - CRM Student Tracking Schema
tags:
  - vault/capoeira
  - type/note
  - section/operations
---
# CRM Student Tracking Schema

> [!summary]
> This is the canonical student CRM schema for the flagship. It defines the minimum records, fields, lifecycle stages, attendance events, and trigger rules needed to manage the school as an operating system rather than a memory-based room.

## Purpose

Give the founder one student data model that can hold:

- lead capture
- starter-path attendance
- progression unlocks
- retention triggers
- disciple-watchlist visibility

## Reading Rule

If a field does not change a real decision, do not track it.

If a decision depends on memory but has no field, add the field.

## Core Record Objects

Use five linked record types:

1. `person`
2. `attendance_event`
3. `progression_status`
4. `retention_alert`
5. `lead_source_touch`

## Person Record

One row per real person.

| Field | Type | Purpose |
|---|---|---|
| `person_id` | text | stable unique ID |
| `first_name` | text | contact and room use |
| `last_name` | text | contact and billing use |
| `display_name` | text | preferred room-facing name if different |
| `email` | text | follow-up and reminders |
| `phone` | text | reminders and retention outreach |
| `city_area` | text | local geography read and travel-friction check |
| `lead_source_primary` | enum | first-touch source |
| `lead_source_detail` | text | campaign, partner, referral name, or keyword |
| `first_contact_date` | date | funnel timing |
| `first_monday_booked_date` | date | starter-path conversion timing |
| `first_monday_attended_date` | date | activation timing |
| `current_stage` | enum | current lifecycle stage |
| `membership_type` | enum | current plan or none |
| `membership_start_date` | date | paid-start timing |
| `membership_end_date` | date | churn / pause timing if relevant |
| `instructor_notes_summary` | text | short current operating note |

### Current-stage enum

- `lead`
- `booked_starter`
- `starter_active`
- `student_active`
- `paused`
- `inactive`
- `disciple_watchlist`

## Attendance Event Record

One row per attended or missed class event that matters operationally.

| Field | Type | Purpose |
|---|---|---|
| `attendance_id` | text | stable unique event ID |
| `person_id` | text | join back to person |
| `session_date` | date | event timing |
| `session_type` | enum | Monday, Tuesday, Thursday, Saturday, Sunday, Zoom |
| `status` | enum | booked, attended, no_show, cancelled |
| `coach_owner` | text | who ran or reviewed the event |
| `notes` | text | short contextual note if needed |

### Session-type enum

- `monday_starter`
- `tuesday_foundations`
- `thursday_game`
- `saturday_roda`
- `sunday_music`
- `wednesday_zoom`

## Progression Status Record

One row per person, updated whenever a gate changes.

| Field | Type | Purpose |
|---|---|---|
| `person_id` | text | join key |
| `monday_count` | number | first gate count |
| `tuesday_unlocked` | yes/no | earned progression signal |
| `tuesday_unlock_date` | date | timing of unlock |
| `thursday_unlocked` | yes/no | deeper progression signal |
| `thursday_unlock_date` | date | timing of unlock |
| `music_exposure_count` | number | Sunday and song continuity |
| `roda_exposure_count` | number | Saturday and room integration |
| `current_level_band` | enum | current development band |
| `disciple_watchlist_flag` | yes/no | early leadership visibility |
| `assistant_watchlist_flag` | yes/no | later bench visibility |
| `last_progress_review_date` | date | latest formal check |

### Current-level-band enum

- `starter`
- `foundation`
- `integrating`
- `game_ready`
- `disciple_track`

## Retention Alert Record

One row per triggered intervention.

| Field | Type | Purpose |
|---|---|---|
| `alert_id` | text | stable unique ID |
| `person_id` | text | join key |
| `trigger_date` | date | when the rule fired |
| `trigger_type` | enum | what went wrong |
| `risk_level` | enum | yellow or red |
| `required_action` | text | exact next action |
| `owner` | text | named follow-up owner |
| `due_date` | date | when the action must happen |
| `resolved_date` | date | closure proof |
| `resolution_note` | text | what happened |

### Trigger-type enum

- `booked_no_show`
- `first_week_drop`
- `two_week_lapse`
- `four_week_lapse`
- `starter_stall`
- `member_payment_pause`

## Lead Source Touch Record

Use this only when channel detail will change spending or messaging decisions.

| Field | Type | Purpose |
|---|---|---|
| `touch_id` | text | stable unique ID |
| `person_id` | text | join key |
| `touch_date` | date | source timing |
| `channel` | enum | source bucket |
| `campaign_name` | text | ad, post, partner, or event identifier |
| `touch_role` | enum | first touch, booked via, referred by |

### Channel enum

- `instagram`
- `website`
- `referral`
- `google_business`
- `partner`
- `event`
- `direct`

## Minimum Founder Dashboard Fields

At minimum, the founder should be able to filter:

- all `booked_starter` people without `first_monday_attended_date`
- all `starter_active` people with fewer than `3` Mondays
- all people eligible for `tuesday_unlocked = yes`
- all `two_week_lapse` and `four_week_lapse` alerts still open
- all `disciple_watchlist_flag = yes`

## Trigger Rules

### Funnel triggers

- booked but missed first Monday -> create `booked_no_show` alert within 24 hours
- attended first Monday but no second attendance in 10 days -> create `first_week_drop`
- completed 3 Mondays and met readiness standard -> review for Tuesday unlock

### Retention triggers

- no attendance for 14 days while active -> create `two_week_lapse`
- no attendance for 28 days while active -> create `four_week_lapse`
- paid member paused or card issue appears -> create `member_payment_pause`

### Leadership triggers

- consistent attendance plus music participation plus beginner welcome behavior -> set `disciple_watchlist_flag = yes`

## Minimum Weekly Update Rhythm

- Monday night: update new bookings and first-attendance outcomes
- Friday review: update progression status and open retention alerts
- Month end: clean stale inactive records and confirm stage accuracy

## First Tooling Rule

This schema can live in:

- Airtable
- Notion database
- Google Sheets
- a light CRM

The tool matters less than the consistency.

The first win is not software sophistication.

The first win is no longer losing student-state information in the founder's head.

## Close Rule

This ticket is operational when:

1. every active student can be placed into the schema
2. weekly review can filter open alerts and progression gates
3. the founder can tell who is at risk, who is ready, and who is moving

## Related Notes

- [[07_operations/gtm_kpi_dashboard_spec|GTM KPI Dashboard Spec]]
- [[07_operations/weekly-operating-rhythm-sop|Weekly Operating Rhythm SOP]]
- [[07_operations/q3-2026-okr-framework|Q3 2026 OKR Framework]]
- [[07_operations/student-progression-tracker|Student Progression Tracker]]
- [[07_operations/retention-playbook|Retention Playbook]]
