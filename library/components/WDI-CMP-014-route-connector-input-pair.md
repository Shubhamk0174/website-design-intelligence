---
id: WDI-CMP-014
name: Route-Connector Input Pair
category: components
epistemic_type: observed
confidence: high
complexity: low
context_tags:
  - forms
  - mobility
  - booking
  - geolocation
  - combobox
sources:
  - REF-31
last_updated: 2026-12-22
---

# WDI-CMP-014 — Route-Connector Input Pair

> **Epistemic Type:** `observed` — Directly verified live on REF-31 India (`1440×900` & `390×844`; `/` D scored `100` A11y / `100` Agentic).

## Core Metadata

1. **Unique ID:** `WDI-CMP-014`
2. **Name:** Route-Connector Input Pair
3. **Category:** `components`
4. **Description:** Eliminates origin-vs-destination ambiguity by pairing two `16px/24px` autocomplete comboboxes (`Pickup` circle-dot icon + `Dropoff` square icon) linked visually by a continuous `1px` vertical route line, with an inline one-tap geolocation trigger inside the origin field.
5. **Original Reference URL(s):** REF-31 _(inspected 2026-12-22; D+M; analysis: `external archive (REF-31)`)_
6. **Screenshot / Visual Reference:** Not saved to disk — captured in subagent session artifacts.
7. **What Makes It Effective:** Mirrors the mental map of a trip (`A → B`) directly inside the form geometry—cutting input swaps and explaining field sequence without verbose helper copy.
8. **Design Principles Behind It:** Gestalt connectedness; iconic sequence differentiation (circle = start, square = stop); `16px` mobile input floor preventing iOS auto-zoom.
9. **Intended Use Cases:** Ride-hailing, courier/parcel delivery, transit routing, flight/rail booking, logistics quotes, moving estimators.
10. **Suitable Website Categories:** Mobility/travel, on-demand logistics, local delivery.
11. **Unsuitable Use Cases:** Single-location search (use `WDI-CMP-003` or simple searchbox).
12. **Accessibility Considerations:** Keep real `<label>` (or `aria-label` matching placeholder intent), semantic `role="combobox"` + `aria-autocomplete="list"` + `aria-expanded`, give the geolocation paper-plane `<button>` explicit `aria-label="Use current location"` (`≥ 40×40px` target), mark the vertical connector line `aria-hidden="true"`, and **never leave hidden Base Web helper inputs with `aria-hidden="true" tabindex="0"`** (which dropped REF-31 `/drive/` Agentic to `0`!).
13. **Responsive Considerations:** Full-width stacked pair keeping `font-size: 16px` minimum so mobile Safari never zooms into the viewport on focus.
14. **Implementation Complexity:** `low` — CSS relative container with `::before` vertical hairline spanning icon centers + two combobox inputs.
15. **Potential Implementation Approach:** Render 2 stacked input rows (`gap: 12px`, `border-radius: 8px`, `background: #f6f6f6`); draw `1px solid` connecting line `top: 28px; bottom: 28px; left: 20px;` linking the circle-dot and square glyphs.
16. **Related Design Elements:** `WDI-INT-011` (intent-rewriting schedule pill), `WDI-CMP-003` (morphing 3-CDP search pill).
17. **Confidence Level:** `high` — Live desktop + mobile verification on REF-31 India.

## Originality & Adaptation Check

- **Transferable principle:** Bind paired `Origin → Destination` `16px` comboboxes with a vertical dot-to-square route hairline and inline geolocation button.
- **Source-specific expression (do NOT copy):** REF-31's exact `#000`/`#f6f6f6` styling, `geometric display sans` fonts, or route-logo mark.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-22 | created | Batch 3 extraction from REF-31 |
