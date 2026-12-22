---
id: WDI-CMP-008
name: Buy-Box New vs Used Segmented Toggle
category: components
epistemic_type: observed
confidence: high
complexity: medium
context_tags:
  - ecommerce
  - circular-commerce
  - pdp
  - toggle
  - pricing
sources:
  - REF-18
last_updated: 2026-12-22
---

# WDI-CMP-008 — Buy-Box New vs Used Segmented Toggle

> **Epistemic Type:** `observed` — Directly verified live on REF-18 [redacted-sku] PDP (`Shop New` vs `Shop Used $56.00 – $70.00`).

## Core Metadata

1. **Unique ID:** `WDI-CMP-008`
2. **Name:** Buy-Box New vs Used Segmented Toggle
3. **Category:** `components`
4. **Description:** A rounded segmented pill switcher embedded directly inside the primary product buy box (right below `<h1>` and rating) juxtaposing the `New` price against live refurbished/secondhand inventory pricing (`Shop Used $56.00 – $70.00`)—bringing circular/trade-in choices to parity with full-price conversion.
5. **Original Reference URL(s):** REF-18 _(inspected 2026-12-21; desktop `1440×900`; analysis: `references/websites/REF-18`)_
6. **Screenshot / Visual Reference:** Not saved to disk — captured in subagent session artifacts.
7. **What Makes It Effective:** Eliminates hunting for a hidden footer resale microsite, demonstrates authentic circularity/value stewardship, and captures budget-conscious shoppers who would otherwise bounce on full MSRP.
8. **Design Principles Behind It:** Choice parity; upfront price-option framing; semantic surface pairing (e.g. cool bone new vs warm parchment used).
9. **Intended Use Cases:** Durable goods with refurbishment, open-box, certified pre-owned, or trade-in programs (outdoor gear, electronics, furniture, instruments, strollers, watches).
10. **Suitable Website Categories:** Ecommerce, DTC durable brands, circular marketplaces, consumer hardware.
11. **Unsuitable Use Cases:** Single-use consumables, perishable food/beauty, digital subscriptions with no secondhand tier.
12. **Accessibility Considerations:** Mark up as `<div role="radiogroup">` or linked segmented tabs with clear `aria-checked`/`aria-pressed`, descriptive labels including price range and stock availability (`"Shop Used, $56 to $70, 4 sizes available"`), and `≥ 4.5:1` contrast.
13. **Responsive Considerations:** Stack pills full-width side-by-side (`grid-template-columns: 1fr 1fr`) above the size selector on `<480px` so both price strings fit without truncation.
14. **Implementation Complexity:** `medium` — Requires live SKU-level recommerce/open-box feed mapping parent style ID to available used conditions and price range.
15. **Potential Implementation Approach:** Show `New` as active bordered pill and `Used` with real min–max range (gracefully dimmed/hidden if 0 used stock exists); clicking swaps to condition selector or links cleanly to matching style inventory while preserving color/size context.
16. **Related Design Elements:** `WDI-VIS-006` (semantic mode surface shift `#f3f4ef` vs `#EFE8D9`), `WDI-UXP-006` (transparent material/care disclosure card).
17. **Confidence Level:** `high` — Direct live PDP observation verified via CSS (`#btnShopUsed`, `#f5f5f5`).

## Originality & Adaptation Check

- **Transferable principle:** Place verified used/open-box/refurbished price ranges directly inside the primary buy box beside `New`—never bury circular programs in footers.
- **Source-specific expression (do NOT copy):** REF-18's recommerce sub-brand trademark, [redacted-sku] pricing, or Salesforce Commerce Cloud params.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-22 | created | Batch 2 extraction from REF-18 |
