---
id: WDI-VIS-005
name: Monochrome Active-Idle Micro-Diagrams
category: visual-treatments
epistemic_type: observed
confidence: high
complexity: low
context_tags:
  - diagrams
  - billing
  - monochrome
  - svg
  - dev-tools
sources:
  - REF-14
last_updated: 2026-12-22
---

# WDI-VIS-005 — Monochrome Active-Idle Micro-Diagrams

> **Epistemic Type:** `observed` — Directly verified live on REF-14 (`1440×900` & `390×844` — `1px` pure CSS/SVG timelines and bars explaining usage billing!).

## Core Metadata

1. **Unique ID:** `WDI-VIS-005`
2. **Name:** Monochrome Active-Idle Micro-Diagrams
3. **Category:** `visual-treatments`
4. **Description:** Explains abstract infrastructure mechanics—active vs idle compute, spend ceilings, rate-limit bursts, and multiplier allowances—in under 2 seconds using crisp `1px` monochrome CSS/SVG bars, dashed ceiling thresholds, and labeled tick marks right inside feature/pricing cards (zero stock art or rainbow charts).
5. **Original Reference URL(s):** REF-14 _(inspected 2026-12-21; analysis: `references/websites/REF-14`)_
6. **Screenshot / Visual Reference:** Not saved to disk — captured in subagent session artifacts.
7. **What Makes It Effective:** Turns intimidating pricing/architecture prose ("fluid compute only bills active CPU") into self-evident visual logic at near-zero network byte cost and razor-sharp DPI scaling.
8. **Design Principles Behind It:** Visual explanation over adjective claims; restraint (single accent or pure grayscale value ramp); zero image-weight overhead.
9. **Intended Use Cases:** Cloud/serverless pricing, usage-based AI token billing, SLAs, latency comparisons, rate-limit tiers, observability docs.
10. **Suitable Website Categories:** Developer tools, infrastructure/cloud, B2B SaaS, technical fintech.
11. **Unsuitable Use Cases:** Emotional consumer storytelling, photography-led fashion/travel, datasets requiring multi-series categorical color coding.
12. **Accessibility Considerations:** Mark decorative mini-SVGs `aria-hidden="true"` and pair with concise 1-sentence prose summarizing the rule (e.g., *"Idle wait time is never billed"*); maintain `≥ 3:1` non-text contrast for essential chart bars and `≥ 4.5:1` for axis labels.
13. **Responsive Considerations:** Build as fluid CSS flex/SVG `viewBox` blocks so bars never clip or warp below `360px`; hide redundant dense tick marks on narrow cards.
14. **Implementation Complexity:** `low` — Pure CSS divs (`height: 2px`/`24px`, dashed border, opacity ramp) or minimal inline SVG.
15. **Potential Implementation Approach:** Pair a concise heading + 1-line explanation above a `64px`-tall timeline track comparing shaded `Active` spans against hatched/hollow `Idle` gaps and a crisp dashed `Cap` line with `tabular-nums` annotations.
16. **Related Design Elements:** `WDI-VIS-002` (drafting-grid hatched gutter aesthetic), `WDI-TYP-007` (tight dark display type).
17. **Confidence Level:** `high` — Live desktop + mobile verification on REF-14.

## Originality & Adaptation Check

- **Transferable principle:** Communicate usage/billing/architecture rules in `<2s` using crisp `1px` monochrome CSS/SVG active-vs-idle timelines and ceiling bars paired with plain-text captions.
- **Source-specific expression (do NOT copy):** REF-14's exact copy, product labels, or SVG markup.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-22 | created | Batch 2 extraction from REF-14 |
