---
name: website-design-intelligence
description: >-
  Researches live reference websites at two levels (shared effective practices
  and individual differentiators), extracts context-preserving reusable design
  elements into a persistent cross-session knowledge library, and creates or
  evaluates original, production-quality websites without homogenisation or
  cloning. Use when the user asks to research/analyse reference websites, build
  or expand the web design knowledge base, extract design patterns, plan a
  website's design direction, build or redesign a website using accumulated
  design intelligence, or audit a website's visual, UX, responsive,
  accessibility, and technical quality.
metadata:
  version: "1.4.1"
---

# Website Design Intelligence

A continuously evolving system for studying _why_ exceptional websites work,
preserving both shared foundations and singular differentiators, and turning
that understanding into original, production-grade websites.

This is **not** a cloning skill, **not** a template pack, and **not** a style
guide that converges every project on one aesthetic.

## Core Principles

1. **Two-level analysis:** Separate **Level A (common good practices)** from
   **Level B (individual website differentiators)**. Never let commonalities
   average away what makes a site remarkable.
2. **Evidence & epistemic honesty:** Label every claim (`[OBS]` observed live,
   `[DER]` derived across ≥ 2 observations, `[ADP]` original adaptation,
   `[INF]` inferred hypothesis, `[N/A]` inaccessible/untested, `[STD]`
   web/accessibility standard). Never fabricate observations or mark incomplete
   research as done.
3. **Context before patterns:** Popularity ≠ quality. Select design choices
   only after defining the project's purpose, audience, tone, content, and
   primary journeys—and explicitly log what you **reject** and why.
4. **Anti-homogenisation:** Treat the library as a menu of trade-offs, never a
   default look. Actively diverge from recent projects when context warrants.
5. **Originality & integrity:** Never clone a reference site or copy proprietary
   branding, copy, assets, illustrations, or source code.
6. **Quality over volume:** Extract only elements with genuine design value.
   Enrich existing entries instead of creating duplicates.

## Session-Start Protocol (Always First)

Before researching, synthesizing, or building, read **only** what you need
(progressive disclosure):

1. [progress/current-state.md](./progress/current-state.md) — exact resume point,
   active batch, blockers, next action.
2. [knowledge/index.md](./knowledge/index.md) — what knowledge exists and which
   topic files to load for this task.
3. [progress/pending-work.md](./progress/pending-work.md) — queued sites or
   unresolved items (for research sessions).
4. [projects/index.md](./projects/index.md) — recent project choices (for
   creation sessions, to prevent repeating the same aesthetic).

Do **not** load the entire `library/` or all `references/websites/` folders at
once. Use [scripts/library_search.py](./scripts/library_search.py) or
[library/index.md](./library/index.md) to pull only relevant entries.

## Route by Task

| User Goal                                                                         | Load This Workflow                                                                               | Key Supporting Files                                                                                                                                                                                                                                                                   |
| :-------------------------------------------------------------------------------- | :----------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Research a batch of URLs (recommended: 8–12; 2–4 parallel browser subagents/wave) | [workflows/research-workflow.md](./workflows/research-workflow.md)                               | [templates/subagent-research-brief.md](./templates/subagent-research-brief.md), [templates/website-analysis.md](./templates/website-analysis.md), [templates/element-extraction.md](./templates/element-extraction.md)                                                                 |
| Run Level A vs Level B synthesis, deduplicate, or promote principles              | [workflows/two-level-analysis-and-synthesis.md](./workflows/two-level-analysis-and-synthesis.md) | [templates/batch-synthesis.md](./templates/batch-synthesis.md), [knowledge/common-principles.md](./knowledge/common-principles.md), [knowledge/differentiators.md](./knowledge/differentiators.md)                                                                                     |
| Plan, design, and build an original website                                       | [workflows/website-creation-workflow.md](./workflows/website-creation-workflow.md)               | [knowledge/context-matrix.md](./knowledge/context-matrix.md), [knowledge/anti-patterns.md](./knowledge/anti-patterns.md), [templates/project-design-brief.md](./templates/project-design-brief.md), [templates/project-selected-patterns.md](./templates/project-selected-patterns.md) |
| Audit or QA a built website                                                       | [workflows/quality-evaluation.md](./workflows/quality-evaluation.md)                             | [templates/quality-audit.md](./templates/quality-audit.md), [knowledge/anti-patterns.md](./knowledge/anti-patterns.md)                                                                                                                                                                 |

## Helper Scripts (Python 3 stdlib)

Run from `website-design-intelligence/`:

- **Scaffold** a new reference, library element, or project from templates:
  `python scripts/scaffold.py reference <slug> --name "<Name>" --url "<URL>"`
  `python scripts/scaffold.py element <category> <slug> --name "<Name>" --epistemic observed`
  `python scripts/scaffold.py project <slug> --name "<Name>"`
- **Search** the library without loading every file:
  `python scripts/library_search.py --category layouts --query "editorial" --epistemic observed`
- **Validate** skill structure, links, IDs, metadata, and progress counts:
  `python scripts/validate_skill.py`

## Browser & Access Guardrails

- Inspect live sites with the `browser` subagent across multiple pages and
  desktop/mobile viewports whenever available. Never judge a site by its
  homepage alone.
- **Stop immediately** on CAPTCHAs, "verify you are human" gates, or anti-bot
  challenges—record `[N/A: anti-bot/CAPTCHA]` and never attempt to bypass them.
- If a site is auth-walled or blocked, inspect only public pages and document
  exact limitations.
- If browser tools are unavailable, **never** claim visual, motion, or
  responsive observations; mark output as text-only/low-confidence pending live
  inspection.

## Session-End Protocol (Always Last)

1. Save every completed `analysis.md`, `extracted-elements.md`, library entry,
   or project artifact to its canonical folder.
2. Update [library/index.md](./library/index.md),
   [references/index.md](./references/index.md), or
   [projects/index.md](./projects/index.md) plus touched `knowledge/*.md` files.
3. Update all four progress files:
   [current-state.md](./progress/current-state.md),
   [research-log.md](./progress/research-log.md),
   [changelog.md](./progress/changelog.md), and
   [pending-work.md](./progress/pending-work.md).
4. Record unresolved questions, access limitations, and exact next actions.
5. Run `python scripts/validate_skill.py` and fix any reported issues before
   finishing.
