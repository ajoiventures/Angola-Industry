---
aliases:
  - Public Site Analytics Implementation Guide
tags:
  - vault/capoeira
  - type/note
  - section/marketing
---
# Public Site Analytics Implementation Guide

> [!summary]
> This guide defines the measurement layer for the public site package before founder-side IDs are available. It gives the editor a ready event model for GA4 and Meta Pixel so the live site can measure booking intent the day it ships.

## Purpose

Make the public site measurable on day one.

This note exists so the live publish does not stop at copy and layout.

## Tools In Scope

- Google Analytics 4
- Meta Pixel
- Squarespace page-level code injection or header injection

## Founder-Blocked Inputs

The following values still need real owner input:

- GA4 measurement ID
- Meta Pixel ID
- real booking destination URL

Everything else in this guide is implementable now.

## Minimum Event Model

| Event | Where it fires | Why it matters |
|---|---|---|
| `view_homepage` | home page load | confirms traffic is landing on the starter-path surface |
| `view_classes_page` | classes page load | confirms readers are exploring the weekly structure |
| `click_book_monday` | any starter-path CTA click | core conversion-intent event |
| `click_view_classes` | home page secondary CTA click | measures progression-path curiosity |
| `click_email_footer` | footer email click | captures high-intent contact behavior |
| `click_instagram_footer` | footer Instagram click | captures lower-friction social interest |

## GA4 Implementation Pattern

Use a single site-wide config block and explicit click events on CTA buttons.

### Placeholder script

```html
<!-- Replace G-XXXXXXXXXX with the live GA4 measurement ID -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-XXXXXXXXXX"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'G-XXXXXXXXXX');
</script>
```

### CTA event example

```html
onclick="if (window.gtag) { gtag('event', 'click_book_monday', { page_location: window.location.href }); }"
```

## Meta Pixel Implementation Pattern

Load the base pixel once, then track booking-intent clicks as a custom event.

### Placeholder script

```html
<!-- Replace 000000000000000 with the live Meta Pixel ID -->
<script>
  !function(f,b,e,v,n,t,s)
  {if(f.fbq)return;n=f.fbq=function(){n.callMethod?
  n.callMethod.apply(n,arguments):n.queue.push(arguments)};
  if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';
  n.queue=[];t=b.createElement(e);t.async=!0;
  t.src=v;s=b.getElementsByTagName(e)[0];
  s.parentNode.insertBefore(t,s)}(window, document,'script',
  'https://connect.facebook.net/en_US/fbevents.js');
  fbq('init', '000000000000000');
  fbq('track', 'PageView');
</script>
```

### CTA event example

```html
onclick="if (window.fbq) { fbq('trackCustom', 'ClickBookMonday'); }"
```

## Squarespace Placement Rule

Use:

- header injection for the global GA4 and Meta base scripts
- per-button click handlers for the booking CTA, classes CTA, and footer contact links

Do not rely on page-view data alone.

The key system-side win is measuring booking intent, not just visits.

## Launch-Day Checks

1. load the live page and confirm GA4 fires in browser dev tools
2. click the main booking CTA and confirm `click_book_monday`
3. click the footer email and confirm contact-click event
4. confirm Meta Pixel base code loads if Meta is in use

## Close Rule

This guide is complete when an editor can:

- paste the base scripts into Squarespace
- attach events to the booking CTA and footer links
- verify that booking-intent clicks are being tracked

## Related Notes

- [[05_marketing/public-site-implementation-package|Public Site Implementation Package]]
- [[05_marketing/public-site-squarespace-publish-guide|Public Site Squarespace Publish Guide]]
- [[05_marketing/public-site-booking-embed-spec|Public Site Booking Embed Spec]]
