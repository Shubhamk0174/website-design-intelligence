---
id: WDI-VIS-007
name: Brand-Glyph Video Mask Hero
category: visual-treatments
epistemic_type: observed
confidence: high
complexity: medium
context_tags:
  - hero
  - masking
  - video
  - brand-expression
  - variable-font
sources:
  - REF-20
last_updated: 2026-12-22
---

# WDI-VIS-007 — Brand-Glyph Video Mask Hero

> **Epistemic Type:** `observed` — Directly verified live on REF-20 India `/in-en/premium/` (`1440×900` & `390×844` — circular soundwave mark clipping looping creator montage beside `94.4px` `font-stretch: 156.25%` rotating H1!).

## Core Metadata

1. **Unique ID:** `WDI-VIS-007`
2. **Name:** Brand-Glyph Video Mask Hero
3. **Category:** `visual-treatments`
4. **Description:** Clips a muted auto-playing editorial montage directly inside the geometric silhouette of a brand mark via CSS `mask-image`/`clip-path`, pairing it with an ultra-extended variable-width rotating headline and an explicit `Pause video` toggle.
5. **Original Reference URL(s):** REF-20 _(inspected 2026-12-21; desktop `1440×900` & mobile `390×844`; analysis: `references/websites/REF-20`)_
6. **Screenshot / Visual Reference:** Not saved to disk — captured in subagent session artifacts.
7. **What Makes It Effective:** Turns the brand logo itself into a living media vessel—instantly recognizable in `<100ms` without relying on generic full-bleed banner photography or rectangular hero cards.
8. **Design Principles Behind It:** Figure-ground brand integration; motion-as-energy bounded by accessible Pause control.
9. **Intended Use Cases:** Consumer entertainment, music/audio, youth-culture campaigns, creative tools, sports/media brands possessing a bold, simple geometric icon.
10. **Suitable Website Categories:** Entertainment/media, creative/design brands, consumer subscriptions, lifestyle launches.
11. **Unsuitable Use Cases:** Complex intricate wordmarks/crests (video turns into illegible confetti), high-urgency civic/utility forms, B2B compliance portals.
12. **Accessibility Considerations:** Pair with `WDI-INT-005` (`Pause video` `<button>` synced to `prefers-reduced-motion: reduce`, static poster fallback); ensure rotating headline word doesn't spam screen readers (`aria-live="off"` or static sr-only sentence!); **reserve non-overlapping mobile margin** so the Pause button never collides with legal copy (REF-20 bug!).
13. **Responsive Considerations:** Stack masked mark cleanly centered above headline (`clamp(40px, 8vw, 96px)`) on `<768px`; do not preload unused mobile posters on desktop.
14. **Implementation Complexity:** `medium` — SVG `<mask>` or CSS `mask-image: url(glyph.svg); mask-size: contain` over muted `<video playsinline loop poster="...">` + variable `wdth` font.
15. **Potential Implementation Approach:** Render static high-res poster frame under `prefers-reduced-motion: reduce`; animate a CSS variable/clip scale subtly only when motion allowed; cap video clip under `15s` muted WebM/MP4.
16. **Related Design Elements:** `WDI-INT-005` (pauseable live-media controller), `WDI-CMP-009` (tier-tinted plan card).
17. **Confidence Level:** `high` — Live desktop + mobile verification with computed `custom variable title grotesque` `94.4px` / `156.25%`.

## Originality & Adaptation Check

- **Transferable principle:** Use a bold geometric brand silhouette as a living CSS mask over short muted looping media beside fluid variable-width display typography.
- **Source-specific expression (do NOT copy):** REF-20's soundwave mark, `#1ED760` green, or rotating noun copy.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-22 | created | Batch 2 extraction from REF-20 |
