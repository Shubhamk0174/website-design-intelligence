# Interaction & Motion Patterns Synthesis

> **Status:** Populated from **Batch 1** (12 cross-industry sites). Only motion
> actually observed live or verified in CSS/DOM is recorded; unmeasured timings
> remain labeled in each site's `analysis.md`.

## Verified Findings (Batch 1)

### Micro-Interactions & Control Feedback
- **Measured UI easing benchmarks `[OBS]`:**
  - REF-01: `100–250ms` `cubic-bezier(.25, .46, .45, .94)` (`ease-out-quad`), zero bounce.
  - REF-08: `--motion-standard-curve-animation-timing-function: cubic-bezier(0.2, 0, 0, 1)` (`100–300ms`).
  - REF-02 light design system: `0.3s cubic-bezier(0.25, 1, 0.5, 1)` (buttons, gated `no-preference`); `0.24s` nav.
  - REF-05: `0.32s` flyout (`0.08s` delay, `translateY(-4px→0)`); `240ms` locale bar.
  - REF-10: `250ms` button hover (`0ms` tap press!), modal `opacity 100ms + transform 533ms cubic-bezier(0.32, 0.94, 0.6, 1)`.
  - REF-09: `150ms` subtle opacity transitions.
  - REF-12: `--duration: 0s` — radical zero-motion determinism.
- **Honest affordance signaling:** REF-01 illuminates circular `→` solely on clickable bento cards; REF-09/REF-01/REF-12 validate forms inline with crisp state cues (watch `cursor: default` on REF-09 buttons!).
- **Keyboard shortcut discoverability:** REF-01 changelog footer tooltip **`Toggle theme [T]`**; REF-03 `Ctrl K` DocSearch badge (note: hide desktop keycap hint on mobile touch screens!).

### Scroll-Based & Storytelling Choreography
- **Sticky split-pane contextual inspector (`WDI-INT-001`):** REF-04 updates right-hand agent prompt, undo log, and code diff as left-column chapters scroll.
- **Accordion-deck showcase slider (`WDI-INT-003`):** REF-02 expands active story wide beside 7 tapered vertical spines.
- **Single-variable manipulative bento toys:** REF-03 lets visitors drag breakpoint rulers, wipe light/dark sliders, and inspect live easing tracks directly on `/` (needs keyboard `role="slider"` parity!).
- **Tokenized scroll reveals w/ opt-out:** REF-05's `StaggeredFadeIn` (`0.15` stagger, `30px` lift, `0.7s`/`0.9s`) gated under `html.no-reduced-motion` (avoid hiding near-fold headings at `opacity: 0`!).
- **Spatial continuity preloader (`WDI-INT-002`):** REF-11 expands a glowing spotlight aperture around the exact same vehicle from loading into live 3D play.

### Navigation, Transitions & Disclosure
- **3-stage morphing search pill (`WDI-CMP-003`):** REF-08 expands active CDP, morphs circular icon → labeled `Search` pill, collapses on scroll, then docks price + `Reserve` into PDP header.
- **Bidirectional card↔map pin sync (`WDI-INT-004`):** REF-08 inverts map price pill `#fff` → `#222222` on card hover; mobile stacks map + draggable sheet (cluster colliding pins + label markers!).
- **Mutual-exclusion FAQ accordions:** REF-10 `250ms` single-open `#2D2D2D`/`#414141` rows with `+` → `×`.
- **Accessibility-first focus-returning modals:** Verified live on REF-01 mobile dialog, REF-05 Search overlay, REF-09 `Download App` modal, and REF-10 poster preview (`Escape` returns focus cleanly to trigger!).

### Loading, Skeleton & State Transitions
- **Universal Pause/Play controls:** REF-05 (`/`, `/iphone/`, `/environment/`), REF-07 (`gwm-window-layout` video hero), and REF-10 (`/in/title/` muted trailer) prove auto-playing loops must expose tactile user control.
- **Silent failure warnings observed:** Aggressive lazy-loading left blank `"Download Now"` boxes on REF-09 fast scroll and blank dark square before REF-11's `map-night.webp` arrived; duplicate `?cb=1` preloads doubled downloads on REF-11; `WebGPU Device Lost` lacked fallback recovery.

## Verified Additions (Batch 2)

- **Additional measured UI easing benchmarks `[OBS]`:**
  - REF-19: `--bui_animation_press: 0.12s cubic-bezier(0.2, 0, 0.4, 0.8)` (`transform`).
  - REF-20 design system: `--design system-shortest-3: 0.15s cubic-bezier(.3, 0, 0, 1)`.
  - REF-18 `.btn`: `0.2s cubic-bezier(.235, 0, .05, .95)`.
  - REF-21 focus outlines: `0.1s ease-out` gated inside `prefers-reduced-motion: no-preference`.
- **Pauseable live-media & `prefers-reduced-motion` standard (`WDI-INT-005` `derived`):** REF-23 live-verified `prefers-reduced-motion: reduce` auto-pausing `hero-loop.mp4` + flipping `aria-pressed`; REF-13 Pause/Resume demo controllers; REF-16 pauseable live FX rate table w/ timestamp; REF-20 `Pause video` on glyph mask *(reserve non-overlapping mobile safe zone!)*.
- **On-demand compare mode (`WDI-INT-006`):** REF-19 keeps SRP cards checkbox-free until `Compare properties` switch toggles ON.
- **Muted video boxed captions (`WDI-INT-007`):** REF-21 inline video player pairs dateline stamp + white boxed captions + right-edge circular controls.
- **Documentary photo caption trigger (`WDI-INT-008`):** REF-18 corner camera icon toggles photographer/subject/location overlay.
- **Caution — uncleaned kinetic patterns:** REF-17 rolling digit odometer `Buy at ₹883` exposes 30 raw digits to screen readers unless wrapped `aria-hidden="true"`; REF-21 ticker fade temporarily dropped contrast to `1.02–1.03:1`; REF-23 `Escape` failed to close `Multimedia` dropdown.

## Verified Additions (Batch 3)

- **Additional measured UI easing benchmarks `[OBS]`:**
  - REF-24: `180/250/400ms`, `ease-out` (`Pause` `keyshortcuts="Space"`; reload `reduced-motion` honored).
  - REF-28: `0.15s cubic-bezier(0.4,0,0.2,1)` buttons; native CSS `animation-timeline: view()` (`oklab` blends!).
  - REF-25: Fibonacci timing scale (`150/300/450/750/1200/1950/3150ms`), `inoutquad`/`inoutcubic`/`inoutquart`.
  - REF-27: `100/200/300/450/900ms`, `cubic-bezier(0.15,0.5,0.5,1)`, toast bounce `(0.175,0.885,0.21,1.65)`.
  - REF-31: `200ms cubic-bezier(0.4,0,0.2,1)` headings, `300ms` sticky header.
  - REF-34: `.25s cubic-bezier(.25,.1,.25,1)` design system buttons; `1200ms` counter gated `no-preference`.
  - REF-30: `0.5s cubic-bezier(.38,1,.44,1)` header slide.
- **New Batch 3 patterns:** REF-27 `90°` collapsible comparison rails (`WDI-INT-009`), REF-28 inline prose sentence tabs (`WDI-INT-010`), REF-31 href-rewriting `Pickup now`/`Schedule later` pill (`WDI-INT-011`), REF-33 `desktop/basic/mobile` WebGL & audio manifest (`WDI-INT-012`), REF-32 `4px` physical bottom-lip press (`WDI-CMP-012`).
- **Batch 3 motion warnings:** `prefers-reduced-motion: reduce` ignored by **REF-29**, **REF-30**, and **REF-26** hero loops; **REF-28**, **REF-25**, **REF-27**, and **REF-31** omitted Pause controls on looping media/carousels; REF-27 comma-less `transition:` collapsed to `0s`; REF-24 animated Fortune 500 stat froze mid-count at `45%` beside `95%`.

## Verified Additions (Batch 4)

- **Additional measured UI easing benchmarks `[OBS]`:**
  - REF-36: `0.2s cubic-bezier(0.4,0,0.2,1)`.
  - REF-38: hero `opacity .5s, transform 1.5s cubic-bezier(0,0.18,0.07,1)`, CTA `.2s`, GNB `.5s`.
  - REF-44: tactile pill spring **`0.3s cubic-bezier(0.5,2.5,0.7,0.7)`** (`translateY(-1.625px)` + `0 3.25px 0 #231e15`), explicitly gated `@media (prefers-reduced-motion: no-preference)`.
  - REF-39: **`125ms`** highlighter-sweep underline (`background-size`), `350ms` carousel bezier.
  - REF-43: **`80ms ease-out`** inset pills + native CSS **`REF-01()` spring tokens** (`--spring-bounce` `700ms`, `--spring-soft` `500ms`).
  - REF-41: `0.15s`; REF-42: `100–300ms` restrained utility curves.
- **New Batch 4 interactions:** REF-35 `checkbox "Enable animation"` marquee pause (`WDI-INT-005`), REF-36 slider+spinbutton + REF-45 `--pill-x`/`--pill-w` sliding mock switcher (`WDI-INT-001` `derived`), REF-40 9×3 palette filter (`WDI-INT-014`) + abortable typeahead, REF-43/REF-42 adaptive hover D / persistent touch M card actions (`WDI-INT-015` `derived`), REF-41 lazy `Sections` tab (`WDI-INT-016`), REF-39 highlighter-sweep (`WDI-INT-013`).
- **Overlay & motion warnings:** REF-41 **`22` `.mp4` streams w/ zero posters/pause buttons**; REF-45 successor autoplay HLS w/o pause; REF-40/REF-39/REF-35 `Escape` failing to close hover/tab mega-menus; REF-44/REF-36/REF-38 floating chat covering open mobile drawers!
