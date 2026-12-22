# Batch Synthesis: Batch 1 — Priority Foundation (12 Sites)

- **Date:** 2026-12-21
- **Sites Included (`complete` — 7):** REF-01, REF-02 (`/in`), REF-05, REF-07, REF-08 (`.co.in`), REF-10 (`/in`), REF-12 (`v6.3.0`)
- **Sites Included (`partial` — 4):** REF-03 (`/plus` auth-walled), REF-04 (mobile on 2/4 URLs), REF-09 (inner pages MCP timeout), REF-11 (`WebGPU Device Lost` crash)
- **Sites Limited (`blocked` — 1):** REF-06 (Cloudflare `403` `cf-mitigated: challenge` on subresources — HTTP `200` CSS/fonts/DOM/JSON-LD preserved)
- **Cross-Industry Spread Check:** 8 distinct industries — SaaS/Dev Tools (REF-01, REF-03, REF-04), Fintech (REF-02), Retail/Marketplaces (REF-05, REF-06, REF-07, REF-08), Mobility (REF-09), Entertainment (REF-10), Experimental 3D (REF-11), Public Service (REF-12).

---

## 1. Level A Synthesis — Common Good Practices (Popularity ≠ Quality Gate)

| Candidate Practice | Sites | Functional Value? | Trend Only? | Counter-Cases Known? | Decision |
| :--- | :--- | :---: | :---: | :---: | :--- |
| Variable/optical font + scale tracking + tabular figs | REF-01, REF-05, REF-08, REF-02, REF-03, REF-09 | Yes | No | Yes | `promote CP-001` |
| Polarity-safe semantic color/accent/ink tokens | REF-05, REF-09, REF-02, REF-01 (+5 counter-fails) | Yes | No | Yes | `promote CP-002` |
| Shared-hairline grids + honest affordance | REF-01, REF-04, REF-02, REF-03 | Yes | No | Yes | `promote CP-003` |
| Progressive mobile simplification (don't shrink UI) | REF-01, REF-04, REF-02, REF-05, REF-10, REF-07 IN | Yes | No | Yes | `promote CP-004` |
| Accessible overlays + Escape restore + SR suffixes | REF-12, REF-09, REF-05, REF-10, REF-04, REF-06, REF-01 | Yes | No | Yes | `promote CP-005` |
| Upfront cost, constraint & trust transparency | REF-12, REF-08, REF-07 IN, REF-02 | Yes | No | Yes | `promote CP-006` |
| URL-backed navigation & context-preserving modals | REF-01, REF-03, REF-07 IN, REF-10, REF-12 | Yes | No | Yes | `promote CP-007` |
| Crisp motion + `prefers-reduced-motion` + Pause pills | REF-05, REF-02, REF-01, REF-08, REF-07 IN, REF-10, REF-12 | Yes | No | Yes | `promote CP-008` |
| Dark OLED canvas | REF-01, REF-04, REF-10, REF-11, REF-03 dark mode | Context | Yes | Yes | `watchlist` |
| Hairline bento grid everywhere | REF-01, REF-04, REF-03, REF-02 | Context | Partly | Yes | `watchlist` |
| 3D miniature object icons | REF-08, REF-09, REF-07 IN | Context | Partly | Yes | `watchlist` |
| `llms.txt` / AI-agent readiness | REF-02, REF-04, REF-12 | Yes (emerging) | No | Pending | `watchlist` |

---

## 2. Level B Synthesis — Individual Differentiators Preserved (12/12 Sites)

| Site | Differentiator(s) | ID(s) | Saved to `differentiators.md`? |
| :--- | :--- | :---: | :---: |
| REF-01 | Light-frame takeover; `44→72px` inverted arc; partner-tinted quotes; `Inter→editorial serif 128px` | `DF-001`–`DF-004` | `[x]` |
| REF-02 | Inline wt `300` two-tone headings; SVG text-mask `Sign in` + *Library* + `4242` CLI + `llms.txt` | `DF-005`–`DF-006` | `[x]` |
| REF-03 | Drafting-grid hatched blueprint; live system-state captions + toy bento | `DF-007`–`DF-008` | `[x]` |
| REF-04 | Sticky Agent Inspector + `/agents/` prompt playbook; mixed-aspect marquee + MCP terminal | `DF-009`–`DF-010` | `[x]` |
| REF-05 | Stepped Buy configurator + universal Pause-pill choreography | `DF-011` | `[x]` |
| REF-06 | Warm `#fffef2` paper + `0px` CTAs + literary lexicon *(CSS/DOM verified)* | `DF-012` | `[x]` |
| REF-07 | RAG `"Suggested Filters"` + portrait video story-card hero + translated reviews | `DF-013` | `[x]` |
| REF-08 | Destination-aware SRP topology + custom 3D miniature object icons | `DF-014` | `[x]` |
| REF-09 | Hyperlocal vehicle-first framing + asymmetric CTA corner + OS-honest disclosure | `DF-015` | `[x]` |
| REF-10 / REF-11 / REF-12 | Cinema curve & Top 10 numerals / Spotlight WebGPU & Whispers / Anti-hero 17-req utility | `DF-016` | `[x]` |

---

## 3. Deduplication, Merges & Library Promotions (`58` Raw Candidate Rows → `24` Curated Elements)

- **20 distinct `[OBS]` elements promoted directly:** `WDI-LAY-001/003/004`, `WDI-CMP-001/003/004`, `WDI-INT-001/002/003/004`, `WDI-TYP-001/002/004`, `WDI-VIS-001/002/004`, `WDI-UXP-001/002/003/004`.
- **4 `[DER]` library entries synthesised across sites (absorbing 6 candidate rows + cross-site `analysis.md` tokens):**
  - `WDI-LAY-002`: merged REF-01 (`hairline-joined-grid-conditional-arrow`) + REF-04 (`architectural-hairline-bento-grid`) + REF-02 (`architectural-hairline-rail-grid`) + REF-03 drafting-grid structure.
  - `WDI-CMP-002`: merged REF-07 (`ai-review-synthesis-aspect-chips`) + REF-08 (`quantified-ugc-topic-chips-ai-highlights`).
  - `WDI-VIS-003`: derived from REF-05 (`polarity-safe-domain-pill-tokens`) + REF-09, REF-01, and REF-02 `[data-theme]` / luminance token architectures in `analysis.md`.
  - `WDI-TYP-003`: derived from REF-01, REF-05, and REF-08 variable/optical-font tracking evidence in `analysis.md`.
- **32 secondary candidate rows intentionally kept local** in `references/websites/<slug>/extracted-elements.md` to prevent library bloat (still indexed in `knowledge/*.md` and ready for promotion if reinforced in Batch 2: e.g., REF-03 route-backed install tabs, REF-07 inverted-bolding autocomplete & split-pane mobile drawer, REF-09 dual-combobox hero & OS-honest modal, REF-10 curved divider / FAQ accordion / chromatic tier matrix, REF-04 MCP terminal & non-jumping pricing toggle, REF-01 binary encoding grid & keyboard theme toggle, REF-05 chapter icon strip / frosted flyout / media pill, REF-06 dual-link nav / reading strip / SR suffixes, REF-11 audio entry prompt / manual overlay / controls switcher / Whispers, REF-12 Best Bet search & feedback/print strip).

---

## 4. Contradictions & Context-Matrix Additions

Recorded **8** verified Batch 1 tensions in `knowledge/context-matrix.md` (density, polarity, motion budget, hero scale arc, pricing disclosure, radius geometry, navigation visibility, conversion posture).

---

## 5. Observed Anti-Patterns & Trade-Offs Added

Recorded **10 `[OBS]` failure classes** in `knowledge/anti-patterns.md`, anchored by the **Batch 1 cross-industry finding**: *6 of 12 flagship sites dropped to `Agentic Browsing: 0` (or `33`–`50`) due to unnamed controls and broken ARIA!*

---

## 6. Updates Completed

- [x] `knowledge/common-principles.md` (8 `[DER]`)
- [x] `knowledge/differentiators.md` (16 `[OBS]`, 12/12 sites)
- [x] `knowledge/design-patterns.md`, `interaction-patterns.md`, `ux-patterns.md`, `typography.md`, `visual-design.md`, `context-matrix.md`, `anti-patterns.md`, `index.md`
- [x] `library/` (24 elements across 6 folders) + `library/index.md`
- [x] `references/index.md` (7 `complete`, 4 `partial`, 1 `blocked`, 33 `pending`)
- [x] `progress/current-state.md`, `research-log.md`, `changelog.md`, `pending-work.md`

---

## 7. Next-Batch Recommendations & Blind Spots

- **Under-represented styles/sectors so far:** Long-form news/editorial publishing (`REF-21`), climate/purpose-led storytelling (`REF-18`), audio/music streaming (`REF-20`), playful gamified education (`REF-32`), creative agency portfolios (`REF-22`, `REF-33`), science/space storytelling (`REF-23`), and Indian fintech (`REF-15`, `REF-16`).
- **Batch 1 follow-ups (optional re-inspect later):** REF-06 (manual human browser if Cloudflare clears), REF-09 inner pages, REF-04 mobile `/agents/` & `/marketplace/templates/`, REF-03 `/plus` (auth-gated), REF-11 desktop driving on hardware GPU.
- **Recommended next wave:** **Batch 2 — Wave 1** (`REF-13`, `REF-14`, `REF-15`, `REF-16`) or **Wave 1B** mixing `REF-21`, `REF-18`, `REF-20`, `REF-22` for maximum aesthetic contrast!
