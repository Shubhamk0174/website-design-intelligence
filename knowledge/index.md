# Knowledge Base Index

**Status:** **All 4 Batches Complete (`v1.4.0`, 2026-12-22)** — **45 / 45** cross-industry sites
inspected (**34** `complete`, **9** `partial`, **2** `blocked`); **103** reusable library
elements (**77** `observed`, **26** `derived`, **0** `adaptation`); **18** `[DER]` common principles;
**48** `[OBS]` differentiators; **20** verified design tensions; **24** `[OBS]` failure classes.

## Epistemic Legend (Used Across All Knowledge Files)

| Tag | Meaning |
| :--- | :--- |
| `[OBS]` | Directly observed live in browser on named reference URL(s). |
| `[DER]` | Principle derived across ≥ 2 independent `[OBS]` findings from distinct contexts. |
| `[ADP]` | Original adaptation synthesised from existing knowledge for a novel problem. |
| `[INF]` | Hypothesis/inference awaiting verification (never promoted into `library/` as observed). |
| `[N/A]` | Blocked, auth-walled, untested, or inaccessible. |
| `[STD]` | Established technical, usability, or accessibility standard (e.g. WCAG 2.2 AA). |

## Topic Map & Selective Loading Guide

Do **not** read every file on every session. Load only the files matching your task:

| File | Purpose | Load When… | Verified Entries |
| :--- | :--- | :--- | :---: |
| [common-principles.md](./common-principles.md) | Level A: shared effective practices passing the Popularity ≠ Quality gate | Synthesising batches; starting any new website design direction | 18 `[DER]` |
| [differentiators.md](./differentiators.md) | Level B: singular, unconventional techniques worth preserving (first-class!) | Synthesising batches; pushing Phase 2 creative originality | 48 `[OBS]` |
| [design-patterns.md](./design-patterns.md) | Layout, grid, hero, section rhythm, and structural composition synthesis | Designing page architecture, hero sections, grids, or footers | Batches 1–4 live |
| [interaction-patterns.md](./interaction-patterns.md) | Motion choreography, hover/scroll/state feedback, transitions, loading | Designing interactive flows, animations, or motion budgets | Batches 1–4 live |
| [ux-patterns.md](./ux-patterns.md) | IA, navigation, search/filter, onboarding, forms, conversion, feedback | Planning journeys, navigation systems, catalogs, or conversion | Batches 1–4 live |
| [typography.md](./typography.md) | Font pairing, hierarchy, fluid scaling, measure, rhythm, editorial systems | Setting type scale, pairing fonts, or tuning reading comfort | Batches 1–4 live |
| [visual-design.md](./visual-design.md) | Color polarity, contrast, surfaces, borders, depth, imagery, iconography | Defining palette, surface language, or art direction | Batches 1–4 live |
| [context-matrix.md](./context-matrix.md) | Archetype/goal trade-offs & documented tensions between great sites | Phase 2 direction selection; resolving contradictory patterns | 20 tensions |
| [anti-patterns.md](./anti-patterns.md) | Homogenisation traps, generic AI clichés & verified failure modes | Phase 2 rejection log; Phase 3 build guardrails; Phase 4 QA | 24 `[OBS]` classes |

## Maintenance Rules

1. Update the `Verified Entries` column above whenever entries are added, merged, promoted, or deprecated.
2. When any topic file exceeds ~400 lines, split mature sub-topics into `knowledge/<topic>/<subtopic>.md` and link them from the topic overview file.
3. Link directly to `library/` IDs (`WDI-<CAT>-<NNN>`) and `references/websites/<slug>/analysis.md` rather than duplicating raw metadata.
4. Keep Level A (`common-principles.md`) and Level B (`differentiators.md`) rigorously separated—never fold a remarkable outlier into a bland average.
