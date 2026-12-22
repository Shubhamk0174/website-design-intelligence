---
id: WDI-UXP-016
name: Trimmed-Mean Jury Score Table
category: ux-patterns
epistemic_type: observed
confidence: high
complexity: medium
context_tags:
  - transparency
  - scoring
  - rubric
  - awards
  - trust
sources:
  - REF-40
last_updated: 2026-12-22
---

# WDI-UXP-016 — Trimmed-Mean Jury Score Table

> **Epistemic Type:** `observed` — Verified live during Batch 4 (2026-12-22).

---

## Core Metadata

1. **Unique ID:** `WDI-UXP-016`
2. **Name:** Trimmed-Mean Jury Score Table
3. **Category:** `ux-patterns`
4. **Description:** Weighted rubric totals paired with per-juror score rows that visually dim excluded outlier votes (.list-jury-notes__item--rejected) rather than hiding them.
5. **Why It Works:** Demystifies subjective scoring with radical governance candor.
6. **Unsuitable Contexts:** Anonymous surveys or low-sample (<5 rater) panels where singling out voters feels punitive.
7. **Responsive & Accessibility Notes:** Use tabular-nums, <th scope='col'>, legend text, and an explicit sr-only 'Excluded outlier' label (never rely on dimming opacity alone).
8. **Reference Sources:** REF-40
