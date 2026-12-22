---
id: WDI-TYP-009
name: Script-Aware Variable Font Loader
category: typography
epistemic_type: observed
confidence: high
complexity: low
context_tags:
  - i18n
  - localization
  - variable-font
  - performance
  - lazy-load
sources:
  - REF-32
last_updated: 2026-12-22
---

# WDI-TYP-009 — Script-Aware Variable Font Loader

> **Epistemic Type:** `observed` — Directly verified live on REF-32 (`custom rounded variable sans` `100 900` + `feather` swap on `["ru","uk","vi"]` + lazy `Noto Sans Math`).

## Core Metadata

1. **Unique ID:** `WDI-TYP-009`
2. **Name:** Script-Aware Variable Font Loader
3. **Category:** `typography`
4. **Description:** Serves full UI/body weights from one `100–900` variable `.woff2` (`max-age=315360000`), automatically substitutes unsupported expressive display fonts in locales with dense diacritics/Cyrillic (`["ru","uk","vi"]` → heavy sans `900`), and lazily registers heavy niche subsets (Math/CJK) only on routes that actually render them.
5. **Original Reference URL(s):** REF-32 _(inspected 2026-12-22; D+M Pixel 8 UA; analysis: `references/websites/REF-32`)_
6. **Screenshot / Visual Reference:** Not saved to disk — verified via live inline `FontFace` registration & network logs.
7. **What Makes It Effective:** Prevents garbled fallback display mismatches in Vietnamese/Russian/Ukrainian AND saves megabytes on English pages (contrast REF-32's own Ghost blog accidentally eagerly downloading `cjk-display.ttf` on English!).
8. **Design Principles Behind It:** Graceful internationalized fallback; route-scoped & locale-scoped asset budgeting.
9. **Intended Use Cases:** Multilingual consumer apps, global SaaS, edtech, travel marketplaces, documentation covering Latin + Cyrillic/CJK/Devanagari/Math.
10. **Suitable Website Categories:** Global platforms, media/publishing, edtech, ecommerce.
11. **Unsuitable Use Cases:** Single-locale English-only brochure sites.
12. **Accessibility Considerations:** Keep `font-display: swap`, test stacked diacritics (Vietnamese `ệ`, `ở`) with generous `line-height` (`≥ 1.25–1.35`) so tall accents never clip inside buttons, and never drop `unicode-range` subsets for currency glyphs like `₹` (`U+20B9`).
13. **Responsive Considerations:** One immutable-cached `.woff2` protects mobile cold-load budgets far better than static per-weight `.ttf` files.
14. **Implementation Complexity:** `low` — Locale map checking `document.documentElement.lang` + `unicode-range` CSS `@font-face` declarations + `Cache-Control: public, max-age=31536000, immutable`.
15. **Potential Implementation Approach:** Define `--font-display` default per supported script group (e.g., `en/es/fr` → display font; `ru/uk/vi` → bold variable sans; `hi/ja/zh` → regional `Noto Sans` subset via `unicode-range`).
16. **Related Design Elements:** `WDI-TYP-003` (optical tracking curve), `WDI-TYP-008` (single-file sans+mono variable).
17. **Confidence Level:** `high` — Direct live verification of REF-32's `FontFace` loader + Ghost blog counter-example!

## Originality & Adaptation Check

- **Transferable principle:** Map expressive display fonts conditionally by locale/script (`ru`/`uk`/`vi` fallback) and register heavy Math/CJK subsets lazily via `unicode-range`.
- **Source-specific expression (do NOT copy):** REF-32's proprietary `Feather` or `DuolingoSansVF` binaries.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-22 | created | Batch 3 extraction from REF-32 |
