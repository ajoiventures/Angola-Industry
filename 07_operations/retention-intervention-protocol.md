---
aliases:
  - Retention Intervention Protocol
tags:
  - vault/capoeira
  - type/note
  - section/operations
---
# Retention Intervention Protocol

> [!summary]
> This note turns retention from a general good intention into a timed intervention ladder. It defines what to do after missed sessions, who owns the follow-up, and when a student shifts from gentle support to active rescue.

## Purpose

Make retention intervention predictable.

The question is not whether someone misses classes.

The question is what the system does next.

## Intervention Ladder

### Trigger 1 - booked but no-show

Timing:

- within 24 hours

Action:

- send a direct follow-up text
- offer the next Monday clearly
- remove ambiguity about how to re-enter

Owner:

- founder or ops owner

Close condition:

- student rebooks or explicitly declines

### Trigger 2 - no second visit within 10 days of first Monday

Timing:

- day 10

Action:

- send one encouragement message
- name the student's last positive moment in class
- invite them to the next Monday or Saturday

Owner:

- founder

Close condition:

- student attends again or gives a clear reason for delay

### Trigger 3 - two-week lapse for active student

Timing:

- 14 days without attendance

Action:

- send a direct check-in
- recommend one specific return day
- mention Tuesday, Saturday, Sunday, or Zoom if that is the better re-entry surface

Owner:

- founder or designated retention owner

Close condition:

- student attends within 7 days or a next-step plan is scheduled

### Trigger 4 - four-week lapse for active student

Timing:

- 28 days without attendance

Action:

- personal call or voice note
- state that the school wants them back
- offer one easiest-path re-entry option

Owner:

- founder only

Close condition:

- student attends, pauses formally, or exits clearly

### Trigger 5 - eight-week lapse or repeated pattern

Timing:

- 56 days without attendance or repeated churn-rescue cycle

Action:

- mark as high-risk inactive
- send one respectful closure message
- invite future return without pressure

Owner:

- founder

Close condition:

- student is reactivated or moved to inactive archive

## Message Design Rules

- be direct, not corporate
- reference the real class path
- invite one specific next action
- do not shame the student
- do not send long essays

## Re-Entry Surface Rules

Use the easiest believable re-entry path:

- Monday for beginners and stalled starters
- Tuesday for students already on the structured path
- Saturday if relationship and atmosphere are the real missing piece
- Sunday if music, belonging, or lower-pressure cultural re-entry is better
- Zoom if logistics, confidence, or schedule disruption is the real issue

## Retention Risk Flags

Escalate faster if any of these are true:

- beginner did not form one named relationship
- student has not attended Saturday or Sunday at all
- student appears unsure where they belong next
- student misses after an apparent unlock stall
- student reports schedule or confidence friction repeatedly

## Weekly Friday Review Questions

- who triggered a new two-week lapse this week
- who moved from two weeks to four weeks
- which intervention actually brought someone back
- which class surface is currently the easiest rescue path

## Minimum Log Fields

Track each intervention with:

- person
- trigger type
- trigger date
- owner
- message sent or call made
- outcome
- next check date

Use [[07_operations/crm-student-tracking-schema|CRM Student Tracking Schema]] as the canonical record model.

## Close Rule

This ticket is complete when every common attendance lapse has:

1. a timing rule
2. a named owner
3. a defined next action
4. a close condition

## Related Notes

- [[07_operations/retention-playbook|Retention Playbook]]
- [[07_operations/crm-student-tracking-schema|CRM Student Tracking Schema]]
- [[07_operations/weekly-operating-rhythm-sop|Weekly Operating Rhythm SOP]]
