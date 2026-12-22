---
id: WDI-TYP-005
name: Editorial Multi-Voice Type Scale
category: typography
epistemic_type: observed
confidence: high
complexity: medium
context_tags:
  - editorial
  - serif
  - news
  - hierarchy
  - reading-measure
sources:
  - REF-21
last_updated: 2026-12-22
---

# WDI-TYP-005 — Editorial Multi-Voice Type Scale

> **Epistemic Type:** `observed` — Directly verified live across REF-21 (`/`, `/section/world`, article, `/subscription`).

## Core Metadata

1. **Unique ID:** `WDI-TYP-005`
2. **Name:** Editorial Multi-Voice Type Scale
3. **Category:** `typography`
4. **Description:** Assigns distinct, functional typographic families to separate editorial roles inside one publication: institutional display/masthead, high-authority news serif (bold & italic), condensed serif for Opinion, high-x-height reading serif (`20px/30px` in `600px`), slab serif for section fronts, and wide-tracked uppercase sans (`10–11px`, `0.1em`) for metadata/read times.
5. **Original Reference URL(s):** REF-21 _(inspected 2026-12-22; desktop `1440×900` & mobile `390×844`; analysis: `references/websites/REF-21`)_
6. **Screenshot / Visual Reference:** Not saved to disk — captured in subagent session artifacts.
7. **What Makes It Effective:** Lets readers distinguish *news fact* vs *opinion commentary* vs *feature storytelling* vs *system metadata* in milliseconds purely from letterform voice—without colored category pill clutter.
8. **Design Principles Behind It:** Semantic typography; form follows editorial genre; optimal `600px` reading measure (`1.50×` leading).
9. **Intended Use Cases:** Newspapers, research journals, newsletters, essay platforms, institutional publishing hubs, documentation magazines.
10. **Suitable Website Categories:** Media/editorial, publishing, education/research, high-content brand newsrooms.
11. **Unsuitable Use Cases:** Single-screen SaaS tools or lightweight landing pages where loading 14–19 font files adds needless payload.
12. **Accessibility Considerations:** Keep minimum micro-labels `≥ 11px` (avoid `10px` where low-vision legibility suffers), maintain `#121212`–`#5A5A5A` ink contrast (`≥ 4.5:1`), declare serif fallbacks (`georgia, serif`) consistently (fix `/subscription` falling back to `sans-serif`!).
13. **Responsive Considerations:** Scale article `<h1>` `40px → 31px`, deck `23px → 20px`, and body `20px/30px → 18px/25px` smoothly below `740px`; subset/audit ad-injected fonts (REF-21 leaked `ad-slab.woff` & `legacy sans` onto desktop!).
14. **Implementation Complexity:** `medium` — Use open-licensed equivalents (e.g., variable Newsreader/Source Serif + Libre gothic sans/Inter + slab display) subsetted carefully to ≤ 4–6 `.woff2` files.
15. **Potential Implementation Approach:** Define semantic tokens (`--font-news`, `--font-opinion`, `--font-body`, `--font-section`, `--font-meta`) instead of font-name classes; cap prose at `max-width: 60ch` (`~600px`).
16. **Related Design Elements:** `WDI-TYP-004` (multi-register switching — per-page manifesto shift vs per-role coexistence), `WDI-LAY-005` (broadsheet hairline grid).
17. **Confidence Level:** `high` — Full live `.woff2` inventory and computed metrics across 4 templates.

## Originality & Adaptation Check

- **Transferable principle:** Encode editorial roles (news, opinion, section, body, metadata) via disciplined semantic font-voice tokens paired with a `600px` reading column.
- **Source-specific expression (do NOT copy):** Proprietary REF-21 editorial serif/reading serif/slab display/gothic sans font binaries or blackletter masthead.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-22 | created | Batch 2 extraction from REF-21 |
