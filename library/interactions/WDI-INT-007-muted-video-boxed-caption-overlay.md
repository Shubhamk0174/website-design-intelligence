---
id: WDI-INT-007
name: Muted Video Boxed-Caption Overlay
category: interactions
epistemic_type: observed
confidence: high
complexity: medium
context_tags:
  - video
  - captions
  - editorial
  - feed
  - accessibility
sources:
  - REF-21
last_updated: 2026-12-22
---

# WDI-INT-007 — Muted Video Boxed-Caption Overlay

> **Epistemic Type:** `observed` — Directly verified live on REF-21 inline video player inline homepage video (`inline video player`).

## Core Metadata

1. **Unique ID:** `WDI-INT-007`
2. **Name:** Muted Video Boxed-Caption Overlay
3. **Category:** `interactions`
4. **Description:** Keeps muted autoplaying inline feed videos immediately legible and verifiable with a top-left dateline/location stamp, crisp high-contrast boxed caption cards (not bare outlined text!), compact right-edge circular controls (expand, mute, copy link), and a hairline bottom progress bar.
5. **Original Reference URL(s):** REF-21 _(inspected 2026-12-22; desktop `1440×900` & mobile `390×844`; analysis: `references/websites/REF-21`)_
6. **Screenshot / Visual Reference:** Not saved to disk — captured in subagent session artifacts.
7. **What Makes It Effective:** Turns sound-off scrolling feeds into instantly comprehensible journalism—never losing caption contrast against chaotic bright sky or snow footage.
8. **Design Principles Behind It:** Guaranteed figure-ground contrast on variable backgrounds; compact contextual controls; provenance framing (place + date).
9. **Intended Use Cases:** News feeds, documentary snippets, product launch explainers, case-study clips, social/editorial embeds.
10. **Suitable Website Categories:** Media/editorial, product marketing, portfolios, education platforms.
11. **Unsuitable Use Cases:** Pure ambient atmospheric textures with no speech or narrative content.
12. **Accessibility Considerations:** **Always wrap controls in semantic `<article>` or `<figure>`—never bare `<button>` inside `role="feed"`** (which broke REF-21 Agentic Browsing to `0`!); sync captions via WebVTT `<track kind="captions">`, include Pause/Play (`WDI-INT-005`), and keep circular control hit targets `≥ 36–44px`.
13. **Responsive Considerations:** Ensure caption boxes reflow cleanly above bottom controls without obscuring key visual subjects on `9:16` or `1:1` mobile crops.
14. **Implementation Complexity:** `medium` — HTML5 `<video muted playsinline>` + WebVTT caption renderer + lightweight progress bar & focus-accessible circular button stack.
15. **Potential Implementation Approach:** Render top-left scrim pill (`Location · Date`), `::cue` or custom overlay styled with `background: rgba(255,255,255,0.96); color: #121212; padding: 2px 6px`, right-edge stacked circular `<button>`s (`Pause`, `Unmute`, `Expand`, `Copy link`), and `2px` bottom timeline.
16. **Related Design Elements:** `WDI-INT-005` (pauseable live media & reduced-motion controller), `WDI-INT-008` (photo caption toggle).
17. **Confidence Level:** `high` — Live verification of inline video player web component on REF-21 homepage.

## Originality & Adaptation Check

- **Transferable principle:** Pair muted feed video with high-contrast boxed captions, dateline provenance, thin progress track, and accessible Pause/Mute/Expand controls.
- **Source-specific expression (do NOT copy):** REF-21's gothic `T` watermark, inline video player bundle, or news footage.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-22 | created | Batch 2 extraction from REF-21 |
