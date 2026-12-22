---
id: WDI-CMP-011
name: Agent Prompt-Copy Hero CTA
category: components
epistemic_type: derived
confidence: high
complexity: low
context_tags:
  - ai-agent
  - hero
  - onboarding
  - skill-md
  - cta
sources:
  - REF-28
  - REF-26
  - REF-36
last_updated: 2026-12-22
---

# WDI-CMP-011 — Agent Prompt-Copy Hero CTA

> **Epistemic Type:** `observed` — Directly verified live on REF-28 India (`"Start with your agent"` w/ Claude/OpenAI/Cursor sprite → `SKILL.md`), corroborated on REF-26 `/docs` (`Agent prompt` tab → `agent-setup.md`).

## Core Metadata

1. **Unique ID:** `WDI-CMP-011`
2. **Name:** Agent Prompt-Copy Hero CTA
3. **Category:** `components`
4. **Description:** Pairs a platform's traditional human signup CTA (`Start for free`) with a secondary translucent outline pill featuring an inline 3-agent mark sprite (e.g., Claude, OpenAI, Cursor) that copies a canonical setup prompt referencing `/SKILL.md` or `/agent-setup.md` directly to the clipboard.
5. **Original Reference URL(s):**
   - REF-28 _(inspected 2026-12-22; D+M iOS 17.4 UA; analysis: `references/websites/REF-28`)_
   - REF-26 _(corroborating `Agent prompt` hero switcher)_
6. **Screenshot / Visual Reference:** Not saved to disk — captured in subagent session artifacts.
7. **What Makes It Effective:** Recognizes that late-2026 builders often bootstrap platforms inside coding agents rather than clicking 7 setup wizards—giving agents one authoritative URL instead of broken hallucinated boilerplate.
8. **Design Principles Behind It:** Dual-track onboarding (human UI + agent prompt); zero-friction clipboard activation; canonical truth pointer (`/SKILL.md`).
9. **Intended Use Cases:** Developer clouds, commerce APIs, databases, SaaS integrations, SDKs, MCP platforms.
10. **Suitable Website Categories:** Dev tools, commerce platforms, B2B SaaS, API-first fintech.
11. **Unsuitable Use Cases:** Pure consumer entertainment/retail with no developer/agent setup step.
12. **Accessibility Considerations:** Mark inline logo sprite `aria-hidden="true"`, keep button label explicit (`"Copy setup prompt for your AI agent"`), announce clipboard confirmation via `aria-live="polite"`, and display clear fallback copy dialog if clipboard API fails. **Security hygiene:** ensure linked `SKILL.md` contains zero unauthenticated mutating POST instructions (flagged on REF-26 `branching.md`!).
13. **Responsive Considerations:** Stack full-width directly below the primary `Start for free` pill on `<480px` (`height: 48–56px`).
14. **Implementation Complexity:** `low` — Button + clipboard copy + lightweight inline SVG icon stack + static `/SKILL.md` guide.
15. **Potential Implementation Approach:** Button copies a crisp 1–2 line prompt (`"Fetch https://example.com/SKILL.md and follow the setup guide."`) and flips icon to checkmark for `2s`.
16. **Related Design Elements:** `WDI-UXP-005` (dual-track human & agent Markdown twin), `WDI-UXP-010` (`Ask AI about us` evaluator prompts), `WDI-UXP-003` (zero-login CLI hero).
17. **Confidence Level:** `high` — Live verified on REF-28 + corroborated on REF-26.

## Originality & Adaptation Check

- **Transferable principle:** Pair primary human signup CTAs on developer/platform sites with a one-click prompt-copy pill linking agents to a verified `/SKILL.md`.
- **Source-specific expression (do NOT copy):** REF-28's exact SVG sprite or proprietary `/SKILL.md` contents.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-22 | created | Batch 3 extraction from REF-28 (corroborated by REF-26) |

---

## Batch 4 Enrichment (2026-12-22)

Enriched with REF-36 (Batch 4): `/docs/` hero pairs `Agent prompt` (`/prompts/agent-setup.md`) and `CLI` (`brew install <cli-client>`) tabs with `aria-live="polite"` `Copy prompt` ↔ `Copy command` label transitions — promoted `observed → derived` across independent dev-infra brands.
