---
id: WDI-CMP-015
name: Case-Study Hairline Metadata Strip
category: components
epistemic_type: observed
confidence: high
complexity: low
context_tags:
  - portfolio
  - case-study
  - editorial
  - metadata
  - minimalist
sources:
  - REF-33
last_updated: 2026-12-22
---

# WDI-CMP-015 — Case-Study Hairline Metadata Strip

> **Epistemic Type:** `observed` — Directly verified live on REF-33 `featured case study` case study (`1440×900`).

## Core Metadata

1. **Unique ID:** `WDI-CMP-015`
2. **Name:** Case-Study Hairline Metadata Strip
3. **Category:** `components`
4. **Description:** Frames editorial or creative-agency case studies with a disciplined 3-column metadata strip (`AGENCY + CLIENT`, `ROLE`, `DATE`) anchored beside a crisp `1px`-bordered rectangular `LAUNCH SITE →` action button—giving rich project provenance in minimal vertical height.
5. **Original Reference URL(s):** REF-33 _(inspected 2026-12-22; desktop `1440×900`; analysis: `external archive (REF-33)`)_
6. **Screenshot / Visual Reference:** Not saved to disk — captured in subagent session artifacts.
7. **What Makes It Effective:** Answers the 4 questions every creative director asks in `<3s` (*who, what did they do, when, can I open it?*) without bulky info cards or sidebar crowding.
8. **Design Principles Behind It:** Scannable horizontal datum; uniform typographic hierarchy (`11px` uppercase label over `13px` muted value).
9. **Intended Use Cases:** Design portfolios, agency case studies, architectural monographs, research/experiment archives, open-source project showcases.
10. **Suitable Website Categories:** Creative/portfolios, agencies, B2B case-study libraries, editorial journals.
11. **Unsuitable Use Cases:** Dense SaaS product PDPs requiring pricing/buy boxes and feature tabs.
12. **Accessibility Considerations:** Use semantic `<dl>` (`<dt>`/`<dd>`), **ensure real URL rendering** (fix REF-33's broken unrendered `href="{ props.url }"` template bug!), maintain `≥ 4.5:1` contrast on metadata values, and give the external link `rel="noopener noreferrer"` + accessible suffix `(opens in new tab)` if leaving the site.
13. **Responsive Considerations:** Wrap into a `2×2` grid on `<640px` placing the `LAUNCH SITE →` CTA full-width beneath metadata rows.
14. **Implementation Complexity:** `low` — Flex/grid row pairing `<dl>` columns with an outlined `<a>` button.
15. **Potential Implementation Approach:** `display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)) auto; gap: 24px; border-top: 1px solid var(--border); padding-top: 20px;`.
16. **Related Design Elements:** `WDI-LAY-013` (sector-grouped client matrix), `WDI-LAY-006` (darkroom media spec ledger).
17. **Confidence Level:** `high` — Live case-study verification on REF-33.

## Originality & Adaptation Check

- **Transferable principle:** Place a horizontal 3-column `<dl>` provenance strip beside a crisp `1px`-outlined `LAUNCH SITE →` CTA at the head of portfolio case studies.
- **Source-specific expression (do NOT copy):** REF-33's `featured case study` copy, Getty assets, or `Fort` font files.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-22 | created | Batch 3 extraction from REF-33 |
