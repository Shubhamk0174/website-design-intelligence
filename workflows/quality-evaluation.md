# Quality Evaluation & QA Workflow

Use this workflow to audit either a website built with this skill (Phase 4) or
an existing website requested by the user.

Save project audits to `projects/<slug>/qa-audit.md` using
[../templates/quality-audit.md](../templates/quality-audit.md).

---

## 1. The 9-Dimension Evaluation Framework

Score every dimension **1–10** with **concrete observed evidence** (never vague
praise or arbitrary numbers).

| Dimension | What It Evaluates |
| :--- | :--- |
| **Visual hierarchy** | Focal clarity, reading path, heading/body contrast, CTA prominence, scannability |
| **Aesthetics** | Composition, proportion, color harmony, whitespace/density balance, polish |
| **Usability** | Navigation clarity, task completion ease, predictability, feedback, copy clarity |
| **Distinctiveness** | Original identity, contextual fit, freedom from generic/template clichés |
| **Consistency** | Coherent tokens, spacing rhythm, component rules, cross-page continuity |
| **Responsiveness** | Fluid adaptation across mobile/tablet/desktop, touch targets, overflow, reflow |
| **Accessibility** | Semantic HTML, keyboard/focus, contrast, labels, ARIA, reduced motion, zoom |
| **Performance** | Load speed cues, CLS/layout stability, image sizing, JS/animation smoothness |
| **Maintainability** | Code clarity, token centralization, modularity, dead-code hygiene, scalability |

### Score Anchors (Use Honestly)

- **1–3 (Broken / Failing):** Severe defects blocking comprehension, access, or
  core tasks; major layout breaks or generic/unpolished execution.
- **4–5 (Below Standard):** Noticeable structural, visual, UX, or technical
  weaknesses requiring substantial rework.
- **6–7 (Functional / Good):** Solid, usable, clean craft with minor polish
  gaps, small inconsistencies, or safe-but-unremarkable identity.
- **8–9 (Strong / High Craft):** Intentional, cohesive, well-engineered,
  genuinely distinctive for its context; only subtle refinements left.
- **10 (Exceptional Reference-Grade):** Rare benchmark execution with zero
  meaningful flaws found across viewports, states, and technical checks.

---

## 2. Critical Blocker Veto Rule (NO Averaging Away Defects)

**Never compute an average score to hide a serious weakness.**

A website **cannot pass QA**—even if 8 dimensions score 9/10—if **any** critical
blocker remains open:

- Broken primary navigation, dead critical link, or non-functional core flow/form.
- Console runtime error or uncaught promise rejection impacting UI/functionality.
- Severe accessibility failure (missing keyboard access to core controls,
  unusable contrast < 3:1 on key text, trapped focus, unlabeled critical form
  inputs, no reduced-motion consideration on heavy/vestibular motion).
- Horizontal overflow, clipped/overlapping content, or unreadable text on mobile
  (390px) or desktop (1440px).
- Missing/broken critical images or assets (`404`, crushed aspect ratios, CLS jumps).
- Obvious cloning of a reference site's proprietary identity, copy, or assets.
- Generic drift that contradicts the project's documented `design-direction.md`.

Also note **minimum bar** for shipping a completed project:
- Zero open critical blockers.
- Accessibility, Usability, Responsiveness, and Maintainability each ≥ 7/10 (or
  explicitly documented trade-off accepted by the user).
- Distinctiveness evaluated honestly against `projects/index.md` and
  `design-direction.md`.

---

## 3. Multi-Viewport & Functional Inspection Matrix

Inspect with the `browser` subagent (and code/build checks where local source
exists):

| Viewport / Check | Minimum Width × Height | Verify |
| :--- | :--- | :--- |
| Small mobile | 360×780 or 390×844 | Nav drawer/menu, stacking order, sticky bars, tap targets (≥ ~44px recommended / WCAG 2.2 2.5.8 min 24px), text ≥ 16px inputs, zero horizontal scroll |
| Tablet / split | 768×1024 | Grid transitions (avoid awkward 1-word columns or huge gaps), header wrap/collapse |
| Desktop | 1440×900 | Measure/line length (~45–75ch prose), hero framing above fold, alignment, max-width balance |
| Wide (if relevant) | 1920×1080 | Background/container anchoring, no absurdly stretched text lines |
| Interactions | All viewports | Hover/active/focus-visible, tabs, accordions, modals (Escape close + focus return), filters, forms (valid + invalid + empty states) |
| Direction fidelity | Side-by-side vs `design-direction.md` | Typography, palette, rhythm, imagery, motion, rejected-pattern discipline |
| Technical checks | DevTools / build / tests | Console errors/warnings, broken links, missing assets, alt text, semantic landmarks, single `h1`, reduced-motion check, build/typecheck/lint |

If inspecting a remote site where source code is inaccessible, mark
`Maintainability` as `[N/A: source unavailable]` rather than inventing a score!

---

## 4. Iterative Fix → Re-Inspect Loop

1. Record **every** finding with: Severity (`Critical` / `High` / `Medium` /
   `Low`), Viewport/Page, Concrete Observation, Root Cause, Recommended Fix.
2. Fix all `Critical` and `High` defects first (plus quick `Medium` wins).
3. **Re-open in the browser and re-verify** fixed areas plus surrounding layout
   (watch for regressions caused by CSS/spacing changes!).
4. Log each pass under `Iteration Log` in `qa-audit.md` — show before/after
   evidence and revised scores, never overwrite history silently.
5. Exit QA only when all veto gates pass and remaining `Low` items (if any) are
   explicitly listed for user visibility.
