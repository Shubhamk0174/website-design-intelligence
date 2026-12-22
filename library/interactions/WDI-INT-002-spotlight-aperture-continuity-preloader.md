---
id: WDI-INT-002
name: Spotlight Aperture Continuity Preloader
category: interactions
epistemic_type: observed
confidence: high
complexity: high
context_tags:
  - loading
  - storytelling
  - experimental
  - spatial-continuity
  - portfolio
  - webgl
sources:
  - REF-11
last_updated: 2026-12-21
---

# WDI-INT-002 — Spotlight Aperture Continuity Preloader

> **Epistemic Type:** `observed` — Directly verified live on REF-11 `folio-2025` (`1440×900` & `390×844`).

---

## Core Metadata

1. **Unique ID:** `WDI-INT-002`
2. **Name:** Spotlight Aperture Continuity Preloader
3. **Category:** `interactions`
4. **Description:** Instead of a blank spinner or progress bar swapped out for a different screen, the entry view illuminates a single focused hero artifact inside a glowing circular aperture on a calm dark ground—then seamlessly expands the aperture outward around that **exact same object** once the user triggers entry (optionally unlocking audio simultaneously).
5. **Original Reference URL(s):**
   - REF-11 _(2026-12-21; D+M; `references/websites/REF-11`)_
6. **Screenshot / Visual Reference:** Not saved to disk — inspected across multiple loading/reveal frames on desktop & mobile.
7. **What Makes It Effective:** Eliminates dead "loading tax" boredom by turning startup into theatrical anticipation, while guaranteeing effortless spatial continuity between Frame 1 (intro) and Frame 2 (interactive world) and solving browser audio autoplay consent in a single gesture.
8. **Design Principles Behind It:** Shared-object continuity; progressive reveal (`clip-path`/radial mask); explicit audio gesture consent; craft-by-demonstration.
9. **Intended Use Cases:** Experimental 3D/WebGL portfolios, interactive museum/exhibition sites, flagship creative campaigns, audio-rich narratives, interactive map launches.
10. **Suitable Website Categories:** Creative agencies, experimental developer portfolios, cultural storytelling, gaming/music launches.
11. **Unsuitable Use Cases:** Utility apps, ecommerce, docs, public services, SaaS dashboards, or low-bandwidth mobile audiences needing instant text/task access.
12. **Accessibility Considerations:** **Critical upgrades over REF-11:** Render real semantic `<h1>` + `<button>` (`"Enter experience with sound"` + optional `"Enter muted"` and `"View 2D summary"` link!) directly in the accessible DOM—never leave the intro tree empty with unnamed buttons (`A11y: 74 / Agentic: 0`)! Support `prefers-reduced-motion: reduce` (instant cut, no expanding zoom) and **always provide a WebGL/WebGPU-loss fallback**.
13. **Responsive Considerations:** Scale camera FOV/aperture & diegetic labels parametrically for narrow `9:19.5` portrait viewports so text never clips off `390px` edges (observed `"CLICK T / START"` clip!).
14. **Implementation Complexity:** `high` — Masked WebGL/Canvas or SVG/CSS `clip-path: circle()` choreography, async asset pipeline (avoid eager pre-start fetching of 40+ SFX files!), error-recovery fallback.
15. **Potential Implementation Approach:** Mount lightweight hero diorama/SVG/illustration immediately inside `clip-path: circle(20% at 50% 50%)` (or shader mask); stream secondary assets lazily; on `<button>` click/Enter, unlock `AudioContext` and animate radius to `150%` over `~600–900ms` ease-out.
16. **Related Design Elements:** `WDI-TYP-004` (expressive brand framing), `WDI-VIS-003` (dark ambient canvas).
17. **Confidence Level:** `high` — Live desktop + mobile verification across loading ring, diorama, and `Enter` reveal (note FPS/bytes unmeasured `[N/A]`).

## Originality & Adaptation Check

- **Transferable principle (safe to adapt):** Load a single tiny focal artifact inside a glowing aperture and *expand the environment around it* on user gesture—paired with a real semantic button, muted option, and 2D fallback.
- **Source-specific expression (do NOT copy):** REF-11's red truck, cherry tree, pink-grid diorama, or `hand-lettered display` `"CLICK TO START"` artwork.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-21 | created | Initial Batch 1 extraction from REF-11 |
