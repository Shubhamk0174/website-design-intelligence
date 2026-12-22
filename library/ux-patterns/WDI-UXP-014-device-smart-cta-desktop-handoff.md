---
id: WDI-UXP-014
name: Device-Smart Mobile CTA & Desktop Handoff
category: ux-patterns
epistemic_type: derived
confidence: high
complexity: low
context_tags:
  - mobile
  - download
  - handoff
  - onboarding
  - desktop-first
sources:
  - REF-37
  - REF-45
last_updated: 2026-12-22
---

# WDI-UXP-014 — Device-Smart Mobile CTA & Desktop Handoff

> **Epistemic Type:** `derived` — Verified live during Batch 4 (2026-12-22).

---

## Core Metadata

1. **Unique ID:** `WDI-UXP-014`
2. **Name:** Device-Smart Mobile CTA & Desktop Handoff
3. **Category:** `ux-patterns`
4. **Description:** Detects mobile phones visiting desktop-first tools and replaces dead-end binary download buttons with mobile-intent CTAs (App Store / Web App / 'Send to desktop' or 'Send desktop download link'), removing heavy fixed desktop download bars (112px on REF-45).
5. **Why It Works:** Converts mobile links immediately instead of wasting prime above-the-fold real estate on unusable .dmg/.exe installers.
6. **Unsuitable Contexts:** Web-only products with identical D/M capabilities.
7. **Responsive & Accessibility Notes:** Pair copy/share handoff actions with aria-live='polite' confirmation, preserve a quiet footer hint of desktop OS availability, and give secondary links descriptive aria-labels.
8. **Reference Sources:** REF-37, REF-45
