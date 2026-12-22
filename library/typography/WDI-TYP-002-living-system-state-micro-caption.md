---
id: WDI-TYP-002
name: Living System-State Micro-Caption
category: typography
epistemic_type: observed
confidence: high
complexity: low
context_tags:
  - meta-typography
  - design-system
  - dev-tools
  - monospace
  - live-proof
sources:
  - REF-03
last_updated: 2026-12-21
---

# WDI-TYP-002 — Living System-State Micro-Caption

> **Epistemic Type:** `observed` — Directly verified live on REF-03 homepage (`1440×900` Light/Dark & `390×844`).

---

## Core Metadata

1. **Unique ID:** `WDI-TYP-002`
2. **Name:** Living System-State Micro-Caption
3. **Category:** `typography`
4. **Description:** A whisper-quiet `12px` monospace caption anchored directly above key headings or components that **live-reflects the active design-system state**—updating automatically when theme polarity (`text-white` ↔ `text-gray-950`) or responsive breakpoint (`text-8xl … text-balance` ↔ `text-4xl`) changes.
5. **Original Reference URL(s):**
   - REF-03 _(2026-12-21; D+M, Light & Dark; `references/websites/REF-03`)_
6. **Screenshot / Visual Reference:** Not saved to disk — inspected via live Light/Dark/Mobile screenshots & `get_css_styles`.
7. **What Makes It Effective:** Breaks the fourth wall in the rarest justified way: turns the page's own typography into a live, interactive specimen proving the product works in production rather than relying on abstract claims.
8. **Design Principles Behind It:** Self-referential proof ("show, don't tell"); ambient technical authenticity; responsive/theme transparency.
9. **Intended Use Cases:** CSS/UI frameworks, design-token systems, typography foundries, interactive styleguides, component libraries, dev-tool showcases.
10. **Suitable Website Categories:** Developer tools, design-engineering sites, type specimens, frontend libraries.
11. **Unsuitable Use Cases:** Consumer retail, healthcare, finance, legal, or editorial publications where exposed code/token labels look unfinished or alienate non-technical readers; **also avoid** wedging between a section kicker and its headline (observed visual glitch on REF-03's *"REF-03 IN THE WILD"* band!).
12. **Accessibility Considerations:** **Critical fix over REF-03:** REF-03's `#42454d` on `#030712` measured **`2.09:1`** and was still flagged by Lighthouse even with `aria-hidden="true"`! If the caption is meant to be read, keep contrast `≥ 4.5:1` and include a clean caption role; if purely decorative, avoid rendering literal readable text strings at invisible contrast.
13. **Responsive Considerations:** Swap/truncate desktop-only tokens cleanly below `sm` so narrow viewports never wrap awkward utility strings; hide cleanly if it interferes with reading rhythm on `390px`.
14. **Implementation Complexity:** `low` — CSS responsive pseudo-content/utility toggles (`hidden dark:inline`, `max-lg:hidden`) wired directly to the same theme/breakpoint rules driving the specimen.
15. **Potential Implementation Approach:** Place a single hairline-separated caption row *above* the heading (never between eyebrow kicker and heading!) containing semantic CSS-switched spans showing the active font size, weight, tracking, or token alias.
16. **Related Design Elements:** `WDI-VIS-002` (drafting-grid hatched gutters), `WDI-TYP-003` (optical font pairing).
17. **Confidence Level:** `high` — Direct live verification across Dark, Light, and Mobile viewport states.

## Originality & Adaptation Check

- **Transferable principle (safe to adapt):** Use a whisper-quiet reactive specimen caption tied to live theme/breakpoint state when the site itself demonstrates a design system, token layer, or type engine.
- **Source-specific expression (do NOT copy):** REF-03's exact utility-class micro-strings (`text-8xl tracking-tighter text-balance`) or magenta/cyan kicker colors.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-21 | created | Initial Batch 1 extraction from REF-03 |
