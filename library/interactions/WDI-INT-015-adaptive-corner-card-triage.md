---
id: WDI-INT-015
name: Adaptive Corner Card Triage Actions
category: interactions
epistemic_type: derived
confidence: high
complexity: low
context_tags:
  - cards
  - hover
  - touch
  - gallery
  - save
  - triage
sources:
  - REF-43
  - REF-42
last_updated: 2026-12-22
---

# WDI-INT-015 — Adaptive Corner Card Triage Actions

> **Epistemic Type:** `derived` — Verified live during Batch 4 (2026-12-22).

---

## Core Metadata

1. **Unique ID:** `WDI-INT-015`
2. **Name:** Adaptive Corner Card Triage Actions
3. **Category:** `interactions`
4. **Description:** Reveals compact floating curation buttons (Save, Copy, Download, external arrow) in top/bottom card corners on desktop hover while switching to persistently visible controls on touch devices (REF-42 lesson — never hide essential actions behind hover!).
5. **Why It Works:** Keeps resting desktop thumbnails clean and free of auto-scroll distraction while remaining functional on phones/tablets.
6. **Unsuitable Contexts:** Cards where corner screenshot content carries critical buttons (REF-42's mobile action pills overlapped a showcased entry's corner CTA).
7. **Responsive & Accessibility Notes:** Prefer moving persistent mobile actions into the caption row below the artwork; support :focus-within on keyboard and >=24-44px targets.
8. **Reference Sources:** REF-43, REF-42
