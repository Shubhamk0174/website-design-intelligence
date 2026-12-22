---
id: WDI-LAY-007
name: Editorial Two-Column Portrait PDP Gallery
category: layouts
epistemic_type: observed
confidence: high
complexity: low
context_tags:
  - ecommerce
  - pdp
  - gallery
  - apparel
  - portrait
sources:
  - REF-17
last_updated: 2026-12-22
---

# WDI-LAY-007 — Editorial Two-Column Portrait PDP Gallery

> **Epistemic Type:** `observed` — Directly verified live on REF-17's `batman-returns` Campus Hurricane PDP (`1440×900`, desktop `79/100/83/0`; mobile `84/100/83/0`).

## Core Metadata

1. **Unique ID:** `WDI-LAY-007`
2. **Name:** Editorial Two-Column Portrait PDP Gallery
3. **Category:** `layouts`
4. **Description:** Replaces traditional tiny vertical thumbnail rails beside one hero photo with a `2×2` grid of large portrait product shots (showing 4 angles simultaneously at full detail) terminating in a `+N` overflow tile opening the full lightbox.
5. **Original Reference URL(s):** REF-17 _(Campus Hurricane PDP inspected 2026-12-21; desktop `1440×900` & Pixel 8 Android m-site `390×844`; analysis: `references/websites/REF-17`)_
6. **Screenshot / Visual Reference:** Not saved to disk — captured in subagent session artifacts.
7. **What Makes It Effective:** Apparel and footwear shoppers judge silhouette, material texture, and heel/sole angles faster when 4 large frames sit side-by-side instead of hovering over `40px` thumbnails one by one.
8. **Design Principles Behind It:** Spatial parallelism over sequential hover inspection; progressive overflow (`+3` tile keeps scroll height bounded).
9. **Intended Use Cases:** Fashion, footwear, furniture, eyewear, accessories, industrial-design PDPs with 4–10 visual angles.
10. **Suitable Website Categories:** Ecommerce, retail, DTC apparel/footwear, luxury storefronts.
11. **Unsuitable Use Cases:** Technical SKUs with only 1–2 stock shots, dense B2B hardware spec sheets requiring diagram zoom panes.
12. **Accessibility Considerations:** Give each tile a unique `<button>` with descriptive `aria-label` (e.g., `"Open heel angle photo, 4 of 7"`) and support keyboard arrow navigation + Escape focus return inside the `+N` lightbox.
13. **Responsive Considerations:** Convert the `2×2` desktop grid into a horizontal scroll-snap swipe carousel with pagination dots (`1 / 7`) on `<768px`.
14. **Implementation Complexity:** `low` — CSS Grid `repeat(2, minmax(0, 1fr))`, `aspect-ratio: 3 / 4`, shared lightbox modal.
15. **Potential Implementation Approach:** Pair the sticky left `2×2` gallery grid with a scrolling right buy box; render items `0..3` inline with an accessible overlay badge (`+N more photos`) on index `3` when `images.length > 4`.
16. **Related Design Elements:** `WDI-UXP-001` (sticky split configurator), `WDI-CMP-008` (New vs Used buy-box toggle).
17. **Confidence Level:** `high` — Live desktop + Android m-site verification.

## Originality & Adaptation Check

- **Transferable principle:** Show 4 large simultaneous portrait angles with a `+N` overflow lightbox instead of tiny hover thumbnail rails.
- **Source-specific expression (do NOT copy):** REF-17's Campus Hurricane imagery, colors, or `Buy at` odometer bar.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-22 | created | Batch 2 extraction from REF-17 |
