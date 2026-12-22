---
id: WDI-CMP-005
name: Anti-Self-Bias Competitor Comparison Chart
category: components
epistemic_type: observed
confidence: high
complexity: medium
context_tags:
  - trust
  - pricing
  - comparison
  - fintech
  - transparency
sources:
  - REF-16
last_updated: 2026-12-22
---

# WDI-CMP-005 — Anti-Self-Bias Competitor Comparison Chart

> **Epistemic Type:** `observed` — Directly verified live on REF-16 (`REF-16`, honest live comparison where **REF-16 ranked #2** behind a competitor on an inspected corridor!).

## Core Metadata

1. **Unique ID:** `WDI-CMP-005`
2. **Name:** Anti-Self-Bias Competitor Comparison Chart
3. **Category:** `components`
4. **Description:** A live interactive price/rate comparison table that ranks competitors strictly by real outcome—explicitly showing the host brand at `#2` or lower when a rival is cheaper, paired with a visible methodology link, timestamp, and candid empty-state messaging when data is unavailable.
5. **Original Reference URL(s):** REF-16 _(inspected 2026-12-21; desktop `1440×900` & mobile `390×844`; analysis: `external archive (REF-16)`)_
6. **Screenshot / Visual Reference:** Not saved to disk — captured in subagent session artifacts.
7. **What Makes It Effective:** Instantly shatters the "rigged vendor checkmark matrix" skepticism buyers bring to commercial comparison tables—earning extraordinary brand credibility that lifts trust even when a rival wins one row.
8. **Design Principles Behind It:** Costly signaling & radical transparency; verifiable methodology over marketing assertions.
9. **Intended Use Cases:** FX/remittance providers, cloud hosting/pricing comparisons, insurance brokers, shipping/logistics quotes, travel aggregators.
10. **Suitable Website Categories:** Fintech, SaaS infrastructure, marketplaces, price-sensitive consumer utilities.
11. **Unsuitable Use Cases:** Categories with no objective standardized comparison unit (e.g., bespoke creative agencies) or unverifiable competitor data.
12. **Accessibility Considerations:** Mark up as semantic `<table>` with `<caption>`, `<th scope="col">`, `tabular-nums`, clear visual + text winner/delta indicator (never color-only!), and polite `aria-live` updates when corridor/input changes.
13. **Responsive Considerations:** Convert wide multi-column rows into stacked comparison cards on `<640px`, keeping provider name, total received/cost, delta vs best, and fee breakdown readable without horizontal clipping.
14. **Implementation Complexity:** `medium` — Requires honest live or periodically verified fee/rate API, methodology disclosure modal/page, and timestamped caching with clear fallback states.
15. **Potential Implementation Approach:** Sort rows deterministically by net user outcome (`received_amount DESC` or `total_cost ASC`); highlight the host row neutrally (subtle border/tint) without rigging sort order; render `"As of <timestamp> · How we collect this data"`.
16. **Related Design Elements:** `WDI-CMP-006` (display-numeral quote calculator), `WDI-UXP-006` (radical material/care honesty).
17. **Confidence Level:** `high` — Live corridor output directly observed showing host brand ranked `#2`.

## Originality & Adaptation Check

- **Transferable principle:** Sort competitor comparisons strictly on real user outcome—never rig rank—and attach timestamped methodology + honest empty states.
- **Source-specific expression (do NOT copy):** REF-16's lime/forest palette, logo assets, or proprietary FX corridor data feed.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-22 | created | Batch 2 extraction from REF-16 |
