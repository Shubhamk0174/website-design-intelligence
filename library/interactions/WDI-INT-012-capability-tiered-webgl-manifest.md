---
id: WDI-INT-012
name: Capability-Tiered WebGL Asset Manifest
category: interactions
epistemic_type: observed
confidence: high
complexity: medium
context_tags:
  - webgl
  - performance
  - mobile
  - audio
  - progressive-enhancement
sources:
  - REF-33
last_updated: 2026-12-22
---

# WDI-INT-012 — Capability-Tiered WebGL Asset Manifest

> **Epistemic Type:** `observed` — Directly verified live on REF-33 (`interactives.json` declaring `desktop`, `basic`, and `mobile` slots; `0` `.mp3` fetched on iOS 17 UA!).

## Core Metadata

1. **Unique ID:** `WDI-INT-012`
2. **Name:** Capability-Tiered WebGL Asset Manifest
3. **Category:** `interactions`
4. **Description:** Ships ambitious interactive 3D/WebGL/audio experiences without crashing or draining mobile batteries by declaring per-tier asset manifests (`desktop`, `basic`, `mobile`) that selectively disable heavy shader scenes (`null`) and strip ambient audio arrays (`sounds: []`) on constrained devices.
5. **Original Reference URL(s):** REF-33 _(inspected 2026-12-22; D+M iOS 17 UA; analysis: `external archive (REF-33)`)_
6. **Screenshot / Visual Reference:** Not saved to disk — verified via live network requests (`interactives.json`, `0` `.mp3` mobile vs `26` desktop).
7. **What Makes It Effective:** Prevents REF-11–style WebGPU crashes and bloated mobile audio downloads while letting high-end desktop GPUs enjoy the full installation.
8. **Design Principles Behind It:** Graceful degradation by capability; explicit budget separation (`audio`, `shaders`, `textures`).
9. **Intended Use Cases:** Creative studio portfolios, interactive product launches, WebGL/WebGPU storytelling, digital exhibitions, browser games.
10. **Suitable Website Categories:** Creative/experimental, gaming/media, flagship brand campaigns.
11. **Unsuitable Use Cases:** Standard DOM websites needing no 3D/canvas runtime.
12. **Accessibility Considerations:** Pair with a **non-canvas HTML/DOM fallback** (real `<h1>`, copy, links, controls), respect `prefers-reduced-motion: reduce` by defaulting directly to the `basic`/static tier, and unlock `AudioContext` strictly after explicit user click/unmute (never preload 26 `.mp3`s silently!).
13. **Responsive Considerations:** Detect GPU capability + `saveData` + `prefers-reduced-motion` + viewport rather than brittle UA sniffing alone; lazy-load archive thumbnails rather than preloading all ~80 posters on mobile!
14. **Implementation Complexity:** `medium` — JSON manifest schema keyed by tier (`full | reduced | static`) + runtime feature/motion probe + lazy dynamic `import()`.
15. **Potential Implementation Approach:** Check `matchMedia('(prefers-reduced-motion: reduce)')`, `navigator.connection?.saveData`, and WebGL2 context loss handler (`webglcontextlost` → graceful static poster swap); fetch only active tier's assets.
16. **Related Design Elements:** `WDI-INT-002` (spotlight aperture continuity preloader), `WDI-INT-005` (pauseable live-media controller).
17. **Confidence Level:** `high` — Live `interactives.json` and network request delta verified between desktop and iPhone UA.

## Originality & Adaptation Check

- **Transferable principle:** Gate WebGL/audio scenes through a declarative `full / basic / static` manifest honoring device tier, `saveData`, and `prefers-reduced-motion`.
- **Source-specific expression (do NOT copy):** REF-33's `drop_gem5.obj`, hidden toys, or legacy `jQuery`/`Backbone` stack.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-22 | created | Batch 3 extraction from REF-33 |
