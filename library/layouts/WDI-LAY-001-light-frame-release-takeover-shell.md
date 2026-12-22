---
id: WDI-LAY-001
name: Light-Frame Release Takeover Shell
category: layouts
epistemic_type: observed
confidence: high
complexity: medium
context_tags:
  - launch
  - homepage
  - dark-canvas
  - framing
  - announcement
sources:
  - REF-01
last_updated: 2026-12-21
---

# WDI-LAY-001 — Light-Frame Release Takeover Shell

> **Epistemic Type:** `observed` — Directly verified live on REF-01's homepage (`1440×900` & `390×844`).

---

## Core Metadata

1. **Unique ID:** `WDI-LAY-001`
2. **Name:** Light-Frame Release Takeover Shell
3. **Category:** `layouts`
4. **Description:** A contrasting light outer viewport mat (`~8px` side/top inset + `12px` top radius) integrated with a compact `64px` announcement strip that frames a dark main homepage during major product releases, releasing cleanly into edge-to-edge scrolling past the fold.
5. **Original Reference URL(s):**
   - REF-01 _(inspected 2026-12-21; viewports: desktop `1440×900` & mobile `390×844`; analysis: `references/websites/REF-01`)_
6. **Screenshot / Visual Reference:** Not saved to disk — inspected via live browser screenshot (`aside.vJC9Aa_bar` light matte framing `#08090a` canvas).
7. **What Makes It Effective:** Eliminates the "tacked-on nagging ribbon" feeling of ordinary announcement bars by turning the announcement into an intentional editorial proscenium around the flagship product—immediately signaling a landmark release while preserving dark-hero calm inside.
8. **Design Principles Behind It:** Figure-ground framing; progressive release of chrome; scope containment (disabled automatically on pricing, docs, customers, changelog, and manifesto pages).
9. **Intended Use Cases:** Major annual platform launches, v2/rebrand reveals, flagship hardware/software announcements on a marketing homepage.
10. **Suitable Website Categories:** Design-forward SaaS, developer platforms, creative studios, flagship consumer-tech launches.
11. **Unsuitable Use Cases:** Pricing, documentation, checkout, or high-frequency utility pages; narrow mobile screens if side inset eats too much horizontal reading width; minor routine announcements that don't justify full-viewport framing.
12. **Accessibility Considerations:** Mark the top strip as semantic `<aside aria-label="Announcement">`, ensure full contrast in the light theme (`≥ 4.5:1`), keep `Skip to content` above/visible above the frame, and respect `prefers-reduced-motion` if animating corner/inset values on scroll.
13. **Responsive Considerations:** Shorten announcement headline cleanly on `<640px` (REF-01 drops to *"The new REF-01 / Learn more →"*); shrink side inset or collapse to top bar only on `<400px` so mobile content preserves comfortable line measure.
14. **Implementation Complexity:** `medium` — CSS theme scoping (`[data-theme="light"]` outer wrapper vs dark inner main), CSS `@property` transitions if interpolating corner/overscroll, sticky header offset switch.
15. **Potential Implementation Approach:** Outer light wrapper renders `<aside>` strip + `padding: 0 8px` top frame around `<div class="app-shell">` with `border-radius: 12px 12px 0 0; overflow: clip` (never `hidden` if sticky descendants live inside!), switching header to `position: sticky; top: 0` with frosted dark backing once scrolled past the `64px` strip.
16. **Related Design Elements:** `WDI-VIS-003` (polarity-safe tokens), `WDI-LAY-002` (hairline-joined dark bento inside shell).
17. **Confidence Level:** `high` — Direct live desktop + mobile observation + verified CSS custom properties (`--takeover-inset`, `--takeover-radius`, `--takeover-overscroll`).

## Originality & Adaptation Check

- **Transferable principle (safe to adapt):** Frame a temporary flagship release homepage inside a slim, contrasting outer matte that dissolves into full-bleed scrolling below the fold, disabled on utility pages.
- **Source-specific expression (do NOT copy):** REF-01's `#08090a` Orbit relaunch copy, exact `8px`/`12px` geometry, and logo placement.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-21 | created | Initial Batch 1 extraction from REF-01 |
