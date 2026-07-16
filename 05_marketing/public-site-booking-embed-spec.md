---
aliases:
  - Public Site Booking Embed Spec
tags:
  - vault/capoeira
  - type/note
  - section/marketing
---
# Public Site Booking Embed Spec

> [!summary]
> This note defines the booking section implementation for the live public site once the real scheduling link is available. The target state is a Monday-first booking surface that can accept either a button-to-booking-page flow or an inline Acuity embed.

## Purpose

Make the `#book` section publish-ready before the founder supplies the final booking URL.

## Recommended Booking Rule

Use one primary booking path:

- `Book Monday Starter Path`

Do not offer multiple equal booking routes at the top of the funnel.

## Booking Modes

### Mode A: direct button

Use this if the live platform or owner wants the simplest publish path.

- CTA text: `Book Monday Starter Path`
- destination: real booking URL
- open in same tab if possible

### Mode B: inline Acuity embed

Use this if the owner wants fewer clicks and the booking tool is Acuity Scheduling.

- keep the same CTA above the embed
- scroll the user into the inline widget
- pre-frame the embed with one short line of reassurance

## Booking Section Copy

Recommended live copy:

- eyebrow: `Ready to begin`
- headline: `Book the Monday-first starter path`
- support line: `Reserve your place in Monday training and start with structure.`

## Acuity Embed Pattern

```html
<section id="book" class="footer-card">
  <div>
    <span class="eyebrow">Ready to begin</span>
    <h3>Book the Monday-first starter path.</h3>
    <p class="muted">Reserve your place in Monday training and start with structure.</p>
  </div>

  <div class="acuity-wrap">
    <!-- Replace the src value with the real Acuity embed URL -->
    <iframe
      src="https://app.acuityscheduling.com/schedule.php?owner=XXXXXXXX"
      title="Book Monday Starter Path"
      width="100%"
      height="900"
      frameborder="0">
    </iframe>
  </div>
</section>
```

## Form Fields To Keep

If the booking tool supports intake questions, keep only what improves show-up or class fit:

- first name
- last name
- email
- phone number
- prior capoeira experience: yes / no
- how did you hear about us

Do not overload the first booking step with long narrative questions.

## Reminder Sequence

Minimum reminder set:

1. immediate confirmation
2. 24-hour reminder
3. same-day reminder

Each reminder should restate:

- Monday is the first step
- what to wear
- arrival timing
- that beginners are welcome

## Fallback If Embed Is Not Allowed

If Squarespace or the page layout makes embeds awkward:

- keep the `#book` section
- use the primary button only
- place one short expectation-setting paragraph beneath it

The important thing is not the widget.

The important thing is that every public CTA resolves to the same Monday-first action.

## Close Rule

This spec is complete when the editor can:

- wire the real booking URL into every booking CTA
- choose button-only or embed mode
- keep the public message aligned with the starter-path offer

## Related Notes

- [[05_marketing/public-site-implementation-package|Public Site Implementation Package]]
- [[05_marketing/public-site-analytics-implementation-guide|Public Site Analytics Implementation Guide]]
- [[05_marketing/public-site-squarespace-publish-guide|Public Site Squarespace Publish Guide]]
