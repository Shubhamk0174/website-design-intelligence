---
id: WDI-UXP-004
name: Task-Indexed Copy-Prompt Playbook
category: ux-patterns
epistemic_type: derived
confidence: high
complexity: medium
context_tags:
  - ai-agent
  - onboarding
  - prompts
  - recipes
  - sticky
  - dev-tools
sources:
  - REF-04
  - REF-15
last_updated: 2026-12-22
---

# WDI-UXP-004 — Task-Indexed Copy-Prompt Playbook

> **Epistemic Type:** `observed` — Directly verified live on REF-04 Agents (`1440×900`; desktop only, mobile untested `[N/A]`).

---

## Core Metadata

1. **Unique ID:** `WDI-UXP-004`
2. **Name:** Task-Indexed Copy-Prompt Playbook
3. **Category:** `ux-patterns`
4. **Description:** A public product-education route turning vague AI/automation promises into immediately usable utility: a 5×2 hairline jump-nav grid of jobs-to-be-done linking down to chapters combining a sticky left icon rail, a sticky colored chapter card, and a scrollable stack of real, one-click copyable prompt/command recipes (`aria-label` + `aria-live="polite"`).
5. **Original Reference URL(s):**
   - REF-04 _(2026-12-21; D; `references/websites/REF-04`)_
6. **Screenshot / Visual Reference:** Not saved to disk — inspected via live desktop scroll & a11y snapshot.
7. **What Makes It Effective:** Solves "blank prompt box paralysis" for new users *and* proves real product depth to skeptical evaluators—blending marketing persuasion and actionable onboarding seamlessly on one page.
8. **Design Principles Behind It:** Jobs-to-be-done indexing; concrete example over vague slogan; zero-friction clipboard activation; scannable chapter rhythm.
9. **Intended Use Cases:** AI coding/design agents, MCP/CLI workflows, automation builders, SQL/analytics copilots, prompt-driven creative apps, API recipe cookbooks.
10. **Suitable Website Categories:** AI platforms, developer tools, productivity SaaS, automation suites.
11. **Unsuitable Use Cases:** Products whose primary workflow is not prompt/command/recipe-driven; **fix REF-04's flaws:** give every sticky icon-rail link a text `aria-label` (REF-04 left 10 unnamed!), prevent frosted cards from overlapping clickable video play buttons mid-scroll, and make OS download links detect the user's platform!
12. **Accessibility Considerations:** Follow REF-04's best move here: give every copy button a unique descriptive `aria-label="Copy prompt: <short summary>"` plus an `aria-live="polite"` confirmation (`"Copied to clipboard"`). Add explicit labels/tooltips to the sticky icon rail, avoid nested mid-page `<header>`/`banner` landmarks.
13. **Responsive Considerations:** On `<1024px`, convert the vertical sticky icon rail into a horizontal sticky chip strip (`overflow-x: auto`) and stack chapter header card cleanly above its prompt recipes (`1fr`).
14. **Implementation Complexity:** `medium` — Jump-anchor matrix, `IntersectionObserver` rail highlight, clipboard helper + live-region toast, sticky chapter card grid.
15. **Potential Implementation Approach:** Top `5×2` hairline anchor grid (`WDI-LAY-002`) → per-chapter `grid-template-columns: 48px minmax(260px, 340px) 1fr` with `position: sticky` on icon rail + chapter card and clean bordered recipe cards on right. Keep clear `z-index` separation so scrolling cards never mask interactive media controls.
16. **Related Design Elements:** `WDI-INT-001` (sticky inspector), `WDI-UXP-003` (zero-login CLI sandbox), `WDI-LAY-002` (hairline jump matrix).
17. **Confidence Level:** `high` — Direct live desktop verification of anchor grid, sticky rail, copy ARIA wiring, and copy behavior; mobile untested (`[N/A]`).

## Originality & Adaptation Check

- **Transferable principle (safe to adapt):** Index your AI/CLI product by concrete user jobs above chapters pairing a sticky chapter card with one-click copyable real recipes (prompts, commands, queries) using descriptive `aria-label` + `aria-live` copy confirmation.
- **Source-specific expression (do NOT copy):** REF-04's exact violet chapter card styling, creator video thumbnails, or verbatim REF-04 prompts.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-21 | created | Initial Batch 1 extraction from REF-04 |
| 2026-12-22 | merged | Promoted to `derived` (`Batch 2`): enriched with REF-15 `/docs/home` localized visual `Copy prompt` cards (`UPI`/`GST` developer recipes + AI search) |
