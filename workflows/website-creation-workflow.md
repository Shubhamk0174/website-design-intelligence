# Website Creation Workflow

Use this 4-phase workflow whenever planning, designing, redesigning, or
building a website with this skill. Never jump straight to code before Phase 1
and Phase 2 are grounded.

Scaffold the project folder first:
```powershell
python scripts/scaffold.py project <slug> --name "<Project Name>"
```

This creates `projects/<slug>/` with `brief.md`, `design-direction.md`,
`selected-patterns.md`, `implementation-notes.md`, and `qa-audit.md`.

---

## Phase 1: Understand the Project (Missing-Info Gate)

Complete `projects/<slug>/brief.md` using
[../templates/project-design-brief.md](../templates/project-design-brief.md).

Establish clearly:

1. **Purpose & business/product context:** What exists, why now, what success
   means.
2. **Target audience:** Who visits, domain fluency, device/network context,
   trust barriers, emotional state.
3. **Primary user journeys:** Concrete start → goal paths (not vague "explore
   the site").
4. **Required pages, features & content:** What real copy, media, data, forms,
   or interactive flows must exist.
5. **Brand identity & voice:** Existing guidelines or constraints; desired feel
   expressed in concrete contrast pairs (e.g. "calm & archival, not sterile &
   corporate").
6. **Technical & accessibility constraints:** Stack, hosting, SEO, i18n,
   performance budgets, browser support, WCAG target (baseline AA minimum).

**Missing-info gate:** If critical facts (purpose, audience, core conversion
action, real brand/content, or tech stack) are unknown and cannot be safely
inferred from the workspace, **ask concise clarifying questions before locking
design direction**. Label any temporary assumption explicitly in `brief.md`.

---

## Phase 2: Develop a Coherent, Original Design Direction

### 2.1 Check History & Anti-Homogenisation First
1. Read [../projects/index.md](../projects/index.md) to see what layouts,
   palettes, typography pairings, and hero structures the last 3–5 projects used.
   Do **not** lazily repeat them unless the same brand family explicitly requires
   continuity.
2. Read [../knowledge/context-matrix.md](../knowledge/context-matrix.md) and
   [../knowledge/anti-patterns.md](../knowledge/anti-patterns.md).
3. Search selectively (do not dump everything into context):
   ```powershell
   python scripts/library_search.py --query "<relevant concept>"
   ```
   Also inspect relevant entries in
   [../knowledge/common-principles.md](../knowledge/common-principles.md) and
   [../knowledge/differentiators.md](../knowledge/differentiators.md).

### 2.2 Explore 2–3 Distinct Directions (Not One Default)
In `projects/<slug>/design-direction.md`, sketch **2–3 genuinely distinct**
directions before committing (different visual languages, spatial rhythms, and
density—not "blue theme vs green theme"):
- Each direction states: mood/positioning, typography character, color logic &
  surface philosophy, layout/grid rhythm, hero concept, imagery direction,
  motion posture, and what trade-off it makes.
- Choose the direction that **best serves this project's context**, and explain
  why the others lost. (If collaborating interactively on an ambiguous brand,
  present the options concisely to the user before coding.)

### 2.3 Pattern Selection **and** Rejection Log
Populate `projects/<slug>/selected-patterns.md` using
[../templates/project-selected-patterns.md](../templates/project-selected-patterns.md):
- **Selected patterns:** ID/principle + **why it fits this specific project** +
  **how it will be originally adapted** (never copied visually).
- **Rejected patterns:** Strong/popular library patterns deliberately **NOT**
  used + why they hurt or distract here.
- **Original adaptations:** Any newly invented idea (`[ADP]`) worth feeding back
  into `library/` after shipping.

### 2.4 Lock Design Tokens & Structural Spec
Define concrete tokens before implementation:
- Color roles (semantic names, light/dark decision, verified contrast pairs)
- Typeface roles, scale, line heights, measure (`ch`), weights
- Spacing scale, container widths, grid columns, breakpoints
- Border/radius/elevation philosophy (e.g. sharp editorial rules vs tactile
  depth vs rounded utility—chosen for meaning, never habit)
- Motion budget (reduced-motion posture, easing/duration character, *which*
  interactions earn motion and which stay static)

> **Cold-start rule:** While `library/` is still small (e.g. before Batch 1 is
> researched), rely honestly on Phase 1 context, foundational web standards
> (`[STD]`), and explicit original design reasoning. Never pretend a choice came
> from unresearched reference sites.

---

## Phase 3: Design & Engineering Implementation

Translate `design-direction.md` into clean, maintainable, production-quality
code.

### Craft & Originality Checkpoints
- Build around **real structure and real content**, not lorem ipsum filler.
- Reject generic AI-slop defaults unless concretely justified by the brief:
  no gratuitous purple/indigo gradients, glow blobs, random glassmorphism,
  cookie-cutter 3-card icon grids, oversized rounded boxes everywhere, nested
  card-in-card soup, floating badges on every heading, or meaningless entrance
  animations on every paragraph.
- Keep visual hierarchy unmistakable: clear focal point, disciplined type
  scale, deliberate whitespace/density, aligned optical baselines.
- Ensure every interactive element earns its existence and gives crisp feedback
  (hover, focus-visible, active, disabled, loading, error, empty states).

### Engineering Baseline (`[STD]`)
- **Semantic HTML:** Proper landmarks (`header`, `nav`, `main`, `footer`,
  `section`, `article`), single logical heading hierarchy (`h1` → `h2` → `h3`),
  native `<button>`/`<a>`/form controls over clickable `<div>`s.
- **Design tokens:** Centralize colors, type scale, spacing, radii, shadows, and
  z-index layers in CSS custom properties (or project theme system) so tweaks
  are systemic.
- **Responsive architecture:** Mobile-first or fluid breakpoints (`clamp()`,
  CSS Grid, Flexbox, container queries where helpful); verify zero horizontal
  overflow at 320–1920px.
- **Accessibility:** WCAG 2.2 AA contrast (≥ 4.5:1 normal text, ≥ 3:1 large text
  & UI components), visible `:focus-visible` outlines, keyboard navigation
  (Escape closes dialogs/menus, logical tab order, skip link), meaningful `alt`
  text, form `<label>`s + accessible error messages, `aria-*` only where native
  HTML falls short.
- **Motion discipline:** Animate compositor-friendly properties (`transform`,
  `opacity`), honor `@media (prefers-reduced-motion: reduce)`, keep UI
  feedback brisk and purposeful, never block reading or interaction.
- **Performance:** Optimized/properly sized images with explicit dimensions
  (prevent CLS), lazy-load below-the-fold media, avoid unnecessary JS bundles
  or layout-thrashing scroll listeners, font loading strategy (`font-display:
  swap` / local/system fallbacks).
- **Maintainability:** Clean component boundaries, predictable naming, no dead
  CSS/unused code, self-contained assets or properly licensed media, no copied
  proprietary reference code/assets.

Record key architectural/trade-off notes in
`projects/<slug>/implementation-notes.md`.

---

## Phase 4: Iterative Quality Assurance & Feedback Loop

**A website is NOT complete because it compiles or renders once.**

1. Run [quality-evaluation.md](./quality-evaluation.md) using the `browser`
   subagent (desktop + tablet + mobile) and save the report to
   `projects/<slug>/qa-audit.md`.
2. Compare the **actual rendered site** against `design-direction.md`:
   - Did typography, rhythm, imagery, and identity come through with conviction?
   - Or did implementation drift back toward safe/generic defaults?
3. Fix **every** critical blocker and high-impact polish defect.
4. Re-inspect in the browser after edits. Repeat until all critical veto gates
   pass and quality scores genuinely match the evidence.
5. Update [../projects/index.md](../projects/index.md) with the project's
   visual fingerprint (layout, palette polarity, type character, hero type,
   motion posture, selected & rejected IDs) so future projects stay diverse.
6. If you invented a genuinely reusable `[ADP]` adaptation during this project,
   extract it into `library/` (clearly tagged `adaptation` / `[ADP]`).
7. Update progress files and run `python scripts/validate_skill.py`.
