---
id: WDI-VIS-011
name: ASCII Blueprint CLI Hero Card
category: visual-treatments
epistemic_type: observed
confidence: high
complexity: low
context_tags:
  - developer-docs
  - cli
  - ascii
  - blueprint
  - monospace
sources:
  - REF-25
last_updated: 2026-12-22
---

# WDI-VIS-011 — ASCII Blueprint CLI Hero Card

> **Epistemic Type:** `observed` — Directly verified live on REF-25 Developers (`developers.REF-25`, `#146ef5` CLI card + `WFVisualSans-Mono` + keycap nav!).

## Core Metadata

1. **Unique ID:** `WDI-VIS-011`
2. **Name:** ASCII Blueprint CLI Hero Card
3. **Category:** `visual-treatments`
4. **Description:** Breaks generic dark-gray SaaS terminal cliché by staging the hero CLI command inside a vivid single-brand-color card framed by corner registration dots, dashed ASCII rules, bracketed `[ COPY ]` button, soft ambient under-glow, custom monospace (`ss02`/`ss10`/`zero`), and keyboard-shortcut keycap pills (`[T]`, `[M]`, `[D]`, ...).
5. **Original Reference URL(s):** REF-25 dev docs _(inspected 2026-12-22; desktop `1440×900`; analysis: `references/websites/REF-25`)_
6. **Screenshot / Visual Reference:** Not saved to disk — captured in subagent session artifacts.
7. **What Makes It Effective:** Immediately distinguishes a developer hub visually from 100 identical black-box `npm i` terminals while expressing drafting/engineering craft with zero raster imagery.
8. **Design Principles Behind It:** Domain-native graphic minimalism; zero-image high-impact identity; copy-first quickstart affordance.
9. **Intended Use Cases:** API/SDK developer portals, CLI tool homepages, MCP server landing pages, open-source documentation hubs.
10. **Suitable Website Categories:** Dev tools, cloud infrastructure, SaaS ecosystems, open-source.
11. **Unsuitable Use Cases:** Non-technical consumer sites; long multi-line code tutorials (keep vivid chromatic fill strictly for 1–3 line hero commands!).
12. **Accessibility Considerations:** Verify **`≥ 4.5:1`** contrast between `#fff` command text and the brand fill (REF-25 `#146ef5` gives razor-thin `~4.59:1` — slightly darken to `#0055d4` for comfortable AAA/AA safety!); mark decorative corner dots/ASCII rules `aria-hidden="true"`; announce `[ COPY ]` confirmation via `aria-live="polite"`; ensure mobile hides/collapses keyboard keycaps!
13. **Responsive Considerations:** Allow horizontal `overflow-x: auto` on the single command line on `<480px` and suppress desktop-only shortcut badges (`[T]`, `[M]`).
14. **Implementation Complexity:** `low` — CSS positioned corner dot pseudo-elements, dashed border box, mono OpenType font (`zero` slashed zero!), clipboard helper.
15. **Potential Implementation Approach:** Solid high-contrast brand card (`border-radius: 4px`, `padding: 24px`) with 4 corner registration squares, single-line `<code>`, right-aligned `[ COPY ]` `<button>`, and subtle bottom-edge radial glow.
16. **Related Design Elements:** `WDI-VIS-002` (drafting-grid hatched gutter frame), `WDI-UXP-003` (zero-login CLI hero).
17. **Confidence Level:** `high` — Live desktop screenshot & `WFVisualSans-Mono` verification.

## Originality & Adaptation Check

- **Transferable principle:** Frame a 1–3 line hero CLI command in a high-contrast solid brand-color card with registration dots, ASCII dashed dividers, slashed-zero mono, and a `[ COPY ]` action instead of a generic gray terminal box.
- **Source-specific expression (do NOT copy):** REF-25's `#146ef5` blue, proprietary `WFVisualSans-Mono`, or exact CLI package strings.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-22 | created | Batch 3 extraction from REF-25 dev docs |
