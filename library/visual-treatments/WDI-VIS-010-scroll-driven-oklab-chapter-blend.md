---
id: WDI-VIS-010
name: Scroll-Driven OKLAB Chapter Color Blend
category: visual-treatments
epistemic_type: observed
confidence: high
complexity: medium
context_tags:
  - css
  - scroll-driven
  - oklab
  - color-transition
  - progressive-enhancement
sources:
  - REF-28
last_updated: 2026-12-22
---

# WDI-VIS-010 — Scroll-Driven OKLAB Chapter Color Blend

> **Epistemic Type:** `observed` — Directly verified live on REF-28 Editions Fall '26 (`animation-timeline: view()`, `color-mix(in oklab, ...)`, `@supports` gated).

## Core Metadata

1. **Unique ID:** `WDI-VIS-010`
2. **Name:** Scroll-Driven OKLAB Chapter Color Blend
3. **Category:** `visual-treatments`
4. **Description:** Smoothly crossfades page and fixed-header background hues across multi-chapter releases (`#051daa` cobalt → `#7000a9` violet → `#b2005b` magenta → `#b03400` vermilion → `#00632e` emerald → `#0f0f0f`) using **native CSS `animation-timeline: view()`** and perceptually uniform `color-mix(in oklab, ...)`—zero JavaScript scroll-listener jank.
5. **Original Reference URL(s):** REF-28 _(inspected 2026-12-22; desktop `1440×900`; analysis: `references/websites/REF-28`)_
6. **Screenshot / Visual Reference:** Not saved to disk — verified live in CSS & screenshot capture.
7. **What Makes It Effective:** Transitions between bold saturated chapters feel silky, muddy-gray-free (thanks to `oklab` interpolation!), and compositor-smooth—far cleaner than JS `onScroll` background flickers.
8. **Design Principles Behind It:** Perceptual color mixing (`oklab` avoids muddy sRGB midpoints); progressive native CSS enhancement.
9. **Intended Use Cases:** Seasonal release microsites, annual lookbooks/wrapped recaps, multi-chapter launch essays, conference showcases.
10. **Suitable Website Categories:** Tech/commerce launches, media/editorial features, creative campaigns.
11. **Unsuitable Use Cases:** Core task apps, checkout/pricing, or reading-heavy documentation where shifting backdrops distract from comprehension.
12. **Accessibility Considerations:** Guarantee foreground ink (`#ffffff`) maintains **`≥ 4.5:1`** at **every** midpoint color along the blend (test midpoints, not just start/end stops!); wrap scroll animation strictly in `@supports (animation-timeline: view())` **AND** `@media (prefers-reduced-motion: no-preference)` so unsupported or reduced-motion browsers fall back to crisp static dark chapters!
13. **Responsive Considerations:** Works identically on mobile GPUs without main-thread scroll handlers; avoid mixing with hollow `rgba(255,255,255,0.4)` stroked headings (legibility drops on bright midpoints!).
14. **Implementation Complexity:** `medium` — Native CSS `@keyframes` + `animation-timeline: view()` + `@supports` & reduced-motion fallback.
15. **Potential Implementation Approach:** Store chapter hue tokens on `<section data-hue="...">`; interpolate `--bg` through `color-mix(in oklab, var(--from), var(--to) var(--p))` using compositor-friendly CSS timelines; keep static `#0f0f0f` fallback default.
16. **Related Design Elements:** `WDI-LAY-012` (dark-to-light chapter polarity cadence), `WDI-LAY-010` (rounded-sheet section stacking).
17. **Confidence Level:** `high` — Live `@supports` CSS & Editions chapter palette verified.

## Originality & Adaptation Check

- **Transferable principle:** Use `@supports (animation-timeline: view())` + `prefers-reduced-motion: no-preference` with `color-mix(in oklab, ...)` to crossfade chapter palettes smoothly off the main thread.
- **Source-specific expression (do NOT copy):** REF-28 Editions Fall '26 chapter titles, `"Exponential"` masthead, or exact 11-hue sequence.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-22 | created | Batch 3 extraction from REF-28 |
