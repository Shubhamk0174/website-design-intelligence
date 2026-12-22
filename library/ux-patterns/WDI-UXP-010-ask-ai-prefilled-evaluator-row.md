---
id: WDI-UXP-010
name: Ask-AI Prefilled Evaluator Row
category: ux-patterns
epistemic_type: observed
confidence: high
complexity: low
context_tags:
  - ai-agent
  - evaluation
  - saas
  - footer
  - referral
sources:
  - REF-25
last_updated: 2026-12-22
---

# WDI-UXP-010 — Ask-AI Prefilled Evaluator Row

> **Epistemic Type:** `observed` — Directly verified live on REF-25 (`/` & `/pricing` — `"Ask AI about us"` row targeting ChatGPT, Claude, Grok, Perplexity!).

## Core Metadata

1. **Unique ID:** `WDI-UXP-010`
2. **Name:** Ask-AI Prefilled Evaluator Row
3. **Category:** `ux-patterns`
4. **Description:** Turns buyer behavior that already happens off-site—pasting a vendor's URL into an LLM to compare options—into a transparent first-class funnel control: a row of AI assistant links (`ChatGPT`, `Claude`, `Perplexity`, etc.) launching structured, **pre-filled neutral evaluation prompts** pointing directly at the site's canonical product URL.
5. **Original Reference URL(s):** REF-25 _(plus `/pricing`; inspected 2026-12-22; analysis: `references/websites/REF-25`)_
6. **Screenshot / Visual Reference:** Not saved to disk — captured in subagent session artifacts.
7. **What Makes It Effective:** Builds confident buyer trust (*"don't take our word for it—ask an independent assistant"*) and ensures accurate canonical URLs enter the user's evaluation prompt instead of vague brand guesses.
8. **Design Principles Behind It:** Confidence through external verification; meeting buyers inside their existing workflow; canonical URL grounding.
9. **Intended Use Cases:** High-consideration B2B SaaS, dev platforms, hosting/clouds, technical fintech, enterprise software comparisons.
10. **Suitable Website Categories:** Product/SaaS, developer tools, B2B fintech, enterprise platforms.
11. **Unsuitable Use Cases:** Impulse consumer retail or regulated medical/legal advice where open-ended third-party LLM output carries liability.
12. **Accessibility Considerations:** Give every icon link a clear descriptive label (`"Ask ChatGPT to evaluate <Product> (opens in new tab)"`), include `rel="noopener noreferrer"`, and avoid duplicate `<h1>` styling on the `"Ask AI about us"` band (REF-25 made it a 2nd/3rd `<h1>`!).
13. **Responsive Considerations:** Wrap 4–5 pill/icon buttons into a clean `2×2` grid on `<480px` with `≥ 44px` tap targets.
14. **Implementation Complexity:** `low` — Static outbound deep links (`?q=<URL-encoded neutral prompt>`) + clean icon set.
15. **Potential Implementation Approach:** Write a **genuinely neutral** prompt (avoid manipulative instructions or hidden prompt-injection fluff!) referencing your canonical overview/docs URL and `llms.txt`; open in a new tab with explicit disclosure.
16. **Related Design Elements:** `WDI-CMP-011` (agent prompt-copy hero CTA), `WDI-UXP-005` (Markdown twin & `llms.txt`), `WDI-CMP-005` (anti-self-bias comparison chart).
17. **Confidence Level:** `high` — Verified live on both `REF-25` and `REF-25`.

## Originality & Adaptation Check

- **Transferable principle:** Offer one-click outbound links with neutral, pre-filled evaluation prompts grounded in your canonical URL so high-intent evaluators can cross-check claims in their preferred assistant.
- **Source-specific expression (do NOT copy):** REF-25's exact prompt wording or trademarked footer arrangement.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-22 | created | Batch 3 extraction from REF-25 |
