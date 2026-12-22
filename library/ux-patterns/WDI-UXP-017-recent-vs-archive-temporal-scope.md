---
id: WDI-UXP-017
name: Recent-vs-Archive Temporal Scope Toggle
category: ux-patterns
epistemic_type: observed
confidence: high
complexity: low
context_tags:
  - archive
  - filtering
  - url-sync
  - gallery
  - recency
sources:
  - REF-42
last_updated: 2026-12-22
---

# WDI-UXP-017 — Recent-vs-Archive Temporal Scope Toggle

> **Epistemic Type:** `observed` — Verified live during Batch 4 (2026-12-22).

---

## Core Metadata

1. **Unique ID:** `WDI-UXP-017`
2. **Name:** Recent-vs-Archive Temporal Scope Toggle
3. **Category:** `ux-patterns`
4. **Description:** Defaults directory exploration to a fresh 24-month rolling window while offering one quiet inline toggle ('Include archive' -> &scope=archive) to unlock 17 years of history.
5. **Why It Works:** Prevents decade-old entries from diluting contemporary discovery without erasing historical design lineage.
6. **Unsuitable Contexts:** Ephemeral news feeds or timeless encyclopedias where publication age does not matter.
7. **Responsive & Accessibility Notes:** Preserve scope=archive when removing individual filter chips (bug caught on REF-42) and label/flag legacy http:// archive links.
8. **Reference Sources:** REF-42
