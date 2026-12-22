---
id: WDI-INT-013
name: Highlighter-Sweep Link Underline
category: interactions
epistemic_type: observed
confidence: high
complexity: low
context_tags:
  - micro-interaction
  - editorial
  - hover
  - links
  - css
sources:
  - REF-39
last_updated: 2026-12-22
---

# WDI-INT-013 — Highlighter-Sweep Link Underline

> **Epistemic Type:** `observed` — Verified live during Batch 4 (2026-12-22).

---

## Core Metadata

1. **Unique ID:** `WDI-INT-013`
2. **Name:** Highlighter-Sweep Link Underline
3. **Category:** `interactions`
4. **Description:** 125ms CSS background-size transition on a 2px brand-colored bottom underline (linear-gradient(120deg, #fc0, #fc0)) sweeping smoothly upward behind sparse navigation or CTA links.
5. **Why It Works:** Adds tactile editorial polish without layout shift or jarring color flashes.
6. **Unsuitable Contexts:** Dense body-copy links or pale text where bright sweep fills break contrast.
7. **Responsive & Accessibility Notes:** Gate behind @media (hover: hover) and prefers-reduced-motion; maintain a distinct :focus-visible outline.
8. **Reference Sources:** REF-39
