---
id: WDI-TYP-010
name: Monumental Light-Weight Numeral Anchor
category: typography
epistemic_type: derived
confidence: high
complexity: low
context_tags:
  - numerals
  - telemetry
  - reviews
  - display-type
  - hardware
sources:
  - REF-30
  - REF-34
last_updated: 2026-12-22
---

# WDI-TYP-010 — Monumental Light-Weight Numeral Anchor

> **Epistemic Type:** `derived` — Abstracted across **2 independent `[OBS]` flagship hardware sites**: REF-30 (`155px` `w400` PDP rating `"4.5"` / `95px` M) and REF-34 India (`72px` `w400` `lh: 1` [redacted-sku] spec counters `"4.1 s"`, `"294 km/h"`).

## Core Metadata

1. **Unique ID:** `WDI-TYP-010`
2. **Name:** Monumental Light-Weight Numeral Anchor
3. **Category:** `typography`
4. **Description:** Turns dry quantitative proof—aggregate review score (`4.5/5`) or headline engineering specs (`4.1 s`, `290 kW`, `294 km/h`)—into calm, museum-label focal points using oversized **`72–155px` regular/light (`300–400`)** numerals at `line-height: 1.0`, baseline-aligned smaller units, and reduced-motion-safe odometer reveals.
5. **Original Reference URL(s):**
   - REF-30 _(`155px` D / `105px` T / `95px` M `w400` rating anchor)_
   - REF-34 _(`71.975px` `w400` `lh: 1` spec counter gated by `prefers-reduced-motion: no-preference`)_
6. **Screenshot / Visual Reference:** Not saved to disk — verified via `get_css_styles` on both live sites.
7. **What Makes It Effective:** Conveys precision engineering and social-proof authority without loud bold badge spam, letting proportion and whitespace do all the persuasive work.
8. **Design Principles Behind It:** Scale-as-hierarchy; lightweight elegance (avoids clunky `800–900` sports-ticker yelling); baseline unit pairing.
9. **Intended Use Cases:** Flagship hardware spec bands, review summary headers, climate/impact annual reports, fintech milestone stats, SaaS benchmarks.
10. **Suitable Website Categories:** DTC hardware, automotive/luxury, fintech, science/public reports, B2B platforms.
11. **Unsuitable Use Cases:** Dense 20-row spreadsheets where compact `13–14px` alignment matters more than drama.
12. **Accessibility Considerations:** **Fix both sites' gaps:** **enable `font-variant-numeric: tabular-nums`** (missing on BOTH REF-30 & REF-34!), gate counter animations inside `@media (prefers-reduced-motion: no-preference)` so final values show immediately (never freeze mid-count at `45%` beside `95%` like REF-24 or hide `$345,966` from a11y tree like REF-26!), and write concise screen-reader phrases (`"4.5 out of 5 stars"`).
13. **Responsive Considerations:** Scale fluidly via `clamp(3.5rem, 10vw, 9.7rem)` so 3-digit values (`294 km/h`) never clip horizontally on `390px` phones.
14. **Implementation Complexity:** `low` — CSS display class + `tabular-nums` + optional `prefers-reduced-motion` progressive counter keeping real final text in DOM.
15. **Potential Implementation Approach:** `<p class="stat-anchor"><span class="stat-num">4.1</span> <span class="stat-unit">s</span></p>` with `.stat-num { font-size: clamp(3.5rem, 7vw, 7.5rem); font-weight: 400; line-height: 1; font-variant-numeric: tabular-nums; }`.
16. **Related Design Elements:** `WDI-CMP-002` (AI review synthesis & aspect chips), `WDI-TYP-003` (optical tracking curve), `WDI-CMP-006` (52px editable calculator numeral).
17. **Confidence Level:** `high` — **2** independent flagship live observations with exact `get_css_styles` values.

## Originality & Adaptation Check

- **Transferable principle:** Showcase 1–3 decisive quantitative specs or review scores at `72–155px` weight `400` (`tabular-nums`, `lh: 1`) with baseline-aligned units and reduced-motion-safe final DOM text.
- **Source-specific expression (do NOT copy):** proprietary display font binaries or specific vehicle/vacuum numbers.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-22 | created | Derived `[DER]` during Post-Batch 3 synthesis across REF-30 and REF-34 |
