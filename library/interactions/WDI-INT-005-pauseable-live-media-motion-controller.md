---
id: WDI-INT-005
name: Pauseable Live-Media & Reduced-Motion Controller
category: interactions
epistemic_type: derived
confidence: high
complexity: low
context_tags:
  - accessibility
  - reduced-motion
  - wcag-2-2-2
  - video
  - live-data
sources:
  - REF-23
  - REF-13
  - REF-16
  - REF-20
  - REF-05
  - REF-07
  - REF-35
  - REF-38
  - REF-44
last_updated: 2026-12-22
---

# WDI-INT-005 — Pauseable Live-Media & Reduced-Motion Controller

> **Epistemic Type:** `derived` — Abstracted across **6 independent `[OBS]` sites** spanning space/public-sector (REF-23), productivity SaaS (REF-13), fintech live FX (REF-16), music marketing (REF-20), consumer hardware (REF-05), and retail (REF-07).

## Core Metadata

1. **Unique ID:** `WDI-INT-005`
2. **Name:** Pauseable Live-Media & Reduced-Motion Controller
3. **Category:** `interactions`
4. **Description:** A unified accessibility pattern ensuring every auto-playing ambient video, looping UI demo frame, carousel, or auto-updating live data table/chart exposes a visible, keyboard-accessible `Pause`/`Play` toggle (`aria-pressed`) synchronized automatically to `prefers-reduced-motion: reduce`, plus a timestamp for live feeds.
5. **Original Reference URL(s):**
   - REF-23 _(live-verified `prefers-reduced-motion: reduce` auto-pausing `hero-loop.mp4` + `aria-pressed` flip!)_
   - REF-13 _(Pause/Resume control across looping marketing frames)_
   - REF-16 _(auto-updating FX rate table w/ timestamp, keyboard cue & `Pause` toggle)_
   - REF-20 _(`Pause video` on hero glyph montage)_
   - REF-05 & REF-07 _(Batch 1 universal Pause pills & video replay)_
6. **Screenshot / Visual Reference:** Not saved to disk — verified live via DevTools emulation and snapshots.
7. **What Makes It Effective:** Satisfies WCAG 2.2.2 (Pause, Stop, Hide) and vestibular safety without stripping ambient energy for users who opt into motion—and prevents jittering numbers while reading live FX/price tables.
8. **Design Principles Behind It:** User agency over motion; WCAG 2.2.2 + 2.3.3 compliance; progressive enhancement; honest live-data timestamping.
9. **Intended Use Cases:** Ambient video heroes, looping SaaS product animations, auto-rotating promo carousels, live currency/stock/telemetry feeds.
10. **Suitable Website Categories:** Universal across media, SaaS, fintech, public-sector, ecommerce, and creative sites.
11. **Unsuitable Use Cases:** Static pages with zero video/looping/polling (no button needed—zero motion beats fake toggles).
12. **Accessibility Considerations:** Use native `<button type="button" aria-pressed="...">` with clear verb label flipping (`"Pause background video"` ↔ `"Play background video"`); initialize state from `window.matchMedia('(prefers-reduced-motion: reduce)')`; **reserve a non-overlapping corner safe zone** on mobile (fix REF-20's overlap with hero legal text!).
13. **Responsive Considerations:** Maintain `≥ 40×40px` touch target (`44–50px` ideal as in REF-23's `50×50px` control) inside dedicated bottom/media margin so copy never wraps behind it at `390px`.
14. **Implementation Complexity:** `low` — ~20 lines of vanilla JS binding `<video>`/`requestAnimationFrame`/polling interval to `matchMedia` listener + button `aria-pressed`.
15. **Potential Implementation Approach:** Listen to `change` event on `prefers-reduced-motion: reduce`; pause media/timers automatically if matched; store user manual override cleanly; for live data tables, display `"Updated HH:MM UTC"` beside the Pause button and pause DOM swaps cleanly without losing scroll position.
16. **Related Design Elements:** `WDI-INT-007` (muted video boxed caption overlay), `WDI-VIS-007` (brand-glyph video mask hero).
17. **Confidence Level:** `high` — **6** independent `[OBS]` verifications including live DevTools `prefers-reduced-motion: reduce` test on REF-23.

## Originality & Adaptation Check

- **Transferable principle:** Pair every >5s ambient loop or auto-updating feed with a `prefers-reduced-motion`-synced `Pause`/`Play` button in a non-overlapping safe zone.
- **Source-specific expression (do NOT copy):** Source video assets, specific `50px` circle styling, or brand labels.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-22 | created | Derived `[DER]` during Post-Batch 2 synthesis across 6 independent sites |

---

## Batch 4 Enrichment (2026-12-22)

Enriched with REF-35 (`checkbox "Enable animation"` logo marquee pause), REF-38 (`"Stop automatic slide show"`), and REF-44 (`@media (prefers-reduced-motion: no-preference)` token gating). Counter-lesson: REF-41 (`10–22` `.mp4` streams, zero pause buttons) & REF-45 successor autoplay HLS videos.
