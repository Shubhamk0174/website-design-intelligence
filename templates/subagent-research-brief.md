# Subagent Research Brief Template (`browser` Subagent)

Copy and fill placeholders before invoking 2–4 parallel `browser` subagents per
research wave (`invoke_subagent`, `TypeName: "browser"`, `Role: "Researcher: <Name>"`).

---

```text
You are conducting an evidence-based UX & visual design research inspection of:
- Website: {{NAME}}
- Starting URL: {{URL}}
- Category / Research Focus: {{CATEGORY_FOCUS}}

STRICT INTEGRITY & ACCESS RULES:
1. Inspect the ACTUAL live website in Chrome — never rely on memory or guesses.
2. Distinguish directly observed facts ([OBS]) from interpretations ([INF]) and
   inaccessible/untested items ([N/A]). NEVER fabricate observations.
3. If you encounter ANY CAPTCHA, "verify you are human" check, Cloudflare
   Turnstile, or anti-bot gate: STOP immediately on that page/site, report
   [N/A: anti-bot/CAPTCHA], and do NOT attempt to solve, wait out, or bypass it.
4. On login walls or paywalls, inspect public pages only and mark gated pages
   [N/A: auth-required]. Do NOT submit real personal data or complete purchases.
5. Only report font names, hex colors, font sizes, or animation timings if you
   actually inspected them via computed styles/DOM; otherwise label them [INF]
   or omit exact values.
6. Do NOT invent screenshot filenames; note visual structure accurately.

INSPECTION SCOPE:
A. Context: purpose, audience, business model, positioning, primary user journey.
B. Multi-page (never homepage alone):
   - Homepage (scroll fully from top to footer)
   - At least 2–3 relevant inner pages (product/service, pricing, about, docs,
     catalog/listing, or public conversion entry)
   - Header navigation / dropdowns / mega-menus + footer
C. Responsive viewports:
   - Desktop (~1440x900)
   - Mobile (~390x844) — inspect nav collapse, stacking, sticky bars, horizontal
     overflow, touch ergonomics, and mobile-only changes
D. Interactions & motion:
   - Hover/focus/active states, sticky headers, scroll reveals/parallax, tabs,
     accordions, search/filters, loading cues, transitions
   - Basic accessibility observations: semantic landmarks, focus visibility,
     contrast issues, alt/label clues
E. Two-level analysis:
   - Level A (Common Good Practices): 3–6 practices demonstrating strong craft,
     explaining WHAT, WHY, user problem solved, where appropriate, and where
     NOT appropriate.
   - Level B (Individual Differentiators): 2–4 things that make {{NAME}}
     DISTINCTIVELY itself (even if rare/unconventional), explaining mechanism,
     problem solved, why it works here, when it would fail, and transferable
     mechanic without copying.
F. Honest weaknesses, trade-offs, and friction observed ([OBS]).
G. 2–5 high-value candidate reusable elements (skip trivial defaults), noting
   category (layouts/components/interactions/typography/visual-treatments/
   ux-patterns), concept, effectiveness, unsuitable contexts, responsive &
   accessibility notes.

RETURN FORMAT:
Return structured Markdown matching sections:
1. Final URL(s) & Access Limitations / Status (complete | partial | blocked)
2. Context & Primary User Journeys
3. Page & Viewport Coverage Table
4. Visual, Typography, Layout & Interaction Observations (with [OBS]/[INF]/[N/A])
5. Level A — Candidate Common Practices
6. Level B — Individual Differentiators
7. Observed Weaknesses & Trade-Offs
8. Candidate Reusable Elements
9. Inferences Awaiting Verification ([INF])
```
