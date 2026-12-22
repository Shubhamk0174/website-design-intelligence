---
id: WDI-LAY-010
name: Rounded-Sheet Section Stacking
category: layouts
epistemic_type: observed
confidence: high
complexity: low
context_tags:
  - dark-mode
  - scrollytelling
  - chapters
  - ecommerce-platform
  - layering
sources:
  - REF-28
last_updated: 2026-12-22
---

# WDI-LAY-010 — Rounded-Sheet Section Stacking

> **Epistemic Type:** `observed` — Directly verified live on REF-28 India (`REF-28`, D `100/100/100/100`, M `100/100/100/50`).

## Core Metadata

1. **Unique ID:** `WDI-LAY-010`
2. **Name:** Rounded-Sheet Section Stacking
3. **Category:** `layouts`
4. **Description:** Overlaps consecutive full-bleed dark landing chapters using generous `48px` (`3rem`) top corner radii and a crisp `1px` inset top hairline shadow (`inset 0 1px 0 0 rgba(39,44,49,0.4)`) so each chapter peels upward like a tactile sheet over dramatic color shifts (obsidian → deep indigo → emerald-black).
5. **Original Reference URL(s):** REF-28 _(inspected 2026-12-22; D+M iOS 17.4 UA; analysis: `references/websites/REF-28`)_
6. **Screenshot / Visual Reference:** Not saved to disk — captured in subagent session artifacts.
7. **What Makes It Effective:** Eliminates monotonous flat horizontal stripes on long dark-mode marketing pages without introducing card-grid clutter.
8. **Design Principles Behind It:** Depth layering via corner overlap; figure-ground chapter contrast.
9. **Intended Use Cases:** Flagship platform launches, multi-chapter product narratives, AI/commerce showcases.
10. **Suitable Website Categories:** SaaS, commerce platforms, hardware storytelling, media campaigns.
11. **Unsuitable Use Cases:** Dense editorial broadsheets (`WDI-LAY-005`), utility docs, compact forms where curved seams waste vertical rhythm.
12. **Accessibility Considerations:** Keep `border-radius` strictly decorative on `<section>` wrappers; ensure solid opaque backgrounds underneath every layer so text never bleeds through overlaps; avoid negative margins clipping focus rings on preceding CTAs!
13. **Responsive Considerations:** Scale top radius smoothly (`24px`–`32px` on `<640px`, `48px` desktop) so narrow phone seams don't crowd side-padded headings.
14. **Implementation Complexity:** `low` — CSS `margin-top: -48px; border-radius: 3rem 3rem 0 0; position: relative; z-index: N; box-shadow: inset 0 1px 0 0 rgba(255,255,255,0.08);`.
15. **Potential Implementation Approach:** Pair each sheet with generous `padding-top` (`≥ 64px` below the overlap curve) and `z-index` incrementing per chapter; never use `overflow: hidden` if sticky elements live inside (`overflow: clip`).
16. **Related Design Elements:** `WDI-LAY-008` (sticky stacked pillar deck), `WDI-VIS-010` (scroll-driven `oklab` chapter blend).
17. **Confidence Level:** `high` — Live desktop + iOS 17.4 mobile verification.

## Originality & Adaptation Check

- **Transferable principle:** Overlap consecutive full-bleed dark chapters with `24–48px` top radii and a whisper-thin inset top hairline for tactile sheet pacing.
- **Source-specific expression (do NOT copy):** REF-28's exact `#02090a`/`#2C007F` hues, Sidekick copy, or WebGL globe.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-22 | created | Batch 3 extraction from REF-28 |
