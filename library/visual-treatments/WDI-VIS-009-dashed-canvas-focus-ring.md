---
id: WDI-VIS-009
name: Dashed Canvas-Selection Focus Ring
category: visual-treatments
epistemic_type: observed
confidence: high
complexity: low
context_tags:
  - accessibility
  - focus-visible
  - keyboard
  - brand-signature
  - design-tool
sources:
  - REF-24
last_updated: 2026-12-22
---

# WDI-VIS-009 — Dashed Canvas-Selection Focus Ring

> **Epistemic Type:** `observed` — Directly verified live on REF-24 (`a:focus-visible, button:focus-visible { outline: var(--f-text-color, #000000) dashed 2px; outline-offset: 4px; }`).

## Core Metadata

1. **Unique ID:** `WDI-VIS-009`
2. **Name:** Dashed Canvas-Selection Focus Ring
3. **Category:** `visual-treatments`
4. **Description:** Replaces generic blue browser focus rings with a sharp, domain-native `2px dashed` outline at `4px` offset echoing a vector canvas selection marquee—turning keyboard accessibility compliance directly into unmistakable brand craft.
5. **Original Reference URL(s):** REF-24 _(inspected 2026-12-22; `/` **`100/100/100/100` D+M**; analysis: `references/websites/REF-24`)_
6. **Screenshot / Visual Reference:** Not saved to disk — verified via `get_css_styles` & Lighthouse snapshot.
7. **What Makes It Effective:** Stands out clearly to keyboard users without looking like a bolted-on default browser outline, reinforcing the product's physical/tool metaphor (canvas selection, drafting rules, print crop marks).
8. **Design Principles Behind It:** Accessibility as signature aesthetic; high contrast (`#000` on `#fff`, flipping cleanly to `#fff` on `#000` footer via CSS var!); generous `4px` offset clearing pill edges.
9. **Intended Use Cases:** Design tools, CAD/drafting apps, creative agencies, editorial print magazines, developer utilities.
10. **Suitable Website Categories:** Product/SaaS, creative portfolios, editorial, dev tools.
11. **Unsuitable Use Cases:** High-stress public-service forms needing solid high-vis fills (`WDI-VIS-001` yellow fill wins there!).
12. **Accessibility Considerations:** Bind color to `--focus-ring-color` inside `[data-theme]` so dark sections flip cleanly to `#ffffff` (`≥ 3:1` non-text contrast `[STD]`, `20:1` monochrome!); verify adjacent overflow containers don't clip the `4px` offset.
13. **Responsive Considerations:** Ensure `outline-offset` shrinks to `2px` inside tight mobile nav bars so rings never clip at viewport edges (`x=0` / `x=390`).
14. **Implementation Complexity:** `low` — 1 global CSS rule scoped to `:focus-visible`.
15. **Potential Implementation Approach:** `:is(a, button, summary, [tabindex]):focus-visible { outline: 2px dashed var(--ink-focus); outline-offset: 4px; border-radius: inherit; }`.
16. **Related Design Elements:** `WDI-VIS-001` (REF-12 yellow focus fill — public-service sibling!), `WDI-VIS-002` (drafting-grid hatched frame).
17. **Confidence Level:** `high` — Live CSS declaration verified on `www.REF-24`.

## Originality & Adaptation Check

- **Transferable principle:** Express `:focus-visible` through one sharp, high-contrast domain metaphor (dashed marquee, crop ticks, solid fill) driven by polarity-safe ink tokens.
- **Source-specific expression (do NOT copy):** REF-24's brand assets or literal canvas UI illustrations.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-22 | created | Batch 3 extraction from REF-24 |
