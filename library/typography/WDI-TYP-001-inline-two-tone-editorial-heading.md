---
id: WDI-TYP-001
name: Inline Two-Tone Light-Weight Editorial Heading
category: typography
epistemic_type: derived
confidence: high
complexity: low
context_tags:
  - headings
  - editorial
  - minimalist
  - fintech
  - enterprise
  - light-mode
sources:
  - REF-02
  - REF-24
last_updated: 2026-12-22
---

# WDI-TYP-001 — Inline Two-Tone Light-Weight Editorial Heading

> **Epistemic Type:** `observed` — Directly verified live on REF-02 India light design system (`/` & `/in/pricing`; `get_css_styles` confirmed).

---

## Core Metadata

1. **Unique ID:** `WDI-TYP-001`
2. **Name:** Inline Two-Tone Light-Weight Editorial Heading
3. **Category:** `typography`
4. **Description:** A single typographic rhythm that joins a **light-weight (`300`)** high-contrast primary statement directly inline (`display: inline`) with an equal-sized muted continuation clause—replacing the repetitive "Bold H2 + small grey paragraph stacked below" SaaS block, clamped with viewport-height units (`lvh`) on the hero.
5. **Original Reference URL(s):**
   - REF-02 _(2026-12-21; D+M; `references/websites/REF-02`)_
6. **Screenshot / Visual Reference:** Not saved to disk — inspected via live screenshots & `get_css_styles` (`variable grotesque`, `32px/35.2px`, `-0.02em`, `wt 300`, `#061b31` + `#64748d`).
7. **What Makes It Effective:** Compresses heading + subheadline into one calm, Swiss-institutional sentence—signaling poise and authority instead of shouting with `700/800` display weights, while avoiding boxy vertical sprawl.
8. **Design Principles Behind It:** Contrast via value (hue/lightness) instead of size jump; inline syntactic flow; viewport-height safety clamping (`max(min(6lvh, var(--max)), var(--min))`).
9. **Intended Use Cases:** Editorial section intros, infrastructure/enterprise homepages, pricing headers, product manifesto leads, calm luxury storytelling.
10. **Suitable Website Categories:** Fintech, enterprise SaaS, architectural/design studios, editorial platforms, research labs.
11. **Unsuitable Use Cases:** Accessibility-critical public forms or low-DPI screens where thin `300` strokes erode legibility; urgent retail promotions; dense technical docs needing blunt scannable headings.
12. **Accessibility Considerations:** Ensure the muted continuation stays WCAG AA compliant (**`≥ 3:1`** for large text ≥ 24px regular, **`≥ 4.5:1`** if rendered smaller!); wrap the whole cohesive sentence or lead phrase cleanly inside a single logical `<h2>`/`<h1>` (`<span>` for the muted clause so screen readers read one continuous thought, never a broken `h2 + p` pair if inline semantics feel awkward!).
13. **Responsive Considerations:** On `<640px`, prune the verbose secondary clause entirely (REF-02 drops 26 desktop words → 6 mobile words!) so display copy + primary CTA remain above the fold without shrinking fonts excessively.
14. **Implementation Complexity:** `low` — CSS `display: inline` or nested `<span>` + variable font weight token + `lvh`-clamped `font-size` + `text-wrap-style: pretty`.
15. **Potential Implementation Approach:** `<h2 class="lead">Core claim. <span class="subdued">Concise operational payoff in the exact same scale.</span></h2>` using `--ink-strong` and `--ink-subdued` (tested ≥ 4.5:1 for universal safety) at weight `350–400` if using web sans thinner than Söhne.
16. **Related Design Elements:** `WDI-TYP-003` (optical font tracking), `WDI-TYP-004` (multi-register serif shift).
17. **Confidence Level:** `high` — Direct live computed CSS + desktop/mobile screenshot verification.

## Originality & Adaptation Check

- **Transferable principle (safe to adapt):** Replace bold-heading + tiny-subtitle stacks with a lighter single-scale inline statement split into primary ink + AA-compliant subdued continuation.
- **Source-specific expression (do NOT copy):** REF-02's `Söhne` font file, `#061b31`/`#64748d` exact hexes, or animated green-mask ribbon headline trick.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-21 | created | Initial Batch 1 extraction from REF-02 |
| 2026-12-22 | merged | Promoted to `derived` (`Batch 3`): enriched with REF-24 (`30px` `#000` assertion + `color-mix(in oklch, #000, transparent 46%)` muted continuation!) |
