---
id: WDI-CMP-012
name: Tactile Bottom-Lip Button Pair
category: components
epistemic_type: derived
confidence: high
complexity: low
context_tags:
  - button
  - tactile
  - playful
  - gamified
  - press-feedback
sources:
  - REF-32
  - REF-44
  - REF-43
last_updated: 2026-12-22
---

# WDI-CMP-012 — Tactile Bottom-Lip Button Pair

> **Epistemic Type:** `observed` — Directly verified live across REF-32 (`/`, `/courses`, `/register`, `/super`).

## Core Metadata

1. **Unique ID:** `WDI-CMP-012`
2. **Name:** Tactile Bottom-Lip Button Pair
3. **Category:** `components`
4. **Description:** Gives primary filled (`0 0 4px`) and secondary outlined (`2px 2px 4px`) rounded buttons (`12–16px` radius, `44–50px` tall) unmistakable toy-like pressable physicality using a crisp `4px` darker bottom bevel lip that collapses cleanly on `:active`—without soft muddy drop shadows.
5. **Original Reference URL(s):** REF-32 _(plus `/courses`, `/register`, `/super`; inspected 2026-12-22; D+M Pixel 8 UA; analysis: `references/websites/REF-32`)_
6. **Screenshot / Visual Reference:** Not saved to disk — captured in subagent session artifacts.
7. **What Makes It Effective:** Stands out instantaneously against flat pills and fuzzy SaaS glow buttons, inviting playful tapping and extending cohesively to catalog card tiles (`2px 2px 4px`).
8. **Design Principles Behind It:** Skeuomorphic press affordance with flat-vector crispness; physical state delta on press.
9. **Intended Use Cases:** Gamified learning, kids/family products, casual consumer apps, playful fintech/creator tools, onboarding quizzes.
10. **Suitable Website Categories:** Education/edtech, entertainment, consumer mobile-first web apps.
11. **Unsuitable Use Cases:** Luxury minimalist fashion, somber enterprise banking, civic utilities (`REF-12` `0px` press bar is the formal institutional sibling!).
12. **Accessibility Considerations:** **Critical fix over REF-32:** **NEVER** put `#FFFFFF` on bright `#58CC02` (`~2.09:1` fail!) — use **dark ink `#131F24` on `#93D333` (`~9.28:1` AAA!)** as REF-32 itself fixed on `/courses`, keep `:focus-visible` outlines crisp (never `outline: none`!), and disable translate press flicker under `prefers-reduced-motion` if jarring.
13. **Responsive Considerations:** Preserve `height: 48–50px` full-width touch buttons on `<640px` stacked with `12px` gap.
14. **Implementation Complexity:** `low` — CSS custom properties `--btn-bg`, `--btn-lip`, `border-radius: 12px`, `border-bottom: 4px solid var(--btn-lip)` shifting to `0` + `transform: translateY(4px)` on `:active`.
15. **Potential Implementation Approach:** Pair filled primary + neutral outlined secondary button sharing exact `height` and `--lip-width: 4px`; enforce automated contrast check on `color` vs `--btn-bg` (`≥ 4.5:1`).
16. **Related Design Elements:** `WDI-VIS-001` (REF-12 `0px` hard-shadow press bar — formal counterpart!), `WDI-VIS-003` (polarity-safe ink flipping).
17. **Confidence Level:** `high` — Live CSS verified across 4 REF-32 routes (`--__internal__lip-width: 4px`).

## Originality & Adaptation Check

- **Transferable principle:** Use a flat `4px` darker bottom border lip collapsing on `:active` for unmistakable playful press affordance—with AA/AAA dark-on-bright ink contrast.
- **Source-specific expression (do NOT copy):** REF-32's Owl green `#58CC02`, `Feather` display font, or Duo mascot.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-22 | created | Batch 3 extraction from REF-32 |

---

## Batch 4 Enrichment (2026-12-22)

Enriched with REF-44 & REF-43 (Batch 4): REF-44 applies tactile hard offset bottom shadows (`0 3.25px 0 #231e15`, `0.3s cubic-bezier(0.5,2.5,0.7,0.7)`) on `#ffe01b` pills; REF-43 applies subtle hairline inset micro-bevel pills (`80ms`) on warm stone `#f7f6f5` — promoted `observed → derived`.
