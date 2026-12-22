---
id: WDI-UXP-003
name: Zero-Login Test-Artifact & Interactive CLI Hero
category: ux-patterns
epistemic_type: derived
confidence: high
complexity: medium
context_tags:
  - developer-docs
  - onboarding
  - sandbox
  - llms-txt
  - api
sources:
  - REF-02
  - REF-15
last_updated: 2026-12-22
---

# WDI-UXP-003 — Zero-Login Test-Artifact & Interactive CLI Hero

> **Epistemic Type:** `observed` — Directly verified live on REF-02 Docs (`1440×900` & `390×844`; CLI command switching tested).

---

## Core Metadata

1. **Unique ID:** `WDI-UXP-003`
2. **Name:** Zero-Login Test-Artifact & Interactive CLI Hero
3. **Category:** `ux-patterns`
4. **Description:** A developer-docs hero that delivers tangible **day-1 utility in under 3 seconds without login**: a 1-click copyable dummy test credential (e.g., `4242 4242 4242 4242`), a live interactive CLI request/JSON-response switcher (`Try it out`), prominent `Search` / `Ask AI`, and a first-class footer link to `llms.txt`.
5. **Original Reference URL(s):**
   - REF-02 docs _(2026-12-21; D+M; `references/websites/REF-02`)_
6. **Screenshot / Visual Reference:** Not saved to disk — inspected via live desktop & mobile captures (`Start a payment` → `Create a customer` CLI switch verified).
7. **What Makes It Effective:** Respects skeptical developers' time immediately—turning static API marketing into an executable sandbox before asking for an email, credit card, or dashboard login.
8. **Design Principles Behind It:** Time-to-first-aha minimization; concrete artifact over abstract copy; human + AI-agent dual readability (`llms.txt`).
9. **Intended Use Cases:** Payment/auth/email/data APIs, SDK documentation portals, CLI/developer platforms, MCP servers, AI developer tools.
10. **Suitable Website Categories:** Developer tools, API-first fintech, cloud infrastructure, open-source ecosystems.
11. **Unsuitable Use Cases:** Non-technical consumer products; **never** expose real production tokens or mutable live keys in public sandboxes.
12. **Accessibility Considerations:** Keep task switcher buttons semantic (`role="tablist"`/`aria-pressed`) with strong `:focus-visible` rings (REF-02 Docs passed visibly!), announce clipboard copy confirmations via `aria-live="polite"`, and ensure code blocks scroll cleanly horizontally inside containers.
13. **Responsive Considerations:** **Fix REF-02's mobile gap:** `docs.REF-02` mobile hid `Search`, `Ask AI`, the copyable `4242` test card, and the `Try it out` CLI behind initial collapse—keep at least a compact `Search` trigger and collapsible copyable quickstart snippet accessible on `390px`!
14. **Implementation Complexity:** `medium` — Static mock response switcher + clipboard helper + optional live `llms.txt` markdown endpoint.
15. **Potential Implementation Approach:** Asymmetric hero: left intro + `Search` / `Ask AI` + primary quickstart CTA; right stacked copyable dummy test credential card + interactive CLI tab switcher swapping pre-recorded realistic JSON outputs (with `Copy` button + live toast). Publish real `/llms.txt` at site root and link it in footer!
16. **Related Design Elements:** `WDI-UXP-004` (copy-prompt recipe playbook), `WDI-LAY-004` (searchable catalog rail).
17. **Confidence Level:** `high` — Live desktop CLI switch + mobile layout check completed.

## Originality & Adaptation Check

- **Transferable principle (safe to adapt):** Put one zero-login, immediately copyable sandbox artifact + realistic request/response switcher + `/llms.txt` link right on your developer docs front door.
- **Source-specific expression (do NOT copy):** REF-02's exact `4242` card artwork, halftone dot backdrop, or secondary UI kit CSS styles.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-21 | created | Initial Batch 1 extraction from REF-02 docs |
| 2026-12-22 | merged | Promoted to `derived` (`Batch 2`): enriched with REF-15 hosted docs platform `/docs/home` (Agentic **`100`**, CLI + MCP + `llms.txt` row); cross-linked `WDI-UXP-005` (REF-14 `.md` twin) |
