---
id: WDI-CMP-001
name: Partner-Tinted Quote Duo With Hanging Quotes
category: components
epistemic_type: observed
confidence: high
complexity: low
context_tags:
  - testimonials
  - social-proof
  - monochrome-host
  - chromatic-punctuation
  - b2b
sources:
  - REF-01
last_updated: 2026-12-21
---

# WDI-CMP-001 — Partner-Tinted Quote Duo With Hanging Quotes

> **Epistemic Type:** `observed` — Directly verified live on REF-01's homepage (`1440×900` & `390×844`).

---

## Core Metadata

1. **Unique ID:** `WDI-CMP-001`
2. **Name:** Partner-Tinted Quote Duo With Hanging Quotes
3. **Category:** `components`
4. **Description:** An asymmetric 2-card testimonial row (`flex: 1` wide + fixed narrow card, uniform height) that breaks a restrained monochrome host page by tinting each card exclusively with the **customer's own brand color**, adding a faint oversized watermark, hairline logo/attribution divider, and optically hung curly quotation marks.
5. **Original Reference URL(s):**
   - REF-01 _(2026-12-21; D+M; `references/websites/REF-01`)_
6. **Screenshot / Visual Reference:** Not saved to disk — inspected via live browser screenshots (`Coinbase` tinted pale blue + `Sierra` white; `Scale` white + `Ramp` `#e4f222` volt; mobile horizontal strip revealing `Replit` & `Opendoor`).
7. **What Makes It Effective:** Breaks long vertical monochrome scroll fatigue with authentic color rhythm while foregrounding customer identity above self-promotion—making social proof look editorial and confident rather than slapped in matching grey boxes.
8. **Design Principles Behind It:** Controlled chromatic punctuation; asymmetric visual rhythm; optical typography (`quotes: "“" "”" "‘" "’"` hanging punctuation).
9. **Intended Use Cases:** B2B SaaS social proof bands, developer infrastructure case-study teasers, creative agency client spotlights.
10. **Suitable Website Categories:** Monochrome or near-neutral SaaS, dev tools, infrastructure platforms, design agencies with recognizable client brands.
11. **Unsuitable Use Cases:** Vivid multi-color consumer brands where partner hues clash visually with the host palette; early-stage startups lacking bold customer identities; compact testimonial grids displaying 6+ quotes per viewport.
12. **Accessibility Considerations:** Automatically verify foreground ink contrast (`≥ 4.5:1`) against *every* partner tint swatch—never assume dark text works on saturated blues/reds or white text on volt yellows; keep watermark strictly decorative (`aria-hidden="true"`).
13. **Responsive Considerations:** Convert the asymmetric desktop row into a horizontal scroll-snap peeking strip on `<640px` (can even reveal extra quotes cleanly without lengthening mobile scroll!).
14. **Implementation Complexity:** `low` — CSS Flexbox (`flex: 1` + fixed `~430px` sibling), `color-mix()` safe tint generation, `hanging-punctuation`/negative `text-indent`, horizontal `scroll-snap-type: x mandatory` on mobile.
15. **Potential Implementation Approach:** Card container accepts `--quote-bg` / `--quote-fg` semantic props tested against a WCAG luminance helper; `blockquote::before` hung left via `text-indent: -0.45em`; footer attribution split by `1px` low-alpha rule.
16. **Related Design Elements:** `WDI-LAY-002` (monochrome hairline host grid), `WDI-VIS-003` (contrast-matched ink flips).
17. **Confidence Level:** `high` — Direct live desktop + mobile verification across 2 rows and 6 partner cards.

## Originality & Adaptation Check

- **Transferable principle (safe to adapt):** Outsource chromatic energy on a quiet monochrome marketing page to customer-brand-tinted quote cards with optically hung curly quotes and strict contrast pairing.
- **Source-specific expression (do NOT copy):** REF-01's exact Coinbase/Ramp/Sierra partner artwork, `480px` height, or copy.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-21 | created | Initial Batch 1 extraction from REF-01 |
