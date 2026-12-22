---
id: WDI-CMP-010
name: Workspace-Sidebar Social Proof Carousel
category: components
epistemic_type: observed
confidence: high
complexity: medium
context_tags:
  - social-proof
  - carousel
  - saas
  - workspace
  - product-tour
sources:
  - REF-13
last_updated: 2026-12-22
---

# WDI-CMP-010 — Workspace-Sidebar Social Proof Carousel

> **Epistemic Type:** `observed` — Directly verified live on REF-13's `notionNeueLayout` homepage (`1440×900` & `390×844`).

## Core Metadata

1. **Unique ID:** `WDI-CMP-010`
2. **Name:** Workspace-Sidebar Social Proof Carousel
3. **Category:** `components`
4. **Description:** Replaces generic monochrome customer logo clouds with a horizontal showcase carousel of overlapping real-style product sidebar mockups—revealing exactly *how* named customers organize pages, teams, and agents inside the actual product.
5. **Original Reference URL(s):** REF-13 _(inspected 2026-12-21; desktop `1440×900` & mobile `390×844`; analysis: `references/websites/REF-13`)_
6. **Screenshot / Visual Reference:** Not saved to disk — captured in subagent session artifacts.
7. **What Makes It Effective:** Dual-purposes social proof as **product education**—simultaneously proving enterprise adoption *and* showing hesitant first-time users concrete workspace information architecture templates.
8. **Design Principles Behind It:** Show-don't-tell credibility; mental-model seeding; progressive exploration via horizontal cards.
9. **Intended Use Cases:** Workspaces, project-management suites, wikis, CRMs, BI dashboards, AI agent platforms with customizable sidebars/hierarchies.
10. **Suitable Website Categories:** B2B SaaS, productivity, developer platforms, collaborative tools.
11. **Unsuitable Use Cases:** Single-purpose CLI utilities with no visual workspace tree, consumer ecommerce.
12. **Accessibility Considerations:** Mark decorative duplicated mockup rows `aria-hidden="true"` with a concise summary caption per slide; provide real keyboard `<button>` prev/next controls and a `Pause` button if auto-advancing; never wrap stretched clickable cards in empty `<a>` tags.
13. **Responsive Considerations:** Display 1 crisp card + peeking edge (`overflow-x: auto; scroll-snap-type: x mandatory`) on `<768px` instead of cramming overlapping desktop mockups side-by-side.
14. **Implementation Complexity:** `medium` — Structured JSON data driving lightweight DOM sidebar miniatures (crisp vector/HTML rather than blurry heavy PNG screenshots!) + scroll-snap controls.
15. **Potential Implementation Approach:** Render 3–5 anonymized/approved customer navigation trees (`Teamspaces`, `Roadmaps`, `Agents`) inside compact frame cards overlaid with customer logo + 1-line outcome + link to full story.
16. **Related Design Elements:** `WDI-CMP-001` (partner-tinted quote duo — quote emotion vs structural workspace proof).
17. **Confidence Level:** `high` — Live desktop + mobile verification on REF-13.

## Originality & Adaptation Check

- **Transferable principle:** Turn logo-cloud social proof into inspectable mini-snapshots of how real customers actually structure your product.
- **Source-specific expression (do NOT copy):** REF-13's sidebar icons, customer names, or "spot illustrations" illustration frames.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-22 | created | Batch 2 extraction from REF-13 |
