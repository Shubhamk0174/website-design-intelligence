---
id: WDI-CMP-002
name: AI Review Synthesis & Quantified Sentiment Aspect Chips
category: components
epistemic_type: derived
confidence: high
complexity: medium
context_tags:
  - reviews
  - ai-summary
  - social-proof
  - ecommerce
  - marketplace
  - trust
sources:
  - REF-07
  - REF-08
  - REF-19
  - REF-18
  - REF-17
last_updated: 2026-12-22
---

# WDI-CMP-002 — AI Review Synthesis & Quantified Sentiment Aspect Chips

> **Epistemic Type:** `derived` — Synthesised and deduplicated from 2 independent live `[OBS]` marketplace PDPs (REF-07 `"Customers say"` + REF-08 `"Guests mention"` & AI highlights).

---

## Core Metadata

1. **Unique ID:** `WDI-CMP-002`
2. **Name:** AI Review Synthesis & Quantified Sentiment Aspect Chips
3. **Category:** `components`
4. **Description:** A trust/decision module on review-heavy detail pages combining a concise, explicitly attributed summary (AI highlights or `"AI Generated"` synthesis paragraph) with clickable, count-labeled topic/aspect pills (e.g., `Hospitality 82`, `Quality (35)`, `Bluetooth connectivity (16)`) that jump directly to matching buyer reviews.
5. **Original Reference URL(s):**
   - REF-07 _(2026-12-21; D+M; `references/websites/REF-07`)_
   - REF-08 _(2026-12-21; D; `references/websites/REF-08`)_
6. **Screenshot / Visual Reference:** Not saved to disk — observed across live desktop & mobile inspections.
7. **What Makes It Effective:** Compresses hundreds or thousands of unstructured buyer reviews into a 10-second verification brief—shifting user confidence from compressed star averages (`4.4–4.9★`) to specific dealbreaker certainty (*cleanliness, connectivity, battery, caretaker responsiveness*).
8. **Design Principles Behind It:** Signal distillation; transparent attribution (AI disclosure + link to methodology); positive + mixed/negative balance (credibility through honesty).
9. **Intended Use Cases:** Ecommerce PDPs, travel/hospitality listings, SaaS review directories (G2/Capterra style), restaurant/local-service platforms, job-review portals.
10. **Suitable Website Categories:** High-UGC marketplaces, booking platforms, high-consideration retail.
11. **Unsuitable Use Cases:** Low-review items (<10 reviews, where synthesis sounds repetitive or overconfident); regulated medical/financial claims lacking human verification.
12. **Accessibility Considerations:** **Critical fixes over both observed sites:** Use `<button type="button" aria-pressed="true|false">` (NOT `aria-selected` on `role="button"`, which failed Lighthouse on REF-07!); keep count badges **`≥ 4.5:1`** contrast (REF-08's `#8c8c8c` on `#fff` failed at `3.36:1`!); ensure `aria-label` contains the visible pill text (`WCAG 2.5.3`).
13. **Responsive Considerations:** Render as a horizontally scrollable single-row chip strip with right-edge peek on mobile (`390px`), wrapping to 2–3 rows on desktop; keep tap targets `≥ 36–44px` tall on touch.
14. **Implementation Complexity:** `medium` — UI pill bar + filter state is `low`, backend NLP/LLM aspect extraction + regional translation pipeline is `high` (requires source review citations + freshness check!).
15. **Potential Implementation Approach:** Card displays attribution note (`"Summarised from 328 verified reviews"` + `"How this works"` link), 2–3 sentence balanced prose (pros + caveats), horizontal chip list (`button[aria-pressed]`) with mention count & semantic positive/mixed indicator (icon + text, never color alone), clicking filters the review list immediately below. Disclose cross-region/translated reviews clearly!
16. **Related Design Elements:** `WDI-UXP-001` (honest pre-purchase decision support), `WDI-CMP-001` (social proof).
17. **Confidence Level:** `high` — Independently observed and evaluated on 2 major global marketplaces with different review domains (electronics vs hospitality).

## Originality & Adaptation Check

- **Transferable principle (safe to adapt):** Pair explicitly attributed review synthesis with clickable, mention-counted topic chips that surface *both* strengths and caveats and link directly to underlying quotes.
- **Source-specific expression (do NOT copy):** REF-07's exact green/amber pill chrome or REF-08's bespoke 3D gift-box/caretaker illustrations.
- **Epistemic lineage:** Merged from Batch 1 candidates `REF-07` and `REF-08`.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-21 | merged | Synthesised `[DER]` across REF-07 and REF-08 |
| 2026-12-22 | merged | Enriched across 5 sites (`Batch 2`): REF-19 (0–10 score + 7 category bars + 4 dropdowns + `+ Topic` pills inside isolated `100/100/100/100` slide-over drawer), REF-18 (`True To Size %` + height/size/activity dropdowns + 2-star-first candid reply), and REF-17 (5-tile `+9437` buyer photo mosaic — note colorway-sync & recency warnings!) |
