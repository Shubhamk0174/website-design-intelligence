---
id: WDI-INT-006
name: On-Demand Compare Mode Toggle
category: interactions
epistemic_type: observed
confidence: high
complexity: medium
context_tags:
  - comparison
  - marketplace
  - travel
  - toggle
  - progressive-disclosure
sources:
  - REF-19
last_updated: 2026-12-22
---

# WDI-INT-006 — On-Demand Compare Mode Toggle

> **Epistemic Type:** `observed` — Directly verified live on REF-19 Goa SRP toolbar (`switch "Compare properties"`).

## Core Metadata

1. **Unique ID:** `WDI-INT-006`
2. **Name:** On-Demand Compare Mode Toggle
3. **Category:** `interactions`
4. **Description:** Keeps search result cards clean and checkbox-free by default; flipping a single toolbar switch (`Compare properties`) overlays `[ ] Compare` checkboxes onto every listing thumbnail and persists selection mode across navigation/reloads.
5. **Original Reference URL(s):** REF-19 _(Goa SRP `dest_id=4127`, inspected 2026-12-21; analysis: `references/websites/REF-19`)_
6. **Screenshot / Visual Reference:** Not saved to disk — captured in subagent session artifacts.
7. **What Makes It Effective:** Serves spreadsheet-minded comparison shoppers natively *without* polluting quick-scanning users with rows of unchecked checkboxes on every card.
8. **Design Principles Behind It:** Progressive disclosure by user mode; visual noise reduction; session state continuity.
9. **Intended Use Cases:** Hotels/stays, laptops/electronics, SaaS directories, vehicles, insurance quotes, B2B procurement catalogs.
10. **Suitable Website Categories:** Travel/hospitality, ecommerce/marketplaces, enterprise/SaaS comparison hubs.
11. **Unsuitable Use Cases:** Single-selection feeds, editorial news, catalogs where items share zero comparable attributes.
12. **Accessibility Considerations:** Native `<button role="switch" aria-checked="false">` with concise live announcement when toggled ON (`"Compare mode active. Select 2 or more items."`); thumbnail checkboxes need `aria-label="Compare <item name>"` and solid white backing chip for contrast over any photo.
13. **Responsive Considerations:** Limit side-by-side comparison tray to `2` columns on `<640px` (horizontal scroll for 3+) and collapse toggle switch cleanly into the mobile filter/sort action bar.
14. **Implementation Complexity:** `medium` — Boolean UI mode persisted in URL/sessionStorage + sticky bottom comparison tray showing count (`2 selected · Compare now`).
15. **Potential Implementation Approach:** Toggle `data-compare-mode="true"` on results container to fade in corner checkbox chips; announce exact min/max threshold (e.g., 2–4 items) and provide clear one-click `Exit compare` / `Clear`.
16. **Related Design Elements:** `WDI-CMP-007` (histogram price slider), `WDI-UXP-008` (searchable faceted directory).
17. **Confidence Level:** `high` — Live toggle ON state screenshot-verified on REF-19 SRP *(note: post-selection 2+ comparison tray itself was `[N/A]` untested)*.

## Originality & Adaptation Check

- **Transferable principle:** Hide per-card compare checkboxes behind an explicit toolbar switch so default cards stay serene while power shoppers still get side-by-side trays.
- **Source-specific expression (do NOT copy):** REF-19's exact switch styling or hotel card chrome.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-22 | created | Batch 2 extraction from REF-19 |
