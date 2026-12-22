---
id: WDI-UXP-009
name: Policy-First Summary Block
category: ux-patterns
epistemic_type: derived
confidence: high
complexity: low
context_tags:
  - checkout
  - risk-reversal
  - trust
  - booking
  - ecommerce
sources:
  - REF-19
  - REF-20
  - REF-18
  - REF-27
  - REF-30
last_updated: 2026-12-22
---

# WDI-UXP-009 — Policy-First Summary Block

> **Epistemic Type:** `observed` — Directly verified live on REF-19 (exact cancellation deadline + `"You won't be charged yet"`), corroborated by REF-20 (renewal math directly under pill CTA) and REF-18 (Ironclad Guarantee + return/repair terms).

## Core Metadata

1. **Unique ID:** `WDI-UXP-009`
2. **Name:** Policy-First Summary Block
3. **Category:** `ux-patterns`
4. **Description:** Anchors concrete, deadline-based risk-reversal terms (`"Free cancellation before 8 January 2027"`, `"No prepayment needed"`, `"You won't be charged yet"`, `"Then ₹139/month. Cancel anytime."`) directly adjacent to the primary commit CTA—paired with calm neutral/positive styling rather than red scarcity alarms.
5. **Original Reference URL(s):**
   - REF-19 _(inspected 2026-12-21; analysis: `references/websites/REF-19`)_
   - REF-20 _(trial-to-renewal line beside CTA)_
6. **Screenshot / Visual Reference:** Not saved to disk — captured in subagent session artifacts.
7. **What Makes It Effective:** Removes peak commitment anxiety precisely where users hesitate (*"Will I lose money if plans change?"*), driving conversion ethically without urgency manipulation.
8. **Design Principles Behind It:** Point-of-decision transparency; specific dates over vague reassurance ("Free cancellation" → exact cutoff date & timezone!).
9. **Intended Use Cases:** Travel reservations, subscription trials, high-AOV ecommerce, SaaS annual upgrades, appointment scheduling, event ticketing.
10. **Suitable Website Categories:** Travel/hospitality, fintech/SaaS, ecommerce, media subscriptions, healthcare/mobility.
11. **Unsuitable Use Cases:** Zero-cost downloads or anonymous content browsing with no commitment.
12. **Accessibility Considerations:** Keep text `≥ 13–14px` and `≥ 4.5:1` contrast (green `#0f7a52` / `#127e38` or dark neutral `#1a1a1a`—**never** low-contrast pale green `#4bb550` like REF-17 `2.61:1`!); ensure consistency with fine print (avoid REF-19's `"No prepayment"` contradicting `"INR 10 pre-authorisation"`!).
13. **Responsive Considerations:** Render directly beneath the sticky mobile action CTA with compact vertical spacing (`4–8px`) so users never tap blindly before reading the renewal/cancellation date.
14. **Implementation Complexity:** `low` — Server-computed localized deadline date + 1–2 concise policy bullets beside `<button type="submit">`.
15. **Potential Implementation Approach:** Bind policy copy to the *same backend rules* executing the charge/refund engine so UI promises never contradict fine print or invoice math.
16. **Related Design Elements:** `WDI-UXP-006` (material & care disclosure), `WDI-CMP-009` (dual-billing plan card), `WDI-CMP-005` (anti-self-bias comparison).
17. **Confidence Level:** `high` — Live verification across REF-19, REF-20, and REF-18.

## Originality & Adaptation Check

- **Transferable principle:** Put exact backend-synced cancellation deadlines, renewal math, and zero-charge reassurance directly beside commit CTAs without red scarcity styling.
- **Source-specific expression (do NOT copy):** REF-19's red destructive `"1 left"` chrome, locked Genius teasers, or specific property fine print.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-22 | created | Batch 2 extraction from REF-19 (corroborated by REF-20) |
| 2026-12-22 | merged | Promoted to `derived` (`Batch 3`): enriched with REF-27 (multi-entity PRA/FCA regulatory footer + FSCS/Switch trust marks) and REF-30 (WhatsApp/email/toll-free + statutory importer/CIN + anti-scam warning!) |
