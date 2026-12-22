---
id: WDI-INT-001
name: Sticky Split-Pane Contextual Inspector
category: interactions
epistemic_type: derived
confidence: high
complexity: medium
context_tags:
  - scrollytelling
  - sticky
  - product-demo
  - ai-agent
  - saas
  - dev-tools
sources:
  - REF-04
  - REF-36
  - REF-45
last_updated: 2026-12-22
---

# WDI-INT-001 — Sticky Split-Pane Contextual Inspector

> **Epistemic Type:** `observed` — Directly verified live on REF-04's homepage (`1440×900`; mobile gracefully swaps to static raster previews).

---

## Core Metadata

1. **Unique ID:** `WDI-INT-001`
2. **Name:** Sticky Split-Pane Contextual Inspector
3. **Category:** `interactions`
4. **Description:** An asymmetric `~72% / 28%` desktop split layout where the left column scrolls through 3–4 workflow scenarios (e.g., Design → CMS → Code) while a `position: sticky` right-hand inspector rail stays anchored and dynamically morphs its live state (prompt, activity log, undo count, code diff) to match the active chapter.
5. **Original Reference URL(s):**
   - REF-04 _(2026-12-21; D+M; `references/websites/REF-04`)_
6. **Screenshot / Visual Reference:** Not saved to disk — inspected via live scroll states (`Design`, `CMS` `320 Items`, `Code` `ImageWheel.tsx` diff).
7. **What Makes It Effective:** Turns passive feature scrolling into an embodied mental-model simulation—literally behaving like the real split-pane software being sold instead of stacking 3 disconnected screenshots.
8. **Design Principles Behind It:** Spatial continuity; embodied product explanation; chaptered progressive reveal with minimal decorative clutter.
9. **Intended Use Cases:** Agentic IDEs, design tools, BI/spreadsheet apps, collaborative docs, workflow builders, developer observability platforms.
10. **Suitable Website Categories:** Product-led SaaS, AI agent platforms, creative/engineering tools whose real UI uses a persistent sidebar/inspector.
11. **Unsuitable Use Cases:** Short landing pages (<2 chapters), mobile narrow viewports, products lacking a sidebar/inspector metaphor, or low-JS static marketing sites.
12. **Accessibility Considerations:** Keep real descriptive headings/copy in semantic DOM on the left column; mark purely decorative inspector internals `aria-hidden="true"` **with zero focusable descendants** (fixing REF-04's `aria-hidden-focus` error!); swap states instantly under `prefers-reduced-motion: reduce`.
13. **Responsive Considerations:** Below `1024px`, unstick and replace with vertically stacked chapter cards paired with crisp, static, copy-synced preview graphics (note REF-04's mobile degradation jumped A11y from `76 → 91`!).
14. **Implementation Complexity:** `medium` — CSS Grid `position: sticky`, `IntersectionObserver` chapter index state, keyed state crossfade transition (`opacity`/`transform` only).
15. **Potential Implementation Approach:** Left `<section data-chapter="0..2">` elements observed at `threshold: 0.5` update `activeChapter` React/JS state driving the right `position: sticky; top: 96px; align-self: start` inspector panel. Keep identical source-of-truth copy across desktop and mobile previews (avoid model-name drift!).
16. **Related Design Elements:** `WDI-UXP-004` (sticky dual-rail prompt playbook), `WDI-UXP-001` (sticky gallery configurator).
17. **Confidence Level:** `high` — Direct live desktop scroll verification + mobile fallback inspection.

## Originality & Adaptation Check

- **Transferable principle (safe to adapt):** Mirror your product's real persistent control panel as a sticky sidebar that updates live telemetry/diff/output as users scroll through concrete scenario chapters.
- **Source-specific expression (do NOT copy):** REF-04's exact `ImageWheel.tsx` mock, `#0099ff` outlines, or verbatim prompt copy.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-21 | created | Initial Batch 1 extraction from REF-04 |

---

## Batch 4 Enrichment (2026-12-22)

Enriched with REF-36 & REF-45 (Batch 4): REF-36 pairs slider+spinbutton estimators beside a sticky live summary (mind `81`/`80` desync); REF-45 embeds live HTML/CSS DOM browser mocks with `--pill-x`/`--pill-w` `Personal`/`Work` sliding switchers — promoted `observed → derived`.
