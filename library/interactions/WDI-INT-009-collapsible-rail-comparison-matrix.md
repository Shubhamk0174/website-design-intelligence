---
id: WDI-INT-009
name: Collapsible Vertical-Rail Comparison Matrix
category: interactions
epistemic_type: observed
confidence: high
complexity: medium
context_tags:
  - pricing
  - comparison
  - table
  - fintech
  - progressive-disclosure
sources:
  - REF-27
last_updated: 2026-12-22
---

# WDI-INT-009 — Collapsible Vertical-Rail Comparison Matrix

> **Epistemic Type:** `observed` — Directly verified live on REF-27 `/our-pricing-plans/` (`1440×900`; column collapse tested interactively!).

## Core Metadata

1. **Unique ID:** `WDI-INT-009`
2. **Name:** Collapsible Vertical-Rail Comparison Matrix
3. **Category:** `interactions`
4. **Description:** Lets users compare any subset of 5+ dense pricing tiers side-by-side on desktop without horizontal scroll chaos: unchecking/collapsing a tier shrinks its entire column smoothly into a narrow vertical rail with its plan label rotated **`90° CCW`** (`Plus`), expandable again in one click.
5. **Original Reference URL(s):** REF-27 _(inspected 2026-12-22; desktop `1440×900`; analysis: `references/websites/REF-27`)_
6. **Screenshot / Visual Reference:** Not saved to disk — captured in subagent session artifacts.
7. **What Makes It Effective:** Solves the classic "5-to-7 plan matrix overflow" problem while keeping hidden tiers unmistakably discoverable and one tap away—beating total deletion/dropdown swapping!
8. **Design Principles Behind It:** User-driven focus; spatial permanence (rail preserves tier order); progressive disclosure without amnesia.
9. **Intended Use Cases:** Multi-tier fintech/banking plans (`Standard / Plus / Premium / Metal / Ultra`), SaaS enterprise matrices, telecom bundles, hardware SKU compare tables.
10. **Suitable Website Categories:** Fintech, B2B SaaS, telecom, ecommerce comparison views.
11. **Unsuitable Use Cases:** Simple 2–3 plan pricing pages where full columns fit effortlessly at `1024px`.
12. **Accessibility Considerations:** **Critical fix over REF-27:** give every collapse control a **visible label naming the plan** (e.g. `Hide Plus` / `Show Plus`, NOT bare `checkbox` with `aria-label="Collapse"`!), sync `aria-expanded` / `aria-pressed`, use real `<th>` headers with `scope="col"`, keep `tabular-nums` in rate cells, and ensure `writing-mode: vertical-rl; transform: rotate(180deg)` rails remain clickable `≥ 36px` wide.
13. **Responsive Considerations:** On `<768px`, switch to a **2-tier pin selector** (`Compare [Standard ⌄] vs [Metal ⌄]`) instead of rotated vertical rails.
14. **Implementation Complexity:** `medium` — CSS Grid dynamic `grid-template-columns` (`44px` when collapsed vs `1fr` when expanded) + React/vanilla state tracking visible plan IDs (enforce min 1–2 visible!).
15. **Potential Implementation Approach:** Store `collapsedIds: Set<string>`; collapsed header renders vertical button restoring that column; cells swap to blank slender hairline strips preserving row height alignment.
16. **Related Design Elements:** `WDI-LAY-004` (pricing catalog & scroll-spy rail), `WDI-INT-006` (on-demand compare mode toggle).
17. **Confidence Level:** `high` — Live interactive collapse test confirmed on REF-27 `/our-pricing-plans/`.

## Originality & Adaptation Check

- **Transferable principle:** Shrink deselected pricing columns into narrow `90°`-rotated vertical restore rails so users compare any subset of 5+ tiers without horizontal overflow.
- **Source-specific expression (do NOT copy):** REF-27's metallic plan names, `geometric grotesque` typography, or empty `/legal/paid-plans/` anchors.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-22 | created | Batch 3 extraction from REF-27 |
