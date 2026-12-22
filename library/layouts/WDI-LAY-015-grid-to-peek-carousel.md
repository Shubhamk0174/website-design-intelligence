---
id: WDI-LAY-015
name: Grid-to-Peek Mobile Carousel
category: layouts
epistemic_type: observed
confidence: high
complexity: medium
context_tags:
  - mobile
  - carousel
  - responsive
  - cards
  - aria-live
sources:
  - REF-35
last_updated: 2026-12-22
---

# WDI-LAY-015 — Grid-to-Peek Mobile Carousel

> **Epistemic Type:** `observed` — Verified live during Batch 4 (2026-12-22).

---

## Core Metadata

1. **Unique ID:** `WDI-LAY-015`
2. **Name:** Grid-to-Peek Mobile Carousel
3. **Category:** `layouts`
4. **Description:** Converts a 4-column desktop peer-card grid into a swipeable peek carousel on 390px mobile with left/right card peeking, Prev/Next buttons, and aria-live='polite' slide status ('Slide 1 of 7').
5. **Why It Works:** Prevents endless vertical stacking on mobile while preserving horizontal swipe affordance and screen-reader feedback.
6. **Unsuitable Contexts:** Desktop comparisons or tables where users must compare values simultaneously.
7. **Responsive & Accessibility Notes:** Maintain visible Prev/Next buttons, mark off-screen/duplicate slides cleanly, and keep card heights uniform.
8. **Reference Sources:** REF-35
