---
id: WDI-CMP-003
name: Morphing Three-CDP Search Pill
category: components
epistemic_type: observed
confidence: high
complexity: medium
context_tags:
  - search
  - booking
  - progressive-disclosure
  - marketplace
  - header
sources:
  - REF-08
last_updated: 2026-12-22
---

# WDI-CMP-003 — Morphing Three-CDP Search Pill

> **Epistemic Type:** `observed` — Directly verified live on REF-08 India (`1440×900` & `390×844`; desktop `/` scored `100/100/100/100`).

---

## Core Metadata

1. **Unique ID:** `WDI-CMP-003`
2. **Name:** Morphing Three-CDP Search Pill
3. **Category:** `components`
4. **Description:** A structured multi-criteria search control (`Where` | `When` | `Who`) with 3 progressive states: resting expanded pill, focused active-CDP state (elevated white card over recessed track + circular icon morphing into a labeled `Search` pill), and scroll-collapsed compact sticky row.
5. **Original Reference URL(s):**
   - REF-08 _(2026-12-21; D+M; `references/websites/REF-08`)_
6. **Screenshot / Visual Reference:** Not saved to disk — inspected via live screenshots (`Where`/`When` popovers + compact scroll header + mobile pill).
7. **What Makes It Effective:** Mirrors natural human trip/task sequencing without filling the hero with intimidating multi-box forms, while giving unmistakable spatial feedback about *which* parameter is active and *when* to submit.
8. **Design Principles Behind It:** Progressive disclosure; chunking (3 segments instead of 4+ separate check-in/check-out fields); continuity transition (`cubic-bezier(0.2, 0, 0, 1)`).
9. **Intended Use Cases:** Travel & hospitality booking, real-estate search, coworking/event venues, car rentals, multi-facet job boards.
10. **Suitable Website Categories:** Marketplaces, travel/mobility platforms, structured booking apps.
11. **Unsuitable Use Cases:** Simple keyword catalogs (docs, blogs, small shops) where a single search box is faster and less ceremonial.
12. **Accessibility Considerations:** Use real `<button>`/`role="dialog"` popovers with `Escape` close & focus return; ensure popover `max-height` clears `900px` laptops without awkward inner clipping (REF-08's `When` dual-month calendar clipped row 6 slightly!); **persist active URL parameters** into the header pill on detail pages rather than resetting to `Anywhere | Anytime`.
13. **Responsive Considerations:** Collapse to a single full-width tappable `Start your search` pill on `<768px` that opens a stepped full-screen sheet (`Where` → `When` → `Who`).
14. **Implementation Complexity:** `medium` — Stateful focus/step machine, popover positioning & outside-click/Escape management, scroll-triggered compact header morph, URL param sync.
15. **Potential Implementation Approach:** Segmented flex pill inside `<search>` landmark; active CDP swaps `--bg-elevated` + `--shadow-float` while sibling container shifts to `--bg-muted`; submit button transitions `min-width` + reveals `<span>Search</span>` (honor `prefers-reduced-motion`).
16. **Related Design Elements:** `WDI-INT-004` (card↔map sync downstream), `WDI-LAY-003` (preflight clarity).
17. **Confidence Level:** `high` — Direct live desktop + mobile test including `Where` & `When` popovers and scroll collapse.

## Originality & Adaptation Check

- **Transferable principle (safe to adapt):** Group 3 structured query axes inside one morphing pill that highlights the active axis, expands the icon button to a labeled submit CTA during editing, and collapses on scroll.
- **Source-specific expression (do NOT copy):** REF-08's `#FF385C` brand coral gradient button, bespoke 3D house/balloon icons, or `"Anywhere | Anytime"` exact phrasing.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-21 | created | Initial Batch 1 extraction from REF-08 |
| 2026-12-22 | enriched | Cross-linked REF-19 persistent structured search alternative (`Exact | ±1/2/3/7 days` + `aria-live="assertive"` across SRP/PDP; note: never place `role="region"` on `<form>` — dropped REF-19 Agentic to `0`!) |
