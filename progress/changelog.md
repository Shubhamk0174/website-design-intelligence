# Knowledge & System Changelog

Track every knowledge addition, principle revision, differentiator entry,
deduplication/merge, deprecation, and structural change to the skill.

---

## 2026-12-21 — v1.0.0 (Initial Skill Build)

- **Added:** Complete `website-design-intelligence` Antigravity skill:
  - Entrypoint `SKILL.md` + `README.md` + `.agents/skills.json`
  - 4 workflows: `research-workflow.md`, `two-level-analysis-and-synthesis.md`,
    `website-creation-workflow.md`, `quality-evaluation.md`
  - 10 knowledge files separating `[STD]` baseline framing from `[OBS]`/`[DER]`
    verified findings (`common-principles.md`, `differentiators.md`,
    `design-patterns.md`, `interaction-patterns.md`, `ux-patterns.md`,
    `typography.md`, `visual-design.md`, `context-matrix.md`,
    `anti-patterns.md`, `index.md`)
  - 6 library categories (`layouts`, `components`, `interactions`,
    `typography`, `visual-treatments`, `ux-patterns`) + `index.md`
  - 7 reusable templates (`website-analysis.md`, `element-extraction.md`,
    `batch-synthesis.md`, `subagent-research-brief.md`,
    `project-design-brief.md`, `project-selected-patterns.md`,
    `quality-audit.md`)
  - 4 progress files + `references/index.md` (45 queued sites) +
    `projects/index.md`
  - 3 Python 3 stdlib scripts (`validate_skill.py`, `scaffold.py`,
    `library_search.py`)
- **Principles Added / Revised:** 0 `[DER]` (initialised clean; zero fabricated
  data)
- **Duplicates Resolved:** N/A (0 elements)
- **Library Entries Added:** 0

## 2026-12-21 — Environment Tooling & Companion Skills

- **Installed (user-approved):** Chrome DevTools Antigravity plugin plus 6
  global `skills.sh` skills symlinked to Antigravity: `frontend-design`
  (`anthropics/skills`), `web-design-guidelines` (`vercel-labs/agent-skills`),
  `review-animations` & `animation-vocabulary` (`emilkowalski/skills`),
  `accessibility` (`addyosmani/web-quality-skills`), and `agent-browser`
  (`vercel-labs/agent-browser`, discovery stub only — CLI binary not installed).
- **Updated:** Added optional Companion Skills & Plugins table to `README.md`.
- **Skipped deliberately:** `ui-ux-pro-max` / `taste-skill` (risk of rigid
  default aesthetics conflicting with anti-homogenisation), `*.surge.sh`
  mirrors, and anti-bot skills.

## 2026-12-21 — v1.1.0 (Batch 1 Complete & Synthesised)

- **Researched (12 sites):** `REF-01`, `REF-02`, `REF-03`, `REF-04`, `REF-05`, `REF-06` (`blocked` CF `403`, CSS/DOM preserved), `REF-07`, `REF-08`, `REF-09`, `REF-10`, `REF-11`, `REF-12` (7 `complete`, 4 `partial`, 1 `blocked`).
- **Library Entries Added:** **24** (`WDI-LAY-001..004`, `WDI-CMP-001..004`, `WDI-INT-001..004`, `WDI-TYP-001..004`, `WDI-VIS-001..004`, `WDI-UXP-001..004` — 20 `observed`, 4 `derived`).
- **Duplicates Resolved / Merged:** 4 `[DER]` syntheses (`WDI-LAY-002`, `WDI-CMP-002`, `WDI-TYP-003`, `WDI-VIS-003`) absorbing 6 overlapping candidate rows plus cross-site `analysis.md` token evidence; 32 secondary candidate rows intentionally kept local in `references/` to prevent library bloat.
- **Principles Added:** `CP-001` through `CP-008` in `knowledge/common-principles.md` (+ 4-item Context-Bound Trend Watchlist).
- **Differentiators Added:** `DF-001` through `DF-016` in `knowledge/differentiators.md` (12/12 sites represented).
- **Knowledge Files Populated:** `design-patterns.md`, `interaction-patterns.md`, `ux-patterns.md`, `typography.md`, `visual-design.md`, `context-matrix.md` (8 contradictions), `anti-patterns.md` (10 `[OBS]` failure classes), `index.md`.
- **Synthesis Report:** Added `progress/syntheses/batch-1.md`.

## 2026-12-22 — v1.2.0 (Batch 2 Complete & Synthesised)

- **Researched (11 sites):** `REF-13`, `REF-14`, `REF-15`, `REF-16`, `REF-17`, `REF-18`, `REF-19`, `REF-20`, `REF-21` (`partial` `registration wall`), `REF-22` (`blocked` CF Turnstile `403`, `challenge ray ID redacted`), `REF-23` (9 `complete`, 1 `partial`, 1 `blocked`).
- **Library Entries Added:** **+26** (`WDI-LAY-005..008`, `WDI-CMP-005..010`, `WDI-INT-005..008`, `WDI-TYP-005..007`, `WDI-VIS-005..008`, `WDI-UXP-005..009` — 24 `observed`, 2 `derived`). Cumulative: **50** (`40 observed`, `10 derived`, `0 adaptation`).
- **Duplicates Resolved / Merged:** 5 raw rows merged into 2 new `derived` entries (`WDI-INT-005`, `WDI-UXP-008`); 9 raw rows enriched 8 existing Batch 1 IDs (`WDI-LAY-004`, `WDI-TYP-004`, `WDI-UXP-003`, `WDI-UXP-004` promoted `observed → derived`; `WDI-CMP-002`, `WDI-CMP-003`, `WDI-TYP-003`, `WDI-VIS-003` enriched); 15 secondary rows kept local in `references/`.
- **Principles Added / Revised:** Added `CP-009` through `CP-012` (`12` total `[DER]`); enriched `CP-008` from 7 → 12 independent `[OBS]` sites.
- **Differentiators Added:** `DF-017` through `DF-026` (`26` total `[OBS]`, covering 22/22 accessible sites + explicit `REF-22` `[N/A: blocked]` note).
- **Knowledge Files Updated:** `design-patterns.md`, `interaction-patterns.md`, `ux-patterns.md`, `typography.md`, `visual-design.md`, `context-matrix.md` (`12` tensions + 6 Batch 2 contradictions), `anti-patterns.md` (`16` `[OBS]` failure classes), `knowledge/index.md`.
- **Synthesis Report:** Added `progress/syntheses/batch-2.md`.


## 2026-12-22 — v1.3.0 (Batch 3 Complete & Synthesised)

- **Researched (11 sites):** `REF-24`, `REF-25` (`partial`), `REF-26` (`REF-26` parent cloud platform/managed database), `REF-27`, `REF-28`, `REF-29` (`REF-29` partner retailer white-label), `REF-30`, `REF-31`, `REF-32`, `REF-33`, `REF-34` (**10** `complete`, **1** `partial`, **0** `blocked`).
- **Library Entries Added:** **+25** (`WDI-LAY-009..013`, `WDI-CMP-011..015`, `WDI-INT-009..012`, `WDI-TYP-008..010`, `WDI-VIS-009..012`, `WDI-UXP-010..013` — **23** `observed`, **2** `derived`). Cumulative: **75** (`59 observed`, `16 derived`, `0 adaptation`; category counts `13 / 15 / 12 / 10 / 12 / 13`).
- **Duplicates Resolved / Merged:** `6` raw rows merged into `2` new `derived` entries (`WDI-LAY-012`, `WDI-TYP-010`); `18` raw rows enriched `8` existing Batch 1/2 IDs (`WDI-CMP-006`, `WDI-TYP-001`, `WDI-UXP-005`, `WDI-UXP-009` promoted `observed → derived`; `WDI-LAY-004`, `WDI-TYP-003`, `WDI-VIS-003`, `WDI-UXP-008` enriched); `18` secondary rows kept local in `references/`. Deduplicated multi-replaced blocks in `common-principles.md` (`223 → 190` lines) & `differentiators.md` (`1697 → 378` lines) and rebuilt `library/index.md` from frontmatter.
- **Principles Added:** `CP-013` through `CP-015` (`15` total `[DER]`).
- **Differentiators Added:** `DF-027` through `DF-037` (`37` total `[OBS]`, covering 32/32 accessible sites + explicit `REF-22` `[N/A: blocked]` note).
- **Knowledge Files Updated:** `design-patterns.md`, `interaction-patterns.md`, `ux-patterns.md`, `typography.md`, `visual-design.md`, `context-matrix.md` (`16` tensions + 6 Batch 3 contradictions), `anti-patterns.md` (`20` `[OBS]` failure classes), `knowledge/index.md`.
- **Synthesis Report:** Added `progress/syntheses/batch-3.md`.


## 2026-12-22 — v1.4.0 (Batch 4 Complete — All 45 / 45 Reference Sites Synthesised!)

- **Researched (11 sites):** `REF-35` (`partial`), `REF-36`, `REF-37`, `REF-38`, `REF-39` (`partial`), `REF-44`, `REF-45` (Dec 22, 2026 sunset farewell!), `REF-40`, `REF-41`, `REF-42`, `REF-43` (`partial`, Turnstile `403` inner) (**8** `complete`, **3** `partial`, **0** `blocked`).
- **Library Entries Added:** **+28** (`WDI-LAY-014..019`, `WDI-CMP-016..020`, `WDI-INT-013..016`, `WDI-TYP-011..013`, `WDI-VIS-013..017`, `WDI-UXP-014..018` — **22** `observed`, **6** `derived`). Cumulative: **103** (`77 observed`, `26 derived`, `0 adaptation`; category counts `19 / 20 / 16 / 13 / 17 / 18`).
- **Duplicates Resolved / Merged:** `14` raw rows merged into `6` new `derived` entries; `15` raw rows enriched `9` existing Batch 1–3 IDs (`WDI-CMP-011`, `WDI-CMP-012`, `WDI-INT-001`, `WDI-UXP-001` promoted `observed → derived`; `WDI-INT-005`, `WDI-TYP-003`, `WDI-TYP-004`, `WDI-UXP-005`, `WDI-UXP-008` enriched); `15` secondary rows kept local in `references/`. Rebuilt `library/index.md` directly from all **103** YAML frontmatters.
- **Principles Added:** `CP-016` through `CP-018` (`18` total `[DER]`).
- **Differentiators Added:** `DF-038` through `DF-048` (`48` total `[OBS]`, covering **43 / 43** accessible sites + explicit `REF-22` `[N/A: blocked]` note).
- **Knowledge Files Updated:** `design-patterns.md`, `interaction-patterns.md`, `ux-patterns.md`, `typography.md`, `visual-design.md`, `context-matrix.md` (`20` tensions + 7 Batch 4 contradictions), `anti-patterns.md` (`24` `[OBS]` failure classes), `knowledge/index.md`.
- **Synthesis Report:** Added `progress/syntheses/batch-4.md`.

## 2026-12-22 — v1.4.1 (Anonymization Pass)

- **Privacy cleanup:** Moved raw per-site capture archives and unredacted registries outside the distributable skill package.
- **Strict scrub:** Replaced website names, URLs, slugs, parent brands, proprietary fonts, product/sub-brand identifiers, and leaked strings across `knowledge/`, `library/`, `progress/`, `references/`, `README.md`, `templates/`, `workflows/`, and `scripts/scaffold.py` with anonymized `REF-01`–`REF-45` codes and generic technical descriptors.
- **Filename cleanup:** Renamed `WDI-LAY-011` to `WDI-LAY-011-scene-adjustable-split-configurator.md`.
