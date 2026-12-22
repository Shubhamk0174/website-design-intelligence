# Batch Synthesis Record: Batch 2 — Cross-Industry Depth

- **Date:** 2026-12-22
- **Batch Scope:** 11 sites across 3 waves (`Wave 1`: `REF-13`, `REF-14`, `REF-15`, `REF-16`; `Wave 2`: `REF-17`, `REF-18`, `REF-19`, `REF-20`; `Wave 3`: `REF-21`, `REF-22`, `REF-23`)
- **Final Site Statuses:** **9 `complete`**, **1 `partial`** (`REF-21` — article body past para 6 behind `registration wall`), **1 `blocked`** (`REF-22` — HTTP `403` Cloudflare Turnstile `challenge ray ID redacted`)
- **Cumulative Coverage (Batches 1 + 2):** **23 / 45** websites (`16 complete`, `5 partial`, `2 blocked`, `22 pending`)

---

## 1. Exact Raw Candidate Accounting (Python-Verified)

| Disposition | Raw Rows | Resulting Library IDs | Notes |
| :--- | ---: | ---: | :--- |
| Promoted as new `observed` | **24** | **24** | `WDI-LAY-005..008`, `WDI-CMP-005..010`, `WDI-INT-006..008`, `WDI-TYP-005..007`, `WDI-VIS-005..008`, `WDI-UXP-005..007`, `WDI-UXP-009` |
| Merged into new `derived` | **5** | **2** | `WDI-INT-005` (`REF-13`, `REF-16`, `REF-23` + Batch 1 `REF-05`/`REF-07`/`REF-20`) & `WDI-UXP-008` (`REF-23`, `REF-17` + `REF-19`/`REF-03`) |
| Enriched existing Batch 1 IDs | **9** | **0 new** | `WDI-LAY-004` (promoted `derived`: `REF-14`, `REF-16`, `REF-13`), `WDI-CMP-002` (`REF-19`, `REF-18` + `REF-17` note), `WDI-CMP-003` (`REF-19` cross-link), `WDI-TYP-003` (`REF-14`, `REF-20`), `WDI-TYP-004` (promoted `derived`: `REF-18`, `REF-20`), `WDI-VIS-003` (`REF-16`, `REF-20`, `REF-18`), `WDI-UXP-003` (promoted `derived`: `REF-15`), `WDI-UXP-004` (promoted `derived`: `REF-15`) |
| Kept local in `references/` | **15** | **0** | High-value site-specific notes retained without bloating `library/` (listed below) |
| **Total Batch 2 Raw Rows** | **53** | **+26 new** | `library/` total: **24 → 50** (**40** `observed`, **10** `derived`, **0** `adaptation`) |

### Local-Only Candidates Retained in `references/` (15 rows)
- `REF-13`: `matched-width-hero-pill-pair`, `returning-user-fast-path-shortcut`
- `REF-14`: `job-grouped-docs-changelog-entry`
- `REF-15`: `tabbed-fee-explorer-plus-n-provider-drawer`, `inline-mega-menu-regulatory-footer-line`, `code-to-nocode-dual-persona-bridge`
- `REF-17`: `effective-price-upi-dual-display`, `super-app-adaptive-vertical-pill-switcher`, `dynamic-price-action-cta-odometer`
- `REF-18`: `pill-prioritized-support-footer-group`
- `REF-20`: `annotated-plan-dropdown-mobile-drawer`, `app-as-homepage-container-shell`
- `REF-21`: `topic-package-inline-ribbon`
- `REF-23`: `bento-three-photo-gallery-card`, `hero-mission-status-triad`

*(All 15 remain documented in their respective `references/websites/<slug>/analysis.md` and `knowledge/differentiators.md` / topic files!)*

---

## 2. Level A — New Common Principles (`knowledge/common-principles.md`)

Passed the **Popularity ≠ Quality Gate** (functional value + ≥ 2 independent `[OBS]` sites + clear counter-cases):
- **`CP-009` Single-Source Cross-Stack Governance** (12+ live multi-stack drift examples incl. REF-15 4 CIN footers, REF-16 UK FCA leak on `/in/pricing/`, REF-20 `http://` Platinum links, REF-17 legacy `#2874f0` SRP).
- **`CP-010` Dual-Audience Human + AI/Agent Discoverability & Clean Accessibility Trees** (desktop `100` hiding mobile `0` on REF-23/REF-18; REF-14 `.md` twin, REF-15 `/docs/home` `100`, REF-12 `100`).
- **`CP-011` Radical Honesty, Anti-Self-Bias & Policy Transparency** (REF-16 `#2`, REF-18 pilling/2-star-first, REF-19 deadlines + commission disclosures, REF-20 prepaid CTA, REF-08 absent alarms, REF-12 disqualifiers).
- **`CP-012` Semantic Mode-Shifting Surfaces Inside One Brand Shell** (REF-18, REF-21 Games, REF-16, REF-20, REF-01 `/method`, REF-02 dev band).
- **Enriched `CP-008`:** Expanded from 7 → **12** independent `[OBS]` sites including REF-23's live-verified `prefers-reduced-motion: reduce` auto-pause.

---

## 3. Level B — Protected Differentiators (`knowledge/differentiators.md`)

Added **`DF-017` through `DF-026`** protecting all 10 accessible Batch 2 sites (`REF-13`, `REF-14`, `REF-15`, `REF-16`, `REF-17`, `REF-18`, `REF-19`, `REF-20`, `REF-21`, `REF-23`) plus an explicit `[N/A: blocked]` entry for `REF-22`.

---

## 4. Major Cross-Batch Insights

1. **Multi-stack fragmentation is the #1 real-world governance bug** across flagship tech, media, retail, and government sites—causing conflicting legal entities, insecure `http://` checkout links, spelling/locale leaks, broken contrast, and inconsistent font stacks.
2. **Desktop Lighthouse `100` frequently conceals Mobile `0` on Agentic Browsing** (REF-23 `/` `100` D → `0` M; REF-18 `50` D → `0` M; REF-16 `0` D → `100` M). Always audit **both** viewports and inspect `llms.txt`.
3. **Radical honesty beats urgency theater in high-trust sectors** (REF-16 `#2`, REF-18 `Shop Used` + pilling caveat, REF-20 `One-time payment`)—especially contrasted against REF-19's locked Genius anchors / `#d4111e` scarcity and REF-17's `1.57:1` `AD` badge beside a Dark Pattern Self-Audit PDF.
4. **Public-sector mastery has two valid poles:** REF-12 (`17` reqs, `0px`, `0s`, zero photos) vs REF-23 (`#17171b` darkroom, cinematic photography, `100/100/100/100` D!).

---

## 5. Verification & Next Steps

- Run `python website-design-intelligence/scripts/validate_skill.py` (`0` errors required).
- Next: **Batch 3 — Craft, Commerce & Brand Systems** (`REF-24`, `REF-25`, `REF-26`, `REF-27`, `REF-28`, `REF-29`, `REF-30`, `REF-31`, `REF-32`, `REF-33`, `REF-34`), or start a real website project using the 50-element library!
