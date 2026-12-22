---
id: WDI-INT-003
name: Accordion-Deck Editorial Showcase Slider
category: interactions
epistemic_type: observed
confidence: high
complexity: medium
context_tags:
  - carousel
  - editorial
  - updates
  - progressive-disclosure
  - storytelling
sources:
  - REF-02
last_updated: 2026-12-21
---

# WDI-INT-003 — Accordion-Deck Editorial Showcase Slider

> **Epistemic Type:** `observed` — Directly verified live on REF-02 India's *"What's happening"* band (`1440×900`).

---

## Core Metadata

1. **Unique ID:** `WDI-INT-003`
2. **Name:** Accordion-Deck Editorial Showcase Slider
3. **Category:** `interactions`
4. **Description:** A single-row horizontal editorial deck where the active slide opens wide with full photography, headline, and CTA, while the remaining 5–7 slides compress cleanly into progressively narrower vertical spine peeks along the right edge.
5. **Original Reference URL(s):**
   - REF-02 _(2026-12-21; D; `references/websites/REF-02`)_
6. **Screenshot / Visual Reference:** Not saved to disk — inspected via live desktop screenshot (*Annual letter 2025* wide + 7 vertical spine peeks).
7. **What Makes It Effective:** Communicates breadth and freshness ("8 active stories") inside one compact horizontal band—vastly more tactile and informative than tiny opaque pagination dots (`• • • ○ •`).
8. **Design Principles Behind It:** Spatial metaphor (books on a shelf / accordion folder); affordance of depth without clutter; high content-to-viewport density.
9. **Intended Use Cases:** News/announcements bands, annual reports, case-study highlights, design-system showcase reels, product launch logs.
10. **Suitable Website Categories:** Enterprise SaaS, fintech, research labs, cultural institutions, editorial homepages.
11. **Unsuitable Use Cases:** Text-only FAQs without distinctive imagery/color; sequential tutorials where every step deserves equal immediate visibility; cramped mobile screens (needs horizontal snap conversion!).
12. **Accessibility Considerations:** Keep each spine a native `<button>`/`aria-expanded` trigger with clear title label; announce `"Item 1 of 8: <title>"` via `aria-live="polite"`; include keyboard-operable Prev/Next buttons and honor `prefers-reduced-motion` (instant flex swap).
13. **Responsive Considerations:** Convert desktop accordion spines into a swipeable horizontal snap card carousel (`~85%` card width + peeking edge) below `768px`, avoiding unusable `12px`-wide vertical slivers.
14. **Implementation Complexity:** `medium` — Flex-grow CSS transition + keyboard state control + responsive carousel swap.
15. **Potential Implementation Approach:** Desktop container `display: flex; gap: 8px; height: 420px;`; active item gets `flex: 1 0 60%`, inactive spines get tapered `flex: 0 0 clamp(16px, 4vw, 64px)` (or uniform `40px`) displaying cropped vertical imagery/color edge; animate cleanly only under `prefers-reduced-motion: no-preference`.
16. **Related Design Elements:** `WDI-CMP-004` (horizontal peek poster carousel), `WDI-LAY-002` (hairline architectural containment).
17. **Confidence Level:** `high` — Direct live desktop observation (spine interaction/mobile conversion not exhaustively stress-tested).

## Originality & Adaptation Check

- **Transferable principle (safe to adapt):** Compress inactive showcase slides into tactile vertical edge spines beside one expanded hero feature to signal volume without dot-pagination guesswork.
- **Source-specific expression (do NOT copy):** REF-02's exact *Annual letter 2025* imagery or exact 8-slot taper geometry.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-21 | created | Initial Batch 1 extraction from REF-02 |
