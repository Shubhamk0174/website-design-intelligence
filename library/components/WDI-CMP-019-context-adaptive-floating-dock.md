---
id: WDI-CMP-019
name: Context-Adaptive Floating Pill Dock
category: components
epistemic_type: derived
confidence: high
complexity: medium
context_tags:
  - navigation
  - dock
  - floating
  - mobile
  - contextual-cta
sources:
  - REF-40
  - REF-41
last_updated: 2026-12-22
---

# WDI-CMP-019 — Context-Adaptive Floating Pill Dock

> **Epistemic Type:** `derived` — Verified live during Batch 4 (2026-12-22).

---

## Core Metadata

1. **Unique ID:** `WDI-CMP-019`
2. **Name:** Context-Adaptive Floating Pill Dock
3. **Category:** `components`
4. **Description:** Compact floating pill dock swapping template-scoped anchor links and CTA accent on desktop (REF-40: #FFF Visit Sotd. -> #FFF083 Visit Site, hidden on mobile) OR serving as a frosted-glass bottom thumb-zone route strip + sheet drawer on mobile (REF-41: 390px).
5. **Why It Works:** Delivers rapid contextual jumps and one-tap primary actions without duplicating the full top header bar.
6. **Unsuitable Contexts:** Dense forms, long-form reading layouts where bottom chrome obscures lines, or sites with <=4 routes.
7. **Responsive & Accessibility Notes:** Reserve bottom scroll margin/padding, keep route parity (incl. Submit) across D/M, use aria-current='location', and ensure >=44x44px mobile touch targets.
8. **Reference Sources:** REF-40, REF-41
