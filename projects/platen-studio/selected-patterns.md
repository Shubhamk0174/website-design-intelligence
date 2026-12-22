# Selected, Rejected & Adapted Patterns: Platen Studio

- **Project Slug:** `platen-studio`
- **Date:** 2026-12-22
- **Chosen Design Direction:** [Direction C — Dual-Polarity Archival Proofing House](./design-direction.md)

---

## 1. Selected Patterns & Principles

| Library ID / Principle | Epistemic Tag | Why It Fits *This* Project | How It Is Originally Adapted (Not Copied) |
| :--- | :---: | :--- | :--- |
| `WDI-LAY-012` / `CP-014` | `[DER]` | Photo studios naturally inhabit two rooms: dark calibrated viewing booths and bright client production tables. | Neutral `#111113` darkroom bands host photography/tools; warm `#F6F3EC` cotton-paper bands host pipeline, pricing, spaces, and FAQ. Scoped strictly via CSS `data-surface`. |
| `WDI-LAY-017` | `[OBS]` | Lets the hero photograph breathe edge-to-edge while keeping display typography on crisp solid ground free of overlay noise. | 50/50 split hero (`#111113` left copy + vertical portrait plate right), capped so headline + CTAs + 3-stat hairline strip fit cleanly inside `1440×900`. |
| `WDI-INT-008` | `[OBS]` | Proves authentic camera-and-lighting craft without cluttering the resting hero plate with noisy credit bars. | Accessible corner camera-frame button (`aria-expanded`, `Escape` focus return) toggles a compact plate caption showing lens, body, aperture, and lighting modifier. |
| `WDI-LAY-011` | `[OBS]` | Shows prospective clients how Platen handles lighting & grade previews before booking a shoot day. | Adapted into a streamlined **Stage Lighting & Grade Pre-Vis Lab** with 4 studio lighting presets, a draggable **Capture / Final Grade** split slider, and live exposure telemetry (no fake 100-option bloat). |
| `WDI-LAY-006` | `[OBS]` | Commercial producers & retouchers expect exact camera, lens, resolution, and color-profile provenance. | Used inside the **Darkroom Loupe Modal** and Pre-Vis Lab with semantic `<dl><dt>/<dd>` spec ledgers (`CAMERA`, `OPTICS`, `EXPOSURE`, `PROFILE`, `DELTA-E`). |
| `WDI-LAY-002` / `CP-003` | `[DER]` | Keeps dense studio tech features, workflow stages, and gear matrices legible without nested card borders or drop shadows. | Shared `1px` hairline-joined grid rules (`gap: 1px` or directional borders) with arrows strictly on interactive links/buttons. |
| `WDI-TYP-006` & `WDI-TYP-004` | `[DER]` | Separates emotional creative voice from technical instrument telemetry across a single flagship page. | Three-voice pairing: `Instrument Serif` (editorial display/quotes) + `DM Sans` (UI & reading) + `IBM Plex Mono` (wide-tracked micro eyebrows & `tabular-nums` exposure/pricing ledgers). |
| `WDI-CMP-006` | `[DER]` | Kills shoot-quote anxiety and demonstrates transparent online quoting right on the landing page. | Monumental `tabular-nums` display total updating live as duration, stage, and crew add-ons toggle, separated by a hairline math ledger showing base + add-ons + `18% GST`. |
| `WDI-UXP-009` / `CP-006` / `CP-011` | `[DER]` | Builds buyer trust right beside the booking commit button without urgency alarms or drip fees. | Displays exact dynamically computed reschedule cutoff date (48 hrs prior to selected shoot date), inclusive GST total, and zero-charge hold note directly beside `Hold This Estimate`. |
| `WDI-VIS-016` | `[OBS]` | Unifies varied photography subjects (warm glass, basalt macro, concrete architecture, linen) under one studio mark. | Restrained safelight vermilion (`#D94526` rules / `#B33018` paper text / `#FF7857` dark text) used only as `0px` structural ticks, active underlines, and key primary actions. |
| `WDI-VIS-003` / `CP-002` | `[DER]` | Guarantees contrast never breaks across darkroom and cotton-paper chapters. | Semantic role tokens flipped automatically per `[data-surface]`, keeping every muted text token `≥ 5.2:1` and every accent button `≥ 4.7:1`. |
| `CP-005` / `CP-008` / `CP-010` / `CP-018` | `[DER]` | Avoids `Agentic Browsing: 0` failures, missing focus returns, and motion traps seen across flagship sites. | Native `<button>`/`<a>`/`<input type="range">` controls, `Escape` focus restoration on modal & mobile drawer, `aria-live="polite"` counters, `prefers-reduced-motion`, clean `/llms.txt` spec sheet. |

---

## 2. Rejected Patterns (Intentionally NOT Used)

| Pattern / Trend / ID | Why Attractive in General | Why Rejected for *This* Project |
| :--- | :--- | :--- |
| Pitch-black + neon indigo/purple glow blobs | Default modern tech/AI landing look | Feels generic, undermines calibrated neutral-gray color judgment required in a real photo studio. |
| `WDI-INT-002` (Full-screen WebGL preloader) | Memorable for experimental 3D portfolios | Delays busy producers trying to inspect sample work, studio specs, and pricing within 5 seconds; high mobile GPU/a11y risk. |
| `WDI-CMP-004` (Ranked poster carousel + giant outlined numbers) | Energetic for consumer entertainment streaming | Misaligned with commercial bespoke studio craft; obscures photography edges and adds artificial ranking hype. |
| Red scarcity timers / `"1 slot left today!"` (`REF-19` anti-pattern) | Short-term urgency clicks | Erodes luxury/editorial studio trust; replaced with calm availability status and transparent 48-hour hold policy. |
| Infinite auto-scrolling logo marquee & photo carousels | Creates passive motion across the page | Distracts eyes from evaluating real exposure, focus, and color fidelity; replaced with purposeful user-driven contact sheet & lighting slider. |
| Rounded pill buttons (`9999px`) & nested shadow card soup | Friendly consumer app aesthetic | Contradicts sharp optical/darkroom craft language (print borders, crop marks, loupe frames). |
| Separate multi-page auth wall for proofing preview | Mirrors real SaaS app gating | Hides the studio's #1 tech differentiator; keeping an interactive sample proofing room login-free on `/` proves value immediately (`CP-006`/zero-login proof). |

---

## 3. Original Adaptations Invented (`[ADP]` Library Candidates)

| Concept Name | Inspired By (IDs / Principles) | What Is New Here | Extract to `library/` After Shipping? |
| :--- | :--- | :--- | :---: |
| Interactive Contact-Sheet Proofing Sandbox With Coordinate Pins & Loupe Modal | `WDI-LAY-006`, `WDI-INT-008`, `WDI-VIS-013`, `CP-005` | Combines category filtering, client frame-select approvals, clickable art-director retouch coordinate pins, and a Darkroom `<dl>` EXIF/Delta-E Loupe modal inside one zero-login landing section. | `[x]` |
| Calibrated Dual-Polarity Lighting & Optical Grade Pre-Vis Rig | `WDI-LAY-011`, `WDI-LAY-012`, `WDI-TYP-006` | Pairs 4 studio strobe/daylight lighting mood switches with an accessible `clip-path` Raw-Log vs Graded split scrubber and synchronized `<dl>` camera/key-to-fill exposure telemetry over a single photograph. | `[x]` |
