---
id: WDI-LAY-006
name: Darkroom Media Spec Ledger
category: layouts
epistemic_type: observed
confidence: high
complexity: low
context_tags:
  - gallery
  - media-detail
  - darkroom
  - archive
  - metadata
sources:
  - REF-23
last_updated: 2026-12-22
---

# WDI-LAY-006 — Darkroom Media Spec Ledger

> **Epistemic Type:** `observed` — Directly verified live on REF-23's Image-of-the-Day detail page (`1440×900`, A11y `98` / BP `100` / Agentic `100`).

## Core Metadata

1. **Unique ID:** `WDI-LAY-006`
2. **Name:** Darkroom Media Spec Ledger
3. **Category:** `layouts`
4. **Description:** A dedicated `#17171b` darkroom asset-detail layout pairing a large, unobstructed 3:2 photograph on the left with a narrow (`~435px`) metadata rail housing objective description, credit, high-contrast full-res `Download` CTA (`0px` corners), `Share`, and a 3-column tracked-monospace spec ledger (`TAKEN`, `CREDIT`, `SIZE`).
5. **Original Reference URL(s):** REF-23 _(inspected 2026-12-22; desktop `1440×900`; analysis: `references/websites/REF-23`)_
6. **Screenshot / Visual Reference:** Not saved to disk — captured in subagent session artifacts.
7. **What Makes It Effective:** Turns downloadable high-resolution imagery or archival artifacts into a museum-grade viewing room where color fidelity pops against charcoal `#17171b` while technical provenance stays one glance away.
8. **Design Principles Behind It:** Simultaneous contrast (dark matte elevates photography); tabular/ledger separation of narrative caption vs archival fields.
9. **Intended Use Cases:** Public-domain archives, museum collections, press kits, design asset libraries, photography portfolios, scientific media repositories.
10. **Suitable Website Categories:** Public services/science, media/editorial, creative portfolios, brand pressrooms.
11. **Unsuitable Use Cases:** Text-heavy articles, multi-variant ecommerce checkouts needing reviews/sizing, dense SaaS settings.
12. **Accessibility Considerations:** Keep `#ffffff` primary copy and strong focus rings (`4px solid #2491ff`) on `#17171b`; write descriptive non-filename `alt` text; maintain sequential headings (`<h1>` title → `<h2>` sections, avoid REF-23's `H1→H3` footer skip); replace generic `"Read More"` links.
13. **Responsive Considerations:** Stack photograph full-bleed above the metadata rail on `<900px`, keeping `Download` full-width and the 3-column spec ledger wrapped cleanly to 2 or 3 compact rows.
14. **Implementation Complexity:** `low` — CSS Grid (`1fr minmax(320px, 435px)`), dark token surface, `<dl>` semantic definition list for the spec ledger.
15. **Potential Implementation Approach:** Render optimized responsive `<img srcset>` in the viewing pane (never raw `4684×3123` originals directly as the preview `<img>`!) and reserve the full-res original solely for the `Download` action; render metadata using `<dl><dt>` (tracked mono label) + `<dd>` (value).
16. **Related Design Elements:** `WDI-TYP-006` (tracked mono eyebrow system), `WDI-INT-008` (inline photo caption toggle).
17. **Confidence Level:** `high` — Direct live inspection with verified hex tokens (`#17171b`, `#1c67e3`) and Lighthouse snapshot (`98/100/83/100`).

## Originality & Adaptation Check

- **Transferable principle:** Give standalone high-resolution assets a matte darkroom surface paired with a structured `<dl>` provenance/download rail.
- **Source-specific expression (do NOT copy):** REF-23 meatball branding, Booster 24 imagery, or exact `#1c67e3` federal-blue button copy.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-22 | created | Batch 2 extraction from REF-23 |
