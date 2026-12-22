---
id: WDI-UXP-002
name: Equal-Weight Non-Modal Cookie Banner
category: ux-patterns
epistemic_type: observed
confidence: high
complexity: low
context_tags:
  - privacy
  - consent
  - ethics
  - anti-dark-pattern
  - accessibility
sources:
  - REF-12
last_updated: 2026-12-21
---

# WDI-UXP-002 — Equal-Weight Non-Modal Cookie Banner

> **Epistemic Type:** `observed` — Directly verified live on REF-12 (`1440×900` & `390×844`; reject/confirm tested end-to-end).

---

## Core Metadata

1. **Unique ID:** `WDI-UXP-002`
2. **Name:** Equal-Weight Non-Modal Cookie Banner
3. **Category:** `ux-patterns`
4. **Description:** A non-blocking top-of-document consent banner (`role="region"`) where `Accept` and `Reject` buttons share **identical visual size, weight, color, and prominence**—replacing the prompt in place with a focused confirmation message (`"You have rejected additional cookies..."` + `Hide cookie message`) and permanent footer withdrawal link.
5. **Original Reference URL(s):**
   - REF-12 _(2026-12-21; D+M; `references/websites/REF-12`)_
6. **Screenshot / Visual Reference:** Not saved to disk — inspected live in both initial prompt & post-reject states across D+M.
7. **What Makes It Effective:** Eliminates manipulative "Accept = bright button / Reject = buried link" dark patterns, prevents trapping content behind a dimmed modal backdrop, and builds immediate institutional trust while preserving clean keyboard/SR flow.
8. **Design Principles Behind It:** Choice symmetry (ethical UX); non-blocking progressive flow; deterministic post-action focus management; persistent reversibility.
9. **Intended Use Cases:** Any GDPR/UK-GDPR/DPDP/ePrivacy compliant website deploying non-essential analytics or marketing cookies.
10. **Suitable Website Categories:** Universal—mandatory trust baseline for civic, fintech, healthcare, SaaS, retail, and media sites.
11. **Unsuitable Use Cases:** Sites setting **zero** non-essential cookies (don't show a cookie banner at all!). **Critical upgrade over REF-12:** REF-12's banner ate **`434px` (`51.4%`) of the `390×844` mobile viewport** and `~395px` on desktop—keep copy concise (`2` lines) and place buttons side-by-side on mobile so the hero & primary task stay cleanly visible above the fold!
12. **Accessibility Considerations:** Semantic `<section aria-label="Cookies on [Site]">` (or `role="region"`), identical button contrast/size, move focus cleanly to the confirmation container (`tabindex="-1"`) upon `Accept`/`Reject`, and expose a permanent `Cookies` footer link.
13. **Responsive Considerations:** Side-by-side compact equal buttons on `<640px` + tightened vertical padding (target **≤ 160–180px** max mobile height—do NOT replicate REF-12's `434px` height or REF-02's `22%` floating overlap!).
14. **Implementation Complexity:** `low` — Semantic HTML banner + consent state in `localStorage`/cookie + conditional script gating.
15. **Potential Implementation Approach:** Render non-modal top strip (or compact bottom strip that reserves padding so nothing gets covered!) with equal-styled `Accept` + `Reject` buttons and `Cookie settings` text link; on choice, swap text in place, call `.focus()` on status wrapper, persist decision, and hide via `Hide` button.
16. **Related Design Elements:** `WDI-VIS-001` (yellow focus fill), `WDI-LAY-003` (preflight trust).
17. **Confidence Level:** `high` — Live desktop & mobile click-through verification of reject & hide flow.

## Originality & Adaptation Check

- **Transferable principle (safe to adapt):** Give `Accept` and `Reject` identical visual weight inside a compact non-modal region that swaps to a focus-receiving confirmation message—never trapping users in dimmed consent walls.
- **Source-specific expression (do NOT copy):** REF-12's exact `#f4f8fb`/`#0f7a52` palette or verbose multi-paragraph mobile banner height.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-21 | created | Initial Batch 1 extraction from REF-12 |
