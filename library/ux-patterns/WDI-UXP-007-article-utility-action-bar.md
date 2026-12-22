---
id: WDI-UXP-007
name: Article Utility Action Bar
category: ux-patterns
epistemic_type: observed
confidence: high
complexity: low
context_tags:
  - editorial
  - article
  - audio
  - sharing
  - reading-measure
sources:
  - REF-21
last_updated: 2026-12-22
---

# WDI-UXP-007 — Article Utility Action Bar

> **Epistemic Type:** `observed` — Directly verified live on REF-21 article template (`96/100/100/100` Lighthouse!).

## Core Metadata

1. **Unique ID:** `WDI-UXP-007`
2. **Name:** Article Utility Action Bar
3. **Category:** `ux-patterns`
4. **Description:** A single balanced horizontal toolbar aligned strictly to the `600px` reading column beneath the headline/deck (above the lead photo) bundling **inline audio playback (`Listen · 6:13 min`)**, **gift-article share pill**, Share menu, Save/Bookmark toggle, and Comment count button.
5. **Original Reference URL(s):** REF-21 _(inspected 2026-12-22; desktop `1440×900`; analysis: `references/websites/REF-21`)_
6. **Screenshot / Visual Reference:** Not saved to disk — captured in subagent session artifacts.
7. **What Makes It Effective:** Eliminates sticky vertical floating share rails that crowd side margins while offering audio accessibility, social sharing, bookmarking, and reader discourse at the exact moment a reader decides *how* to consume the piece.
8. **Design Principles Behind It:** Spatial alignment to prose spine; multi-modal consumption (read vs listen with upfront duration); restrained utility density.
9. **Intended Use Cases:** News articles, longform essays, blog posts, research reports, technical RFCs/guides, product release notes.
10. **Suitable Website Categories:** Media/editorial, SaaS blogs, engineering docs, educational platforms.
11. **Unsuitable Use Cases:** Short 100-word blurbs or transactional checkout steps.
12. **Accessibility Considerations:** Keep every icon button `≥ 36×36px` (`aria-label` matching visible text—fix REF-21's `2.2K` vs `aria-label="2192 comments"` mismatch!); announce bookmark state (`aria-pressed="true/false"`) and audio playing state cleanly; include copy-link live feedback.
13. **Responsive Considerations:** Keep `Listen` pill and 3–4 compact circular icons on one clean row (`flex-wrap: nowrap; gap: 8px`) at `390px`, dropping verbose `"Share full article"` text to a compact gift icon + tooltip/aria-label.
14. **Implementation Complexity:** `low` — Flex row (`max-width: 600px; border-top/bottom: 1px solid`) with `<audio>` toggle + share/bookmark state.
15. **Potential Implementation Approach:** Align `margin-inline: auto; max-width: 600px`; left side holds `Listen · MM:SS` pill; right side holds `Gift/Copy`, `Share`, `Save`, `Comments (N)` buttons with consistent `1px` circular borders.
16. **Related Design Elements:** `WDI-TYP-005` (editorial multi-voice type scale), `WDI-LAY-005` (broadsheet hairline grid).
17. **Confidence Level:** `high` — Live verification on REF-21 article template scoring **`100` Agentic Browsing**.

## Originality & Adaptation Check

- **Transferable principle:** Bundle audio-duration play, share/gift, save, and comments into one calm pre-media toolbar aligned to the `600px` reading measure.
- **Source-specific expression (do NOT copy):** REF-21 proprietary audio player or subscriber gift logic.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-22 | created | Batch 2 extraction from REF-21 |
