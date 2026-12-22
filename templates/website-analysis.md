# Website Analysis: {{NAME}}

- **Slug:** `{{SLUG}}`
- **Primary URL:** {{URL}}
- **Final URL Observed (after redirects/region):** `{{FINAL_URL}}`
- **Collection Category:** {{CATEGORY}}
- **Research Batch / Wave:** {{BATCH}}
- **Inspection Date:** {{DATE}}
- **Inspector / Tooling:** Browser subagent (live Chrome DevTools) / _note fallback if any_
- **Overall Research Status:** `pending` | `partial` | `complete` | `blocked`

> **Evidence Legend:** `[OBS]` directly observed live · `[INF]` inferred
> interpretation · `[N/A]` inaccessible / blocked / untested · `[STD]` baseline
> web/accessibility standard. **Never fabricate observations or mark unseen
> pages/animations as observed.**

---

## 1. Context, Audience & Positioning (Understand Before Judging Visuals)

- **Purpose & business model:**
- **Target audience(s):**
- **Positioning & brand voice:**
- **Primary user journey(s):**
  1.
  2.
- **Visual/emotional register:** _(concrete contrast pairs, e.g. "restrained & technical, not sterile & cold")_
- **Confidence on context:** `[OBS]` / `[INF]` — _note source_

---

## 2. Page & Viewport Coverage Matrix

| Page / Area | URL Visited | Desktop (~1440×900) | Mobile (~390×844) | Tablet (~768×1024) | Status (`[OBS]`/`[N/A]`) | Key Notes / Access Limits |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| Homepage (full scroll) | | | | | | |
| Product / Service / Feature | | | | | | |
| Pricing / Plans | | | | | | |
| About / Story / Editorial | | | | | | |
| Docs / Catalog / Search | | | | | | |
| Primary Conversion / Form Entry | | | | | | |
| Header Nav / Mega-menu / Mobile Drawer | | | | | | |
| Footer | | | | | | |

**Screenshots:** _List verified saved paths in `./screenshots/`, or write
`Not saved — tool limitation (visual descriptions + DOM notes recorded below)`._

---

## 3. Core Visual, Typography, Layout & Interaction Observations

### 3.1 Layout & Spatial Composition
- Hero framing & fold composition `[OBS]`:
- Grid / section rhythm / density `[OBS]`:
- Navigation & footer architecture `[OBS]`:
- Mobile reflow & thumb ergonomics `[OBS]` / `[N/A]`:

### 3.2 Typography
- Font family / stack _(only mark `[OBS]` if verified via computed styles/DOM; otherwise `[INF]`)_:
- Scale & hierarchy mechanics (`h1` vs `h2` vs body vs UI labels):
- Measure / line-height / reading comfort:
- Numeric, code, or multilingual details:

### 3.3 Visual Design
- Color polarity & surface hierarchy:
- Accent discipline & contrast notes:
- Borders, rules, radii & elevation language:
- Imagery, product staging & iconography:

### 3.4 Interaction, Motion & Technical Behavior
- Hover / focus / active states `[OBS]`:
- Scroll-triggered / sticky / storytelling behavior `[OBS]` / `[N/A]`:
- Search / filters / tabs / accordions / forms `[OBS]` / `[N/A]`:
- Loading states & page transitions `[OBS]` / `[N/A]`:
- Accessibility cues (semantic landmarks, focus rings, reduced motion, contrast) `[OBS]` / `[N/A]`:
- Notable technical observations / console issues `[OBS]` / `[N/A]`:

---

## 4. Level A — Candidate Common Good Practices

> Practices here are **candidates** for cross-site promotion into
> `knowledge/common-principles.md`. Evaluate functional value, not mere trend
> popularity.

### A1. <Practice Name> `[OBS]`
- **What it is:**
- **Why it works:**
- **User problem solved:**
- **Evidence on this site (page + viewport):**
- **Where appropriate:**
- **Where NOT appropriate:**
- **Implementation approach (conceptual):**

---

## 5. Level B — Individual Website Differentiators (PROTECT FIRST-CLASS)

> What makes **{{NAME}}** unmistakably itself—even if no other website in the
> collection does this? Never skip or dilute this section.

### B1. <Differentiator Name> `[OBS]`
- **What makes it distinctive (specific mechanism):**
- **Design problem solved:**
- **Why it works in {{NAME}}'s context:**
- **How it differs from conventional implementations:**
- **Website types that could benefit:**
- **Circumstances where unsuitable:**
- **Transferable without copying?:** Yes / Conditional / No — _abstract mechanic:_

---

## 6. Observed Weaknesses, Trade-Offs & Friction (`[OBS]`)

List honest downsides, accessibility gaps, confusing interactions, heavy loads,
or context-specific compromises. Great websites still have trade-offs.

-

---

## 7. Candidate Elements for Extraction

Log high-value candidates in `./extracted-elements.md` (not trivial defaults).

| Candidate Slug | Category | Why Worth Extracting | Suggested Library Action (`new` / `enrich WDI-...` / `skip`) |
| :--- | :--- | :--- | :--- |
| | | | |

---

## 8. Limitations, Unresolved Questions & Integrity Check

- **Blocked / inaccessible areas:**
- **Region / A/B test / device caveats:**
- **Inferences awaiting verification (`[INF]`):**
- **Originality check:** No proprietary copy, assets, branding, or source code
  copied into this repository. `[ ] Verified`
