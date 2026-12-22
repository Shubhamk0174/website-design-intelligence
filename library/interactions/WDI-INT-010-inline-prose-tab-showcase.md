---
id: WDI-INT-010
name: Inline Prose Tab Showcase
category: interactions
epistemic_type: observed
confidence: high
complexity: low
context_tags:
  - tabs
  - typography
  - showcase
  - editorial
  - gallery
sources:
  - REF-28
last_updated: 2026-12-22
---

# WDI-INT-010 — Inline Prose Tab Showcase

> **Epistemic Type:** `observed` — Directly verified live on REF-28 India (`REF-28`, D `100/100/100/100`).

## Core Metadata

1. **Unique ID:** `WDI-INT-010`
2. **Name:** Inline Prose Tab Showcase
3. **Category:** `interactions`
4. **Description:** Replaces boxy pill-tab bars with giant flowing display sentences (`56px w330` desktop, `36px` mobile) acting directly as inline tabs—dimming inactive sentences (`#71717a`, `~4.07:1` large-text safe!) and hot-swapping an asymmetric 3-card real-merchant showcase gallery (`wide — narrow portrait — wide`) below.
5. **Original Reference URL(s):** REF-28 _(inspected 2026-12-22; D+M iOS 17.4 UA; analysis: `references/websites/REF-28`)_
6. **Screenshot / Visual Reference:** Not saved to disk — captured in subagent session artifacts.
7. **What Makes It Effective:** Merges headline storytelling *and* interactive filtering into one effortless typographic gesture—cutting visual chrome while maintaining strong editorial drama.
8. **Design Principles Behind It:** Controls-as-content; large-scale contrast differentiation; multi-aspect visual rhythm.
9. **Intended Use Cases:** Multi-capability platform showcases, portfolio category switching, omnichannel commerce demos, feature narratives.
10. **Suitable Website Categories:** SaaS, commerce platforms, creative/brand sites, hardware storytelling.
11. **Unsuitable Use Cases:** Settings panels, dense app toolbars, or 8+ tab lists (cap at 3–4 short sentences!).
12. **Accessibility Considerations:** Mark up with `role="tablist"` + real `<button role="tab" aria-selected="true|false">` + arrow-key switching; keep inactive tab contrast `≥ 3:1` for large text (`≥ 24px`) or `≥ 4.5:1` if smaller; avoid abrupt layout jump by locking uniform gallery aspect height across tabs.
13. **Responsive Considerations:** Scale inline sentence size cleanly (`clamp(2rem, 5vw, 3.5rem)`) and stack or scroll-snap the 3-card gallery cleanly on `<768px`.
14. **Implementation Complexity:** `low` — Flex-wrap button sentence list + `aria-selected` panel state swapping gallery cards with subtle `150–250ms` crossfade (gated by `prefers-reduced-motion`).
15. **Potential Implementation Approach:** Inline display `<button>` tabs inside an `<h2>`-sized prose block; active tab `#ffffff`, inactive `#8b949e` (safer AA large-text margin than `#71717a`), paired with `grid-template-columns: 1.4fr 0.85fr 1.4fr` gallery.
16. **Related Design Elements:** `WDI-LAY-010` (rounded-sheet stacking), `WDI-TYP-001` (two-tone editorial lead).
17. **Confidence Level:** `high` — Live desktop + mobile verification on REF-28 India.

## Originality & Adaptation Check

- **Transferable principle:** Turn 3–4 display-sized headline phrases directly into inline `role="tab"` controls dimming inactive phrases and swapping a multi-aspect gallery below.
- **Source-specific expression (do NOT copy):** REF-28's exact merchant photos, copy, or lime brand accents.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-22 | created | Batch 3 extraction from REF-28 |
