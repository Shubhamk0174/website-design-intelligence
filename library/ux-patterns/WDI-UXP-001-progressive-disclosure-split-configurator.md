---
id: WDI-UXP-001
name: Progressive-Disclosure Split Configurator
category: ux-patterns
epistemic_type: derived
confidence: high
complexity: high
context_tags:
  - configurator
  - ecommerce
  - high-aov
  - progressive-disclosure
  - sticky
sources:
  - REF-05
  - REF-38
last_updated: 2026-12-22
---

# WDI-UXP-001 — Progressive-Disclosure Split Configurator

> **Epistemic Type:** `observed` — Directly verified live on REF-05's iPhone Duo Buy flow (`1440×900`; `Night Sky` selection tested).

---

## Core Metadata

1. **Unique ID:** `WDI-UXP-001`
2. **Name:** Progressive-Disclosure Split Configurator
3. **Category:** `ux-patterns`
4. **Description:** A high-consideration purchase layout pairing a sticky ~65% product gallery on the left with a ~35% vertical decision rail on the right using terse `"Bold step. Muted prompt."` headings, stepped radio cards (`Finish → Storage → Trade In → Payment → Carrier → Protection`), inline `+` helper modals, and a sticky summary bar displaying live price & fulfillment once scrolled.
5. **Original Reference URL(s):**
   - REF-05 _(2026-12-21; D; `references/websites/REF-05`)_
6. **Screenshot / Visual Reference:** Not saved to disk — inspected via live interactive state change (`Night Sky` photo swap + `Storage` unlock).
7. **What Makes It Effective:** Tames 5–6 interdependent choice axes on high-ticket purchases while keeping visual desire (giant studio imagery) and decision help (`Not sure how much storage?` + live Specialist) continuously visible.
8. **Design Principles Behind It:** Stepwise chunking; immediate visual feedback (gallery swaps on click); just-in-time help dialogs; persistent price/fulfillment anchoring.
9. **Intended Use Cases:** Configurable hardware, custom furniture, bikes/vehicles, bespoke SaaS/enterprise plans, insurance quotes, complex print/packaging orders.
10. **Suitable Website Categories:** High-AOV DTC retail, B2B hardware, automotive, tailored SaaS/cloud builders.
11. **Unsuitable Use Cases:** Simple 1–2 variant SKUs (size S/M/L) where flat pills + Buy button win; **note REF-05's own caution:** avoid cramming 6 right-aligned financing/lease lines + 9 footnote glyphs inside one radio card, and consider allowing read-only price peeking on downstream steps!
12. **Accessibility Considerations:** Semantic `<input type="radio">` groups inside `<fieldset>`/`<legend>`, `aria-live="polite"` status regions announcing updated price/selection (REF-05 uses 6!), crisp selected-ring contrast, accessible helper dialogs (`Escape` restore), avoid verbose symbol footnote clutter (`◊◊`, `¶`).
13. **Responsive Considerations:** Stack gallery horizontally/swipeable above the vertical option rail on mobile (`390px`), keeping a compact bottom sticky summary bar displaying running total + active configuration.
14. **Implementation Complexity:** `high` — Dependent state machine (step gating + conditional compatibility + pricing/financing calculation), image preloading per variant, sticky scroll summary synchronization, live ARIA announcements.
15. **Potential Implementation Approach:** Reducer/state schema defining ordered option steps (`dependencies[]`), 2-column CSS Grid (`minmax(0, 1.85fr) minmax(320px, 1fr)`), left `<figure class="sticky-gallery">`, right `<fieldset>` cards capped at `≤ 2` price lines each, sticky top/bottom live readout bar.
16. **Related Design Elements:** `WDI-INT-001` (sticky split-pane inspector), `WDI-LAY-003` (preflight cost transparency).
17. **Confidence Level:** `high` — Live interaction verified (`Finish` → gallery swap + ring + `Storage` unlock + CSS/ARIA inspection); mobile untested.

## Originality & Adaptation Check

- **Transferable principle (safe to adapt):** Pair a sticky product visual with terse `"Step. Question?"` progressive radio groups, inline `+` decision-helper modals, and a live sticky price summary—capping card text to ≤ 2 price lines.
- **Source-specific expression (do NOT copy):** REF-05's exact `iPhone Duo` assets, Klarna leasing copy, or footnote glyph soup.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-21 | created | Initial Batch 1 extraction from REF-05 |

---

## Batch 4 Enrichment (2026-12-22)

Enriched with REF-38 (Batch 4): `sticky top` desktop buy/model bar shifting to `fixed bottom` thumb-zone bar on mobile + `Available on REF-38` exclusive swatch zoning (warning: legacy `legacy configurator template` hit A11y `68 D / 62 M`, Agentic `50`) — promoted `observed → derived`.
