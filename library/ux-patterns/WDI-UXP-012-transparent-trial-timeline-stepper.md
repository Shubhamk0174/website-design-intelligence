---
id: WDI-UXP-012
name: Transparent Trial Timeline Stepper
category: ux-patterns
epistemic_type: observed
confidence: high
complexity: low
context_tags:
  - trial
  - onboarding
  - trust
  - anti-dark-pattern
  - pricing
sources:
  - REF-32
last_updated: 2026-12-22
---

# WDI-UXP-012 — Transparent Trial Timeline Stepper

> **Epistemic Type:** `observed` — Directly verified live on REF-32 `/super` (`Today → Day 28 → Day 30` vertical timeline beneath Eclipse navy hero!).

## Core Metadata

1. **Unique ID:** `WDI-UXP-012`
2. **Name:** Transparent Trial Timeline Stepper
3. **Category:** `ux-patterns`
4. **Description:** Reduces free-trial cancellation anxiety right below plan pricing via a compact 3-milestone vertical timeline (`Today: Instant full access` → `Day N−2: We'll remind you before your trial ends` → `Day N: First charge unless canceled`).
5. **Original Reference URL(s):** REF-32 _(inspected 2026-12-22; desktop `1440×900`; analysis: `references/websites/REF-32`)_
6. **Screenshot / Visual Reference:** Not saved to disk — captured in subagent session artifacts.
7. **What Makes It Effective:** Directly disarms the #1 fear blocking trial starts (*"I'll forget to cancel and get billed silently"*) with a clear promise and visual rhythm—building goodwill before asking for payment details.
8. **Design Principles Behind It:** Temporal transparency; explicit reminder commitment; cognitive reassurance.
9. **Intended Use Cases:** Consumer subscriptions, SaaS free trials, media apps, fitness/edtech memberships, paid newsletters.
10. **Suitable Website Categories:** Entertainment/media, edtech, SaaS, consumer apps, fintech memberships.
11. **Unsuitable Use Cases:** Truly free-forever products or one-time purchases with no renewal clock.
12. **Accessibility Considerations:** Mark up as semantic `<ol>` (`<li>` per step) with decorative rail line `aria-hidden="true"`; **enforce single-source-of-truth duration math** (REF-32 contradicted itself live: homepage `"TRY 1 WEEK FREE"` vs `/super` `"START MY 4 WEEKS FREE"` + `"Day 28"` / `"Day 30"`!). Keep body text `≥ 14px` and `≥ 4.5:1` contrast.
13. **Responsive Considerations:** Naturally vertical—fits effortlessly on `390px` phones directly beneath the sticky trial CTA without wrapping strain.
14. **Implementation Complexity:** `low` — Semantic `<ol>` with `::before` vertical gradient bar and 3 milestone icon nodes backed by the exact `trialDays` billing constant.
15. **Potential Implementation Approach:** Compute reminder & billing labels directly from `trialDays` (`Day ${trialDays - 2}`, `Day ${trialDays}`) and format exact renewal date + price in local currency!
16. **Related Design Elements:** `WDI-UXP-009` (policy-first summary block), `WDI-CMP-009` (tier-tinted dual-billing plan card).
17. **Confidence Level:** `high` — Live `/super` verification (with live contradiction lesson logged!).

## Originality & Adaptation Check

- **Transferable principle:** Render a backend-synced 3-step `<ol>` trial timeline (`Start → Reminder → First Charge`) immediately below trial CTAs so users know exactly when they will be notified and billed.
- **Source-specific expression (do NOT copy):** REF-32's `#000437` holographic comet art or copy strings.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-22 | created | Batch 3 extraction from REF-32 |
