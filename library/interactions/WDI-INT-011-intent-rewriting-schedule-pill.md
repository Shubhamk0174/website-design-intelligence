---
id: WDI-INT-011
name: Intent-Rewriting Schedule Pill
category: interactions
epistemic_type: observed
confidence: high
complexity: low
context_tags:
  - booking
  - mobility
  - progressive-disclosure
  - links
  - hero
sources:
  - REF-31
last_updated: 2026-12-22
---

# WDI-INT-011 — Intent-Rewriting Schedule Pill

> **Epistemic Type:** `observed` — Directly verified live on REF-31 India (`Pickup now` ↔ `Schedule later` rewriting `See prices` & activity hrefs!).

## Core Metadata

1. **Unique ID:** `WDI-INT-011`
2. **Name:** Intent-Rewriting Schedule Pill
3. **Category:** `interactions`
4. **Description:** Keeps a hero booking widget ultra-compact by deferring heavy calendar/time pickers off the homepage: selecting `Pickup now` vs `Schedule later` in a 2-option popover dynamically rewrites downstream CTA `href` targets (`/looking` → `/reserve`) so users pick exact dates only once inside the booking flow.
5. **Original Reference URL(s):** REF-31 _(inspected 2026-12-22; desktop `1440×900`; analysis: `external archive (REF-31)`)_
6. **Screenshot / Visual Reference:** Not saved to disk — captured in subagent session artifacts.
7. **What Makes It Effective:** Cuts above-the-fold form height and cognitive load drastically while honoring upfront temporal intent (`Now` vs `Later`) right inside the hero.
8. **Design Principles Behind It:** Deferred complexity; real URL intent routing; compact hero ergonomics.
9. **Intended Use Cases:** Ride-hailing, food/grocery delivery, home services, telehealth, courier pickups, equipment rentals.
10. **Suitable Website Categories:** Mobility/travel, on-demand services, marketplaces.
11. **Unsuitable Use Cases:** Hotel/flight bookings where date availability directly alters price on step 0 (`WDI-CMP-003` works better there!).
12. **Accessibility Considerations:** **Keep visible on mobile too** (REF-31 hid `Pickup now` at `390×844`!); use `<button aria-haspopup="dialog" aria-expanded>` with `Escape` focus return and announce mode change via `aria-live="polite"`; ensure rewritten CTA hrefs stay **HTTPS** (REF-31 leaked `http:// reserve link` on `/ride/`!).
13. **Responsive Considerations:** Render as a compact rounded pill directly above or beside `See prices` on `<640px` so mobile users retain advance-scheduling access.
14. **Implementation Complexity:** `low` — Single state enum (`now | later`) swapping URL path/query params on submit anchors and updating button text/icon.
15. **Potential Implementation Approach:** Compact pill button opening 2-item radio popover (`Now`, `Schedule later`); selecting updates `href` of primary CTA(s) cleanly without triggering layout shift.
16. **Related Design Elements:** `WDI-CMP-014` (route-connector input pair), `WDI-CMP-003` (morphing 3-CDP search pill).
17. **Confidence Level:** `high` — Live DOM href rewrite verified before and after selection on REF-31 India.

## Originality & Adaptation Check

- **Transferable principle:** Defer heavy calendar/time inputs off the hero by toggling a 2-option intent pill that rewrites downstream booking CTA URLs (`now` vs `reserve`).
- **Source-specific expression (do NOT copy):** REF-31's `m.REF-31` URLs or exact wording.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-22 | created | Batch 3 extraction from REF-31 |
