---
id: WDI-LAY-012
name: Dark-to-Light Chapter Polarity Cadence
category: layouts
epistemic_type: derived
confidence: high
complexity: low
context_tags:
  - polarity
  - pacing
  - dark-mode
  - light-mode
  - storytelling
sources:
  - REF-26
  - REF-30
  - REF-34
  - REF-31
  - REF-02
last_updated: 2026-12-22
---

# WDI-LAY-012 — Dark-to-Light Chapter Polarity Cadence

> **Epistemic Type:** `derived` — Abstracted across **5 independent `[OBS]` sites** spanning dev infrastructure (`REF-26` `#000 ↔ #e4f1eb` mint), consumer hardware (`REF-30` `#000` lab ↔ `#fff` retail), luxury auto (`REF-34` `#fff ↔ #010205`), mobility (`REF-31` `#000` Rider → photo bridge → `#fff` Earner/B2B), and fintech (`REF-02` light light design system ↔ dark Dev chapter).

## Core Metadata

1. **Unique ID:** `WDI-LAY-012`
2. **Name:** Dark-to-Light Chapter Polarity Cadence
3. **Category:** `layouts`
4. **Description:** Alternates high-drama dark chapters (`#000000` / `#010205` / `#18191b`) against crisp light or tinted editorial bands (`#ffffff` / `#e4f1eb` mint) across a single landing scroll—assigning dark polarity to immersion/engineering/urgency and light polarity to reading, pricing, trust, and retail comparison.
5. **Original Reference URL(s):**
   - REF-26 _(`#000000` ↔ `#e4f1eb` mint w/ sticky TOC tracking flips!)_
   - REF-30 _(exploded-motor `#000` ↔ studio `#fff` catalog)_
   - REF-34 _(scroll-triggered `#fff ↔ #010205` gallery inversion)_
   - REF-31 _(`#000` Rider → regional transit panorama bridge → `#fff` Earner/B2B)_
   - REF-02 _(Batch 1 light light design system ↔ dark Dev band)_
6. **Screenshot / Visual Reference:** Not saved to disk — verified live across 5 desktop + mobile studies.
7. **What Makes It Effective:** Breaks visual monotony on long landing pages *while* encoding semantic purpose (awe/urgency vs calm evaluation/shopping) far more gracefully than all-dark or all-white templates.
8. **Design Principles Behind It:** Purposeful figure-ground pacing; semantic polarity mapping; optional photographic bridge across the flip (`REF-31`).
9. **Intended Use Cases:** Multi-chapter product flagships, two-sided marketplaces, hardware DTC, cloud/AI platforms, luxury launches.
10. **Suitable Website Categories:** Dev tools, fintech, mobility, hardware ecommerce, luxury automotive.
11. **Unsuitable Use Cases:** Urgent single-purpose utility forms or pure text reading pages where sudden black↔white flashing causes eye strain.
12. **Accessibility Considerations:** Test **every** muted text & TOC token inside **both** polarities (REF-26 `#797d86` failed on `#e4f1eb` mint at `3.55:1` and mobile `#autoscaling` `22px` at `4.26:1`!). Ensure scroll-triggered inversions never flash white-on-white before JS fires (REF-34 bug!).
13. **Responsive Considerations:** Preserve crisp band padding (`48–64px` top/bottom) and use CSS `[data-surface="dark|light"]` scoping so headings/buttons flip contrast automatically with zero JS lag.
14. **Implementation Complexity:** `low` — `[data-surface="dark|light|mint"]` CSS custom-property blocks paired cleanly with `WDI-VIS-003` polarity-safe tokens.
15. **Potential Implementation Approach:** Map chapters by reader intent (e.g., `Hero/Urgent = dark`, `Architecture/Pricing = light/mint`, `Footer = dark`); optionally bridge hard seams with a full-bleed localized panorama (`REF-31`).
16. **Related Design Elements:** `WDI-VIS-003` (polarity-safe tokens), `WDI-VIS-006` (semantic mode surface switch), `WDI-VIS-010` (`oklab` scroll-driven blends).
17. **Confidence Level:** `high` — **5** independent cross-industry `[OBS]` benchmarks.

## Originality & Adaptation Check

- **Transferable principle:** Alternate dark and light/tinted full-bleed bands deliberately by chapter *job* (awe/engineering vs pricing/reading/trust) using pure CSS surface tokens.
- **Source-specific expression (do NOT copy):** Source photography, exact `#e4f1eb` mint or `#010205` hexes, or brand copy.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-22 | created | Derived `[DER]` during Post-Batch 3 synthesis across 5 independent sites |
