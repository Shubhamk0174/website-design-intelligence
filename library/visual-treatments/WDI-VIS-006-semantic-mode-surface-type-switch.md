---
id: WDI-VIS-006
name: Semantic Mode Surface & Type-Voice Switch
category: visual-treatments
epistemic_type: observed
confidence: high
complexity: medium
context_tags:
  - design-tokens
  - theming
  - editorial
  - circular-commerce
  - brand-architecture
sources:
  - REF-18
last_updated: 2026-12-22
---

# WDI-VIS-006 — Semantic Mode Surface & Type-Voice Switch

> **Epistemic Type:** `observed` — Directly verified live across 4 distinct REF-18 modes inside one shared header/footer shell (`#f3f4ef` bone retail / `#EFE8D9` parchment used / serif journalism / black civic activism).

## Core Metadata

1. **Unique ID:** `WDI-VIS-006`
2. **Name:** Semantic Mode Surface & Type-Voice Switch
3. **Category:** `visual-treatments`
4. **Description:** Assigns distinct ground tints, accent sets, and font voices within a single persistent brand shell to signal *behavioral mode*—e.g. cool bone (`#f3f4ef`) + sans for new retail, warm parchment (`#EFE8D9`) + serif for archive/recommerce, pure literary serif for essays, and black chrome + saturated action cards for civic participation.
5. **Original Reference URL(s):** REF-18 _(plus `/[redacted-sku]/`, `/activism/`, `/ownership/`; inspected 2026-12-21; analysis: `references/websites/REF-18`)_
6. **Screenshot / Visual Reference:** Not saved to disk — captured in subagent session artifacts.
7. **What Makes It Effective:** Eliminates cognitive blurring—visitors feel instinctively whether they are *shopping new*, *browsing archival/used*, *reading journalism*, or *taking action*—without spawning jarring disconnected domains or losing navigation orientation.
8. **Design Principles Behind It:** Mode signposting via surface temperature & typographic voice; unity-through-shell, variety-through-content.
9. **Intended Use Cases:** Multi-pillar brands combining ecommerce + resale/archive + editorial + community, media brands (`REF-21` vs `#4D88F9` `Games`), SaaS ecosystems (Docs vs Blog vs Manifesto).
10. **Suitable Website Categories:** Content-rich commerce, media/publishing, museums/cultural orgs, multi-vertical platforms.
11. **Unsuitable Use Cases:** Simple single-purpose utility apps or 3-page startup sites where switching palettes looks accidental/inconsistent.
12. **Accessibility Considerations:** Test **every** mode's foreground/background token pair automatically for `≥ 4.5:1` contrast (REF-18's `#fff` on `#0096b0` promotional mode failed at **`3.5:1`**!). Keep skip links, focus rings, and nav structure constant across all modes.
13. **Responsive Considerations:** Limit extra mode webfonts (`≤ 1` serif voice) so mobile bandwidth stays lean; keep tile surface semantics (`new` vs `used`) obvious even when color alone isn't relied upon (pair with text badge!).
14. **Implementation Complexity:** `medium` — `[data-mode="retail | archive | editorial | action"]` CSS custom-property scopes overriding `--surface-tile`, `--surface-band`, and `--font-display`.
15. **Potential Implementation Approach:** Lock shell chrome (`header`, `footer`, spacing, radii) across all modes; swap only 3–4 semantic CSS variables per route/section so non-commerce stories never feel like banner ads.
16. **Related Design Elements:** `WDI-CMP-008` (`Shop New` vs `Shop Used` toggle), `WDI-TYP-004` (multi-register typography), `WDI-VIS-003` (polarity-safe tokens).
17. **Confidence Level:** `high` — Live verification across 6 REF-18 routes (echoed conceptually by REF-21 games `#4D88F9` and REF-16 lime/forest inversion!).

## Originality & Adaptation Check

- **Transferable principle:** Use semantic `[data-mode]` surface tint + font-voice swaps inside one consistent header/footer shell so distinct user modes never blend together.
- **Source-specific expression (do NOT copy):** REF-18's exact `#f3f4ef`/`#EFE8D9` brand copy, recommerce sub-brand naming, or Activism layout.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-22 | created | Batch 2 extraction from REF-18 |
