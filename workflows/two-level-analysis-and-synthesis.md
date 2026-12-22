# Two-Level Analysis, Element Extraction & Synthesis Workflow

Run this workflow after completing a research wave/batch (or when folding new
reference analyses into the persistent knowledge base).

The core rule: **never let Level A (common good practices) erase Level B
(individual website differentiators).**

---

## Step 1: Level A — Common Good Practices (With Popularity ≠ Quality Gate)

Review the completed site analyses across the batch (and existing
[../knowledge/common-principles.md](../knowledge/common-principles.md)).

### The Popularity ≠ Quality Gate

Before adding any shared practice to `common-principles.md`, verify it passes
all three tests:

1. **Functional value:** Does it demonstrably improve usability, clarity,
   accessibility, performance, comprehension, or aesthetic coherence—not just
   reflect a current trend?
2. **Independent evidence:** Observed directly (`[OBS]`) across ≥ 2 distinct
   sites/contexts (not two near-identical SaaS landing pages copying each other).
3. **Boundary awareness:** Can you state clearly **where it is NOT appropriate**?
   If you can't name a counter-case, you haven't understood the principle deeply
   enough yet.

*Trend watch:* If multiple sites use giant display headlines, glassmorphism,
bento grids, dark themes, or purple/blue gradients, log them as **context-bound
options** (not universal rules!) and inspect whether they actually help each
site's users.

### Required 7 Fields per Common Practice

1. What the practice is
2. Why it works
3. Which websites demonstrate it (with links to `references/websites/<slug>/analysis.md`)
4. What user problem it solves
5. Where it is appropriate
6. Where it might NOT be appropriate
7. How it could be implemented (framework-agnostic concept first, concrete notes second)

---

## Step 2: Level B — Individual Website Differentiators (Protected First-Class)

Independently analyse each website **in isolation** for what sets it apart from
conventions—even (especially!) if only **1** website in the entire collection
does it.

### Required 7 Fields per Differentiator

1. What makes it distinctive (specific mechanism, not "nice vibes")
2. What design problem its approach solves
3. Why its approach is effective in that site's context
4. What makes it different from conventional implementations
5. What types of websites could benefit from this approach
6. What circumstances would make this approach unsuitable
7. Whether the idea can be adapted without copying its original execution (and
   the abstract transferable mechanic)

Record every verified differentiator in
[../knowledge/differentiators.md](../knowledge/differentiators.md) AND tag it so
it stays discoverable during Phase 2 creative exploration in future projects.

---

## Step 3: Element Extraction, Value Filter & Deduplication

Only promote elements from `references/websites/<slug>/extracted-elements.md`
into `library/<category>/` when they clear the **Genuine Value Test**:

- Does it solve a real design, communication, interaction, or UX problem?
- Can its underlying concept be stated independently of the reference brand?
- Would a skilled designer actually benefit from recalling this 6 months from now?
- Is it clearly documented with use cases, counter-cases, accessibility, and
  responsive considerations?

If NO → keep it in the site's `extracted-elements.md` as local context; do **not**
bloat `library/`.

### Deduplication Check (Mandatory Before Minting Any New ID)

1. Run `python scripts/library_search.py --category <cat> --query "<keywords>"`.
2. Inspect close matches in `library/<category>/`.
3. Choose one outcome:
   - **Substantially similar mechanism & context** → **MERGE/ENRICH** the
     existing entry (add new reference URL, refine trade-offs, raise confidence,
     append revision line). Do **not** mint a duplicate ID.
   - **Same family, genuinely different design problem or trade-off** → Create
     a new entry and cross-link both via `Related design elements` explaining
     the exact distinction.
   - **Opposite valid solution to the same problem** → Create a new entry AND
     add the pair to [../knowledge/context-matrix.md](../knowledge/context-matrix.md)
     as a documented tension/trade-off.

### Minting New Library Elements

Scaffold with:
```powershell
python scripts/scaffold.py element <category> <slug> --name "<Name>" --epistemic observed
```

Ensure all **17 required metadata fields** from
[../templates/element-extraction.md](../templates/element-extraction.md) are
filled truthfully (no placeholder stubs left behind).

### Epistemic Classification Rules

| Type | Code | Promotion Rule |
| :--- | :--- | :--- |
| Observed pattern | `observed` / `[OBS]` | Directly observed in live browser on ≥ 1 reference URL. |
| Derived principle | `derived` / `[DER]` | Abstracted from ≥ 2 independent `[OBS]` entries across different contexts. Cite every source ID. |
| Original adaptation | `adaptation` / `[ADP]` | New concept invented by combining/adapting existing `[OBS]`/`[DER]` elements for a novel problem. Document lineage + originality note. |

Never silently promote `[INF]` (inferred) guesses into `observed`.

---

## Step 4: Handling Contradictions & Multi-Industry Tensions

Great websites routinely disagree (e.g. brutalist density vs extreme
whitespace; instant utility vs cinematic scroll pacing; zero-motion clarity vs
playful physics).

**Do NOT smooth contradictions into bland averages.** Record them explicitly in
[../knowledge/context-matrix.md](../knowledge/context-matrix.md):

- **Design question** (e.g. navigation visibility, information density, motion budget)
- **Pole A** (sites, context where it wins, risks)
- **Pole B** (sites, context where it wins, risks)
- **Decision criteria** (what project signals pick A, B, or a third path)

---

## Step 5: Update Knowledge, Indices & Logs

1. Write batch synthesis record (save under
   `progress/syntheses/<batch-slug>.md` using
   [../templates/batch-synthesis.md](../templates/batch-synthesis.md)).
2. Update affected topic files:
   - `knowledge/common-principles.md`
   - `knowledge/differentiators.md`
   - `knowledge/design-patterns.md`
   - `knowledge/interaction-patterns.md`
   - `knowledge/ux-patterns.md`
   - `knowledge/typography.md`
   - `knowledge/visual-design.md`
   - `knowledge/context-matrix.md`
   - `knowledge/anti-patterns.md`
   - `knowledge/index.md`
3. Update `library/index.md` (exact entry count, category counts, last updated).
4. Append every addition, revision, merge, deprecation, or principle promotion
   to [../progress/changelog.md](../progress/changelog.md).
5. Update [../progress/current-state.md](../progress/current-state.md) and
   [../progress/pending-work.md](../progress/pending-work.md).
6. Run `python scripts/validate_skill.py`.

## Scaling Guardrail (As the Library Grows)

- When any `library/<category>/` folder exceeds **25 elements**, add a
  `library/<category>/index.md` grouped by sub-theme and link it from
  `library/index.md`.
- Keep every `knowledge/*.md` file crisp and distilled; link out to `library/`
  IDs and `references/` analyses instead of copy-pasting raw field dumps.
- Review older `observed` entries periodically when websites undergo major
  redesigns; mark superseded notes `[SUPERSEDED: YYYY-MM-DD]` instead of
  erasing design history.
