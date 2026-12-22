---
id: WDI-VIS-001
name: High-Contrast Yellow Focus Fill
category: visual-treatments
epistemic_type: observed
confidence: high
complexity: low
context_tags:
  - accessibility
  - focus-visible
  - keyboard
  - high-contrast
  - forms
  - public-service
sources:
  - REF-12
last_updated: 2026-12-21
---

# WDI-VIS-001 — High-Contrast Yellow Focus Fill

> **Epistemic Type:** `observed` — Directly verified live via Tab traversal & `get_css_styles` on REF-12 `v6.3.0` (`1440×900` & `390×844`; A11y **`100/100`** everywhere).

---

## Core Metadata

1. **Unique ID:** `WDI-VIS-001`
2. **Name:** High-Contrast Yellow Focus Fill
3. **Category:** `visual-treatments`
4. **Description:** A dual-layer `:focus-visible` treatment that inverts focused links, buttons, menu toggles, and skip links into a solid vivid yellow block (`#ffdd00`) with near-black ink (`#0b0c0c`), a crisp `2–4px` dark bottom anchor bar (`box-shadow: 0 2px 0 #0b0c0c`), and `outline: 3px solid transparent` so Windows High Contrast / forced-colors mode preserves native focus rings.
5. **Original Reference URL(s):**
   - REF-12 _(2026-12-21; D+M; `references/websites/REF-12`)_
6. **Screenshot / Visual Reference:** Not saved to disk — verified live on focused `Accept additional cookies`, full-width `Skip to main content` bar, header `Menu` over `#1d70b8` blue, and Search `Filter and sort`.
7. **What Makes It Effective:** Thin `1px` blue focus rings vanish constantly on blue headers, dark heroes, and photographic backgrounds. Inverting both background **and** ink plus adding a bottom anchor guarantees instant, unmistakable visibility on **every** surface—passing AAA-grade contrast effortlessly.
8. **Design Principles Behind It:** Luminance polarity inversion; dual-channel cue (fill + underline/base bar); forced-colors resilience (`outline: 3px solid transparent`).
9. **Intended Use Cases:** Public services, documentation hubs, enterprise dashboards, form-heavy SaaS workflows, accessibility-first web apps, keyboard-centric tools.
10. **Suitable Website Categories:** Universal foundation—especially impactful for civic, fintech, healthcare, education, and B2B productivity apps.
11. **Unsuitable Use Cases:** Brand systems whose primary button fill is already `#ffdd00` yellow (e.g., REF-09—invert to black/thick outer double-ring instead!); ensure `overflow: hidden` ancestors don't clip the `box-shadow` bottom bar.
12. **Accessibility Considerations:** Satisfies WCAG 2.2 AA `2.4.7` (Focus Visible) and `2.4.13` (Focus Appearance) cleanly; always pair with `:focus-visible` (not `:focus` alone) if mouse-click aesthetics matter, and set `scroll-margin-top`/`bottom` so focused items aren't obscured by sticky bars (`WCAG 2.4.11`).
13. **Responsive Considerations:** Scales seamlessly across desktop and mobile (`390×844`); ensure `Skip to main content` bar wraps cleanly inside narrow headers without horizontal overflow.
14. **Implementation Complexity:** `low` — ~10 lines of global CSS tokens applied to `:focus-visible`.
15. **Potential Implementation Approach:**
    ```css
    :focus-visible {
      outline: 3px solid transparent;
      color: var(--focus-ink, #0b0c0c);
      background-color: var(--focus-bg, #ffdd00);
      box-shadow: 0 -2px var(--focus-bg, #ffdd00), 0 4px var(--focus-ink, #0b0c0c);
      text-decoration: none;
    }
    ```
16. **Related Design Elements:** `WDI-LAY-003` (preflight service layout), `WDI-UXP-002` (equal-weight cookie banner).
17. **Confidence Level:** `high` — Directly observed via Tab keyboard traversal, screenshots, and computed CSS across 4 UI surfaces.

## Originality & Adaptation Check

- **Transferable principle (safe to adapt):** Use a solid high-luminance focus-fill + dark ink inversion + bottom anchor bar + transparent forced-colors outline so keyboard focus never disappears against colored chrome.
- **Source-specific expression (do NOT copy):** You may swap `#ffdd00` for any high-luminance brand-compatible accent verified ≥ 7:1 against dark ink—don't treat yellow as mandatory when brand palette uses yellow surfaces!

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-21 | created | Initial Batch 1 extraction from REF-12 |
