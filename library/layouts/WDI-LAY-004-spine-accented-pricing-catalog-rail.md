---
id: WDI-LAY-004
name: Spine-Accented Pricing Catalog & Sticky Scroll-Spy Rail
category: layouts
epistemic_type: derived
confidence: high
complexity: medium
context_tags:
  - pricing
  - catalog
  - scroll-spy
  - search
  - b2b
  - fintech
sources:
  - REF-02
  - REF-14
  - REF-16
  - REF-13
  - REF-24
  - REF-28
  - REF-25
last_updated: 2026-12-22
---

# WDI-LAY-004 — Spine-Accented Pricing Catalog & Sticky Scroll-Spy Rail

> **Epistemic Type:** `observed` — Directly verified live on REF-02 India Pricing (`1440×900` & `390×844`).

---

## Core Metadata

1. **Unique ID:** `WDI-LAY-004`
2. **Name:** Spine-Accented Pricing Catalog & Sticky Scroll-Spy Rail
3. **Category:** `layouts`
4. **Description:** A multi-SKU pricing architecture pairing executive summary cards above the fold with a searchable lower directory featuring a sticky left rail (`Search` combobox + scroll-spy anchor bar) beside crisp white fee cards marked by thin vertical gradient accent spines (rotating into horizontal top caps on mobile).
5. **Original Reference URL(s):**
   - REF-02 _(inspected 2026-12-21; viewports: D+M; analysis: `references/websites/REF-02`)_
6. **Screenshot / Visual Reference:** Not saved to disk — inspected via live browser screenshots & DOM snapshot.
7. **What Makes It Effective:** Balances top-level fee transparency with exhaustive SKU completeness across 10+ modular products, eliminating `Ctrl+F` fatigue and hidden-pricing skepticism.
8. **Design Principles Behind It:** Dual-speed reading (summary vs exhaustive lookup); spatial orientation (active scroll-spy tick bar); responsive orientation flip (left spine → top cap; left rail → bottom jump drawer).
9. **Intended Use Cases:** API/usage-based cloud platforms, fintech infrastructure, multi-product SaaS suites, enterprise fee schedules, telecom plan catalogs.
10. **Suitable Website Categories:** Developer platforms, fintech/payments, cloud infrastructure, B2B multi-product ecosystems.
11. **Unsuitable Use Cases:** Single-product 3-tier SaaS pricing (equal comparison columns like REF-01 are far faster and clearer).
12. **Accessibility Considerations:** Give the search combobox an explicit `<label>`/`id` and `aria-live="polite"` match-count announcement (fixing REF-02's unlabeled form-field DevTools warning); update `aria-current` on active scroll-spy links; keep currency notation consistent within a region.
13. **Responsive Considerations:** On `<768px`, rotate each card's left gradient spine into a horizontal top accent bar, and collapse the sticky left rail into a bottom-pinned `Navigate to: [Active Section] ^` accordion sheet so users never lose quick-jump navigation.
14. **Implementation Complexity:** `medium` — 2-column CSS Grid (`240px` sticky rail + `1fr` cards), `IntersectionObserver` scroll-spy, client-side filterable combobox, mobile fixed bottom drawer.
15. **Potential Implementation Approach:** Sticky frosted top sub-nav (`Standard` / `Custom` / CTA) + grid with `position: sticky; top: calc(var(--subnav-h) + 24px)` left rail containing search input + section links; cards use `border-left: 3px solid ...` (swapping to `border-top` below `md`).
16. **Related Design Elements:** `WDI-LAY-002` (hairline architectural framing), `WDI-UXP-001` (stepped rail selection).
17. **Confidence Level:** `high` — Direct live desktop + mobile verification incl. scroll-triggered sub-nav & bottom mobile jump bar.

## Originality & Adaptation Check

- **Transferable principle (safe to adapt):** Combine summary overview cards with a searchable scroll-spy SKU directory that flips its rail to a bottom-pinned mobile jump bar and card accent spines to top caps.
- **Source-specific expression (do NOT copy):** REF-02's exact light design system `#533afd` indigo gradient bands, India fee copy, or SVG brand motifs.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-21 | created | Initial Batch 1 extraction from REF-02 |
| 2026-12-22 | merged | Promoted to `derived` (`Batch 2` corroboration): enriched with REF-14 (3-col cap + inline promo toggle + sticky `Search feature...` matrix), REF-16 (`lifecycle-grouped-fees-at-a-glance` + regulator PDF), and REF-13 (2-group job-to-be-done super-card + pull-quote fill for shorter column) |
| 2026-12-22 | merged | Enriched across 7 sites (`Batch 3`): REF-24 (product-icon legend + column-scoped billing toggle on `Professional` + default-expanded FAQs), REF-28 (calm dark cards + lime labels + 10 collapsed accordions), REF-25 (inline bandwidth/session `<select>` dropdowns inside plan cards!) |
