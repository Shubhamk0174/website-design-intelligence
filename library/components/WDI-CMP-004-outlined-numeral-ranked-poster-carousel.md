---
id: WDI-CMP-004
name: Outlined-Numeral Ranked Poster Carousel
category: components
epistemic_type: observed
confidence: high
complexity: low
context_tags:
  - media
  - carousel
  - ranking
  - social-proof
  - dark-canvas
  - entertainment
sources:
  - REF-10
last_updated: 2026-12-21
---

# WDI-CMP-004 — Outlined-Numeral Ranked Poster Carousel

> **Epistemic Type:** `observed` — Directly verified live on REF-10 India (`1440×900` & `390×844`).

---

## Core Metadata

1. **Unique ID:** `WDI-CMP-004`
2. **Name:** Outlined-Numeral Ranked Poster Carousel
3. **Category:** `components`
4. **Description:** A horizontal `5:7` vertical poster rail displaying market-level Top 10 items where oversized hollow dark-filled, crisp white-stroked numerals (`1`–`10`) overlap the bottom-left edge of each artwork tile, with peeking neighboring cards signaling swipe depth.
5. **Original Reference URL(s):**
   - REF-10 _(2026-12-21; D+M; `references/websites/REF-10`)_
6. **Screenshot / Visual Reference:** Not saved to disk — inspected via live desktop & mobile screenshots (`180×252px` desktop, `112×156.8px` mobile).
7. **What Makes It Effective:** Converts static promotional artwork into unmistakable real-time popularity proof (`#1 in your country`) with **zero extra text lines, badges, or clutter beneath cards**.
8. **Design Principles Behind It:** Pre-attentive hierarchy; visual economy; horizontal peek affordance (`~2.4` cards visible on `390px` mobile); subtle `0.2s` hover scale.
9. **Intended Use Cases:** Streaming/media Top 10 rails, bestselling books/courses, trending templates, top podcasts/tracks, seasonal gift charts.
10. **Suitable Website Categories:** Entertainment, media/publishing, content marketplaces, creator platforms.
11. **Unsuitable Use Cases:** Non-ranked editorial collections; artwork with critical title typography sitting flush bottom-left (REF-10's own `"2"`/`"5"` clipped `"D"` in *Drishyam* and `"S"` in *Spider-Man*—add safe bottom-left inset or slight stagger offset!).
12. **Accessibility Considerations:** **Critical fix over REF-10:** Never wrap a focusable `Next` paddle inside `aria-hidden="true"` (crashed REF-10's mobile Agentic Browsing score to `0`!); keep `<button>` labels clear (`"1: Drishyam — open details"`), support `Escape` focus return from preview modal, and provide `prefers-reduced-motion` static scroll fallback.
13. **Responsive Considerations:** Scale poster ratio cleanly (`180×252px` desktop → `112×156.8px` mobile) keeping card #3 peeking at right edge with scroll-snap alignment; ensure numerals scale proportionally without obscuring poster faces.
14. **Implementation Complexity:** `low` — Flex/Grid horizontal `overflow-x: auto; scroll-snap-type: x mandatory` + inline SVG/CSS `-webkit-text-stroke` rank digits with `pointer-events: none`.
15. **Potential Implementation Approach:** Offset `padding-left` inside each ranked `<li>` so the oversized SVG numeral straddles the left margin slightly *beside* the poster edge instead of covering title text; expose clean Previous/Next `<button>` controls outside hidden slide wrappers.
16. **Related Design Elements:** `WDI-CMP-001` (social-proof framing), `WDI-VIS-003` (dark surface contrast).
17. **Confidence Level:** `high` — Direct live desktop + mobile observation + preview modal focus-return verification.

## Originality & Adaptation Check

- **Transferable principle (safe to adapt):** Use oversized hollow-stroked rank numerals overlapping poster margins to turn ranked media/product rails into instant social proof with zero extra metadata lines.
- **Source-specific expression (do NOT copy):** REF-10's `#E50914` red glow curve, exact font glyph contours, or copyrighted title posters.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-21 | created | Initial Batch 1 extraction from REF-10 |
