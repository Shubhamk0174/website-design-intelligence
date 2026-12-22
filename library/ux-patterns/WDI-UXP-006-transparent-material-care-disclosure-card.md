---
id: WDI-UXP-006
name: Transparent Material & Care Disclosure Card
category: ux-patterns
epistemic_type: observed
confidence: high
complexity: low
context_tags:
  - ecommerce
  - pdp
  - trust
  - provenance
  - honesty
sources:
  - REF-18
last_updated: 2026-12-22
---

# WDI-UXP-006 — Transparent Material & Care Disclosure Card

> **Epistemic Type:** `observed` — Directly verified live on REF-18 [redacted-sku] PDP (pilling caveat + sweater-stone link + exact grams/origin/certifications!).

## Core Metadata

1. **Unique ID:** `WDI-UXP-006`
2. **Name:** Transparent Material & Care Disclosure Card
3. **Category:** `ux-patterns`
4. **Description:** Places verifiable product provenance (exact weight, fabric GSM/oz, certification badges, factory country) directly alongside a candid bordered durability caveat (e.g., *"knitted garments are prone to pilling, and this style is no exception"*) and a direct DIY care/repair guide link right beneath the buy-box CTA.
5. **Original Reference URL(s):** REF-18 _(inspected 2026-12-21; analysis: `references/websites/REF-18`)_
6. **Screenshot / Visual Reference:** Not saved to disk — captured in subagent session artifacts.
7. **What Makes It Effective:** Cuts greenwashing skepticism immediately, sets realistic longevity expectations before purchase, reduces frustration-driven returns, and extends product lifespan via self-service care.
8. **Design Principles Behind It:** Pre-purchase honesty; verifiable specificity over vague adjectives ("responsibly sourced" → `Made in Sri Lanka`, `451 g`, `Fair Trade™`); lifecycle stewardship.
9. **Intended Use Cases:** Apparel/footwear, outdoor gear, furniture, cookware, electronics (repairability score!), food/supplements, beauty formulations.
10. **Suitable Website Categories:** Ecommerce, DTC physical goods, sustainable/circular retail, hardware.
11. **Unsuitable Use Cases:** Purely ephemeral digital downloads or novelty gifts with zero durability/maintenance trade-offs.
12. **Accessibility Considerations:** Keep disclaimer text high contrast (`≥ 4.5:1`), avoid tiny footnotes (`≥ 14px`), and link care/repair guides with descriptive anchor text (never bare `"Learn More"`!).
13. **Responsive Considerations:** Render cleanly as a single full-width bordered card directly below `Add to Bag` / `Specs` on `<768px` (zero clipping behind floating `Chat`/`15%` widgets!).
14. **Implementation Complexity:** `low` — Structured product metadata (`origin`, `weight`, `certifications[]`, `caveat`, `care_guide_url`).
15. **Potential Implementation Approach:** Pair 2–3 verified certification chips with a concise bordered callout naming *one concrete trade-off* + linked care action.
16. **Related Design Elements:** `WDI-CMP-008` (New vs Used buy-box toggle), `WDI-CMP-005` (anti-self-bias competitor chart), `WDI-UXP-009` (policy-first summary block).
17. **Confidence Level:** `high` — Verified live on REF-18 PDP `25543`.

## Originality & Adaptation Check

- **Transferable principle:** Pair specific verifiable origin/material specs with one candid durability caveat and a linked DIY care/repair guide beside the CTA.
- **Source-specific expression (do NOT copy):** REF-18's sweater-stone story, [redacted-sku] specs, or Fair Trade badge artwork.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-22 | created | Batch 2 extraction from REF-18 |
