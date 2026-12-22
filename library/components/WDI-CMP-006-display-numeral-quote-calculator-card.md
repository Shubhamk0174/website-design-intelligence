---
id: WDI-CMP-006
name: Display-Numeral Quote Calculator Card
category: components
epistemic_type: derived
confidence: high
complexity: medium
context_tags:
  - calculator
  - fintech
  - quoting
  - hero
  - tabular-nums
sources:
  - REF-16
  - REF-27
last_updated: 2026-12-22
---

# WDI-CMP-006 — Display-Numeral Quote Calculator Card

> **Epistemic Type:** `observed` — Directly verified live on REF-16's hero (`1440×900` & `390×844`, `52px` editable display numeral inputs!).

## Core Metadata

1. **Unique ID:** `WDI-CMP-006`
2. **Name:** Display-Numeral Quote Calculator Card
3. **Category:** `components`
4. **Description:** An elevated pre-signup quoting card anchored by oversized editable display numerals (`~52px`, `tabular-nums`), bidirectional unit/currency dropdowns, a connected vertical fee-breakdown timeline (exact fee + rate + ETA), modal tax disclosure, and inline validation for corridor min/max limits.
5. **Original Reference URL(s):** REF-16 _(inspected 2026-12-21; desktop `1440×900` & mobile `390×844`; analysis: `external archive (REF-16)`)_
6. **Screenshot / Visual Reference:** Not saved to disk — captured in subagent session artifacts.
7. **What Makes It Effective:** Turns intimidating financial/utility quoting into a calm, tactile hero action users complete in 5 seconds *before* creating an account.
8. **Design Principles Behind It:** Immediate interactive proof; progressive calculation transparency; numeric hierarchy (`tabular-nums` prevents jitter while typing).
9. **Intended Use Cases:** FX/remittance, loan/mortgage estimators, SaaS seat/usage cost calculators, shipping/freight quotes, solar/EV savings calculators.
10. **Suitable Website Categories:** Fintech, payments, developer infrastructure, insurance, B2B SaaS, mobility/logistics.
11. **Unsuitable Use Cases:** Simple flat-rate subscriptions where there is nothing to calculate, editorial content sites.
12. **Accessibility Considerations:** Bind explicit `<label for>` above each numeral input; announce computed recipient total and min/max errors via `aria-live="polite"`; ensure currency/unit picker `<button>` has clear accessible name and `Escape` focus return; never block pinch-zoom.
13. **Responsive Considerations:** Scale numeral input smoothly via `clamp(28px, 6vw, 52px)` on `<420px` so 8-digit values never clip inside the card, stacking currency badge compactly beside the input.
14. **Implementation Complexity:** `medium` — Debounced bidirectional calculation, decimal/locale formatting (`Intl.NumberFormat`), corridor rule validation, accessible popover breakdown.
15. **Potential Implementation Approach:** Two oversized `<input inputmode="decimal">` fields separated by a vertical hairline math ledger (`-` Fee, `=` Converted amount, `×` Guaranteed rate), dynamic ETA badge, and primary CTA preserving entered query state into onboarding.
16. **Related Design Elements:** `WDI-CMP-005` (honest competitor chart), `WDI-INT-005` (pauseable live FX updates), `WDI-VIS-003` (dual-polarity brand tokens).
17. **Confidence Level:** `high` — Direct live desktop + mobile testing.

## Originality & Adaptation Check

- **Transferable principle:** Make the hero calculator feel monumental and tactile with `clamp()`/`tabular-nums` inputs, a vertical fee-math timeline, and inline limit feedback.
- **Source-specific expression (do NOT copy):** REF-16's lime accent colors, lock iconography, or proprietary transfer copy.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-22 | created | Batch 2 extraction from REF-16 |
| 2026-12-22 | merged | Promoted to `derived` (`Batch 3`): enriched with REF-27 `/currency-converter/` (live fair-usage fee reveal flipping `No fees £0.00` → `Additional fees` above threshold; fix `tabular-nums`, input masking `£5,001,000` bug, and raw `<feesLink>` tooltip leak!) |
