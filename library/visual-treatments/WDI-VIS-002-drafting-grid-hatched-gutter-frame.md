---
id: WDI-VIS-002
name: Drafting-Grid Hatched Gutter Frame
category: visual-treatments
epistemic_type: observed
confidence: high
complexity: low
context_tags:
  - architectural
  - blueprint
  - zero-image
  - dev-tools
  - light-and-dark
sources:
  - REF-03
last_updated: 2026-12-21
---

# WDI-VIS-002 — Drafting-Grid Hatched Gutter Frame

> **Epistemic Type:** `observed` — Directly verified live on REF-03 (`1440×900` Light/Dark & docs pages; `390×844` mobile collapse).

---

## Core Metadata

1. **Unique ID:** `WDI-VIS-002`
2. **Name:** Drafting-Grid Hatched Gutter Frame
3. **Category:** `visual-treatments`
4. **Description:** A zero-image architectural framing language that flanks a fixed central content column with subtle `45°` diagonal-hatched vertical gutters, spans full-width `1px` horizontal rules between rows/sections, and **reuses the identical hatch pattern** inside empty layout/grid diagram slots and bracketed `[01]` markers.
5. **Original Reference URL(s):**
   - REF-03 _(2026-12-21; D+M, Light & Dark; `references/websites/REF-03`)_
6. **Screenshot / Visual Reference:** Not saved to disk — inspected via live Light, Dark, Installation, and Docs screenshots.
7. **What Makes It Effective:** Gives a purely utilitarian, text-and-code tool an unmistakable engineered personality with **zero photographic weight or decorative gradients**—turning the product's own medium (layout grids & gutters) into cohesive brand language.
8. **Design Principles Behind It:** Motif economy (one domain-native graphic primitive reused across chrome, empty states, and diagrams); crisp alignment; light/dark polarity harmony via low-alpha CSS gradients.
9. **Intended Use Cases:** Developer tools, CAD/engineering apps, design systems, CSS/layout libraries, technical architecture hubs, blueprint-style portfolios.
10. **Suitable Website Categories:** Dev tools, infrastructure, technical documentation, industrial/architectural design brands.
11. **Unsuitable Use Cases:** Warm lifestyle, hospitality, food, healthcare, luxury fashion, or editorial photo-essays where exposed drafting hairlines feel mechanical or cold.
12. **Accessibility Considerations:** Render hatching strictly via CSS `repeating-linear-gradient()` background on decorative gutter tracks (`aria-hidden="true"`); keep line opacity whisper-soft (`~4–8%`) so adjacent text contrast stays crisp (`≥ 4.5:1`).
13. **Responsive Considerations:** Collapse outer hatched gutters completely below `768px` (`md`) so narrow `390px` screens preserve full reading width with clean `16px` padding.
14. **Implementation Complexity:** `low` — Pure CSS `repeating-linear-gradient(315deg, ...)` + 3-column outer grid (`minmax(0, 1fr) min(100%, 72rem) minmax(0, 1fr)`).
15. **Potential Implementation Approach:** Define `--pattern-fg: color-mix(in oklab, var(--ink) 5%, transparent)` and paint `background-image: repeating-linear-gradient(315deg, var(--pattern-fg) 0, var(--pattern-fg) 1px, transparent 0, transparent 50%); background-size: 10px 10px;` on gutters and empty diagram placeholders.
16. **Related Design Elements:** `WDI-LAY-002` (hairline-joined bento grid), `WDI-TYP-002` (living specimen captions).
17. **Confidence Level:** `high` — Direct live verification across Light, Dark, Homepage, Installation, and Docs utility pages.

## Originality & Adaptation Check

- **Transferable principle (safe to adapt):** Derive *one* structural geometric primitive from the product's actual domain (e.g., ruler ticks, staff lines, hatch tracks, margin dots) and reuse it consistently across page chrome, empty states, and inline diagrams.
- **Source-specific expression (do NOT copy):** REF-03's exact sky-blue dashed corner-dot `Plus` box or verbatim magenta/cyan kicker colors.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-21 | created | Initial Batch 1 extraction from REF-03 |
