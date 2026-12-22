---
id: WDI-LAY-016
name: Interactive Docs Surface Previewer
category: layouts
epistemic_type: observed
confidence: high
complexity: medium
context_tags:
  - docs
  - multi-surface
  - tabs
  - product-tour
  - dev-tools
sources:
  - REF-37
last_updated: 2026-12-22
---

# WDI-LAY-016 — Interactive Docs Surface Previewer

> **Epistemic Type:** `observed` — Verified live during Batch 4 (2026-12-22).

---

## Core Metadata

1. **Unique ID:** `WDI-LAY-016`
2. **Name:** Interactive Docs Surface Previewer
3. **Category:** `layouts`
4. **Description:** Embeds a 2x3 surface selector grid (App, Mobile, Web, CLI, IDEs, SDK) coupled to nested feature tabs showing annotated real UI frames directly at the top of documentation.
5. **Why It Works:** Bridges the marketing-to-docs comprehension cliff for multi-surface platforms before users install anything.
6. **Unsuitable Contexts:** Single-surface products or low-bandwidth pages that eager-load all preview frames upfront.
7. **Responsive & Accessibility Notes:** Lazy-load inactive tab images, collapse to a 2-col or chip strip on mobile, and wire proper tab/tabpanel ARIA + descriptive alt text.
8. **Reference Sources:** REF-37
