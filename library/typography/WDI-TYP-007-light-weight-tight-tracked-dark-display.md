---
id: WDI-TYP-007
name: Light-Weight Tight-Tracked Dark Display Type
category: typography
epistemic_type: observed
confidence: high
complexity: low
context_tags:
  - dark-mode
  - display-type
  - dev-tools
  - minimalist
  - tracking
sources:
  - REF-14
last_updated: 2026-12-22
---

# WDI-TYP-007 — Light-Weight Tight-Tracked Dark Display Type

> **Epistemic Type:** `observed` — Directly verified live on REF-14 (`geometric sans`, wt `400`/`450`, `-0.06em` tracking, `#ededed` on `#000000`!).

## Core Metadata

1. **Unique ID:** `WDI-TYP-007`
2. **Name:** Light-Weight Tight-Tracked Dark Display Type
3. **Category:** `typography`
4. **Description:** Pairs crisp off-white ink (`#ededed`) on pure black (`#000000`) with **regular/medium-light display weights (`400`–`450`)**, aggressive negative tracking (`-0.05em` to `-0.06em`), tight leading (`1.0–1.1`), and `tabular-nums`—replacing shouting `700–900` dark-mode SaaS headings with calm architectural precision.
5. **Original Reference URL(s):** REF-14 _(inspected 2026-12-21; desktop `1440×900` & mobile `390×844`; analysis: `references/websites/REF-14`)_
6. **Screenshot / Visual Reference:** Not saved to disk — captured in subagent session artifacts.
7. **What Makes It Effective:** Eliminates bright dark-mode halation ("fuzzy glowing bold white letters on OLED black") while achieving effortless authority through geometric tightness rather than stroke thickness.
8. **Design Principles Behind It:** Optical compensation on dark polarity; contrast via scale + tracking rather than bold mass.
9. **Intended Use Cases:** Developer infrastructure, AI/cloud platforms, creative engineering studios, technical product launches.
10. **Suitable Website Categories:** Dev tools, SaaS, fintech dark chapters, creative portfolios.
11. **Unsuitable Use Cases:** Public-service utilities needing chunky legibility on cheap bright-sunlight screens, small body sizes (tight `-0.06em` MUST only apply at large display sizes `≥ 36px`!).
12. **Accessibility Considerations:** Soften pure `#fff` to `#ededed` (`~17:1` on `#000`) to cut halation while far exceeding WCAG AAA; keep muted secondary ink `≥ 4.5:1` (`#a1a1a1` range, never dim `#525252`!); restrict `-0.06em` strictly to headings `≥ 36px` (`-0.01em`–`0` on body!).
13. **Responsive Considerations:** Loosen tracking smoothly from `-0.06em` on desktop display down toward `-0.03em` / `-0.02em` at `32–36px` mobile headings so glyphs never touch.
14. **Implementation Complexity:** `low` — Open-licensed `geometric sans` / `Inter Variable` + 4 CSS custom properties.
15. **Potential Implementation Approach:** `font-weight: 450; color: #ededed; letter-spacing: clamp(-0.06em, -0.02em - 0.03vw, -0.03em); line-height: 1.05; font-variant-numeric: tabular-nums;` on `<h1>`/`<h2>`.
16. **Related Design Elements:** `WDI-TYP-001` (light-mode `300`-weight two-tone editorial heading — light counterpart!), `WDI-TYP-003` (optical tracking curve), `WDI-VIS-005` (monochrome `1px` diagrams).
17. **Confidence Level:** `high` — Direct live CSS verification on REF-14.

## Originality & Adaptation Check

- **Transferable principle:** Use `400/450` weights with `#ededed` ink and scale-clamped tight negative tracking (`-0.06em`→`-0.03em`) on pure black display headlines to project calm engineering authority.
- **Source-specific expression (do NOT copy):** REF-14's triangle brand glyph, copy, or exact page layouts.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-22 | created | Batch 2 extraction from REF-14 |
