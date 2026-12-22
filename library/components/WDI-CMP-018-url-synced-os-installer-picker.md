---
id: WDI-CMP-018
name: URL-Synced OS Installer Picker
category: components
epistemic_type: observed
confidence: high
complexity: medium
context_tags:
  - download
  - dev-tools
  - cli
  - os-detection
  - url-sync
sources:
  - REF-37
last_updated: 2026-12-22
---

# WDI-CMP-018 — URL-Synced OS Installer Picker

> **Epistemic Type:** `observed` — Verified live during Batch 4 (2026-12-22).

---

## Core Metadata

1. **Unique ID:** `WDI-CMP-018`
2. **Name:** URL-Synced OS Installer Picker
3. **Category:** `components`
4. **Description:** Auto-detects visitor OS, switches App binaries, CLI snippet (PowerShell/CMD vs curl), and IDE installers in-place via ?os= query sync, pulling live release versions into monospace pills from auto-updater JSON feeds.
5. **Why It Works:** Eliminates stale hardcoded version strings and wrong-OS downloads (counter-case: REF-04 serving macOS ARM64 on Windows).
6. **Unsuitable Contexts:** Single-platform apps or SaaS products without downloadable artifacts.
7. **Responsive & Accessibility Notes:** Add role='tablist' or aria-pressed state (gap caught on REF-37), provide static fallback if release JSON fails, and expose accessible copy-code confirmation.
8. **Reference Sources:** REF-37
