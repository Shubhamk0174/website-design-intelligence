---
id: WDI-UXP-011
name: Preset-Synced Usage Pricing
category: ux-patterns
epistemic_type: observed
confidence: high
complexity: medium
context_tags:
  - pricing
  - usage-based
  - serverless
  - calculator
  - tabular-nums
sources:
  - REF-26
last_updated: 2026-12-22
---

# WDI-UXP-011 — Preset-Synced Usage Pricing

> **Epistemic Type:** `observed` — Directly verified live on REF-26 `/pricing` (`AI agent app, a backend per user` updated Launch estimate **`$16 → $94/mo`** live!).

## Core Metadata

1. **Unique ID:** `WDI-UXP-011`
2. **Name:** Preset-Synced Usage Pricing
3. **Category:** `ux-patterns`
4. **Description:** Replaces intimidating raw CU/GB slider calculators with **5 concrete, narrative real-world workload presets** (e.g. `"AI agent app, a backend per user — 100 isolated backends"`) synced instantaneously across tier-card cost dropdowns, a pausable scenario carousel, and a `tabular-nums` line-item breakdown table.
5. **Original Reference URL(s):** REF-26 _(inspected 2026-12-22; desktop `1440×900`; analysis: `external archive (REF-26)`)_
6. **Screenshot / Visual Reference:** Not saved to disk — verified live dropdown interaction (`$16 /mo` → `$94 /mo`).
7. **What Makes It Effective:** Solves usage-based pricing paralysis (*"what will **my** app actually pay?"*) far faster than empty sliders that force novices to guess compute-unit hours.
8. **Design Principles Behind It:** Recognition over computation; coherent cross-section state sync; concrete mental models.
9. **Intended Use Cases:** Serverless databases, cloud hosting, AI token APIs, observability/logging, email/SMS infrastructure, video transcoding.
10. **Suitable Website Categories:** Developer tools, cloud infrastructure, B2B SaaS, API-first fintech.
11. **Unsuitable Use Cases:** Simple flat-rate seat subscriptions (`WDI-LAY-004` / `WDI-CMP-009` are simpler!).
12. **Accessibility Considerations:** **Fix REF-26's 3 bugs:** NEVER put `tabindex="0" aria-hidden="true"` on tooltip info icons (broke Agentic to `63`!), enable `tabular-nums` on **BOTH** the card hero price **and** the breakdown table, keep dropdown labels wide enough so names don't truncate (`"AI agent app, a backe..."`), and keep HTML unit rates identical to `/pricing.md` (`$0.002/hr` vs `$1.50/mo` delta!).
13. **Responsive Considerations:** Sync one compact preset `<select>` above stacked cards on `<768px` and wrap the breakdown table cleanly with horizontal scroll hint + sticky first column.
14. **Implementation Complexity:** `medium` — Shared preset JSON model driving card totals, carousel cards, and line-item calculation table.
15. **Potential Implementation Approach:** Define 4–6 recognizable archetype presets (`Hobby blog`, `Startup SaaS`, `Multi-tenant B2B`, `AI agent fleet`); selecting updates tier card estimate + highlights active line-item drivers (`Compute`, `Storage`, `Branches`). Pair optional `"Custom estimator"` link below for power users.
16. **Related Design Elements:** `WDI-LAY-004` (pricing catalog & scroll-spy rail), `WDI-VIS-012` (hatched-envelope autoscaling chart), `WDI-CMP-006` (display-numeral quote calculator).
17. **Confidence Level:** `high` — Live interactive dropdown recalculation verified on `REF-26`.

## Originality & Adaptation Check

- **Transferable principle:** Bind 4–6 concrete workload archetype presets simultaneously to tier-card estimates, a pausable scenario strip, and a `tabular-nums` line-item breakdown table.
- **Source-specific expression (do NOT copy):** REF-26's exact tier names, unit prices, or parent cloud platform branding.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-22 | created | Batch 3 extraction from REF-26 |
