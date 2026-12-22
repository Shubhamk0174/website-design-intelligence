---
id: WDI-LAY-009
name: Persona-Lens Hero Marquee
category: layouts
epistemic_type: observed
confidence: high
complexity: medium
context_tags:
  - hero
  - persona
  - marquee
  - saas
  - social-proof
sources:
  - REF-25
last_updated: 2026-12-22
---

# WDI-LAY-009 — Persona-Lens Hero Marquee

> **Epistemic Type:** `observed` — Directly verified live on REF-25 (`1440×900` & `390×844` iOS 18.5 UA; `/` desktop scored `100/100/100/100`).

## Core Metadata

1. **Unique ID:** `WDI-LAY-009`
2. **Name:** Persona-Lens Hero Marquee
3. **Category:** `layouts`
4. **Description:** Pairs a compact SaaS hero headline and dual CTAs with an inline persona selector (`"What [marketing teams ⌄] love about REF-25"`) driving a full-bleed horizontal card strip of tiny annotated product UI vignettes mixed with hard ROI outcome cards (`$4M+`, `$200M`).
5. **Original Reference URL(s):** REF-25 _(inspected 2026-12-22; D+M; analysis: `references/websites/REF-25`)_
6. **Screenshot / Visual Reference:** Not saved to disk — captured in subagent session artifacts.
7. **What Makes It Effective:** Lets multi-persona platforms tailor hero proof above the fold without cloning separate landing pages or burying real metrics beneath generic stock mockups.
8. **Design Principles Behind It:** Audience self-selection; paired qualitative UI vignette + quantitative outcome proof.
9. **Intended Use Cases:** Multi-role SaaS, web/design platforms, B2B suites serving marketers, designers, agencies, and engineers simultaneously.
10. **Suitable Website Categories:** Product/SaaS, dev tools, enterprise platforms.
11. **Unsuitable Use Cases:** Single-persona tools where a dropdown adds needless choice friction.
12. **Accessibility Considerations:** **Add a visible Pause/Play toggle (`WDI-INT-005`)** — REF-25 omitted one on its auto-scrolling marquee! Give persona `<button aria-expanded>` and modal links unique descriptive labels (avoid `"Open Dialog"` ×7).
13. **Responsive Considerations:** Center persona dropdown above a touch-scrollable horizontal card strip with peeking right edge on `<768px`.
14. **Implementation Complexity:** `medium` — Role-keyed JSON data driving horizontal CSS track + accessible dropdown switcher.
15. **Potential Implementation Approach:** Top split grid (`h1 + CTAs` left, inline persona `<select>`/`<button>` right); below, horizontal card track swapping UI/metric cards on selection and pausing cleanly on hover/focus/reduced-motion.
16. **Related Design Elements:** `WDI-CMP-010` (workspace-sidebar carousel), `WDI-INT-005` (pauseable live-media controller).
17. **Confidence Level:** `high` — Verified live desktop + iOS 18.5 mobile.

## Originality & Adaptation Check

- **Transferable principle:** Pair an inline persona switcher with a proof strip combining micro-UI vignettes and concrete ROI cards.
- **Source-specific expression (do NOT copy):** REF-25's `#146ef5` blue, customer stats, or UI vignette copy.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-22 | created | Batch 3 extraction from REF-25 |
