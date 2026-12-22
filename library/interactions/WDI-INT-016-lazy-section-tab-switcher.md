---
id: WDI-INT-016
name: Lazy Section Tab Switcher
category: interactions
epistemic_type: observed
confidence: high
complexity: low
context_tags:
  - performance
  - tabs
  - gallery
  - lazy-loading
  - detail-page
sources:
  - REF-41
last_updated: 2026-12-22
---

# WDI-INT-016 — Lazy Section Tab Switcher

> **Epistemic Type:** `observed` — Verified live during Batch 4 (2026-12-22).

---

## Core Metadata

1. **Unique ID:** `WDI-INT-016`
2. **Name:** Lazy Section Tab Switcher
3. **Category:** `interactions`
4. **Description:** Defers heavy secondary screenshot suites (Hero, CTA, Footer crops) until the visitor clicks the Sections tab (observed 32 -> 48 requests on demand).
5. **Why It Works:** Protects initial detail-page load weight for visitors who only glance at the full-page overview.
6. **Unsuitable Contexts:** Tiny assets (<30KB total) or SEO-critical copy required in initial HTML.
7. **Responsive & Accessibility Notes:** Sync active tab to URL hash/query (#sections) for shareability and wire proper role='tablist'/'tab'/'aria-selected'.
8. **Reference Sources:** REF-41
