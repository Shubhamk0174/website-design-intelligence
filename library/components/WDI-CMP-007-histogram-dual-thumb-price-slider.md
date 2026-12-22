---
id: WDI-CMP-007
name: Histogram Dual-Thumb Price Slider
category: components
epistemic_type: observed
confidence: high
complexity: medium
context_tags:
  - filter
  - slider
  - histogram
  - marketplace
  - travel
sources:
  - REF-19
last_updated: 2026-12-22
---

# WDI-CMP-007 — Histogram Dual-Thumb Price Slider

> **Epistemic Type:** `observed` — Directly verified live on REF-19 Goa SRP left filter rail (`₹0–₹30,000+`, `aria-live="polite"`).

## Core Metadata

1. **Unique ID:** `WDI-CMP-007`
2. **Name:** Histogram Dual-Thumb Price Slider
3. **Category:** `components`
4. **Description:** Renders a subtle gray bar-chart frequency distribution directly behind a dual-thumb numeric range slider so users see exactly where inventory clusters before dragging min/max handles, paired with an `aria-live="polite"` readout.
5. **Original Reference URL(s):** REF-19 _(Goa SRP `dest_id=4127`, inspected 2026-12-21; analysis: `references/websites/REF-19`)_
6. **Screenshot / Visual Reference:** Not saved to disk — captured in subagent session artifacts.
7. **What Makes It Effective:** Turns a blind numeric slider into an informed market-supply map—preventing users from accidentally dragging below/above the dense cluster and ending up with 3 results.
8. **Design Principles Behind It:** Information scent; data visualization embedded directly inside control affordance.
9. **Intended Use Cases:** Hotels/travel, real estate rentals/sales, used cars, jobs/salaries, electronics, marketplaces with skewed price distributions.
10. **Suitable Website Categories:** Travel/hospitality, ecommerce/marketplaces, real estate, recruiting platforms.
11. **Unsuitable Use Cases:** Uniformly priced catalogs (<10 items or narrow range) where simple checkboxes or 3 tiers are faster.
12. **Accessibility Considerations:** Use two native `<input type="range">` thumbs with clear `aria-label`s (`Minimum budget`, `Maximum budget`), `aria-valuetext` including currency & unit, `aria-live="polite"` result count readout, keyboard arrow increments, and `≥ 24×24px` draggable thumbs.
13. **Responsive Considerations:** Ensure thumb hit areas expand cleanly to `44×44px` on touch screens inside mobile filter drawers and display numeric min/max fields below or editable inline.
14. **Implementation Complexity:** `medium` — Bucketized histogram API (20–30 bins), synchronized dual-range state, active-range fill mask (`#006ce4` vs muted unselected bars).
15. **Potential Implementation Approach:** Compute 20–30 normalized bar heights (`aria-hidden="true"`) inside a flex container positioned directly above the slider track; **enforce strict unit parity** (avoid REF-19's bug where slider filtered *per night* while cards showed *2-night total*!).
16. **Related Design Elements:** `WDI-UXP-008` (URL-synced searchable faceted directory), `WDI-INT-006` (on-demand compare toggle).
17. **Confidence Level:** `high` — Live SRP verification (desktop + 390px desktop-UA screenshot).

## Originality & Adaptation Check

- **Transferable principle:** Embed a supply-density histogram directly behind a dual-thumb range filter and keep filter units identical to card headline prices.
- **Source-specific expression (do NOT copy):** REF-19's `#006ce4` blue chrome or Goa inventory copy.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-22 | created | Batch 2 extraction from REF-19 |
