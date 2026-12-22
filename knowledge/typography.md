# Typography Synthesis

> **Status:** Populated from **Batch 1** (12 cross-industry sites; every font name,
> size, weight, tracking, and OpenType value verified via `get_css_styles` &
> `list_network_requests`).

## Verified Findings (Batch 1)

### Pairing & Voice Archetypes
- **Single-family optical grotesque discipline (`WDI-TYP-003`):**
  - REF-01: `Inter Variable` (`510`/`590`/`680`, `"cv01", "ss03"`) + `technical mono` (`"cv01", "ss02"`).
  - REF-05: `SF Pro Display` + `SF Pro Text` + `SF Pro Icons`.
  - REF-08: `custom variable sans` (`"DRKM" 0`, `"salt"`).
  - REF-12: `civic grotesque` (2 WOFF2 files: `bold` + `light`, `font-display: fallback`).
  - REF-09: self-hosted `Noto Sans` (includes Devanagari `U+900-97F` + `₹` `U+20B9`).
- **Display/UI pairing:** REF-04 (`geometric display sans` `-0.04em` `"ss02"` + `Inter Variable` `"opsz"` matched to size + `Input Mono` / `JetBrains Mono`).
- **Editorial serif + precision grotesque:** REF-06 (`humanist serif` `31px` + `neo-grotesque` / `neo-grotesque medium`) — warm print apothecary register.
- **Multi-register switching (`WDI-TYP-004`):** REF-01 jumps from `Inter` product chrome to monumental `128px` `editorial display serif` serif strictly on `/method`.
- **Hand-lettered expressive pairing:** REF-11 (`hand-lettered display` `50px` headers + rounded `rounded sans` `20px` body + `playful sans`).
- **Tech/docs sans + mono:** REF-03 (`InterVariable` `"cv02", "cv03", "cv04", "cv11"` + `technical mono` `"ss02", "zero"` slashed zero); REF-02 light design system (`variable grotesque` `"ss01"` + `monospace`).

### Scale, Rhythm & Hierarchy Systems
- **Measured Desktop → Mobile `h1` range (notice massive contextual diversity!):**
  - REF-01 `/`: `44px` → `24px` (with inverted **`72px` closing H2**!)
  - REF-02 `/in`: `48px` (wt `300`, `lvh`-clamped!) → `34px` (clause pruned!)
  - REF-04 `/`: `54px` (`-0.04em`) → `36px`
  - REF-05 `/iphone/`: `80px` (`/` Hero H2 `56px` → `32px`)
  - REF-03 `/`: **`96px`** (`-0.05em`) → `36px`
  - REF-10 `/in/`: `56px` → `32px`
  - REF-12 `/`: `64px` → `40px`
  - REF-09 `/`: `48px` → `32px`
  - REF-01 `/method`: **`128px`** serif manifesto!
- **Tracking curve rule (`[DER]`):** Tight negative tracking on large display (`-0.015em` to `-0.05em`), loosening toward neutral/slightly positive at subheads & mobile (`+0.002em` to `+0.011em`). **Never** pinch small uppercase eyebrows negative (REF-01 `/method` `-0.013em` pitfall).
- **Body size & measure:** REF-12 keeps **`19px/25px`** on *both* desktop and mobile (`max-width: 640px`); SaaS/docs hover at `14–18px` (`624–672px` reading spine); REF-06 sets a too-tiny `12px` root `body` relying on component overrides.

### Editorial, Documentation & Technical Reading
- **Inline two-tone light heading (`WDI-TYP-001`):** REF-02 light design system `300`-weight `#061b31` + inline `#64748d` continuation.
- **Literal backtick inline code & mono kickers:** REF-03 docs (`technical mono` `12px` uppercase `+0.1em` kicker, literal `` `grid-cols-subgrid` ``).
- **Living system-state micro-caption (`WDI-TYP-002`):** REF-03 monospace captions live-reflecting active theme/breakpoint classes.

### Display & Numeric Treatments
- `font-variant-numeric: tabular-nums` + `"ss01"` on changelog dates (REF-01); slashed zero `"zero"` on dev docs (REF-03).
- `text-box: trim-both cap alphabetic` for optical cap-height alignment on headers/buttons (REF-01 `/pricing`, REF-02 light design system buttons).
- Optically hung opening curly quotes (`quotes: "“" "”" "‘" "’"`) on partner quote cards (REF-01); negative left optical indent (`-2px` desktop / `-1px` mobile) on large H1s.
- **Common font hygiene failures caught live:** Duplicate variable + static webfont loads (REF-10); CSS reset dropping brand font inside modals (REF-10); unpreloaded/faux-bold `700` (REF-06); `Arial` fallback on desktop `#navbar` (REF-07); unused preloaded fonts (`handwritten font`, `legacy sans` warnings); `display=block` invisible-text risk (REF-11).

## Verified Additions (Batch 2)

- **Five-voice editorial hierarchy (`WDI-TYP-005`, REF-21):** Blackletter masthead + `editorial serif` (bold/italic news, `200`-wt display) + `condensed editorial serif` (Opinion) + `reading serif` (`20px/30px` in `600px` body!) + `slab display` (`44px` `900` section fronts) + `gothic sans` (`10–11px` uppercase `0.1em`).
- **Wide-tracked monospace ledger (`WDI-TYP-006`, REF-23):** `DM Mono` `11.2px`, wt `500`, **`letter-spacing: 3.5px`**, uppercase (note `db-mono` folder typo!).
- **Calm dark engineering display (`WDI-TYP-007`, REF-14):** `geometric sans` wt **`400/450`**, **`-0.06em`**, `#ededed` on `#000`, `tabular-nums`.
- **Ultra-extended variable width (`WDI-TYP-003` enriched, REF-20):** `custom variable title grotesque` **`94.4px`** D / `40px` M, wt `900`, **`font-stretch: 156.25%`**; Newsroom pairs `Wide ↔ Narrow` (`98px` Narrow uppercase).
- **Additional verified Batch 2 pairings:** REF-13 (`neo-grotesque` + `editorial serif`), REF-18 (`10px` root, `brand sans` + `editorial serif` serif), REF-17 (`inter_extra_bold` `27px` price; faux-bold risk on `16px` `h1`), REF-19 (`Avenir Next` system stack vs `Blue Sans`/`BookingBold.woff` split).
- **Additional Batch 2 font hygiene warnings:** REF-20 Newsroom loading **12 static font files** (use 1 variable `wdth`+`wght` file!); REF-21 leaking `ad-slab.woff` + `legacy sans` via ad stack on desktop HP; REF-21 `/subscription` dropping `georgia, serif` fallback; REF-20 Svelte retaining retired `legacy grotesque`.

## Verified Additions (Batch 3)

- **Single-file multi-axis variable mastery (`WDI-TYP-008`, REF-24):** `7c42ed55...woff2` serves **both** `custom variable sans` (`wdth 96–98`, `wght 320–330`) AND `custom variable mono` (`MONO 100`)!
- **Script-aware variable loader (`WDI-TYP-009`, REF-32):** `custom rounded variable sans` (`100–900`) + `feather` auto-swapping on `["ru","uk","vi"]` + lazy `Noto Sans Math` *(vs Ghost blog leaking eager `cjk-display.ttf`!)*.
- **Monumental light-weight numeral anchors (`WDI-TYP-010` `derived`):** REF-30 `155px w400` (`4.5/5`) + REF-34 `72px w400 lh:1` (`4.1 s`, `294 km/h`).
- **Two-tone leads (`WDI-TYP-001` `derived`):** REF-24 adds `30px` `#000` + OKLCH `54%` muted inline continuation to REF-02's `300`-wt template.
- **Additional Batch 3 scales (`WDI-TYP-003` enriched):** REF-28 `custom variable grotesque` (`1` `.woff2`, `300/330/450/550`, `96px` D / `56px` M), REF-25 `custom optical sans` (`opsz 100/24/20`, `79.5px` D / `46.25px` M), REF-31 `geometric display sans` (**positive** `+0.25–0.38px` display vs `-0.05px` body, `120px` dev hero), REF-29 `condensed display sans` (`72px / 0.9 / -0.5px`!), REF-27 `geometric grotesque` (`87.57px` `-2.08px`), REF-26 `Inter` `w400` `-0.04em` `indent-24` + `technical mono`.
- **Batch 3 font/numeric warnings:** **Zero `tabular-nums`** on REF-27 FX/prices, REF-34 `4.1` / `INR 2,11,29,000`, REF-30 prices, REF-31, & REF-26 `$16/mo` card hero! REF-33 loads **0 `.woff2`** (`.woff` only!) + faux-bold `700` on mobile `h1` & archive `h4`; REF-27 preloads 3 unused legacy `Inter` files; REF-30 forces `font-family ... !important` + `* { word-break: keep-all; }`; REF-26 downloads unsampled `esbuild`.

## Verified Additions (Batch 4)

- **New typographic archetypes:**
  - **Editorial single-weight grotesque (`WDI-TYP-013`, REF-42):** `neutral grotesque` **`w400`**, `24px` `h1`, `-0.4px` everywhere — museum-label timelessness *(subset weights instead of 8 eager `.woff2`!)*.
  - **Article-only serif progressive loading (`WDI-TYP-012`, REF-39):** `5` sans `.woff2` on hubs → adds `long-form reading serif` (`18px/32px`) strictly on articles.
  - **Obsidian highlighter word-mark (`WDI-TYP-011`, REF-36):** `wide geometric display` `64.8px w800` `85%` leading + purple highlight blocks + `geometric sans Mono` *(fix `letter-spacing: -2%` & `font-family: var(--font-body)` bugs!)*.
  - **Zero-webfont gallery speed:** REF-41 (`0` `.woff2`, inline `Georgia` on `/` `h1` only) & REF-43 (`0` `.woff2`, `Inter, system-ui`).
- **Notable scales & variable axes (`WDI-TYP-003`/`004` enriched):** REF-37 **`custom variable sans` signature `w450`** (`opsz 8..144`, `ROND 0..100`, `--9xl: 148px`); REF-45 **`variable editorial serif [-10]`** `65.8px` (`ls: -0.057em`) + `neo-grotesque` + **`100cqw`** container-scaled captions; REF-44 **`high-contrast editorial serif`** italic yellow punch + `brand sans` *(legacy `legacy sans` still loaded!)*; REF-35 `display grotesque` `66.24px` + `UI grotesque` *(raw `.scss` loaded!)*; REF-40 **`tight grotesque` `.ttf` (`126.73px`)**; REF-38 naked `px → vw` (`768–1440px`, add `clamp()` floor!).
