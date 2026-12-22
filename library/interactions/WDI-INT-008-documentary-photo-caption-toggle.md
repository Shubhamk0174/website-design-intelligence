---
id: WDI-INT-008
name: Documentary Photo Caption Toggle
category: interactions
epistemic_type: observed
confidence: high
complexity: low
context_tags:
  - photography
  - attribution
  - editorial
  - progressive-disclosure
  - storytelling
sources:
  - REF-18
last_updated: 2026-12-22
---

# WDI-INT-008 — Documentary Photo Caption Toggle

> **Epistemic Type:** `observed` — Directly verified live across REF-18's Homepage, PLP, recommerce sub-brand, and Activism heroes (`Photography Caption` camera icon button).

## Core Metadata

1. **Unique ID:** `WDI-INT-008`
2. **Name:** Documentary Photo Caption Toggle
3. **Category:** `interactions`
4. **Description:** A subtle bottom-corner circular camera-icon `<button>` resting over full-bleed hero or editorial imagery that toggles a compact overlay crediting the photographer, subject, location, and story context—keeping imagery serene at rest while honoring documentary transparency.
5. **Original Reference URL(s):** REF-18 _(plus `/[redacted-sku]/`, `/activism/`, `/shop/womens/fleece`; inspected 2026-12-21; analysis: `references/websites/REF-18`)_
6. **Screenshot / Visual Reference:** Not saved to disk — captured in subagent session artifacts.
7. **What Makes It Effective:** Preserves full-bleed photographic breathing room with zero permanent credit bars while proving real field photography (not synthetic stock gloss) and ethically crediting creative contributors.
8. **Design Principles Behind It:** Progressive disclosure; creative attribution; editorial authenticity.
9. **Intended Use Cases:** Outdoor/travel/hospitality heroes, cultural newsrooms, architecture portfolios, museum/documentary stories, purpose-led commerce.
10. **Suitable Website Categories:** Ecommerce (editorial), media, travel/hospitality, portfolios, public-sector science.
11. **Unsuitable Use Cases:** Diagrams, UI screenshots, legal/regulatory graphics where captions must always be visible.
12. **Accessibility Considerations:** Native `<button type="button" aria-expanded="false" aria-controls="...">` with label `"Show photography caption"`; dismiss via `Escape` returning focus; ensure `≥ 4.5:1` scrim contrast inside the revealed caption popover and `≥ 32×32px` hit target.
13. **Responsive Considerations:** Reserve clear corner margin so the trigger never collides with floating `Chat` / `Pause` / cookie buttons on `<480px` viewports (noted collision risk on REF-18).
14. **Implementation Complexity:** `low` — Button + positioned accessible popover card inside image wrapper `<figure>`.
15. **Potential Implementation Approach:** Place `<button>` (`bottom: 12px; left: 12px` or `right: 12px` away from Chat widgets) toggling a compact `<figcaption>` overlay with subject, location, and `Photo: <Name>`.
16. **Related Design Elements:** `WDI-LAY-006` (always-visible darkroom spec ledger), `WDI-INT-007` (muted video boxed captions).
17. **Confidence Level:** `high` — Repeated consistently across 4+ live REF-18 templates.

## Originality & Adaptation Check

- **Transferable principle:** Hide photographer/location/subject credits behind an accessible corner camera trigger on uncluttered editorial hero photography.
- **Source-specific expression (do NOT copy):** REF-18's exact camera SVG or caption copy.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-22 | created | Batch 2 extraction from REF-18 |
