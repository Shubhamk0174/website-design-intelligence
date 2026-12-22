---
id: WDI-LAY-003
name: Service-Start Preflight Layout
category: layouts
epistemic_type: observed
confidence: high
complexity: low
context_tags:
  - public-service
  - onboarding
  - forms
  - plain-language
  - accessibility
  - trust
sources:
  - REF-12
last_updated: 2026-12-21
---

# WDI-LAY-003 — Service-Start Preflight Layout

> **Epistemic Type:** `observed` — Directly verified live on REF-12 (`1440×900` & `390×844`; Lighthouse `100/100/100/100` on desktop).

---

## Core Metadata

1. **Unique ID:** `WDI-LAY-003`
2. **Name:** Service-Start Preflight Layout
3. **Category:** `layouts`
4. **Description:** A task-entry template for multi-step applications or transactions that places exact fees, eligibility checklists, disqualifying exceptions (with left-border inset callouts), offline alternatives, and a `Related content` rail *ahead* of a tactile `Start now` button.
5. **Original Reference URL(s):**
   - REF-12 _(2026-12-21; D; `references/websites/REF-12`)_
   - REF-12 _(2026-12-21; D+M; `references/websites/REF-12`)_
6. **Screenshot / Visual Reference:** Not saved to disk — inspected via live browser screenshots & DOM snapshots.
7. **What Makes It Effective:** Eliminates wasted 10-minute form attempts by surfacing disqualifiers, exact costs (`£102` online vs `£115.50` paper; `£14`), and required documents *before* the user enters an authenticated workflow.
8. **Design Principles Behind It:** Respect for user time; progressive error prevention; plain-language cognitive clarity; honest fallback routing (offline/post/phone/alternate jurisdiction).
9. **Intended Use Cases:** Government/civic services, insurance/loan applications, KYC onboarding, healthcare intake, enterprise procurement, paid certification exams.
10. **Suitable Website Categories:** Public services, fintech onboarding, healthcare, legal/compliance workflows, B2B self-serve setup.
11. **Unsuitable Use Cases:** Low-stakes impulse consumer checkouts or entertainment sign-ups where preflight prose creates unnecessary friction; avoid overloading top content until `Start now` drops far below the mobile fold (observed caveat on Driving Licence page!).
12. **Accessibility Considerations:** Single `<h1>` (fix REF-12's dual-`<h1>` slip on multi-part guides!), `19px` readable prose capped at `60–65ch`, high-contrast `Start now` button with physical `0 2px 0` base, printable companion link (`/print`), and inline feedback strip.
13. **Responsive Considerations:** Asymmetric `2/3` prose + `1/3` right rail stacks cleanly to 1 column on mobile (`390×844`) keeping `19px` body size intact; consider a compact mobile summary chip (`£14 · ~5 min`) near the title so users see action context above the fold.
14. **Implementation Complexity:** `low` — Static semantic HTML + 2-column CSS Grid + styled `border-left` inset callouts.
15. **Potential Implementation Approach:** Breadcrumbs → `<h1>` → concise cost/time summary → `"Before you start"` bullet checklist → inset exception callouts → tactile `Start now` anchor (`<a role="button">` or `<button>`) → `"Other ways to apply"` section + `<aside>` `Related content` rail separated by a colored top border.
16. **Related Design Elements:** `WDI-UXP-002` (equal-weight cookie banner), `WDI-VIS-001` (yellow focus fill).
17. **Confidence Level:** `high` — Verified live across 2 distinct REF-12 transaction templates on desktop and mobile.

## Originality & Adaptation Check

- **Transferable principle (safe to adapt):** Put exact fees, prerequisites, and disqualifying edge cases in scannable bullets ahead of high-commitment multi-step flows—while pairing clear offline alternatives.
- **Source-specific expression (do NOT copy):** REF-12's exact Crown header, civic grotesque font, or UK-specific wording.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-21 | created | Initial Batch 1 extraction from REF-12 |
