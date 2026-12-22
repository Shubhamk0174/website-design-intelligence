---
id: WDI-CMP-009
name: Tier-Tinted Dual-Billing Plan Card
category: components
epistemic_type: observed
confidence: high
complexity: low
context_tags:
  - pricing
  - subscription
  - prepaid
  - localization
  - tiers
sources:
  - REF-20
last_updated: 2026-12-22
---

# WDI-CMP-009 — Tier-Tinted Dual-Billing Plan Card

> **Epistemic Type:** `observed` — Directly verified live on REF-20 India `/in-en/premium/#plans` (desktop `1440×900` & mobile `390×844`, `96/100/100/50`).

## Core Metadata

1. **Unique ID:** `WDI-CMP-009`
2. **Name:** Tier-Tinted Dual-Billing Plan Card
3. **Category:** `components`
4. **Description:** Dark neutral subscription plan cards where each tier owns one high-contrast semantic accent color (corner ribbon badge, plan heading, primary pill CTA)—paired with an optional outlined secondary `"One-time payment"` prepaid CTA and 1-line post-trial renewal math directly beneath.
5. **Original Reference URL(s):** REF-20 _(inspected 2026-12-21; desktop `1440×900` & mobile `390×844`; analysis: `references/websites/REF-20`)_
6. **Screenshot / Visual Reference:** Not saved to disk — captured in subagent session artifacts.
7. **What Makes It Effective:** Color-codes tier identity (`#1ED760` Standard / `#F3FF46` Platinum / `#96F0B6` Student) for rapid visual mapping while directly solving autopay/mandate friction in prepaid-preferring markets like India—and builds trust via explicit renewal math.
8. **Design Principles Behind It:** Semantic color grouping; payment-method autonomy; transparent recurring terms.
9. **Intended Use Cases:** Consumer streaming/media subscriptions, telecom plans, mobile-first SaaS in markets with UPI/prepaid preference, education discounts.
10. **Suitable Website Categories:** Entertainment/media, consumer SaaS, edtech, telecom, fitness apps.
11. **Unsuitable Use Cases:** Complex usage-based enterprise pricing (use `WDI-LAY-004` + `WDI-VIS-005`), regulated banking cards needing single institutional tone.
12. **Accessibility Considerations:** Give recurring and prepaid buttons **distinct accessible names matching visible labels** (fix REF-20's bug where BOTH shared `aria-label="Checkout for Premium Standard"`!); check every tier accent color for `≥ 4.5:1` contrast against dark card fill AND dark ink on bright pill buttons.
13. **Responsive Considerations:** Stack cards full-width on `<900px` with full-width `48px` pill CTAs; **reserve a fixed top-badge slot height on ALL columns** on desktop (fixes REF-20's ~16px misalignment on unbadged Platinum card!).
14. **Implementation Complexity:** `low` — CSS custom property `--tier-accent` scoped per card; flex-column layout with `margin-top: auto` pinning bottom terms/CTAs evenly.
15. **Potential Implementation Approach:** Card grid `repeat(auto-fit, minmax(280px, 1fr))`; scoped `--tier-accent` drives ribbon/title/CTA; pair optional expandable comparison table below for 3+ tiers so buyers don't diff bullets mentally.
16. **Related Design Elements:** `WDI-LAY-004` (pricing catalog + rail), `WDI-VIS-003` (polarity-safe domain accents).
17. **Confidence Level:** `high` — Direct live desktop + mobile verification with computed hex tokens (`#1ED760`, `#F3FF46`, `#96F0B6`).

## Originality & Adaptation Check

- **Transferable principle:** Tint each neutral dark plan card with its own verified tier accent token, pair recurring + prepaid CTAs in autopay-sensitive markets, and print renewal math right below.
- **Source-specific expression (do NOT copy):** REF-20's exact hex triad, ₹99/₹299 copy, or circular pill branding.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-22 | created | Batch 2 extraction from REF-20 |
