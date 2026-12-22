---
id: WDI-TYP-012
name: Article-Only Serif Progressive Loader
category: typography
epistemic_type: observed
confidence: high
complexity: low
context_tags:
  - performance
  - typography
  - editorial
  - serif
  - webfonts
sources:
  - REF-39
last_updated: 2026-12-22
---

# WDI-TYP-012 — Article-Only Serif Progressive Loader

> **Epistemic Type:** `observed` — Verified live during Batch 4 (2026-12-22).

---

## Core Metadata

1. **Unique ID:** `WDI-TYP-012`
2. **Name:** Article-Only Serif Progressive Loader
3. **Category:** `typography`
4. **Description:** Loads only compact sans-serif .woff2 files (5) on homepage/topic hubs and defers the long-form serif reading face (long-form reading serif, 18px/32px, 1.78 leading) until article templates.
5. **Why It Works:** Protects discovery-hub font payload while elevating long-form reading comfort and voice inside stories.
6. **Unsuitable Contexts:** SPAs mixing hero and long prose on a single route where late serif swap triggers CLS.
7. **Responsive & Accessibility Notes:** Cap line measure at 60-68ch (REF-39's 717px runs slightly wide) and pair font-display: swap with metric-matched fallbacks.
8. **Reference Sources:** REF-39
