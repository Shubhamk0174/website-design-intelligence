---
id: WDI-TYP-003
name: Variable Optical Font & Responsive Tracking Curve
category: typography
epistemic_type: derived
confidence: high
complexity: low
context_tags:
  - variable-font
  - tracking
  - optical-size
  - readability
  - typography-system
sources:
  - REF-01
  - REF-05
  - REF-08
  - REF-14
  - REF-20
  - REF-28
  - REF-25
  - REF-31
  - REF-29
  - REF-37
  - REF-38
  - REF-45
last_updated: 2026-12-22
---

# WDI-TYP-003 — Variable Optical Font & Responsive Tracking Curve

> **Epistemic Type:** `derived` — Synthesised from 3 independent live `[OBS]` typographic systems (REF-01 `Inter Variable`, REF-05 `SF Pro Display/Text`, REF-08 `custom variable sans`).

---

## Core Metadata

1. **Unique ID:** `WDI-TYP-003`
2. **Name:** Variable Optical Font & Responsive Tracking Curve
3. **Category:** `typography`
4. **Description:** Using a single variable or optical-size font family across an entire product ecosystem with **non-linear size tracking** (tight negative tracking at large display sizes transitioning neutral/positive at subheads & mobile sizes), intermediate weights (`510`/`590`/`680`) to counter dark-mode halation, `tabular-nums` for dates/prices, and optical trimming (`text-box: trim-both cap alphabetic`).
5. **Original Reference URL(s):**
   - REF-01 _(2026-12-21; D+M; `references/websites/REF-01`)_
   - REF-05 _(2026-12-21; D+M; `references/websites/REF-05`)_
   - REF-08 _(2026-12-21; D+M; `references/websites/REF-08`)_
6. **Screenshot / Visual Reference:** Not saved to disk — all font metrics, OpenType tags, and tracking curves verified via `get_css_styles` & `list_network_requests`.
7. **What Makes It Effective:** Delivers editorial polish and razor-sharp hierarchy from a single compact `.woff2` payload—preventing awkward jumps between `400`→`600` on dark surfaces, stopping loose billboard headlines, and keeping card/table numbers optically aligned.
8. **Design Principles Behind It:** Optical compensation across scale; single-family payload economy; vertical cap-height rhythm; halation mitigation on dark backgrounds.
9. **Intended Use Cases:** Any web app, SaaS, ecommerce store, marketplace, or editorial system demanding cohesive cross-device typography with low payload.
10. **Suitable Website Categories:** Universal foundation across SaaS, retail, fintech, marketplaces, docs, and media (note: pair with expressive display face if brand voice requires contrast!).
11. **Unsuitable Use Cases:** Do **not** blindly transfer REF-05's tight `-0.022em` body tracking onto wider/less-engineered faces (causes glyph collision!), nor use single-sans minimalism when a brand truly demands editorial serif warmth (`WDI-TYP-004`).
12. **Accessibility Considerations:** Keep mobile tracking neutral/slightly positive (`0` to `+0.004em`), avoid shrinking body prose below `14–16px` (`19px` on public/reading-heavy portals like REF-12!), verify `text-box-trim` fallbacks on older engines, and keep `font-display: swap` (avoid `display=block` invisible text risk!).
13. **Responsive Considerations:** Scale display sizes fluidly with `clamp()`, relax tracking upward as font size drops (e.g., REF-05: `80px -0.015em` → `56px -0.005em` → mobile `32px +0.002em`), apply `text-wrap: balance` on short headings (`text-wrap: pretty` on prose).
14. **Implementation Complexity:** `low` — One self-hosted variable `.woff2` + semantic CSS tokens for `--fw-medium`, `--fw-semibold`, OpenType features (`cv01`, `ss03`, `tnum`), and size-paired `letter-spacing`.
15. **Potential Implementation Approach:** Define `:root` font scale tokens pairing each size with explicit `line-height` and `letter-spacing`, enable `font-variation-settings: "opsz" auto` when supported, use `font-variant-numeric: tabular-nums` on prices/dates/counters, and progressively enhance single-line buttons/headers with `text-box: trim-both cap alphabetic`.
16. **Related Design Elements:** `WDI-TYP-001` (inline two-tone headings), `WDI-TYP-004` (multi-register brand shift).
17. **Confidence Level:** `high` — Independently confirmed across 3 flagship production webfont stacks via live computed styles.

## Originality & Adaptation Check

- **Transferable principle (safe to adapt):** Tune tracking, optical size, intermediate variable weights, and tabular numerals mathematically by font scale and polarity rather than shipping uniform defaults.
- **Source-specific expression (do NOT copy):** REF-05's proprietary `SF Pro` fonts or REF-08's proprietary `custom variable sans` files (use open-licensed equivalents like `Inter Variable`, `geometric sans`, `Instrument Sans`, `Plus Jakarta`, or `Noto Sans` for Indic scripts!).
- **Epistemic lineage:** Derived `[DER]` from REF-01 (`Inter Variable` `510/590/680` + `text-box-trim` + `-2px` hanging margin), REF-05 (`SF Pro Display/Text` tracking curve), and REF-08 (`custom variable sans` + single-file density scaling).

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-21 | merged | Synthesised `[DER]` across REF-01, REF-05, and REF-08 |
| 2026-12-22 | merged | Enriched with Batch 2 variable fonts: REF-14 (`geometric sans` wt `400/450`, `-0.06em`, `tabular-nums` — see `WDI-TYP-007`) and REF-20 (`custom variable title grotesque` `94.4px` D / `40px` M, `font-stretch: 156.25%`) |
| 2026-12-22 | merged | Enriched across 9 sites (`Batch 3`): REF-28 (`custom variable grotesque` 1 `.woff2` `300/330/450/550`), REF-25 (`custom optical sans` `opsz 100/24/20` + `clamp()`), REF-31 (`geometric display sans` `+0.25–0.38px` display vs `-0.05px` body), REF-29 (`condensed display sans` `72px / 0.9 / -0.5px` poster display) |

---

## Batch 4 Enrichment (2026-12-22)

Enriched with REF-37 (`custom variable sans` signature `w450`, `opsz 8..144`, `ROND 0..100`), REF-45 (`100cqw` container-query editorial captions), and REF-38 counter-lesson (naked `vw` scaling without `clamp()` floor shrinks `14px` CTAs near `768px`).
