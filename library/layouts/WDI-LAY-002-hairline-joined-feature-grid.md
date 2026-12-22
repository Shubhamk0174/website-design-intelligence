---
id: WDI-LAY-002
name: Hairline-Joined Feature Grid With Conditional Affordance
category: layouts
epistemic_type: derived
confidence: high
complexity: low
context_tags:
  - bento
  - grid
  - hairline
  - anti-card-soup
  - saas
  - dev-tools
sources:
  - REF-01
  - REF-04
  - REF-02
  - REF-03
last_updated: 2026-12-21
---

# WDI-LAY-002 — Hairline-Joined Feature Grid With Conditional Affordance

> **Epistemic Type:** `derived` — Synthesised and deduplicated from 4 independent live `[OBS]` implementations (REF-01, REF-04, REF-02, REF-03).

---

## Core Metadata

1. **Unique ID:** `WDI-LAY-002`
2. **Name:** Hairline-Joined Feature Grid With Conditional Affordance
3. **Category:** `layouts`
4. **Description:** A zero-gap, shadow-free multi-column grid (equal 3-up, asymmetric 65/35, or mixed bento) unified inside a single outer frame and subdivided exclusively by `1px` low-alpha hairlines—showing directional arrows (`→`) **only** on navigable tiles while static or `Coming soon` cells omit them.
5. **Original Reference URL(s):**
   - REF-01 _(2026-12-21; D+M; `references/websites/REF-01`)_
   - REF-04 _(2026-12-21; D+M; `references/websites/REF-04`)_
   - REF-02 _(2026-12-21; D+M; `references/websites/REF-02`)_
   - REF-03 _(2026-12-21; D+M; `references/websites/REF-03`)_
6. **Screenshot / Visual Reference:** Not saved to disk — observed across 4 live desktop & mobile inspections.
7. **What Makes It Effective:** Eliminates boxy nested-card soup and redundant drop shadows while creating calm architectural order across dense capability sets (3 to 9 features) and preventing "dead click" frustration on roadmap items.
8. **Design Principles Behind It:** Law of proximity + shared-edge economy (1 shared divider instead of 2 facing card borders); honest affordance signaling (visual cue strictly tied to `href` presence).
9. **Intended Use Cases:** Product capability overviews, SaaS platform matrices, pricing comparison shells, design-system feature indexes, jump-nav anchor grids.
10. **Suitable Website Categories:** Developer tools, B2B SaaS, fintech infrastructure, design software, technical documentation.
11. **Unsuitable Use Cases:** Drag-and-drop widget boards requiring independent floating cards; warm organic consumer brands where sharp grid hairlines feel austere; sunlit mobile retail needing chunky, high-contrast tap separation.
12. **Accessibility Considerations:** Keep each navigable cell one clean `<a>` (avoid nesting focusable mock UI inside `aria-hidden` wrappers — caught failing on REF-04 Analytics!). Maintain `≥ 4.5:1` text contrast inside cell labels and illustrations; keep hairline dividers decorative CSS (`border`/`gap` background), not DOM elements.
13. **Responsive Considerations:** Collapse asymmetric splits cleanly to `1fr` on `<768px`, swapping vertical separators to horizontal `1px` rules; balance heading word-counts so sibling cells avoid orphan wraps shifting baselines (caught on REF-01's `Documents` tile).
14. **Implementation Complexity:** `low` — Pure CSS Grid (`gap: 1px; background: var(--hairline); overflow: hidden; border-radius: var(--frame-r)`) with child background matching `--surface`.
15. **Potential Implementation Approach:** Outer container sets `display: grid; gap: 1px; background-color: var(--border-hairline);` while cells set `background-color: var(--bg-canvas)`. Render trailing circular `→` affordance conditionally inside the link template only when `item.href` is defined.
16. **Related Design Elements:** `WDI-VIS-002` (hatched blueprint gutters), `WDI-LAY-001` (dark takeover shell), `WDI-UXP-004` (5×2 jump-nav anchor matrix).
17. **Confidence Level:** `high` — Independently verified on 4 distinct live sites across dark and light polarities.

## Originality & Adaptation Check

- **Transferable principle (safe to adapt):** Use shared `1px` grid hairlines inside one outer frame rather than floating bordered cards, and bind click arrows strictly to interactive destinations.
- **Source-specific expression (do NOT copy):** REF-01's exact `#ffffff14` dark glow cards, REF-04's exact asymmetric cell sequence, or REF-03's sky-blue dashed corner dots.
- **Epistemic lineage:** Merged from Batch 1 candidates: `REF-01`, `REF-04`, `REF-02`, and `REF-03` drafting-grid structure.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-21 | merged | Synthesised `[DER]` across REF-01, REF-04, REF-02, and REF-03 |
