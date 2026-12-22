---
id: WDI-LAY-008
name: Sticky Stacked Pillar Deck
category: layouts
epistemic_type: observed
confidence: medium
complexity: medium
context_tags:
  - scrollytelling
  - sticky
  - pillars
  - scroll-spy
  - fintech
sources:
  - REF-15
last_updated: 2026-12-22
---

# WDI-LAY-008 — Sticky Stacked Pillar Deck

> **Epistemic Type:** `observed` — Directly verified live on REF-15's homepage (`1440×900`, `100/100/100/100` Lighthouse desktop!).

## Core Metadata

1. **Unique ID:** `WDI-LAY-008`
2. **Name:** Sticky Stacked Pillar Deck
3. **Category:** `layouts`
4. **Description:** Linearizes 4–6 broad product pillars into full-width tactile sheets that stack and subtly recede behind the next sheet as you scroll, paired with a compact scroll-spy anchor tab bar highlighting the active pillar.
5. **Original Reference URL(s):** REF-15 _(inspected 2026-12-21; desktop `1440×900` & mobile `390×844`; analysis: `references/websites/REF-15`)_
6. **Screenshot / Visual Reference:** Not saved to disk — captured in subagent session artifacts.
7. **What Makes It Effective:** Breaks long vertical multi-product homepages into memorable tactile chapters—conveying breadth of a suite without disorienting tab-panel hiding or giant anchor jumps.
8. **Design Principles Behind It:** Spatial depth layering; continuous scroll-spy orientation; single active reading surface.
9. **Intended Use Cases:** Multi-product platforms (payments, banking, ERP, creative suites, developer clouds) showcasing 4–6 distinct pillars.
10. **Suitable Website Categories:** Fintech, B2B SaaS, enterprise platforms, developer tools.
11. **Unsuitable Use Cases:** Short 2-feature landing pages, rapid task-lookup docs, low-memory mobile browsers if heavy backdrop blurs are used on every layer.
12. **Accessibility Considerations:** Keep ONE sticky anchor nav (avoid REF-15's duplicate static nav stacked right above it!); update `aria-current="true"` via `IntersectionObserver`; maintain REF-01 DOM order and `scroll-margin-top` so anchor clicks never land covered; disable receding scale motion under `prefers-reduced-motion: reduce`.
13. **Responsive Considerations:** On `<768px`, reduce vertical stack offsets to simple sticky headers or normal sequential cards with a horizontal scrolling anchor chip strip so viewport height isn't lost to stacked tops.
14. **Implementation Complexity:** `medium` — CSS `position: sticky` with incremental `top` offsets (`calc(var(--nav-h) + var(--i) * 12px)`), `IntersectionObserver` scroll-spy, lightweight `transform: scale()` gated by `prefers-reduced-motion`.
15. **Potential Implementation Approach:** Place all pillar `<section>`s inside a non-`overflow: hidden` wrapper (`overflow: clip` if needed); give each sheet opaque surface background, `1px` hairline top border, and incremental sticky `top`; sync anchor `<a href="#pillar-n">` list cleanly.
16. **Related Design Elements:** `WDI-INT-001` (sticky split-pane contextual inspector — single side pane vs full-width stacked sheets), `WDI-LAY-004` (sticky scroll-spy catalog rail).
17. **Confidence Level:** `medium` — Verified live on REF-15 desktop + mobile; ensure duplicate-nav flaw is fixed on reuse.

## Originality & Adaptation Check

- **Transferable principle:** Stack 4–6 major suite pillars as sticky receding sheets tied to one scroll-spy tab bar.
- **Source-specific expression (do NOT copy):** REF-15's blue suite copy, illustration artwork, or duplicated header bar.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-22 | created | Batch 2 extraction from REF-15 |
