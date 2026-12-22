---
id: WDI-VIS-012
name: Hatched-Envelope Autoscaling Chart
category: visual-treatments
epistemic_type: observed
confidence: high
complexity: medium
context_tags:
  - data-viz
  - serverless
  - billing
  - halftone
  - dev-tools
sources:
  - REF-26
last_updated: 2026-12-22
---

# WDI-VIS-012 — Hatched-Envelope Autoscaling Chart

> **Epistemic Type:** `observed` — Directly verified live on REF-26 (`REF-26`; `Avoid outages` ↔ `Save costs` toggle tested!).

## Core Metadata

1. **Unique ID:** `WDI-VIS-012`
2. **Name:** Hatched-Envelope Autoscaling Chart
3. **Category:** `visual-treatments`
4. **Description:** Makes variable infrastructure cost savings legible in `<2s` using a crisp dot-matrix/SVG curve paired with a **hatched envelope** showing wasted fixed-provisioned headroom above real-time stepped autoscaling—controlled by a sharp-cornered dual-narrative toggle (`Avoid outages` ↔ `Save costs`) updating tooltip & savings KPI live.
5. **Original Reference URL(s):** REF-26 _(inspected 2026-12-22; desktop `1440×900` & mobile `390×844`; analysis: `external archive (REF-26)`)_
6. **Screenshot / Visual Reference:** Not saved to disk — verified live before & after clicking `Save costs`.
7. **What Makes It Effective:** Translates abstract "elastic compute" into visceral wasted-spend geometry—far stronger than generic bullet points or glowing AI wave graphics.
8. **Design Principles Behind It:** Visual delta encoding (area = money wasted); interactive narrative perspective switch (`Reliability` vs `Cost`).
9. **Intended Use Cases:** Serverless clouds, autoscaling databases, elastic Kubernetes, AI GPU inference billing, energy/grid optimization tools.
10. **Suitable Website Categories:** Developer platforms, cloud/infrastructure SaaS, technical fintech.
11. **Unsuitable Use Cases:** Flat-rate consumer plans with zero elastic resource delta.
12. **Accessibility Considerations:** **Fix REF-26's 2 bugs:** expose the live animated savings figure (`$345,966 SAVED`) as real readable DOM text in the accessibility tree (REF-26 left only `"$ SAVED..."`!), and keep heading contrast `≥ 4.5:1` on mobile (REF-26's `#autoscaling h2` dropped to `22px` `4.26:1`!). Pair SVG hatch with `role="img"` + concise summary caption.
13. **Responsive Considerations:** Preserve crisp `viewBox` aspect scaling and simplify dense axis ticks on `<640px`; keep the `0px` segmented toggle full-width above the chart.
14. **Implementation Complexity:** `medium` — SVG `<pattern>` diagonal hatch + stepped polyline + 2-state React/vanilla toggle.
15. **Potential Implementation Approach:** Draw static hatched fixed-ceiling polygon (`aria-hidden`) layered behind real-time/illustrative stepped curve; toggle switches narrative annotation (`Spike absorbed` vs `80% idle saved`) and clearly labels illustrative data!
16. **Related Design Elements:** `WDI-VIS-005` (REF-14 `1px` active-idle micro-diagrams), `WDI-UXP-011` (preset-synced usage pricing).
17. **Confidence Level:** `high` — Live toggle & visual frame change verified on `REF-26`.

## Originality & Adaptation Check

- **Transferable principle:** Hatch the unused area between a fixed ceiling and a stepped elastic demand curve, toggling between Reliability (`Avoid outages`) and Efficiency (`Save costs`) views with accessible text summaries.
- **Source-specific expression (do NOT copy):** REF-26's `#34d59a` emerald brand green, `$345,966` figure, or pixel halftone artwork.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-22 | created | Batch 3 extraction from REF-26 |
