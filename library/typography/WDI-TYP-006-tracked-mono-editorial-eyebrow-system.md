---
id: WDI-TYP-006
name: Tracked-Mono Editorial Eyebrow System
category: typography
epistemic_type: observed
confidence: high
complexity: low
context_tags:
  - monospace
  - eyebrow
  - metadata
  - editorial
  - public-service
sources:
  - REF-23
last_updated: 2026-12-22
---

# WDI-TYP-006 — Tracked-Mono Editorial Eyebrow System

> **Epistemic Type:** `observed` — Directly verified live across `www.REF-23`, `science.REF-23`, `/image-detail/...`, and `/missions/` (`DM Mono` `11.2px`, **`letter-spacing: 3.5px`**, uppercase!).

## Core Metadata

1. **Unique ID:** `WDI-TYP-006`
2. **Name:** Tracked-Mono Editorial Eyebrow System
3. **Category:** `typography`
4. **Description:** Pairs geometric sans display headings (`Inter`) and humanist reading prose (`Public Sans`) with a crisp monospace micro-label layer (`DM Mono`, `~0.7rem / 11.2px`, weight `500`, `line-height: 1`, `letter-spacing: 0.25–0.31em` / `3.5px`, `uppercase`) reserved strictly for format tags, dates, read times, statuses, and archival specs.
5. **Original Reference URL(s):** REF-23 _(plus `science.REF-23`, `/image-detail/...`; inspected 2026-12-22; analysis: `references/websites/REF-23`)_
6. **Screenshot / Visual Reference:** Not saved to disk — captured in subagent session artifacts.
7. **What Makes It Effective:** Visually separates *editorial voice* (prose/titles) from *instrument/archive telemetry* (`ACTIVE MISSION`, `4 MIN READ`, `TAKEN`, `422 IMAGES`), creating unmistakable scientific/editorial calm.
8. **Design Principles Behind It:** Structural contrast (proportional vs monospaced, tight display vs wide-tracked caps); restrained token scope.
9. **Intended Use Cases:** Multi-format publishing hubs, science/aerospace portals, documentation, changelogs, engineering portfolios, museum archives.
10. **Suitable Website Categories:** Public services/science, editorial/media, dev tools, creative portfolios, archives.
11. **Unsuitable Use Cases:** Long prose paragraphs (wide-tracked uppercase mono ruins reading speed!), dense financial tables needing tight width.
12. **Accessibility Considerations:** Keep eyebrows short (1–4 words) and high contrast (`≥ 4.5:1`); **never** set negative letter-spacing on small uppercase labels; verify consistent CSS font-family strings (`db-mono` vs `dm-mono` mismatch observed on REF-23!).
13. **Responsive Considerations:** Slightly tighten tracking (`2px–2.5px` on `<420px`) when pairing long status tags beside dates so metadata wraps cleanly without horizontal overflow.
14. **Implementation Complexity:** `low` — One compact `.woff2` mono subset (`DM Mono`, `IBM Plex Mono`, or `JetBrains Mono`) + single `.label-mono` utility token.
15. **Potential Implementation Approach:** `.meta-label { font-family: var(--font-mono); font-size: 0.7rem; font-weight: 500; line-height: 1.1; letter-spacing: 0.25em; text-transform: uppercase; }` applied cleanly to `<dt>`, eyebrow chips, and count badges.
16. **Related Design Elements:** `WDI-LAY-006` (darkroom spec ledger), `WDI-TYP-002` (living system-state micro-caption).
17. **Confidence Level:** `high` — Live `.woff2` and computed CSS verification across 6 REF-23 URLs.

## Originality & Adaptation Check

- **Transferable principle:** Reserve wide-tracked uppercase monospace strictly for 1–4 word status, date, count, and archival-ledger tokens beside proportional sans prose.
- **Source-specific expression (do NOT copy):** REF-23 mission copy or exact `db-mono` folder typo.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-22 | created | Batch 2 extraction from REF-23 |
