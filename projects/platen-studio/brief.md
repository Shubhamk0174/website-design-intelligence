# Project Design Brief: Platen Studio

- **Project Slug:** `platen-studio`
- **Date:** 2026-12-22
- **Status:** `phase-2-direction`

---

## Phase 1 — Project Understanding

- **Purpose & objective:** Design and build a flagship Next.js landing page for **Platen Studio** (`platen.studio`, Indiranagar, Bengaluru) that attracts commercial, editorial, architectural, and portrait clients while concretely demonstrating the studio's physical craft and proprietary **website & client-workflow technology** (live tethered proofing, lighting/grade pre-vis, transparent online quoting, real-time stage hold booking, calibrated asset delivery).
- **Business / product context:** Brands and art directors increasingly choose studios not just for strobes and cycloramas, but for frictionless digital production—remote approvals, pixel-accurate retouch notes, honest upfront pricing, instant booking holds, and calibrated multi-format asset exports.
- **Target audience(s) & device/network context:**
  - *Primary:* Brand creative directors, agency producers, architects, fashion/product founders, and independent art buyers (desktop `1440×900` during vendor shortlisting; mobile `390×844` when reviewing links on set or in transit).
  - *Secondary:* Remote stakeholders approving frames during live shoots and photographers renting daylight stages.
  - *Trust barriers:* Hidden overtime/GST fees, sluggish post-shoot proofing chains (WhatsApp/Drive chaos), color drift between monitor and print, ambiguous hold/cancellation policies.
- **Primary user journeys (start → goal):**
  1. *Evaluate craft & tech:* Hero Split-Lead → Test Stage Pre-Vis lighting/grade slider → Inspect live interactive Proofing Contact Sheet (filter, select, view retouch coordinate pin) → Check studio hardware ledger.
  2. *Estimate & hold a shoot:* Scroll to Quote Estimator → Configure format, duration, stage & crew add-ons → Review transparent subtotal + `18% GST` + cancellation cutoff → Open **Hold a Studio Date** drawer → Pick stage/slot & submit validated demo request.
  3. *Verify studio fit:* Compare Stage A vs Stage B & technical specs → Read client outcomes → Browse concise FAQ → Jump straight to booking or copy pre-shoot spec sheet JSON.
- **Required pages / routes:** Single cohesive high-craft flagship landing page (`/`) in Next.js App Router with deep hash-linked sections (`#previs`, `#proofing`, `#spaces`, `#tech`, `#pricing`, `#faq`), plus clean `/llms.txt` machine-readable studio spec sheet (`CP-010`, `CP-018`) and accessible client booking drawer.
- **Required functionality & interactive flows:**
  - Accessible sticky header with anchor links + single primary `Hold a Date` CTA + mobile drawer (`Escape` + focus return + `inert` handling).
  - Split-Lead photo-essay hero with `Photography Caption` corner toggle (`WDI-INT-008`) showing camera/lens/lighting metadata.
  - Interactive **Stage Lighting & Grade Pre-Vis Lab** (4 lighting setups, `Before / After` draggable optical grading split slider with full keyboard `range` support, live `<dl>` exposure telemetry).
  - Interactive **Live Client Proofing Portal Demo** (category filter chips with URL-hash sync option, click-to-select frames with live select counter, interactive retouching coordinate pins with popover comments, modal **Darkroom Loupe View** with camera EXIF/Delta-E ledger + `Escape` focus restore).
  - **Studio Spaces & Tech Pipeline** showcase (Stage A Daylight Cyclorama vs Stage B Darkroom / Grading Bay, 4-stage capture-to-archive workflow timeline with copyable studio spec sheet / `llms.txt` preview).
  - **Transparent Shoot & Stage Quote Estimator** (monumental `tabular-nums` display numerals, duration/stage/add-on toggles, live `18% GST` breakdown, exact backend-computed cancellation date, pass-through state directly into the Hold drawer).
  - **Hold a Studio Date Drawer** (date/slot availability picker, validated form fields with proper `<label>`s & error states, honest demo-mode receipt summary so nothing falsely claims a live email was sent).
  - Accessible FAQ accordion (`<details>` or controlled button ARIA).
- **Content & media requirements:** 100% original copy (zero lorem ipsum) and **8 bespoke studio photographs** generated locally into `public/images/` for cohesive art direction, zero broken external URLs, and true aspect-ratio matching.
- **Brand identity, voice & emotional target:**
  - *Tactile & optical*, not sterile corporate SaaS
  - *Precise & candid*, not hype-driven or discount-loud
  - *Warmly hospitable*, not aloof art-gallery gatekeeping
  - *Technologically fluent*, not neon-cyberpunk gimmickry
- **Technical constraints:** Next.js (App Router, TypeScript), React, Tailwind CSS v4 (or clean CSS Modules + custom properties — centralized semantic tokens), `next/font/google` (`Instrument Serif`, `DM Sans`, `IBM Plex Mono`), zero heavy unused runtime bundles, static/client islands kept lean, WCAG 2.2 AA baseline, `prefers-reduced-motion` support, responsive from `320px` to `1920px`.
- **Accessibility target:** WCAG 2.2 AA minimum across both darkroom (`#111113`) and cotton-paper (`#F6F3EC`) surface polarities; `≥ 4.5:1` normal text, `≥ 3:1` large text/UI borders, visible `:focus-visible`, keyboard-only operable sliders/modals/drawers, semantic `<dl>` ledgers, descriptive `alt` text, `aria-live="polite"` dynamic counters.

### Missing-Info Gate
- **Confirmed facts:** Photo studio landing page; attract clients; showcase studio website/tech features; user invited agent to choose compelling features; must use `website-design-intelligence` skill; must be built in Next.js.
- **Open clarifying questions for user:** None blocking delivery (real studio name, city, rates, and live email/booking backend were left open to creative direction).
- **Explicit temporary assumptions (labeled):**
  - `[ASSUMPTION]` Original fictional brand **Platen Studio** based in **Indiranagar, Bengaluru**, pricing in **INR (`₹`)** with Indian number formatting (`Intl.NumberFormat('en-IN')`) and transparent `18% GST`.
  - `[ASSUMPTION]` Booking hold drawer operates as a self-contained interactive client-side demo with an honest confirmation receipt (no fabricated backend webhook).
  - `[ASSUMPTION]` Client testimonials and studio metrics are clearly illustrative demo fixtures representing realistic Bengaluru commercial studio scale.

---

## Phase 2 — Design Direction & Anti-Homogenisation Audit

### 2.1 Recent Projects Check (`projects/index.md`)
- **Last 3–5 project fingerprints:** None yet (`projects/index.md` had 0 entries prior to `platen-studio`).
- **Deliberate divergences for this project:** Established a distinctive **dual-polarity archival proofing house** baseline (matte neutral `#111113` darkroom ↔ warm `#F6F3EC` cotton rag paper, `0px–2px` sharp print geometry, `Instrument Serif` + `DM Sans` + `IBM Plex Mono`, safelight vermilion structural punctuation). Avoids the cliché AI-slop dark-purple-gradient SaaS look AND avoids generic flat white wedding-template photography sites.

### 2.2 Three Distinct Direction Options

| Attribute | Direction A: Warm Daylight Contact Sheet | Direction B: Obsidian Darkroom Workbench | Direction C: Dual-Polarity Archival Proofing House (Chosen) |
| :--- | :--- | :--- | :--- |
| Positioning / mood | Serene print-magazine studio | Technical color-lab engineering console | Balanced hospitality + D50 optical-grade tech studio |
| Palette polarity & logic | All-light `#F5F2EB` paper + black ink | All-dark `#0A0A0B` + cool cyan accents | Matte `#111113` darkroom for imagery/tools ↔ `#F6F3EC` warm paper for reading/pricing/booking |
| Typography voice | Heavy serif + humanist sans | Single grotesque + dense mono | `Instrument Serif` (voice) + `DM Sans` (UI/prose) + `IBM Plex Mono` (camera/telemetry ledgers) |
| Layout / density / grid | Open editorial gallery, sparse | Tight hairline bento dashboard | Split-Lead hero → full-bleed tools → open hairline ledgers & split estimator |
| Hero concept | Full-bleed sunlit lookbook | Giant headline over UI screenshot | 50/50 Split-Lead photo-essay (`#111113` lock + full-bleed portrait + caption toggle) |
| Imagery / visual language | Bright film grain & pastel linen | Moody dark strobe macros only | Cohesive medium-format mix (architectural daylight, luxury glass, moody portrait, basalt macro, real stage spaces) |
| Motion posture | Very calm paper fades | Sharp springy console transitions | Crisp optical `160–280ms` deceleration, interactive scrubbing sliders, `prefers-reduced-motion` static parity |
| Key strength | Warm & artistically calm | Unmistakably tech-driven | Photographs pop optically in darkroom bands while rates, specs & booking stay effortless on warm paper |
| Key trade-off / risk | Weakens "studio tech" perception & darkroom contrast | Dark-fatigue on pricing & forms; risks SaaS-template feel | Requires strict polarity-safe token discipline (`CP-002`) so contrast holds on both surfaces |

- **Chosen direction:** **Direction C — Dual-Polarity Archival Proofing House.** A photo studio is literally two physical rooms: the calibrated **darkroom / viewing booth** (where light, grain, and color grade are judged honestly) and the sunlit **cyclorama / client table** (where producers plan schedules, review call-sheets, and sign off quotes). Alternating `#111113` and `#F6F3EC` maps directly to those two real rooms—never arbitrary striping!
- **Cliché trap avoided (`knowledge/context-matrix.md`):** Avoided both the *Developer/SaaS cliché* (pitch-black void + neon indigo glow blobs + 3-col icon bento soup) and the *Photography-template cliché* (empty full-screen hero slideshow + microscopic cursive serif + zero pricing/tech transparency).

### 2.3 Design Token & System Spec (Locked Before Code)

- **Color roles & verified contrast pairs (`[data-surface="dark"]` & `[data-surface="paper"]`):**
  - *Darkroom surface (`dark`):* `--bg: #111113`, `--bg-elevated: #1A1A1E`, `--bg-sunken: #0B0B0D`, `--line: rgba(246, 243, 236, 0.14)`, `--line-strong: rgba(246, 243, 236, 0.28)`.
    - `--ink: #F5F2EB` (~`16.8:1` on `#111113`)
    - `--ink-muted: #B6B1A6` (~`8.6:1` on `#111113`)
    - `--ink-subtle: #948F85` (~`5.7:1` on `#111113` — passes AA everywhere!)
    - `--accent-ink: #FF7857` (~`7.2:1` on `#111113`)
    - `--accent-fill: #D94526`, `--accent-on-fill: #FFFFFF` (~`4.7:1` — verified AA!)
    - `--status-live: #4FD18B` (~`9.9:1` on `#111113`)
  - *Archival Cotton Paper surface (`paper`):* `--bg: #F6F3EC`, `--bg-elevated: #FFFFFF`, `--bg-sunken: #ECE7DC`, `--line: rgba(24, 23, 21, 0.14)`, `--line-strong: rgba(24, 23, 21, 0.30)`.
    - `--ink: #181715` (~`16.1:1` on `#F6F3EC`)
    - `--ink-muted: #524E46` (~`7.4:1` on `#F6F3EC`)
    - `--ink-subtle: #68635A` (~`5.2:1` on `#F6F3EC` — passes AA!)
    - `--accent-ink: #B33018` (~`5.8:1` on `#F6F3EC` — passes AA!)
    - `--accent-fill: #B33018`, `--accent-on-fill: #FAF8F4` (~`6.0:1` — verified AA!)
    - `--accent-rule: #D94526` (non-text structural rules & `2px` ticks only, `≥ 3.6:1` UI graphics)
    - `--status-live: #157A4B` (~`4.9:1` on `#F6F3EC`)
  - *Focus ring:* `2px solid var(--accent-ink)` with `3px` offset (`--bg` buffer) — sharp `0px` corners echoing a negative frame / optical crop marquee.
- **Typography (`next/font/google`, `display: "swap"`):**
  - Display: `Instrument Serif` (400 regular + italic), optical editorial contrast, tight tracking (`-0.02em` at `clamp(2.75rem, 5.5vw, 5.25rem)`), `line-height: 1.02`, `text-wrap: balance`.
  - Body & UI: `DM Sans` (400, 500, 600, 700), base `16px`, prose measure `≤ 62ch`, `line-height: 1.58`.
  - Telemetry / Ledger: `IBM Plex Mono` (400, 500), `11.5px–12.5px` uppercase eyebrows (`letter-spacing: 0.16em` mobile → `0.2em` desktop), `font-variant-numeric: tabular-nums` on every price, date, coordinate, exposure, and frame number.
- **Spacing, grid & container widths:** Fluid outer gutters `clamp(1.25rem, 4vw, 3.5rem)`, max content width `1400px` (`max-w-[1400px]`), section vertical cadence `clamp(4.5rem, 8vw, 7.5rem)`, shared `1px` architectural hairline dividers instead of nested shadow boxes.
- **Radius, borders & elevation philosophy:** Sharp `0px`–`2px` archival print edges across buttons, image plates, ledgers, inputs, and drawers. Zero blurred box-shadow stacks; elevation is communicated exclusively via surface polarity shift (`#111113` ↔ `#1A1A1E` or `#F6F3EC` ↔ `#FFFFFF`) and `1px` rules.
- **Motion budget:** Compositor-only (`transform`, `opacity`, `clip-path` on interactive split slider), crisp deceleration `cubic-bezier(0.2, 0, 0, 1)`, `160–280ms` for interactive state switches; **no** scroll-blocking hijacks, **no** `opacity: 0` trapped sections waiting on JS; full `@media (prefers-reduced-motion: reduce)` parity disabling non-essential transitions and decorative pulses.
