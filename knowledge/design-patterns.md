# Design Patterns — Layout & Composition Synthesis

> **Status:** Populated from **Batch 1** (12 cross-industry sites; 24 library
> elements promoted). Load specific `library/layouts/` or `library/components/`
> entries via `scripts/library_search.py` when building.

## Verified Findings (Batch 1)

### Hero & Opening Compositions
- **Interactive product-first hero (compact H1):** REF-01 caps `<h1>` at `44px` so the playable OS-aware workspace composer fills the first viewport—saving `72px` for the closing band (REF-01).
- **Statement + live utility front door:** REF-12 (`64px` H1 + search + 6 exit shortcuts, 0 photos, 17 reqs) and REF-09 (dual Pickup/Drop autocomplete + yellow `Book Ride`) put the core task straight above the fold.
- **Editorial framing / release proscenium:** REF-01's homepage-only light-frame takeover shell (`WDI-LAY-001`) turns a launch banner into deliberate matting; REF-02 uses a sweeping living ribbon with `lvh`-clamped two-tone `h1`.
- **Parallel merchandising / social-commerce hero:** REF-07's 4.5-card rounded portrait video carousel (`gwm-window-layout`) replaces monolithic rotating sliders.
- **Cinematic / experimental immersion:** REF-10's angled collage + curved luminous horizon divider; REF-11's spotlight aperture micro-diorama (`WDI-INT-002`).
- **Editorial conversion discipline:** REF-04 opens with compact H1 + live editor preview + `Connect with` AI icons; REF-05 stacks 3 calm studio hero bands with white gutters.

### Grid Systems, Asymmetry & Density
- **Hairline-joined zero-gap grids (`WDI-LAY-002`):** Shared `1px` dividers across REF-01, REF-04, REF-02, and REF-03 — eliminates nested card soup.
- **Outer framing rails:** REF-02 (`#f8fafd` margins + `1px` vertical rails + selective sunburst bleed) and REF-03 (45° diagonal-hatched gutters, `WDI-VIS-002`).
- **Adaptive density by page intent:** REF-08 shifts seamlessly across 7-col discovery carousel (`2 lines`) → 5-col region SRP → 2-col split-map city SRP (`5–6 lines`); REF-02 separates executive pricing summary from deep catalog (`WDI-LAY-004`).
- **Fixed calm reading measure:** REF-12 (`960px` container, `640px` prose), REF-03 docs (`672px` reading spine), REF-01 (`624px` prose / `736px` `/method`).

### Feature & Product Presentation
- **Multi-tier pricing archetypes (4 proven approaches):**
  1. Quiet borderless columns, inverted pill on target tier — REF-01 (`/pricing`).
  2. Non-jumping cycle toggle w/ in-place dimming + sticky matrix header — REF-04 (`/pricing`).
  3. Searchable scroll-spy catalog w/ spine-accented cards — REF-02 (`/in/pricing`, `WDI-LAY-004`).
  4. Chromatic gradient tier progression radio matrix — REF-10 (`Step 1 of 3`).
- **Split sticky showcases:** REF-04's contextual Agent Inspector (`WDI-INT-001`) and REF-05's stepped Buy configurator (`WDI-UXP-001`).

### Navigation & Footer Structures
- **Icon-free typographic mega-menus:** REF-02 (`Products` by pillar; `Solutions` by 4 lenses) and REF-01 (`Plan → Build → Review → Other`) eliminate noisy icon walls.
- **Dual-link + expandable-button nav (a11y safe):** REF-06 pairs category `<a>` with dedicated flyout `<button>` (avoids hover-only traps).
- **Compact glass nav vs full-width utility bar:** REF-05 (`44px` frosted glass), REF-03 (`57px` w/ version pill + `Ctrl K`), REF-12 (`62px` `#1d70b8` blue push-down menu), REF-09 (`88px` sticky).
- **Mobile drawer upgrades:** REF-02 pins **dual thumb-zone CTAs** at bottom; REF-05 collapses 60 footer links into **11 accordions**; REF-09 separates Customer vs Captain store badges & terms across footer.

## Verified Additions (Batch 2)

- **Open broadsheet hairline grid (`WDI-LAY-005`):** REF-21 uses double horizontal nav rules, `1px` anchor bars, and vertical dividers (`2/3 + 1/3` + `2×2` Opinion sub-grid) with zero card boxes; `600px` centered article col.
- **Darkroom gallery layout (`WDI-LAY-006`):** REF-23 `#17171b` asset viewing room + `~435px` `<dl>` provenance/download rail.
- **2×2 portrait PDP gallery (`WDI-LAY-007`):** REF-17 shows 4 large simultaneous portrait angles + `+N` overflow tile instead of tiny hover rails.
- **Sticky stacked pillar deck (`WDI-LAY-008`):** REF-15 recedes 4–6 product sheets cleanly with scroll-spy tab highlight *(use ONE nav bar!)*.
- **Zero-wall root redirect:** REF-20 redirects even zero-cookie `REF-20` straight to the playable `open.REF-20` container-query app shell.
- **Pricing catalog evolutions (`WDI-LAY-004` `derived`):** REF-13 2-group job-to-be-done super-card + pull-quote fill; REF-14 3-col cap + sticky `Search feature...` matrix; REF-16 lifecycle-grouped fees (`Registering/Sending/Spending/Holding`); REF-20 tier-tinted cards w/ prepaid `"One-time payment"` (`WDI-CMP-009`).
- **Editorial footer craft:** REF-18 pill-prioritized `Need Help?` column + screen-reader hotline; REF-23 federal accountability trio (`Page Last Updated / Page Editor / Responsible Official`); REF-15 inline regulatory lines inside mega-menus.

## Verified Additions (Batch 3)

- **Dark-to-light chapter polarity cadence (`WDI-LAY-012` `derived`):** REF-26 (`#000 ↔ #e4f1eb` mint), REF-30 (`#000` lab ↔ `#fff` retail), REF-34 (`#fff ↔ #010205`), REF-31 (`#000` → regional transit panorama bridge → `#fff`).
- **Rounded-sheet stacking (`WDI-LAY-010`, REF-28):** `48px` top radii + inset hairline overlap across dark chapters.
- **Persona-lens hero marquee (`WDI-LAY-009`, REF-25):** Inline role switcher pairing tiny UI vignettes + ROI cards.
- **Scene-adjustable `65/35` configurator (`WDI-LAY-011`, REF-34):** Parallel `fuzzy search` rail + `Adjust scene` Day/Night studio popover + `shareable build code` (contrasts REF-05's REF-01 steps!).
- **Sector-grouped client `<dl>` matrix (`WDI-LAY-013`, REF-33)** & **case-study 3-col hairline meta strip (`WDI-CMP-015`)**.
- **Pricing matrix advances (`WDI-LAY-004` enriched):** REF-24 column-scoped billing toggle + product-icon legend + default-expanded FAQs; REF-25 inline bandwidth/session `<select>` dropdowns; REF-28 calm dark cards + 10 collapsed accordions; REF-27 `90°` collapsible vertical rails (`WDI-INT-009`) & `3-over-2` dark footer plan bento.

## Verified Additions (Batch 4)

- **Neutral matte gallery archetypes (`WDI-LAY-014` `derived`):** All 4 curated galleries converge on quiet monochrome chrome — REF-40 (`#F8F8F8`, zero resting titles), REF-41 (`#000`/`#fff` mat), REF-42 (`zinc-100` `@container`, `2-up → 13×3-up` zero orphans), REF-43 (`#f7f6f5`, `2:3` WebP crops).
- **Paired desktop-mobile specimen views (`WDI-LAY-019` `derived`):** REF-41 (D+M + lazy `Sections` tab) and REF-42 (unframed flat D+M contact sheet, zero fake device bezels).
- **Specialized layouts:** REF-35 grid-to-peek mobile carousel (`WDI-LAY-015`), REF-37 2×3 interactive docs surface previewer (`WDI-LAY-016`), REF-39 50/50 L/R-alternating SplitLead photo-essay (`WDI-LAY-017`), REF-45 1:1 concept-mapping migration grid (`WDI-LAY-018`), REF-38 `sticky top` D ↔ `fixed bottom` M buy bar (`WDI-UXP-001`).
- **Pricing matrix contrast:** REF-44 reverses anchoring (`Premium → Standard → Essentials → Free`) + sticky `"Find my plan"` quiz bar; REF-36 URL-syncs `?cloud=&region=` + slider/spinbutton sidebar; REF-35 syncs `?billing=monthly`.
