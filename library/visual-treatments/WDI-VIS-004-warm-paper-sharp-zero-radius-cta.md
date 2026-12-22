---
id: WDI-VIS-004
name: Warm Paper & Sharp Zero-Radius Architectural CTA
category: visual-treatments
epistemic_type: observed
confidence: medium
complexity: low
context_tags:
  - luxury
  - editorial
  - warm-paper
  - zero-radius
  - commerce
sources:
  - REF-06
last_updated: 2026-12-21
---

# WDI-VIS-004 — Warm Paper & Sharp Zero-Radius Architectural CTA

> **Epistemic Type:** `observed` — Directly verified from HTTP `200` CSS/fonts/DOM on REF-06 (`1440×900`). **Caveat:** Rendered photography, inner pages, and mobile were blocked by Cloudflare `403` (`[N/A: anti-bot/CAPTCHA]`); confidence kept `medium`.

---

## Core Metadata

1. **Unique ID:** `WDI-VIS-004`
2. **Name:** Warm Paper & Sharp Zero-Radius Architectural CTA
3. **Category:** `visual-treatments`
4. **Description:** Replacing sterile digital `#FFFFFF` / `#000000` and trendy rounded pills with an apothecary-paper ivory surface (`#fffef2`), deep charcoal ink (`#333`), a `#252525` matte footer, and crisp `48px`-tall **`border-radius: 0px`** buttons across three quiet variants (solid charcoal, hairline light ghost, overlay ivory ghost).
5. **Original Reference URL(s):**
   - REF-06 _(2026-12-21; HTTP `200` CSS/DOM only, Cloudflare blocked imagery/JS; `references/websites/REF-06`)_
6. **Screenshot / Visual Reference:** Not saved to disk — token values verified via `get_css_styles` (`commons.css`, `header-transparent.css`); degraded screenshot showed hero fallback risk.
7. **What Makes It Effective:** Communicates physical print/packaging craft, calm hospitality, and timeless restraint—immediately standing apart from rounded SaaS pills and glaring pure-white retail templates.
8. **Design Principles Behind It:** Material warmth (`#fffef2` reduces screen glare and echoes uncoated cotton paper); geometric discipline (`0px` radius aligns tightly to grids and imagery); understated `250ms ease-out` color transitions.
9. **Intended Use Cases:** Premium skincare/homeware/fashion retail, independent bookshops, specialty hospitality, architectural studios, artisanal food/coffee brands, editorial magazines.
10. **Suitable Website Categories:** Luxury & editorial commerce, hospitality, architecture, cultural institutions.
11. **Unsuitable Use Cases:** Playful kids/ed-tech apps, fast utility transit apps, or trendy clones—remember **anti-homogenisation**: warm cream + high-contrast serif is also a common AI-slop default when used without real brand/material grounding!
12. **Accessibility Considerations:** **Critical lesson observed live on REF-06:** Transparent `#fffef2` overlay nav/logos turned **completely invisible** over an empty white canvas when the hero photo failed (`403`)! Always pair light overlay headers with a **solid dark `background-color` fallback** matching the photograph's expected darkness. Raise body base font above `12px` (REF-06's `body` base was `12px`, relying on overrides).
13. **Responsive Considerations:** Full-width `48px`-tall sharp buttons give generous mobile touch targets (`≥ 44px`); keep `0px` horizontal bleed consistent across form inputs and modals.
14. **Implementation Complexity:** `low` — CSS custom properties for paper/ink/footer tokens + 3 button modifier classes.
15. **Potential Implementation Approach:** Define `--paper: #faf9f2` (tuned to brand warmth, not blindly cloned!), `--ink: #2c2c2a`, `--border-hairline: rgba(44,44,42,0.22)`; buttons `height: 48px; border-radius: 0; border: 1px solid; transition: background-color 250ms ease-out, color 250ms ease-out;` with mandatory dark fallback on hero media containers.
16. **Related Design Elements:** `WDI-VIS-003` (polarity-safe fallback tokens), `WDI-TYP-004` (editorial serif discipline).
17. **Confidence Level:** `medium` — CSS/fonts/button metrics directly `[OBS]`, but full rendered photographic pairing and mobile behavior remain `[N/A: anti-bot/CAPTCHA]`.

## Originality & Adaptation Check

- **Transferable principle (safe to adapt):** Pair subtly warmed neutral paper surfaces with matte charcoal ink and sharp `48px` zero-radius hairline buttons when brand identity draws from physical print, packaging, or architecture—always guarding overlay text with solid dark fallbacks.
- **Source-specific expression (do NOT copy):** REF-06's exact `#fffef2` hex, `humanist serif` + `neo-grotesque` files, or literary phrases like *"Add to cabinet"*.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-21 | created | Initial Batch 1 extraction from REF-06 (CSS/DOM verified; imagery blocked) |
