---
id: WDI-LAY-011
name: Scene-Adjustable Split Configurator
category: layouts
epistemic_type: observed
confidence: high
complexity: high
context_tags:
  - configurator
  - high-aov
  - fuzzy-search
  - automotive
  - studio
sources:
  - REF-34
last_updated: 2026-12-22
---

# WDI-LAY-011 — Scene-Adjustable Split Configurator

> **Epistemic Type:** `observed` — Directly verified live on REF-34 India's login-free [redacted-sku] Configurator (`1440×900`, `swatch-only crimson` swatch & `Adjust scene` popover tested).

## Core Metadata

1. **Unique ID:** `WDI-LAY-011`
2. **Name:** Scene-Adjustable Split Configurator
3. **Category:** `layouts`
4. **Description:** A `65/35` high-complexity customization workspace pairing a sticky photorealistic Image-on-Demand canvas—complete with a frosted `Adjust scene` lighting/environment popover (`Day`/`Night` + 3 backdrops), `Before/After`, `360°`, and 10-angle thumbnails—against a parallel, fuzzy-searchable (`fuzzy search`) accordion rail with preset recommendations and shareable build codes.
5. **Original Reference URL(s):** REF-34 _(inspected 2026-12-22; desktop `1440×900`; analysis: `references/websites/REF-34`)_
6. **Screenshot / Visual Reference:** Not saved to disk — captured in subagent session artifacts.
7. **What Makes It Effective:** Manages **100+ interdependent options** without forcing users through endless linear wizard pages (contrast `WDI-UXP-001` REF-01 REF-05 steps!)—while testing finishes under realistic lighting boosts buyer confidence.
8. **Design Principles Behind It:** Parallel expert control; environmental realism; portable state serialization (`shareable build code`).
9. **Intended Use Cases:** Vehicles, bespoke furniture, modular kitchens, custom PCs/bikes, luxury watches, architectural finishes.
10. **Suitable Website Categories:** Automotive/luxury, high-AOV DTC customization, industrial configurators.
11. **Unsuitable Use Cases:** Simple 2–5 SKU hardware (use `WDI-UXP-001` stepped flow instead!).
12. **Accessibility Considerations:** **Fix REF-34's bugs:** expose mutually exclusive paint swatches as `role="radio"` (NOT `checkbox`!), **sync all angle thumbnails** to the active paint finish (REF-34 kept 10 thumbs White!), enable `tabular-nums` on live totals (`INR 2,11,29,000`), avoid truncating tax disclaimers, honor `motion-reduce:transition-none`.
13. **Responsive Considerations:** Pin compact visualizer + live total bar at top (`~40%` height) above scrollable option accordions on `<900px`, tucking `Adjust scene` into an icon button.
14. **Implementation Complexity:** `high` — Dynamic render/IoD backend, fuzzy option indexing, shareable configuration code state.
15. **Potential Implementation Approach:** Grid `minmax(0, 1.85fr) minmax(320px, 1fr)`; sticky left stage holds layered scene/product viewer + frosted dark-glass scene popover; right rail embeds search box, preset starter, narrative swatch groups (`Contrasts`, `Shades`, `Dreams`, `Legends`, `Custom`), and top live price bar.
16. **Related Design Elements:** `WDI-UXP-001` (linear stepped configurator — opposite valid approach for low option counts!), `WDI-TYP-010` (monumental spec numerals).
17. **Confidence Level:** `high` — Live login-free configurator verification + swatch/popover interaction test.

## Originality & Adaptation Check

- **Transferable principle:** For 50–100+ option configurators, use a `65/35` parallel workspace with lighting/scene switcher, fuzzy search, narrative swatch tiers, and shareable build codes.
- **Source-specific expression (do NOT copy):** REF-34 911 imagery, `"shareable build code"` name, or `Oasis`/`Whiteroom` backdrop assets.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-22 | created | Batch 3 extraction from REF-34 |
