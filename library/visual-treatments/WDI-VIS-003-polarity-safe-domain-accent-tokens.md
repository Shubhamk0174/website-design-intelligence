---
id: WDI-VIS-003
name: Polarity-Safe Surface & Domain Accent Tokens
category: visual-treatments
epistemic_type: derived
confidence: high
complexity: low
context_tags:
  - color-system
  - dark-mode
  - light-mode
  - contrast
  - design-tokens
  - accessibility
sources:
  - REF-05
  - REF-09
  - REF-01
  - REF-02
  - REF-16
  - REF-20
  - REF-18
  - REF-34
  - REF-27
  - REF-29
  - REF-30
last_updated: 2026-12-22
---

# WDI-VIS-003 — Polarity-Safe Surface & Domain Accent Tokens

> **Epistemic Type:** `derived` — Synthesised from 4 independent live `[OBS]` color-token architectures (REF-05 light/dark/env, REF-09 yellow+ink, REF-01 dark/light, REF-02 light design system light/dark).

---

## Core Metadata

1. **Unique ID:** `WDI-VIS-003`
2. **Name:** Polarity-Safe Surface & Domain Accent Tokens
3. **Category:** `visual-treatments`
4. **Description:** Semantic button/ink/border token mapping that **automatically shifts accent luminance and flips foreground ink** whenever surface polarity or sub-brand hue changes (e.g., REF-05 `#0066cc` light outline → `#2997ff` dark outline, `#00d959` bright fill → `#1d1d1f` dark ink; REF-09 `#f9c935` yellow → `#1a1a1a` ink; REF-02 light design system `.light-ds-mode--light` swapping `#061b31` ↔ `#ffffff`).
5. **Original Reference URL(s):**
   - REF-05 _(2026-12-21; D+M; `references/websites/REF-05`)_
   - REF-09 _(2026-12-21; D+M; `references/websites/REF-09`)_
   - REF-01 _(2026-12-21; D+M; `references/websites/REF-01`)_
   - REF-02 _(2026-12-21; D+M; `references/websites/REF-02`)_
6. **Screenshot / Visual Reference:** Not saved to disk — all hex/rgb token pairs verified via `get_css_styles` & Lighthouse audits.
7. **What Makes It Effective:** Prevents the #1 real-world contrast failure found across Batch 1—hardcoding one brand accent hex (`#0099ff` on REF-04 = `2.99:1`, `#00a6f4` on REF-03 light mode = `2.7:1`, `#62666d` on REF-01 Dark = `3.45:1`) regardless of the background behind it.
8. **Design Principles Behind It:** Relative luminance invariance; role-based semantic naming (`--btn-bg`, `--btn-fg`) over literal color names (`--blue`); chapter-level tonal inversion (REF-02's dark Developer band on a light page).
9. **Intended Use Cases:** Every multi-surface website, dual-theme app (light/dark toggle), editorial page with tonal chapter shifts, or product with topical sub-brand accents (e.g., sustainability green, yellow mobility, dark developer band).
10. **Suitable Website Categories:** Universal design-system foundation across all website categories.
11. **Unsuitable Use Cases:** None—just avoid flipping polarity mid-form or on purely utilitarian docs without narrative justification.
12. **Accessibility Considerations:** Test **every** `--fg` / `--bg` pair per surface (`≥ 4.5:1` normal text, `≥ 3:1` large text & UI borders). Check muted/quaternary text tokens aggressively (REF-01 `#62666d`, REF-04 `#666`, REF-08 `#8c8c8c` all failed AA!).
13. **Responsive Considerations:** Ensure gradient/image-overlaid surfaces include a guaranteed opaque dark/light fallback color matching text polarity (learned from REF-06's invisible `#fffef2` nav when hero photography failed!).
14. **Implementation Complexity:** `low` — CSS custom properties scoped under `[data-theme="light|dark"]` and `.surface-accent-*` utility classes.
15. **Potential Implementation Approach:** Never reference raw palette hexes inside components; expose `--surface`, `--ink`, `--ink-muted` (AA-verified), `--accent-fill`, `--accent-on-fill`, `--accent-text` (darker in light mode, brighter in dark mode), and test automatically during QA.
16. **Related Design Elements:** `WDI-VIS-001` (contrast-safe focus inversion), `WDI-VIS-004` (warm-paper fallback rule), `WDI-CMP-001` (partner-tinted contrast check).
17. **Confidence Level:** `high` — Verified live across 4 major brands with direct contrast-audit confirmation (both passes and counter-example failures!).

## Originality & Adaptation Check

- **Transferable principle (safe to adapt):** Bind interactive hues and foreground inks to semantic surface-polarity tokens—never hardcode white text on bright accents or reuse one link blue across both light and dark themes.
- **Source-specific expression (do NOT copy):** REF-05's exact `#0071e3`/`#00d959`, REF-09's `#f9c935`, or REF-02's `#533afd`.
- **Epistemic lineage:** Derived `[DER]` from REF-05 (Light/Dark/`#00d959` flip), REF-09 (`#f9c935`/`#1a1a1a` discipline), REF-01 (`[data-theme]` tokens + `#62666d` cautionary lesson), and REF-02 (light design system tonal chapter inversion).

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-21 | merged | Synthesised `[DER]` across REF-05, REF-09, REF-01, and REF-02 |
| 2026-12-22 | merged | Enriched across 7 sites (`Batch 2`): REF-16 (`#9FE870` lime / `#163300` forest `~9.45:1` AAA dual-polarity inversion!), REF-20 (tier triad `#1ED760` / `#F3FF46` / `#96F0B6`), and REF-18 (`#f3f4ef` cool bone vs `#EFE8D9` parchment; counter-example `#fff`/`#0096b0` `3.5:1` fail!) |
| 2026-12-22 | merged | Enriched across 11 sites (`Batch 3`): REF-34 design system v4 (native `light-dark()` contrast ladder annotating decorative `Low`/`Lower` non-a11y!), REF-27 (`[data-theme-accessible=true]` overrides + metallic tier triplets; `#717173` fail), REF-29 (`#111/#707072/#D33918/#007D48`; `Check` `1.63:1` fail), REF-30 (`#79b928` w/ `#333` reserved strictly for `0px` CTAs!) |
