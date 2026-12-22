---
id: WDI-UXP-013
name: Spec Matrix With Guided Quiz Pair
category: ux-patterns
epistemic_type: observed
confidence: high
complexity: medium
context_tags:
  - comparison
  - quiz
  - ecommerce
  - hardware
  - category-hub
sources:
  - REF-30
last_updated: 2026-12-22
---

# WDI-UXP-013 — Spec Matrix With Guided Quiz Pair

> **Epistemic Type:** `observed` — Directly verified live on REF-30 `/vacuum-cleaners` (7-col spec matrix + 4-question *"Help me choose"* quiz fallback!).

## Core Metadata

1. **Unique ID:** `WDI-UXP-013`
2. **Name:** Spec Matrix With Guided Quiz Pair
3. **Category:** `ux-patterns`
4. **Description:** Serves both analytical researchers and uncertain shoppers on a single category hub by pairing a compact side-by-side multi-SKU spec matrix (5–7 models: core measurable specs, runtime, weight, in-the-box count, `Shop now`) directly alongside a low-friction 4-question *"Help me choose"* guided quiz fallback.
5. **Original Reference URL(s):** REF-30 _(inspected 2026-12-22; desktop `1440×900`; analysis: `references/websites/REF-30`)_
6. **Screenshot / Visual Reference:** Not saved to disk — captured in subagent session artifacts.
7. **What Makes It Effective:** Prevents choice paralysis among closely priced sibling hardware models (`V8 / V12 / V15 / V16 / floor-cleaner SKU`): spec experts scan numbers immediately, novices take a 30-second quiz.
8. **Design Principles Behind It:** Dual-speed decision support (matrix vs guided wizard); concrete physical metrics (`Air watts`, `Weight`, `Run time`).
9. **Intended Use Cases:** Hardware product lines (vacuums, laptops, cameras, espresso machines, mattresses, audio gear), telecom/insurance plans, skincare routines.
10. **Suitable Website Categories:** DTC hardware ecommerce, consumer electronics, specialized retail.
11. **Unsuitable Use Cases:** Vast 1,000-SKU marketplaces (use `WDI-UXP-008` faceted directory + `WDI-INT-006` compare mode!).
12. **Accessibility Considerations:** **Fix REF-30's bugs:** give **every** column/row proper `<th scope="col|row">` + `<caption>` (REF-30 failed `td-has-header`!), enable `tabular-nums` on specs/prices, verify **unit consistency** (`0.77 L` vs `0.76L`, never `240:AW`!), and keep quiz radio options keyboard-accessible with `Escape` exit!
13. **Responsive Considerations:** Convert the 7-column table on `<768px` into a sticky-left-attribute horizontal scroll table with `scroll-snap-type` showing 2 models side-by-side at a time, promoting the 4-question quiz prominently near the top.
14. **Implementation Complexity:** `medium` — Single shared SKU JSON dataset powering both comparison matrix and quiz scoring rules (prevents spec mismatch bugs!).
15. **Potential Implementation Approach:** Cap table at 5–7 key decision metrics (avoid 30-row spec dumps); link `"Still unsure? Answer 4 quick questions →"` straight under the header to open the client-side quiz.
16. **Related Design Elements:** `WDI-INT-009` (collapsible rail comparison matrix), `WDI-UXP-001` (stepped configurator), `WDI-LAY-011` (scene-adjustable configurator).
17. **Confidence Level:** `high` — Live verification on REF-30 category hub.

## Originality & Adaptation Check

- **Transferable principle:** Pair a concise 5–7 model key-spec matrix (`<th>`-compliant, `tabular-nums`) directly with a 3–5 question guided selector quiz powered by the same SKU dataset.
- **Source-specific expression (do NOT copy):** REF-30's vacuum model names, laser dust imagery, or `#79b928` CTA color.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-22 | created | Batch 3 extraction from REF-30 |
