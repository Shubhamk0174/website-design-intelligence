# Batch Synthesis Record: Batch 3 — Craft, Commerce & Brand Systems

- **Date:** 2026-12-22
- **Batch Scope:** 11 sites across 3 waves (`Wave 1`: `REF-24`, `REF-27`, `REF-28`, `REF-32`; `Wave 2`: `REF-25`, `REF-29`, `REF-31`, `REF-34`; `Wave 3`: `REF-26`, `REF-30`, `REF-33`)
- **Final Site Statuses:** **10 `complete`**, **1 `partial`** (`REF-25` — click/hover timed out on interactive panels across 7 views; `REF-29` `complete` for geo-redirected `REF-29` third-party white-label retail partner), **0 `blocked`**
- **Cumulative Coverage (Batches 1 + 2 + 3):** **34 / 45** websites (**26** `complete`, **6** `partial`, **2** `blocked`, **11** `pending` — only Batch 4 remains!)

---

## 1. Exact Raw Candidate Accounting (`65` Total Rows)

| Disposition | Raw Rows | Resulting Library IDs | Notes |
| :--- | ---: | ---: | :--- |
| Promoted as new `observed` | **23** | **23** | `WDI-LAY-009..011`, `WDI-LAY-013`, `WDI-CMP-011..015`, `WDI-INT-009..012`, `WDI-TYP-008..009`, `WDI-VIS-009..012`, `WDI-UXP-010..013` |
| Merged into new `derived` | **6** | **2** | `WDI-LAY-012` (`dark-to-light-chapter-cadence`: REF-26, REF-30, REF-31, REF-34, REF-28, REF-02) & `WDI-TYP-010` (`monumental-numeral-anchor`: REF-30, REF-34, REF-16) |
| Enriched existing Batch 1/2 IDs | **18** | **0 new** | `WDI-LAY-004` (`REF-24`, `REF-28`, `REF-25`), `WDI-CMP-006` (→ `derived`: `REF-27`), `WDI-TYP-001` (→ `derived`: `REF-24`), `WDI-TYP-003` (`REF-28`, `REF-25`, `REF-29`, `REF-31`), `WDI-VIS-003` (`REF-27`, `REF-29`, `REF-34`, `REF-30`), `WDI-UXP-005` (→ `derived`: `REF-24`, `REF-26`), `WDI-UXP-008` (`REF-29`), `WDI-UXP-009` (→ `derived`: `REF-27`, `REF-30`) |
| Kept local in `references/` | **18** | **0** | High-value site-specific techniques retained in `references/websites/<slug>/` without bloating `library/` (listed below) |
| **Total Batch 3 Raw Rows** | **65** | **+25 new** | `library/` total: **50 → 75** (**59** `observed`, **16** `derived`, **0** `adaptation`) |

> Every `library/` category remains well below the 25-entry sharding limit: `layouts` **13**, `components` **15**, `interactions` **12**, `typography` **10**, `visual-treatments` **12**, `ux-patterns` **13**.

### Local-Only Candidates Retained in `references/` (18 rows)
- `REF-24`: `mega-menu-editorial-plus-module-grid`
- `REF-27`: `wireframe-phone-editorial-overlay`, `asymmetric-3x2-tier-bento-footer`
- `REF-32`: `tactile-catalog-card-grid`, `sub-brand-eclipse-tier-showcase`, `subject-flag-ribbon-carousel`
- `REF-25`: `isometric-fanned-showcase-strip`
- `REF-29`: `zero-gap-2x2-campaign-quadrant-grid`, `subbrand-shrinking-secondary-nav`, `accessible-hero-carousel-controls-corrected`
- `REF-31`: `pill-rail-sticky-header`, `adaptive-service-grid-morph`
- `REF-34`: `specular-paint-swatch-tiers`
- `REF-26`: `halftone-dither-tech-atmosphere`, `pill-cta-vs-sharp-utility-grammar`
- `REF-30`: `sticky-pdp-buy-card-and-inbox-accordion`
- `REF-33`: `chromatic-refractive-prism-hero`, `selective-user-select-recovery`

---

## 2. Level A — New Common Principles (`knowledge/common-principles.md`)

Passed the **Popularity ≠ Quality Gate** (functional value + ≥ 2 independent `[OBS]` sites + clear counter-cases):
- **`CP-013` Native Dual-Theme & Optical-Axis Token Engineering (`light-dark()`, `oklab`, `opsz`)** — REF-34 `light-dark()` contrast ladder, REF-28 `oklab` scroll-driven chapter blend, REF-24 single-file `sans`+`mono` superfamily (`wdth 96/98`, `wght 320/330`), REF-32 script-aware `ru/uk/vi` loader.
- **`CP-014` Dark-to-Light Semantic Chapter Pacing** — Separating atmospheric engineering/hero proof (`#000`) from dense retail, pricing, or editorial proof (`#fff` / `#e4f1eb` mint) while scoping surface CSS vars to prevent pre-hydration flash and cross-polarity contrast failures (`REF-26` `#797d86` on `#e4f1eb`!).
- **`CP-015` Single-Source Pricing, Localization & Agent-Ready Content Truth** — Backed by live evidence across **11 / 11** Batch 3 sites (REF-28 `$1.6T` vs `$1.1T` GMV + lakh/Western digits; REF-31 India `"calls 911"` + `foreign delivery promo` + `regional delivery subdomain` `410`; REF-34 `"incl. VAT"` vs `"Including GST"`; REF-32 `1 WEEK` vs `4 WEEKS` & `30.3M` vs `18.5M`; REF-30 `₹2,704×24` EMI mismatch; REF-27 `/en-LT/` UK leak & `£5,001,000` input bug; REF-26 `$0.002/hr` vs `$1.50/mo`; REF-25 `monday`→`client-a.svg`).

---

## 3. Level B — Protected Differentiators (`knowledge/differentiators.md`)

Added **`DF-027` through `DF-037`**, protecting all **11 / 11** Batch 3 sites (`REF-24`, `REF-27`, `REF-28`, `REF-32`, `REF-25`, `REF-29`, `REF-31`, `REF-34`, `REF-26`, `REF-30`, `REF-33`) so cumulative Level B coverage reaches **37 `[OBS]` entries** (32 / 32 accessible sites across Batches 1–3).

---

## 4. Major Cross-Batch Insights

1. **White-label & regional governance failures are far worse than cosmetic drift:** `REF-29` geo-redirecting India to `REF-29` (third-party white-label retailer) exposed `"Go to partner-retailer home"`, `wrong-vertical-asset.png`, `##111111`, and `Agentic 0`; REF-31 India `/in/en/drive/` tells Indian drivers to `"call 911"` and advertises `foreign delivery promo` while `regional delivery subdomain` returns HTTP `410`.
2. **Legacy pages can quietly outscore modern storefronts on Agentic Browsing:** REF-30's 5 ecommerce monolith pages all scored **`Agentic 0`** (`25` empty `<a>`, `javascript:void(0)` links) while legacy ASP.NET `support.REF-30` scored **`50`**. Meanwhile REF-28 scored `100` D → `50` M, REF-24 scored `100/100/100/100` D+M on `/` yet `0` on `/design/` (dangling `useId()` `aria-controls`), and REF-26's `26` `tabindex="0" aria-hidden="true"` tooltips dropped `/pricing` to `63`.
3. **Agent-native product marketing matured into a real distribution channel in 2026:** REF-28 (`"Start with your agent"` → `SKILL.md`, 8-agent CLI incl. `agent CLI`), REF-26 (`.md` twins + `/.well-known/mcp/docs-server-card.json` no-auth MCP Card), REF-24 (federated `developers.REF-24/llms.txt`), and REF-25 (`"Ask AI about us"` evaluator row + `Content-Signal:`).
4. **High-craft token engineering shows real convergence without visual homogenisation:** REF-24 serves both `custom variable sans` and `custom variable mono` from **1 `.woff2`**, REF-28 uses **1 `.woff2`** (`300/330/450/550`), REF-34 ships `light-dark()` tokens across design system v4 (though `#d5001c` is swatch-only and 6 stacks run in parallel including `v4.0.0-beta.2` in prod!), and REF-33 proves capability-tiered WebGL manifests (`desktop/basic/mobile`) still prevent crashes even on legacy `three.js r84`.
5. **Broken shipped templates & swapped assets hit elite design brands too:** REF-33's #1 featured case study `featured case study` ships broken `href="%7B%20props.url%20%7D"`, REF-25 swaps `monday.com`→`client-a.svg` and `checkout.com`→`client-b.svg`, and REF-30 layers 4 overlays over PDP `Add to Cart`.

---

## 5. Verification & Next Steps

- Run `python website-design-intelligence/scripts/validate_skill.py` (`0` errors required) and spot-check `library_search.py`.
- Next: **Batch 4 — Curated Galleries, Niche & Additional References** (final **11** sites: `REF-35`, `REF-36`, `REF-37`, `REF-38`, `REF-39`, `REF-40`, `REF-41`, `REF-42`, `REF-43`, `REF-44`, `REF-45`), or build/audit a real website using the **75-element** curated library!
