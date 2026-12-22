---
id: WDI-TYP-008
name: Single-File Sans+Mono Variable Superfamily
category: typography
epistemic_type: observed
confidence: high
complexity: low
context_tags:
  - variable-font
  - performance
  - monospace
  - design-system
  - minimal-payload
sources:
  - REF-24
last_updated: 2026-12-22
---

# WDI-TYP-008 — Single-File Sans+Mono Variable Superfamily

> **Epistemic Type:** `observed` — Directly verified live on REF-24 (`7c42ed55a7834032-s.p.woff2` serving **BOTH** `custom variable sans` AND `custom variable mono`!).

## Core Metadata

1. **Unique ID:** `WDI-TYP-008`
2. **Name:** Single-File Sans+Mono Variable Superfamily
3. **Category:** `typography`
4. **Description:** Serves an entire editorial sans (`wdth: 96–100`, `wght: 320–700`, `slnt: -6`) **and** uppercase technical monospace (`MONO: 100`) from **one single self-hosted `.woff2` file**—achieving multi-register typographic precision with a single font request.
5. **Original Reference URL(s):** REF-24 _(inspected 2026-12-22; D+M iOS 17.5 UA; `/` **`100/100/100/100`**; analysis: `references/websites/REF-24`)_
6. **Screenshot / Visual Reference:** Not saved to disk — verified via `get_css_styles` & `list_network_requests`.
7. **What Makes It Effective:** Eliminates secondary font downloads, flash-of-mismatched-metrics between sans & mono, and bloated `12`-file static packs (contrast REF-20 Newsroom!), while enabling ultra-light gallery voices (`wght: 320–330`, `wdth: 96–98`).
8. **Design Principles Behind It:** Payload minimalism; metric harmony across UI & code/badges; continuous optical width/weight tuning.
9. **Intended Use Cases:** Design tools, SaaS platforms, developer docs, marketing sites using mono micro-labels (`NEW`, `BETA`, `PRODUCT`) alongside grotesque headings.
10. **Suitable Website Categories:** Product/SaaS, dev tools, fintech, design systems.
11. **Unsuitable Use Cases:** Editorial newsrooms requiring true serif/italic contrast (`WDI-TYP-005`) or multi-script non-Latin hubs needing separate CJK/Indic subsets (`WDI-TYP-009`).
12. **Accessibility Considerations:** Keep `wght 320–330` strictly for crisp high-DPI text `≥ 16px` (`≥ 4.5:1` contrast, `#000` on `#fff` or `#ededed` on `#000`); never drop micro-badges below `11–12px`; declare `font-display: swap`.
13. **Responsive Considerations:** Shift `wdth` axis gently narrower (`96`) on huge display headings and wider (`100`) on small body/mobile prose so legibility stays crisp at `390px`.
14. **Implementation Complexity:** `low` — Open-licensed multi-axis variable font (e.g., `Recursive` `MONO` axis, or `geometric sans`/`Inter` pair if `MONO` axis unavailable) + two `@font-face` declarations pointing to the same URL with CSS `font-variation-settings`.
15. **Potential Implementation Approach:** Bind `--font-sans` (`"MONO" 0, "wdth" 98, "wght" 330`) and `--font-mono` (`"MONO" 100, "wdth" 100, "wght" 400`) to one preloaded `.woff2`; reserve uppercase tracked mono strictly for 1–3 word labels/tags.
16. **Related Design Elements:** `WDI-TYP-003` (optical font tracking curve), `WDI-TYP-006` (tracked-mono eyebrow system), `WDI-VIS-009` (dashed canvas focus ring).
17. **Confidence Level:** `high` — Direct live network & CSS verification on `www.REF-24`.

## Originality & Adaptation Check

- **Transferable principle:** Use a single multi-axis variable `.woff2` (with `MONO`/`wght`/`wdth` axes) to serve both UI sans and badge monospace in one download.
- **Source-specific expression (do NOT copy):** REF-24's proprietary `custom variable sans`/`custom variable mono` font binary (use open-licensed `Recursive` or equivalent!).

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-22 | created | Batch 3 extraction from REF-24 |
