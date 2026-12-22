---
id: WDI-CMP-013
name: Vehicle-Silhouette Navigation Drawer
category: components
epistemic_type: observed
confidence: high
complexity: medium
context_tags:
  - navigation
  - drawer
  - automotive
  - hardware
  - mega-menu
sources:
  - REF-34
last_updated: 2026-12-22
---

# WDI-CMP-013 — Vehicle-Silhouette Navigation Drawer

> **Epistemic Type:** `observed` — Directly verified live on REF-34 India (`phn-nd-double-drawer`, `1440×900`).

## Core Metadata

1. **Unique ID:** `WDI-CMP-013`
2. **Name:** Vehicle-Silhouette Navigation Drawer
3. **Category:** `components`
4. **Description:** Replaces text-only product mega-menus with a two-pane slide-in drawer: crisp white primary category rail on the left paired with a cool-gray gallery of uniform, identically angled studio product-silhouette cutouts, powertrain/category pills, and an external circular close button floating in the blurred scrim gutter.
5. **Original Reference URL(s):** REF-34 _(inspected 2026-12-22; desktop `1440×900`; analysis: `references/websites/REF-34`)_
6. **Screenshot / Visual Reference:** Not saved to disk — captured in subagent session artifacts.
7. **What Makes It Effective:** Buyers immediately recognize flagship hardware families (`911`, `Taycan`, `Macan`, `Cayenne`) by iconic silhouette in `<200ms`—turning routine navigation into a gallery experience.
8. **Design Principles Behind It:** Visual recognition over verbal recall; uniform angle/scale framing; clear scrim dismissal.
9. **Intended Use Cases:** Automotive lineups, e-bikes/motorcycles, flagship hardware lines (headphones, vacuums, cameras, drones), furniture collections.
10. **Suitable Website Categories:** Automotive/luxury, DTC hardware, industrial design brands.
11. **Unsuitable Use Cases:** Text-heavy SaaS suites or 1000-SKU marketplaces lacking iconic silhouettes.
12. **Accessibility Considerations:** Trap focus inside open drawer, transfer focus to first item on open, close on `Escape` returning focus to menu trigger, give the external circular close button explicit `aria-label="Close navigation menu"`, keep `alt` concise (model name, not `"side profile 01.png"`).
13. **Responsive Considerations:** Swap two-pane side-by-side layout into stacked accordion steps on `<768px` (Category → Model cutout cards) with sticky top close control.
14. **Implementation Complexity:** `medium` — Uniform studio transparent WebP/AVIF cutouts + two-pane focus-trapped dialog drawer + backdrop blur scrim.
15. **Potential Implementation Approach:** Left `320px` white category `<nav>`, right `440px` `#f4f4f6` cutout list with consistent `aspect-ratio: 16/7` right-facing silhouettes + subtle powertrain badges (`Electric` / `Hybrid` / `Gasoline`); place circular `×` button cleanly outside panel edge on desktop.
16. **Related Design Elements:** `WDI-LAY-011` (scene-adjustable configurator), `WDI-UXP-001` (REF-05 icon-strip chapter nav).
17. **Confidence Level:** `high` — Live desktop observation on REF-34 `phn-nd-double-drawer`.

## Originality & Adaptation Check

- **Transferable principle:** Pair a clean category rail with uniform same-angle studio hardware cutouts and a blurred-scrim external close button inside slide-over product navigation.
- **Source-specific expression (do NOT copy):** REF-34 vehicle cutouts, Crest SVG, or `phn-nd-double-drawer` code.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-22 | created | Batch 3 extraction from REF-34 |
