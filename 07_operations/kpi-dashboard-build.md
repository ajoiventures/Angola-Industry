---
aliases:
  - KPI Dashboard Build
tags:
  - vault/capoeira
  - type/note
  - section/operations
---
# KPI Dashboard Build

> [!summary]
> This is the executable dashboard layer behind the KPI spec. It defines the actual dashboard tabs, columns, formulas, thresholds, and weekly review outputs so the founder can build or maintain one working control sheet instead of only a conceptual metric list.

## Purpose

Turn the KPI framework into one workable dashboard structure.

This note answers:

- what tabs the dashboard needs
- what columns each tab should have
- which formulas matter
- how metrics turn red, yellow, or green

## Minimum Dashboard Tabs

Build four tabs:

1. `weekly_funnel`
2. `member_health`
3. `capacity_and_progression`
4. `exec_summary`

## Tab 1 - `weekly_funnel`

One row per week.

| Column | Meaning | Formula / source |
|---|---|---|
| `week_start` | Monday of that review week | manual |
| `new_leads` | all new inbound leads | count from CRM |
| `qualified_leads` | leads meeting minimum contact + intent standard | count from CRM |
| `starter_bookings` | booked starter-path entries | count from CRM |
| `starter_attended` | first Monday attendees | count from attendance |
| `second_visit_count` | attendees who returned for another session | count from attendance |
| `third_monday_count` | people who completed three Mondays | count from progression status |
| `new_student_memberships` | paid conversions | count from membership records |
| `ad_spend` | weekly acquisition spend | manual |

### Required formulas

- `qualified_lead_rate = qualified_leads / new_leads`
- `starter_booking_rate = starter_bookings / qualified_leads`
- `starter_show_rate = starter_attended / starter_bookings`
- `second_visit_rate = second_visit_count / starter_attended`
- `third_monday_completion = third_monday_count / starter_attended`
- `starter_to_student_conversion = new_student_memberships / third_monday_count`
- `cost_per_lead = ad_spend / new_leads`
- `cost_per_booked_starter = ad_spend / starter_bookings`

## Tab 2 - `member_health`

One row per month.

| Column | Meaning | Formula / source |
|---|---|---|
| `month` | reporting month | manual |
| `active_members` | current paying members | count from CRM |
| `new_members` | new paid members this month | count |
| `cancelled_members` | churned members this month | count |
| `retained_90_day_members` | members still active at day 90 | count |
| `eligible_90_day_members` | members who reached day 90 measurement window | count |
| `mrr` | monthly recurring revenue | manual or billing export |
| `referral_leads` | leads attributed to referrals | count |
| `total_leads` | all monthly leads | count |

### Required formulas

- `net_member_change = new_members - cancelled_members`
- `ninety_day_retention = retained_90_day_members / eligible_90_day_members`
- `arpu = mrr / active_members`
- `referral_rate = referral_leads / total_leads`

## Tab 3 - `capacity_and_progression`

One row per week.

| Column | Meaning | Formula / source |
|---|---|---|
| `week_start` | Monday of review week | manual |
| `monday_capacity` | total Monday seats | manual |
| `monday_attendance` | actual Monday attendance | count |
| `starter_seats_used` | Monday attendance from starter-path students | count |
| `returning_member_seats_used` | Monday attendance from existing members | count |
| `waitlist_count` | people unable to get a seat | count |
| `tuesday_unlock_candidates` | people at gate review point | count |
| `tuesday_unlocks_approved` | actual Tuesday unlocks | count |
| `thursday_unlocks_approved` | actual Thursday unlocks | count |
| `sunday_music_attendance` | Sunday participation count | count |

### Required formulas

- `monday_utilization = monday_attendance / monday_capacity`
- `starter_seat_share = starter_seats_used / monday_attendance`
- `tuesday_unlock_rate = tuesday_unlocks_approved / tuesday_unlock_candidates`

## Tab 4 - `exec_summary`

This is the founder's Friday view.

Show only:

- starter booking rate
- starter show rate
- third-Monday completion
- starter-to-student conversion
- Monday utilization
- active members
- 90-day retention
- one red / yellow / green status per KPI
- one notes column for intervention this week

## Threshold Rules

Use these starting bands.

| KPI | Green | Yellow | Red |
|---|---|---|---|
| starter booking rate | `>= 40%` | `30-39%` | `< 30%` |
| starter show rate | `>= 70%` | `60-69%` | `< 60%` |
| third-Monday completion | `>= 60%` | `50-59%` | `< 50%` |
| starter-to-student conversion | `>= 60%` | `50-59%` | `< 50%` |
| Monday utilization | `70-90%` | `55-69%` or `91-95%` | `< 55%` or `> 95%` |
| 90-day retention | `>= 65%` | `55-64%` | `< 55%` |

## Friday Review Output Rule

Every dashboard review must end with:

1. one KPI marked as the biggest leak
2. one named intervention owner
3. one follow-up date

If the dashboard does not produce an action, it is only reporting, not management.

## Suggested Sheet Logic

Conditional formatting:

- green fill for green threshold
- amber fill for yellow threshold
- red fill for red threshold

Freeze:

- top row on all tabs
- first column on summary tabs

## Close Rule

This ticket is complete when a founder can build one sheet from this note and run the Friday review without inventing formulas on the fly.

## Related Notes

- [[07_operations/gtm_kpi_dashboard_spec|GTM KPI Dashboard Spec]]
- [[07_operations/crm-student-tracking-schema|CRM Student Tracking Schema]]
- [[07_operations/weekly-operating-rhythm-sop|Weekly Operating Rhythm SOP]]
