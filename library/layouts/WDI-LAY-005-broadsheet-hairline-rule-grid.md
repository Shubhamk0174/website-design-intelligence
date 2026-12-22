---
id: WDI-LAY-005
name: Broadsheet Hairline-Rule Grid
category: layouts
epistemic_type: observed
confidence: high
complexity: medium
context_tags:
  - editorial
  - news
  - broadsheet
  - hairline
  - multi-column
sources:
  - REF-21
last_updated: 2026-12-22
---

# WDI-LAY-005 — Broadsheet Hairline-Rule Grid

> **Epistemic Type:** `observed` — Directly verified live on REF-21 (`1440×900` & `390×844` Pixel 8 UA).

## Core Metadata

1. **Unique ID:** `WDI-LAY-005`
2. **Name:** Broadsheet Hairline-Rule Grid
3. **Category:** `layouts`
4. **Description:** A print-derived `1200px` multi-column editorial grid (`2/3` primary news stream + `1/3` rail + `2×2` sub-grid) organized solely through double horizontal nav rules, `1px` black anchor rules above topic packages, and full-height vertical hairlines—eliminating rounded card boxes entirely.
5. **Original Reference URL(s):** REF-21 _(inspected 2026-12-22; desktop `1440×900`, mobile `390×844`; analysis: `references/websites/REF-21`)_
6. **Screenshot / Visual Reference:** Not saved to disk — captured in subagent session artifacts.
7. **What Makes It Effective:** Packs high story density onto a single scannable front page with zero card-box visual fatigue and immediate journalistic authority.
8. **Design Principles Behind It:** Proximity and alignment over enclosure; figure-ground hierarchy via rule weight (double rule > `1px` black > light vertical divider).
9. **Intended Use Cases:** Newsrooms, research portals, literary magazines, multi-report hubs, changelogs/digests.
10. **Suitable Website Categories:** Editorial/media, publishing, civic archives, developer release digests.
11. **Unsuitable Use Cases:** Interactive dashboards with draggable widgets, playful consumer apps, sparse luxury lookbooks.
12. **Accessibility Considerations:** Keep DOM order matching reading order across columns; ensure `<h1>`–`<h3>` nesting skips zero levels; mark decorative dividers via CSS borders (not empty DOM nodes); never wrap feeds in `role="feed"` with bare `<button>` children.
13. **Responsive Considerations:** Collapse vertical dividers and `2/3`–`1/3` split into a single stacked stream with horizontal hairlines and art-directed `1:1` mobile crops on `<740px`.
14. **Implementation Complexity:** `medium` — CSS Grid fractional columns (`2fr 1fr`), border-based column rules, disciplined line-height/baseline rhythm.
15. **Potential Implementation Approach:** Outer container `max-width: 1200px`; inner `display: grid; grid-template-columns: minmax(0, 2fr) minmax(0, 1fr)`; draw rules with `border-top` (`2px double`, `1px solid #121212`) and `border-left: 1px solid` on the secondary rail; pair prose article views with a centered `600px` single-column measure.
16. **Related Design Elements:** `WDI-LAY-002` (SaaS hairline bento — enclosed cells vs open print flow), `WDI-TYP-005` (multi-voice editorial type scale), `WDI-VIS-008` (inline newsgraphics lead).
17. **Confidence Level:** `high` — Live desktop + mobile verification across `/` and `/section/world`.

## Originality & Adaptation Check

- **Transferable principle:** Organize high-density editorial feeds with tiered horizontal/vertical rule weights instead of bordered card boxes.
- **Source-specific expression (do NOT copy):** REF-21's gothic masthead, proprietary editorial serif/reading serif fonts, or exact copy/story packages.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-22 | created | Batch 2 extraction from REF-21 |
