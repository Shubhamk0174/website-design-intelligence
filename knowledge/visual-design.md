# Visual Design Synthesis

> **Status:** Populated from **Batch 1** (12 cross-industry sites; verified
> computed hex/rgb/CSS tokens).

## Verified Findings (Batch 1)

### Color Systems & Polarity Choices
Batch 1 destroys the myth of one "best" palette—exceptional sites span the full spectrum:
- **Near-monochrome obsidian dark:** REF-01 (`#08090a`, `#5e6ad2` whisper indigo + partner tints), REF-04 (`#000`, `#0099ff` surgical accent — *fix `#fff` contrast!*).
- **Cinematic dark + high-drama brand accent:** REF-10 (`#000` + `#E50914` red + magenta/indigo horizon arc).
- **Warm editorial / apothecary paper:** REF-06 (`#fffef2` + `#333` + `#252525` matte footer).
- **Cool architectural light + tonal dark pivot:** REF-02 light design system (`#f8fafd` / `#fff` / `#061b31` / `#533afd` flipping dark solely for Developer band!).
- **Dual-theme engineered neutrality:** REF-03 (`#fff` / `#030712` via CSS Color 4 `lab()`/`oklab()`/`color-mix()`).
- **Studio neutral light + polarity-safe domain shifts:** REF-05 (`#fff`/`#f5f5f7`/`#1d1d1f`, `#0071e3`/`#2997ff`/`#00d959` + `#1d1d1f` ink flip).
- **High-visibility utilitarian light:** REF-08 (`#fff`/`#F7F7F7`/`#222222` + `#FF385C` brand coral CTA), REF-09 (`#fff`/`#f6f5fa`/`#000` + `#f9c935` yellow w/ `#1a1a1a` ink + navy supply band), REF-12 `v6.3.0` (`#fff`/`#f4f8fb`/`#1d70b8` blue + `#0f7a52` green + `#ffdd00` focus fill).
- **Atmosphere & twilight game world:** REF-11 (violet-magenta grid, warm emissive lamps, `#251f2b` plum menu).

### Surfaces, Borders, Shadows & Elevation
- **Zero-shadow hairline language (`WDI-LAY-002`):** `1px` low-alpha rules (`#ffffff0d`/`#ffffff14`, `#1a1a1a`, `#d4dee9`), dashed footer dividers (REF-02), double-hairline footer seam (REF-01), 45° hatched blueprint gutters (`WDI-VIS-002`, REF-03).
- **Multi-layer bevel elevation:** REF-01 secondary pills use 4-stop inset+outer `box-shadow` with zero CSS border.
- **Physical press-bar flatness:** REF-12 `0px` radius + `box-shadow: 0 2px 0 #083d29` (green) / `0 3px 0 #0b0c0c` (feedback).
- **Radius as voice (never random habit!):**
  - `0px` sharp: REF-12, REF-06 (`48px` buttons), REF-10 FAQ bars.
  - `4px` engineered: REF-02 light design system, REF-10 CTAs.
  - `8px` studio crisp: REF-04, REF-07 mobile search (asym `8px`/`12px`).
  - Asymmetric speech-bubble (`full` + `br-none`): REF-09 `Download App` pill.
  - `980px` / `9999px` full pill: REF-05, REF-01, REF-08 CTAs.
- **Frosted glass discipline:** Used purposefully for sticky bars & media pills (REF-05 `44px` `saturate(1.8) blur(20px)`, REF-01 `blur(20px)`, REF-09 `blur(8px)`), never gratuitous card-soup glassmorphism.

### Imagery, Photography & Product Framing
- **Binary format encoding:** REF-01 `/customers` enforces **B&W photo = Video** vs **flat brand swatch = Written story**.
- **Mixed-aspect responsive proof:** REF-04 juxtaposes `16:10` desktop + `9:18` phone frames side-by-side.
- **Hyperlocal authenticity:** REF-09 leads with auto-rickshaws & local attire; REF-02 localizes dashboard mockups to INR/JPY/USD; REF-10 localizes poster art on `/in-hi/`.
- **Zero-photography confidence:** REF-12 (`17` reqs total!) and REF-03 rely on structure, diagrams, and tiny spot marks.
- **Dual-audience annotated UI:** REF-02 pins 1-line SDK calls directly onto translucent product mockups.

### Iconography & Visual Hierarchy Craft
- **Controlled 3D miniature icons:** REF-08 (vertical tabs + curated pills), REF-09 (6 service vehicles), REF-07 (compact tiles) — require bespoke art direction to avoid metaphor drift!
- **Monochrome hairline/isometric line art:** REF-03 bento cards & `/blog` keyboard.
- **Focus state as signature craft:** REF-12 `#ffdd00` fill + `#0b0c0c` base (`WDI-VIS-001`) turns accessibility into unmistakable visual authority.

## Verified Additions (Batch 2)

- **AAA dual-polarity brand inversion (`WDI-VIS-003` enriched, REF-16):** `#9FE870` lime & `#163300` forest (`~9.45:1` AAA) flipping cleanly across Personal/Business/Security without needing extra hues.
- **Multi-chroma tier identity (`REF-20`):** Standard `#1ED760`, Platinum `#F3FF46`, Student `#96F0B6` against `#000`/charcoal — intentional alternative to single-accent minimalism (`WDI-CMP-009`).
- **Semantic mode surface temperature (`WDI-VIS-006`, REF-18):** Cool bone `#f3f4ef` (new retail) vs warm parchment `#EFE8D9` (recommerce sub-brand archive) vs black civic chrome + color-coded action cards.
- **Sub-brand tonal divergence (`REF-21`):** Monochrome broadsheet flips intentionally to saturated `#4D88F9` Games Blue + rounded cards + `slab serif` *(watch `#fff`/`#4D88F9` `3.38:1` contrast!)*.
- **Darkroom gallery matte (`WDI-LAY-006`, REF-23):** `#17171b` edge-lit gallery canvas + sharp `0px` `#1c67e3` download CTA + `4px solid #2491ff` public-sector design system focus ring on `#000`.
- **Zero-asset explanation & lead graphics:** REF-14 `1px` monochrome active-idle timelines (`WDI-VIS-005`); REF-21 inline SvelteKit `newsgraphics` waffle/unit charts (`WDI-VIS-008`).
- **Geometric brand-glyph video masking (`WDI-VIS-007`, REF-20):** Logo silhouette clipping a short muted montage.
- **Print-grade editorial restraint:** REF-13 `"spot illustrations"` B&W illustrations & REF-19 calm `"Homes guests love"` card contrasting urgency-heavy hotel `"Deals"` rows.

## Verified Additions (Batch 3)

- **Native CSS `light-dark()` contrast ladder (`REF-34 design system v4`):** `colorCanvas` `#fff`/`#010205`, explicitly documenting `Low`/`Lower` as non-a11y decorative! swatch-only crimson `#d5001c` strictly swatch-only!
- **Brand-native focus geometry (`WDI-VIS-009`, REF-24):** `2px dashed #000` (`4px` offset) canvas marquee — pairs alongside REF-12 `#ffdd00` fill & REF-28 `#751be9` `3px` ring!
- **Modern CSS color spaces (`WDI-VIS-010`, REF-28 & REF-24):** `color-mix(in oklab, ...)` scroll blends + `color-mix(in oklch, #000, transparent X%)` neutral ramps.
- **High-impact dev & infra graphics:** REF-25 `#146ef5` ASCII corner-dot CLI card (`WDI-VIS-011`); REF-26 `#34d59a` halftone dither + hatched-envelope dot-matrix autoscaling chart (`WDI-VIS-012`); REF-28 pixel-art dev docs.
- **Tactile & luxury color discipline:** REF-30 `#79b928` w/ `#333` reserved strictly for `0px` conversion CTAs; REF-27 metallic tier triplets (`Plus`/`Premium`/`Metal`/`Ultra`/`Private`) + reflective specular glass; REF-32 animal-token palette + `#000437` Eclipse tier; REF-29 `#111`/`#D33918`/`#007D48` zero-chrome restraint; REF-33 obsidian crystal RGB dispersion prism.
- **Shape grammar contrast:** REF-26 intentionally pairs `9999px` pill CTAs (`#34d59a`) with `0px` sharp utility controls/cards/search; REF-28 uses `48px` rounded-sheet chapter overlaps.

## Verified Additions (Batch 4)

- **Gallery neutrality & editorial framing:** `WDI-LAY-014` (`#F8F8F8`, `#f7f6f5`, `zinc-100`, `#000`/`#fff` mats); `WDI-VIS-016` (`#ffcc00` `0px` structural punctuation); `WDI-VIS-017` (`38` team signatures on `#0b0b0b` + torn `torn-edge.svg`).
- **Distinctive SaaS / AI signatures (zero neon-purple-gradient slop!):** REF-35 documentary photo + floating `.webm` UI collage (`WDI-VIS-013`) & `#f7f5f2` coconut paper; REF-36 constant 3-layer selective-illumination stack diagram (`WDI-VIS-014`) + `#5ffa74` on `#05080f`; REF-37 cursor-reactive spectral dots framing stark `#fff`/`#121317` (`WDI-VIS-015`); REF-44 `#ffe01b` brand yellow + `#e7b75f` warm ochre footer + black-ink color-block cards; REF-45/REF-45 successor warm cream `#fbfaf6` sunlit leaf shadows.
- **Tactile button depth without heavy shadows (`WDI-CMP-012` `derived`):** REF-44 hard offset bottom shadow (`0 3.25px 0 #231e15`) vs REF-43 `1px` inset hairline micro-bevel pills (`#017c6e` on `#f7f6f5`).
- **Contrast hacks to avoid:** REF-38 adding `text-shadow: 0 0 3px rgba(0,0,0,0.72)` onto white-on-`#2189ff` buttons instead of darkening the blue fill!
