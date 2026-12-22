---
id: WDI-INT-004
name: Bidirectional Card-Map Pin Sync & Mobile Sheet
category: interactions
epistemic_type: observed
confidence: high
complexity: high
context_tags:
  - maps
  - spatial-search
  - marketplace
  - mobile-sheet
  - hover-sync
sources:
  - REF-08
last_updated: 2026-12-21
---

# WDI-INT-004 — Bidirectional Card-Map Pin Sync & Mobile Sheet

> **Epistemic Type:** `observed` — Directly verified live on REF-08 India Bengaluru SRP (`1440×900` & `390×844`).

---

## Core Metadata

1. **Unique ID:** `WDI-INT-004`
2. **Name:** Bidirectional Card-Map Pin Sync & Mobile Sheet
3. **Category:** `interactions`
4. **Description:** A spatial search pattern pairing desaturated cartography overlaid with high-contrast price pills to a scrollable listing grid where hovering a card simultaneously inverts/promotes its linked map pin (`#fff` → `#222222`)—collapsing on mobile to a concurrent top map + draggable bottom listing sheet (no List/Map bounce!).
5. **Original Reference URL(s):**
   - REF-08 _(2026-12-21; D+M; `references/websites/REF-08`)_
6. **Screenshot / Visual Reference:** Not saved to disk — inspected via live hover test & mobile map+sheet capture.
7. **What Makes It Effective:** Bridges abstract neighborhood geography with visual aesthetics instantaneously—eliminating modal List/Map toggle bouncing and letting users triangulate price, location, and quality together.
8. **Design Principles Behind It:** Linked multiple views (brushing & linking); spatial triangulation; mobile progressive sheet stacking; subtle desaturated basemap reducing figure-ground noise.
9. **Intended Use Cases:** Real estate, hotels/stays, coworking spaces, parking/EV charging, local clinics/restaurants, venue finders.
10. **Suitable Website Categories:** Geo-dependent marketplaces, mobility, travel, local discovery.
11. **Unsuitable Use Cases:** Region-wide aesthetic browsing where users aren't choosing by street distance (REF-08 itself switches broad `"Goa"` to a 5-col grid—though keep a manual `"Show map"` toggle!); datasets where coordinates don't matter.
12. **Accessibility Considerations:** **Critical fix over REF-08:** Custom map marker buttons (`gmp-advanced-marker`) MUST carry explicit `aria-label` (e.g., `"₹15,580 — Flat in Hormavu, 4.9 stars"`), and the map container must NOT pair `role="none"` with `aria-label`—REF-08 crashed mobile Agentic Browsing to **`0/100`** from these two bugs! Always provide keyboard-accessible list parity without requiring map interaction.
13. **Responsive Considerations:** On `<768px`, layer ~45–50% interactive map above a rounded-top draggable bottom sheet (`snap points: peek / half / full`) **AND implement pin collision clustering/de-duplication** (REF-08 suffered severe overlapping price pills at `390px`!).
14. **Implementation Complexity:** `high` — Map SDK integration, shared `hoveredListingId` state, viewport-bounds query syncing, pin collision clustering, accessible touch bottom-sheet gesture physics with non-drag button alternative (`WCAG 2.5.7`).
15. **Potential Implementation Approach:** Shared store holds `activeId` (`hover`/`focus`); map pin subscribes to bump `z-index` + invert fill/ink; bottom sheet offers snap-toggle button (`Expand list` / `Show map`) alongside touch drag for WCAG 2.2 dragging-movement compliance.
16. **Related Design Elements:** `WDI-CMP-003` (upstream morphing search pill).
17. **Confidence Level:** `high` — Verified live via hover inversion test on desktop & mobile sheet inspection.

## Originality & Adaptation Check

- **Transferable principle (safe to adapt):** Synchronize listing card hover/focus with map price-pin inversion over desaturated cartography, and stack map + draggable/button-snappable sheet on mobile with clustered labeled pins.
- **Source-specific expression (do NOT copy):** REF-08's exact map palette, Kannada/Google Maps asset styling, or listing card layout.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-21 | created | Initial Batch 1 extraction from REF-08 |
