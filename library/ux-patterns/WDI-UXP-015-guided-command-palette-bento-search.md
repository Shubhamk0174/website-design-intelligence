---
id: WDI-UXP-015
name: Guided Command-Palette & Visual Bento Search
category: ux-patterns
epistemic_type: derived
confidence: high
complexity: medium
context_tags:
  - search
  - command-palette
  - discovery
  - facets
  - aria-live
sources:
  - REF-37
  - REF-41
  - REF-38
last_updated: 2026-12-22
---

# WDI-UXP-015 — Guided Command-Palette & Visual Bento Search

> **Epistemic Type:** `derived` — Verified live during Batch 4 (2026-12-22).

---

## Core Metadata

1. **Unique ID:** `WDI-UXP-015`
2. **Name:** Guided Command-Palette & Visual Bento Search
3. **Category:** `ux-patterns`
4. **Description:** Eliminates blank-input paralysis by combining keyboard invocation (Ctrl+K / /), pre-query discovery (Popular/Recommended, 2x2 quick-jumps, TRY SEARCHING chips, favicon dock), live scoped facet chips, and visual preview cards with aria-live='polite' result counts.
5. **Why It Works:** Turns search into an instant onboarding and visual-recall launcher across large docs, galleries, and multi-category catalogs.
6. **Unsuitable Contexts:** Small brochure sites (<15 pages) or catalogs >50k items where client-side JSON payloads bloat memory.
7. **Responsive & Accessibility Notes:** Trap focus cleanly inside dialog, keep z-index strictly ABOVE floating chat avatars (REF-38 leak!), avoid nesting <main>/<aside> inside <dialog>, and hide Cmd+K hints on touch devices.
8. **Reference Sources:** REF-37, REF-41, REF-38
