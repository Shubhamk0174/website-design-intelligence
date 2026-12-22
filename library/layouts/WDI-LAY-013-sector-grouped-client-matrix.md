---
id: WDI-LAY-013
name: Sector-Grouped Client Matrix
category: layouts
epistemic_type: observed
confidence: high
complexity: low
context_tags:
  - social-proof
  - agency
  - portfolio
  - typography
  - minimalist
sources:
  - REF-33
last_updated: 2026-12-22
---

# WDI-LAY-013 — Sector-Grouped Client Matrix

> **Epistemic Type:** `observed` — Directly verified live on REF-33 `#!/about` (`1440×900`).

## Core Metadata

1. **Unique ID:** `WDI-LAY-013`
2. **Name:** Sector-Grouped Client Matrix
3. **Category:** `layouts`
4. **Description:** Replaces noisy, mismatched SVG logo clouds with a calm 2-column horizontal-ruled editorial index pairing uppercase sector micro-labels on the left (`AUTOMOTIVE`, `ENTERTAINMENT & CULTURE`, `CLIMATECH`) with interpunct-separated client names on the right.
5. **Original Reference URL(s):** REF-33 _(inspected 2026-12-22; desktop `1440×900`; analysis: `external archive (REF-33)`)_
6. **Screenshot / Visual Reference:** Not saved to disk — captured in subagent session artifacts.
7. **What Makes It Effective:** Conveys industry breadth and brand pedigree effortlessly in pure typography—zero visual-weight fighting between intricate serif wordmarks and chunky boxed logos, zero SVG asset bloat.
8. **Design Principles Behind It:** Typographic restraint; categorization aids rapid buyer relevance scanning (*"Have they worked in my sector?"*).
9. **Intended Use Cases:** Creative agencies, architecture practices, consultancies, B2B venture studios, engineering partners, press kits.
10. **Suitable Website Categories:** Creative/portfolios, B2B services, editorial/institutional sites.
11. **Unsuitable Use Cases:** High-velocity consumer ecommerce relying on instant brand-logo recognition badges.
12. **Accessibility Considerations:** Use semantic `<dl>` (`<dt>` sector label, `<dd>` client list) or `<ul>` inside `<section aria-labelledby>`; keep contrast `≥ 4.5:1` (avoid REF-33's dim `opacity: 0.4` subtitles!) and use real text (not canvas-painted!).
13. **Responsive Considerations:** Stack `<dt>` sector label directly above `<dd>` client list on `<640px` while retaining `1px` bottom hairline dividers.
14. **Implementation Complexity:** `low` — Semantic `<dl>` grid (`minmax(180px, 1fr) 2.5fr`) with `border-top` hairlines.
15. **Potential Implementation Approach:** Pair uppercase `12px` mono/sans sector labels with relaxed `15–16px` names separated by `·` (interpunct); optionally highlight clickable names that link straight to case studies!
16. **Related Design Elements:** `WDI-CMP-001` (partner-tinted quotes), `WDI-CMP-010` (workspace-sidebar proof), `WDI-CMP-015` (case-study hairline meta strip).
17. **Confidence Level:** `high` — Live verified on REF-33 About page.

## Originality & Adaptation Check

- **Transferable principle:** Organize client rosters typographically as a sector-grouped `<dl>` hairline table with interpunct-separated names instead of a noisy logo soup.
- **Source-specific expression (do NOT copy):** REF-33's client list or `Fort` font files.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-22 | created | Batch 3 extraction from REF-33 |
