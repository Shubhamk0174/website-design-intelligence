# Common Good Practices (Level A)

> **Purpose:** Preserve practices verified across **≥ 2 independent reference
> sites** that genuinely improve usability, comprehension, accessibility,
> performance, or aesthetic coherence.
>
> **Status:** **18** verified `[DER]` entries across **45** cross-industry
> websites (Batch 1: 12; Batch 2: 11; Batch 3: 11; Batch 4: 11 — **34** `complete`, **9**
> `partial`, **2** `blocked`). Every entry passed the **Popularity ≠ Quality Gate** in
> [../workflows/two-level-analysis-and-synthesis.md](../workflows/two-level-analysis-and-synthesis.md).

## Verified Common Good Practices

### CP-001 — Variable/Optical Typography With Scale-Tuned Tracking & Numeric Alignment `[DER]`
- **What it is:** Using a single variable or optical-size family with intermediate weights (`510`/`590`), non-linear size tracking (negative on large display, neutral/positive on small & mobile), `text-wrap: balance` on headings, `tabular-nums` on prices/dates, and optional `text-box: trim-both cap alphabetic` on tight UI headers/buttons.
- **Why it works:** Eliminates heavy weight jumps (and dark-mode halation), stops loose billboard headlines, aligns metrics vertically, and trims webfont payload to 1–2 `.woff2` files.
- **Demonstrated by:** REF-01, REF-05, REF-08, REF-02, REF-03, REF-09 (`Noto Sans` multi-script).
- **User problem solved:** Instant scannability, optical polish, and crisp readability across desktop and phone without font bloat.
- **Where appropriate:** Virtually every production web app, SaaS, marketplace, fintech, docs, and retail site.
- **Where NOT appropriate:** Do not copy tight negative body tracking (e.g. REF-05's `-0.022em` on `SF Pro Text`) onto wider fonts; verify `text-box-trim` fallbacks on older browsers; avoid single-sans flatness on brands requiring expressive serif contrast (`WDI-TYP-004`).
- **Implementation approach:** Self-host open-licensed variable `.woff2` (`font-display: swap`), pair `--font-size` with explicit `--line-height` and `--tracking` tokens, apply `tabular-nums` on numeric UI.
- **Related library IDs:** `WDI-TYP-003`, `WDI-TYP-001`
- **Confidence:** High (6 independent `[OBS]` sites via `get_css_styles` & network logs).

### CP-002 — Polarity-Safe Semantic Color Tokens & Luminance-Matched Ink `[DER]`
- **What it is:** Naming tokens by *role* (`--surface`, `--ink`, `--accent-fill`, `--accent-on-fill`) so accent luminance shifts and foreground ink flips automatically whenever surface polarity changes (light vs dark vs bright sub-brand hue)—paired with solid fallback backgrounds beneath transparent hero overlay text.
- **Why it works:** Prevents Batch 1's single most widespread defect: reusing one accent hex everywhere and breaking WCAG AA contrast (REF-04 `#fff`/`#0099ff` `2.99:1`; REF-03 light mode `#00a6f4`/`#fff` `2.7:1`; REF-01 `#62666d`/`#08090a` `3.45:1`; REF-06 invisible `#fffef2` header on `403` hero image).
- **Demonstrated by:** REF-05 (`#0066cc`→`#2997ff`; `#00d959`→`#1d1d1f` ink), REF-09 (`#f9c935`→`#1a1a1a`), REF-02 (light design system `.light-ds-mode--light`), REF-01 (`[data-theme]` tokens).
- **User problem solved:** Effortless legibility across light, dark, and brand-colored bands in daylight or low brightness.
- **Where appropriate:** Universal across all multi-surface, themed, or hero-overlay websites.
- **Where NOT appropriate:** None (just avoid mid-form contrast inversions that disorient task completion).
- **Implementation approach:** Scope CSS custom properties by `[data-theme]` / `.surface-*`, test *every* muted & accent pair automatically against `≥ 4.5:1` (`≥ 3:1` large text/UI), and set an opaque fallback `background-color` behind overlay text/media.
- **Related library IDs:** `WDI-VIS-003`, `WDI-VIS-001`
- **Confidence:** High (4 independent `[OBS]` passes + 5 `[OBS]` counter-example failures).

### CP-003 — Shared-Hairline Architectural Grids With Honest Affordance `[DER]`
- **What it is:** Grouping dense capability sets, pricing columns, or jump indexes inside one container divided by shared `1px` low-alpha hairlines (zero nested card borders or drop-shadow soup)—showing directional arrows (`→`) strictly on navigable items.
- **Why it works:** Cuts visual noise in half (one divider instead of two facing card edges) and prevents "dead click" frustration on static/roadmap tiles.
- **Demonstrated by:** REF-01, REF-04, REF-02, REF-03.
- **User problem solved:** Lets buyers scan 3–10 capabilities quickly without visual clutter or mystery clickability.
- **Where appropriate:** Dev tools, B2B SaaS, fintech platforms, pricing matrices, design-system hubs, index pages.
- **Where NOT appropriate:** Warm organic consumer brands, drag-and-drop widget boards, or high-glare mobile retail needing chunky card bounds.
- **Implementation approach:** CSS Grid `gap: 1px` on hairline background color; tie arrow icon rendering strictly to presence of `href`.
- **Related library IDs:** `WDI-LAY-002`, `WDI-VIS-002`
- **Confidence:** High (4 independent `[OBS]` sites across dark and light polarities).

### CP-004 — Progressive Mobile Simplification (Preserve Readability Over Shrinking) `[DER]`
- **What it is:** Rather than shrinking complex desktop demos, multi-column navs, or wide matrices down to illegible `350px` blurs, purposefully simplify, crop, stack, rotate, or substitute them on `<768px` (e.g., REF-01 right-edge mockup crop + peeking quote strip; REF-04 static mobile previews lifting A11y `76 → 91`; REF-02 bottom `Navigate to:` bar + rotated top card caps; REF-10 `文A ▾` icon locale `<select>`; REF-05 11-accordion footer).
- **Why it works:** Protects mobile text legibility, touch target ergonomics, scroll budget, and runtime performance simultaneously.
- **Demonstrated by:** REF-01, REF-04, REF-02, REF-05, REF-10, REF-07.
- **User problem solved:** Fast, comfortable comprehension on `390px` phones without pinch-zooming or endless micro-text walls.
- **Where appropriate:** Any site showcasing dense desktop software, multi-tier matrices, rich footers, or 6+ navigation links.
- **Where NOT appropriate:** Never prune legally/pricing-critical disclaimers, and **keep source-of-truth copy synchronized** (avoid REF-04's desktop `GPT 6.1 Sol` vs mobile `Opus 4.8` drift!).
- **Implementation approach:** Use `<picture>` / responsive view swaps backed by a single data model, `overflow-x: auto` snap strips for peeking rows, and `<details>`/accordion `<button>`s for dense footers.
- **Related library IDs:** `WDI-LAY-004`, `WDI-INT-001`, `WDI-INT-004`
- **Confidence:** High (6 independent `[OBS]` sites).

### CP-005 — Accessible Overlays, Escape Focus Return & SR-Disambiguated Repeated Actions `[DER]`
- **What it is:** Pairing native `<button>`/`<dialog>` overlays with Escape-key dismissal that restores focus to the triggering control, `aria-live="polite"` status announcements (autocomplete counts, copy confirmation, pricing updates), and contextual screen-reader suffixes *after* visible text (`"Yes this page is useful"`, `"Add to cabinet [Product]"`, `"Copy prompt: …"`).
- **Why it works:** Prevents disorienting keyboard resets, announces silent dynamic updates to blind users, and disambiguates repeated card/row controls while keeping visual UI terse (and preserving WCAG 2.5.3 Label in Name).
- **Demonstrated by:** REF-12 (`100/100`), REF-09 (`100/100`), REF-05 (Search + 6 configurator live regions), REF-10 (preview modal), REF-04 (`/agents/` copy buttons), REF-06 (card suffixes), REF-01 (mobile dialog).
- **User problem solved:** Effortless keyboard, screen-reader, voice-control, and AI-agent navigation across interactive sites.
- **Where appropriate:** Universal baseline across all interactive websites.
- **Where NOT appropriate:** Never prepend hidden text *before* visible label (breaks voice control), and never forget `inert` on off-screen panels (caused REF-07 drawer tree duplication & REF-05/REF-10 `aria-hidden-focus`).
- **Implementation approach:** Native `<dialog>` or focus-trapped modal saving `document.activeElement`, `aria-live="polite"` atomic status region, `.sr-only` suffix appended after visible label.
- **Related library IDs:** `WDI-VIS-001`, `WDI-UXP-002`, `WDI-UXP-004`
- **Confidence:** High (7 independent `[OBS]` sites).

### CP-006 — Upfront Cost, Constraint & Trust Transparency Beside Primary Action `[DER]`
- **What it is:** Placing real costs, fee-inclusive totals, eligibility blockers, delivery ETAs, seller/warranty disclosures, or live-event ad notes directly adjacent to the conversion trigger—paired with expandable breakdowns instead of late-checkout surprises.
- **Why it works:** Eliminates drip-pricing abandonment and wasted multi-step form submissions while building durable institutional trust.
- **Demonstrated by:** REF-12 (`£102`/`£14` + preflight blockers), REF-08 (`Prices include all fees` + breakdown popover + crossed-out absent alarms), REF-07 (`Inclusive of all taxes`, pincode ETA, seller/7-icon trust strip), REF-02 (live catalog pricing).
- **User problem solved:** Answers *"What will I really pay, when do I get it, and do I qualify?"* before asking for commitment.
- **Where appropriate:** Ecommerce, travel/marketplaces, public services, fintech, SaaS, B2B checkout/onboarding.
- **Where NOT appropriate:** Avoid dumping 6 simultaneous price/lease models + 9 footnote glyphs inside one card (REF-05 configurator warning!) or withholding device limits behind an entry anchor (REF-10 `₹149` mobile-only caveat!).
- **Implementation approach:** Anchor total price + 1-line key constraint inline; move secondary math/bank offers to a lightweight disclosure popover (`target ≥ 24×24px`!).
- **Related library IDs:** `WDI-LAY-003`, `WDI-LAY-004`, `WDI-UXP-001`
- **Confidence:** High (4 independent `[OBS]` sites across civic, retail, travel, fintech).

### CP-007 — URL-Backed Navigation, Shareable Filters & Context-Preserving Modals `[DER]`
- **What it is:** Backing category tabs, sector filters, installation stacks, and search queries with real `<a href>` routes or synced URL params/hashes, and preserving scroll/filter context when previewing items (in-page preview modal, desktop new-tab comparison, or sticky scroll-spy).
- **Why it works:** Lets buyers share filtered views with teammates, bookmark stack-specific setup guides, use browser Back reliably, and evaluate 3–5 candidates without losing their place.
- **Demonstrated by:** REF-01 (`/customers/<sector>` routes), REF-03 (`/docs/installation/<stack>` tabs + `/partners#<cat>`), REF-07 (desktop new-tab PDP), REF-10 (in-page preview modal), REF-12 (deep search links).
- **User problem solved:** Multi-stakeholder B2B sharing, repeat developer reference, and painless product comparison.
- **Where appropriate:** Case-study directories, docs, marketplaces, search results, multi-path onboarding.
- **Where NOT appropriate:** Never force new tabs on mobile web; don't style *query-resetting* links identically to *additive facet toggles* (caught on REF-07 `"75%"` chip!).
- **Implementation approach:** Use clean route segments or query strings for filters; sync header search inputs from URL params (unlike REF-08 PDP reset!).
- **Related library IDs:** `WDI-LAY-004`, `WDI-CMP-002`
- **Confidence:** High (5 independent `[OBS]` sites).

### CP-008 — Purposeful Motion Discipline With `prefers-reduced-motion` & Explicit Pause `[DER]`
- **What it is:** Keeping interactive UI transitions crisp and fast (`100–320ms`, deceleration curves like `ease-out-quad` / `cubic-bezier(0.2, 0, 0, 1)`), gating non-essential reveals/transitions behind `prefers-reduced-motion: no-preference`, and putting tactile Play/Pause buttons on every auto-playing hero, video card, or looping carousel.
- **Why it works:** Confirms state changes smoothly without delaying reading, exhausting GPUs, or triggering vestibular discomfort.
- **Demonstrated by:** REF-05 (`html.no-reduced-motion` + universal Pause pills), REF-02 (light design system `no-preference` gating), REF-01 (`100–250ms` deceleration), REF-08 (`cubic-bezier(0.2, 0, 0, 1)`), REF-07 (Pause/Play/Replay), REF-10 (`no-preference`), REF-12 (`--duration: 0s`), **Batch 2:** REF-23 (live-verified `prefers-reduced-motion: reduce` auto-pausing MP4 + `aria-pressed` flip!), REF-13 (Pause/Resume across looping demos), REF-16 (pauseable live FX table + timestamp), REF-20 (`Pause video` on glyph hero), REF-21 (`no-preference` focus transitions).
- **User problem solved:** Fast, calm responsiveness that respects user agency and motion sensitivity.
- **Where appropriate:** Universal baseline across all websites with motion or media.
- **Where NOT appropriate:** Never hide near-fold `<h2>`s at `opacity: 0` pending JS (REF-05 scroll-reveal flicker risk!), and never place a floating Pause circle directly over mobile legal copy (REF-20 bug!).
- **Implementation approach:** Animate `transform`/`opacity` only; wrap decorative choreography in `@media (prefers-reduced-motion: no-preference)`; mount visible Pause/Play `<button aria-pressed>` inside a reserved safe zone on all auto-playing loops & live-updating feeds (`>5s` WCAG 2.2.2).
- **Related library IDs:** `WDI-INT-001`, `WDI-INT-002`, `WDI-INT-003`, `WDI-INT-005`, `WDI-INT-007`
- **Confidence:** High (12 independent `[OBS]` sites).

### CP-009 — Single-Source Cross-Stack Governance (Preventing Multi-Stack Drift) `[DER]`
- **What it is:** Driving brand tokens, navigation/footer legal entities, locale routing, accessibility CI, and HTTPS checkout links from **one canonical shared package/config** across marketing, docs, app shells, stores, and regional sub-properties.
- **Why it works:** **Batch 1 + 2's #1 systemic real-world failure mode** across **12+ flagship websites**: multiple concurrent frontend stacks ship contradictory legal footers, broken tokens, dropped a11y fixes, insecure `http://` links, and conflicting locales (REF-15 3+ stacks & **4 live CIN footers**!; REF-16 4 stacks leaking **UK FCA on `/in/pricing/`**!; REF-20 3+ stacks UK `"Centre"` vs US `"Center"` + `http://` Platinum links!; REF-17 `batman-returns` → legacy `#2874f0` SRP A11y `51` → PDP; REF-19 `Avenir Next` vs `Blue Sans`; REF-21 TPL vs `pz-*` vs ad-font leak; REF-23 `www` JS errors vs clean `science.REF-23`).
- **Demonstrated by (counter-evidence & lessons):** REF-02 (3 stacks), REF-16 (4 stacks), REF-15 (3+ stacks), REF-20 (3+ stacks), REF-17 (2 stacks), REF-13 (2 stacks), REF-19 (2 stacks), REF-21 (3 stacks), REF-23 (2 stacks), REF-05, REF-07, REF-04.
- **User problem solved:** Consistent regulatory accuracy, predictable accessibility/keyboard navigation, unified currency/locale behavior, and cohesive brand trust across an entire funnel.
- **Where appropriate:** Any product operating >1 web app, CMS, docs portal, subdomain, or regional storefront.
- **Where NOT appropriate:** Small single-app static sites; note intentional *visual* mode switching (`CP-012`) is good—it's **unmanaged engineering drift** that breaks trust!
- **Implementation approach:** Publish versioned shared header/footer/legal JSON + CSS token package + automated cross-route Lighthouse/axe/link-scheme CI gate.
- **Related library IDs:** `WDI-VIS-003`, `WDI-VIS-006`
- **Confidence:** High (12 independent `[OBS]` flagship sites).

### CP-010 — Dual-Audience Human + AI/Agent Discoverability & Clean Accessibility Trees `[DER]`
- **What it is:** Shipping clean semantic HTML accessibility trees alongside lightweight machine-readable entrypoints (`/llms.txt`, `.md` route twins via `Accept: text/markdown`, and structured prompt/CLI/MCP docs) so both humans and AI agents operate the site reliably without brittle scraping.
- **Why it works:** **15+ inspected flagship pages dropped to `Agentic Browsing: 0`** from tiny fixable defects (unnamed mobile hamburger/search/Quick Add buttons, `<form role="region">`, invalid `role="div"`, `role="feed"` > `button`, Lottie `<g aria-label>`, empty stretched `<a>` tags, `aria-hidden-focus`). Meanwhile REF-12 (`/` D+M), REF-09 (`/` D+M), REF-08 (`/` D), REF-15 (`/` D + `/docs/home`), REF-23 (`/` D + NIAC), REF-21 (article), and REF-16 (`/` M) proved **`100/100` is completely achievable**!
- **Demonstrated by:** REF-14 (`REF-14/.md`), REF-15 (`/docs/home` Agentic `100`, CLI/MCP/`llms.txt`), REF-02 (`llms.txt`), REF-12 (`100`), REF-23 (`/` D `100`).
- **User problem solved:** Accurate screen-reader, voice-control, and AI-agent navigation + lower token waste for developer/research workflows.
- **Where appropriate:** Universal HTML/ARIA baseline; `.md` twins & `llms.txt` especially valuable for docs, SaaS, developer tools, pricing, and public-service sites.
- **Where NOT appropriate:** Never treat `.md` twins as an excuse to ship inaccessible HTML—and check mobile **separately** (REF-23 `/` scored `100` D → `0` M; REF-18 `50` D → `0` M!).
- **Implementation approach:** Gate PRs on `axe-core` + `button-name` + `link-name` + `agent-accessibility-tree` at **both** `1440×900` and `390×844`; emit `.md` twins from the same CMS graph as HTML.
- **Related library IDs:** `WDI-UXP-003`, `WDI-UXP-004`, `WDI-UXP-005`
- **Confidence:** High (23-site cross-batch Lighthouse `13.8.0` evidence!).

### CP-011 — Radical Honesty, Anti-Self-Bias & Policy Transparency Beside Decisions `[DER]`
- **What it is:** Earning skepticism-breaking trust directly at the decision point through verifiable specificity and candor: honest competitor ranks (even `#2`), concrete cancellation/renewal dates, prepaid alternatives, candid durability caveats, absent-feature indicators, commission disclosures, and unvarnished critical reviews.
- **Why it works:** Outperforms urgency theater and dark-pattern anchoring (`₹3,200 → ₹2,534` locked Genius teasers, `#d4111e` scarcity, `AD` badge `1.57:1` next to self-audit PDF) by resolving buyer doubt honestly before checkout.
- **Demonstrated by:** REF-16 (ranks `#2` + lifecycle fees), REF-18 (pilling caveat + 2-star-first + `Shop Used`), REF-19 (`Free cancellation before <date>` + commission disclosures), REF-20 (`One-time payment` + renewal math), REF-08 (crossed-out absent alarms), REF-12 (disqualifiers).
- **User problem solved:** Cuts buyer's remorse, drip-pricing shock, return rates, and greenwashing/autopay distrust.
- **Where appropriate:** Fintech, travel, ecommerce, consumer subscriptions, public services, B2B pricing/comparison tables.
- **Where NOT appropriate:** Ensure UI promises stay strictly synchronized with backend policy (avoid REF-19 `"No prepayment"` vs `"INR 10 pre-authorisation"` and `"no hidden fees"` vs `+18% GST`!).
- **Implementation approach:** Bind dates/rates/fees to the exact backend calculation/refund engine; separate calm policy text from destructive red error tokens.
- **Related library IDs:** `WDI-CMP-005`, `WDI-UXP-006`, `WDI-UXP-009`, `WDI-CMP-008`
- **Confidence:** High (6 independent `[OBS]` sites across 5 industries).

### CP-012 — Semantic Mode-Shifting Surfaces Inside One Brand Shell `[DER]`
- **What it is:** Deliberately shifting surface temperature, accent hue, and/or display font voice—while locking core header/footer/focus chrome—to signal distinct user *modes* (commerce vs archive/recommerce vs literary editorial vs civic activism vs playful utility vs developer docs).
- **Why it works:** Helps multi-pillar platforms feel both unified and cognitively legible—ensuring essays never look like banner ads and playful games never dilute serious broadsheet authority.
- **Demonstrated by:** REF-18 (`#f3f4ef` bone retail / `#EFE8D9` parchment used / serif journalism / black civic), REF-21 (monochrome broadsheet vs `#4D88F9` Games), REF-16 (`#9FE870` lime vs `#163300` forest AAA), REF-20 (`#000` app / tier triad / `Wide↔Narrow` Newsroom), REF-01 (`Inter` → `editorial serif` `/method`), REF-02 (light light design system → dark dev chapter).
- **User problem solved:** Immediate orientation across diverse content/task genres without fragmented microsites.
- **Where appropriate:** Multi-pillar brands spanning >2 distinct workflows (shop + resale + journal, news + games, product + manifesto + docs).
- **Where NOT appropriate:** Small single-purpose apps where extra mode themes look random or inflate font payloads; always verify contrast inside **every** mode (REF-18 `#fff`/`#0096b0` failed `3.5:1`; REF-21 `#fff`/`#4D88F9` failed `3.38:1`!).
- **Implementation approach:** Scope CSS variables under `[data-mode="..."]` swapping 3–4 surface/font tokens while holding grid, nav, footer, and focus rings invariant.
- **Related library IDs:** `WDI-VIS-006`, `WDI-TYP-004`, `WDI-TYP-005`, `WDI-VIS-003`
- **Confidence:** High (6 independent `[OBS]` sites across 5 industries).

### CP-013 — Native Dual-Theme & Optical-Axis Token Engineering (`light-dark()`, `oklab`, `opsz`) `[DER]`
- **What it is:** Shipping modern CSS Level 4/5 primitives—`light-dark()` contrast ladders, `color-mix(in oklab, ...)` neutral/chapter ramps, single-file multi-axis variable `.woff2` fonts (`wght`/`wdth`/`opsz`/`MONO`), and explicit `script-aware` fallbacks—to stay lightweight, perceptually uniform, and contrast-safe across themes.
- **Why it works:** Drops font requests to `1` `.woff2` (REF-24, REF-28), prevents muddy sRGB gradients (REF-28 Editions), and documents decorative-only low-contrast tokens explicitly (REF-34 design system `v4.12.0`).
- **Demonstrated by:** REF-24 (`1` `.woff2` `sans`+`mono`, `oklch` ramp), REF-28 (`1` `.woff2` `300/330/450/550`, `oklab` scroll blends), REF-25 (`opsz 100/24/20` + `clamp()`), REF-34 (`light-dark()` ladder), REF-32 (`ru/uk/vi` swap + lazy Math).
- **User problem solved:** Razor-sharp cross-device optical fidelity, low cold-load font cost, and predictable dual-theme contrast.
- **Where appropriate:** Universal foundation for modern production design systems.
- **Where NOT appropriate:** Test `oklab` / `animation-timeline: view()` midpoints under `@supports` fallbacks and never skip `tabular-nums` on animated metrics (missed on REF-34, REF-30, REF-27, REF-26 hero!).
- **Implementation approach:** Gate scroll-driven blends with `@supports` + `prefers-reduced-motion: no-preference`; keep one self-hosted variable `.woff2` with `unicode-range` lazy subsets.
- **Related library IDs:** `WDI-TYP-008`, `WDI-TYP-009`, `WDI-VIS-010`, `WDI-VIS-003`
- **Confidence:** High (5 independent `[OBS]` flagship sites).

### CP-014 — Dark-to-Light Semantic Chapter Pacing `[DER]`
- **What it is:** Alternating pure dark chapters (`#000000`/`#010205`/`#18191b`) with crisp light or tinted bands (`#ffffff`/`#e4f1eb` mint) deliberately by *job*—dark for cinematic awe, engineering depth, or urgency; light for reading, pricing, retail grids, or trust—sometimes bridged by a localized panorama (`REF-31`).
- **Why it works:** Eliminates dark-mode or white-wall monotony while signaling cognitive mode shifts instantaneously.
- **Demonstrated by:** REF-26 (`#000 ↔ #e4f1eb` mint), REF-30 (`#000` lab ↔ `#fff` retail), REF-34 (`#fff ↔ #010205`), REF-31 (`#000` → regional transit bridge → `#fff`), REF-02 (light light design system ↔ dark dev).
- **User problem solved:** Sustained scannable energy across long flagship product pages without card-soup clutter.
- **Where appropriate:** Multi-chapter product flagships, hardware DTC, two-sided platforms, cloud/AI infra.
- **Where NOT appropriate:** Avoid sudden polarity jumps inside urgent single-task forms or dense reading articles; verify contrast inside **both** polarities (REF-26 `#797d86` failed on `#e4f1eb`!).
- **Implementation approach:** Scope CSS variables under `[data-surface="dark|light|mint"]` so text never flashes white-on-white pre-hydration (`REF-34` lesson!).
- **Related library IDs:** `WDI-LAY-012`, `WDI-VIS-003`, `WDI-VIS-006`
- **Confidence:** High (5 independent `[OBS]` sites across 5 industries).

### CP-015 — Single-Source Pricing, Localization & Agent-Ready Content Truth `[DER]`
- **What it is:** Binding every visible metric, trial length, tax label, regulatory entity, currency digit grouping, and machine-readable twin (`llms.txt`, `.md`, `SKILL.md`, `MCP`) to **one canonical backend data graph**—plus gating deployments on automated cross-locale/scheme checks.
- **Why it works:** Batch 3 exposed **alarming real-world contradictions** even at trillion-dollar scale: REF-28 **`$1.6T` vs `$1.1T` GMV** + mixed lakh/Western digits + US foreign deposit insurer on `/in/pricing`; REF-31 India **`"calls 911"`**, **`foreign delivery promo`** (while `regional delivery subdomain` = `410`!), **`+91` 11-digit phone**; REF-34 **`"incl. VAT"` vs `"Including GST"`**; REF-32 **`1 WEEK` vs `4 WEEKS`** & **`30.3M` vs `18.5M`**; REF-30 **`₹2,704 × 24` EMI mismatch**; REF-27 **`/en-LT/`** on UK Pricing & **`£1.1947` vs `1.19730`**; REF-26 **`$0.002/hr` vs `$1.50/mo`**; REF-25 **`monday`→`client-a.svg`**!
- **Demonstrated by (counter-evidence & leaders):** REF-24 (`developers.REF-24/llms.txt`), REF-26 (`/.well-known/mcp/docs-server-card.json` + `.md`), REF-28 (`SKILL.md` + `REF-28 dev-docs llms.txt`), REF-25 (`llms.txt` + `Content-Signal:`), plus drift lessons from all 11 Batch 3 sites.
- **User problem solved:** Prevents broken legal compliance, safety-number errors, distrust-inducing math contradictions, and stale AI-agent answers.
- **Where appropriate:** Universal engineering requirement for any multi-page, multi-locale, or agent-facing website.
- **Where NOT appropriate:** None (just avoid embedding unauthenticated mutating POST instructions inside public `.md` files — REF-26 `branching.md` caution!).
- **Implementation approach:** Derive UI copy, FAQs, trial timelines, `.md` twins, and `llms.txt` from shared typed constants + run automated link-scheme (`https://`), locale, and `alt`-asset CI tests.
- **Related library IDs:** `WDI-UXP-005`, `WDI-CMP-011`, `WDI-UXP-010`, `WDI-UXP-011`, `WDI-UXP-012`
- **Confidence:** High (**11 / 11** Batch 3 sites supplied concrete live evidence!).


### CP-016 — Neutral Matte Framing for Heterogeneous User Content `[DER]`
- **What it is:** Stripping brand hues, gradients, drop shadows, and competing badges out of multi-author gallery/showcase chrome (`#F8F8F8` / `#f7f6f5` / `zinc-100` / `#000`), framing diverse entries with uniform aspect ratios (`4:3`, `2:3`) and optional `@container` matte padding plus 1-row minimal attribution.
- **Why it works:** All **4 / 4** curated galleries inspected in Batch 4 independently converged on neutral matte framing so neon, editorial, brutalist, and white-on-white submissions coexist without visual clash or dating the container.
- **Demonstrated by:** REF-40 (`#F8F8F8`, zero card titles at rest), REF-41 (`#000`/`#fff` rounded mat), REF-42 (`zinc-100` `@container`, `neutral grotesque` `w400`), REF-43 (`#f7f6f5` warm stone, `2:3` WebP crops).
- **User problem solved:** Prevents platform chrome from overpowering, homogenising, or visually clashing with showcased work.
- **Where appropriate:** Design galleries, portfolios, multi-vendor marketplaces, asset libraries, user-generated showcases.
- **Where NOT appropriate:** Brand-expressive landing pages, news feeds requiring bold headline scannability at rest, or tabular SaaS workspaces.
- **Implementation approach:** Reserve chromatic accents strictly for active states/single indicators; ensure badges remain ≥`4.5:1` (`REF-40 DEV 2.24:1` & `REF-41 #777 4.11:1` pitfalls!) and clearly separate paid `Sponsor` slots (`REF-43` feed-blending caveat).
- **Related library IDs:** `WDI-LAY-014`, `WDI-LAY-019`, `WDI-TYP-013`
- **Confidence:** High (4 / 4 independent curated galleries).

### CP-017 — Device-Appropriate Media, Action Visibility & Mobile Handoff `[DER]`
- **What it is:** Adapting CTAs, asset framing, control placement, and action persistence intentionally by hardware class — switching desktop binary downloads to `"Send to desktop"` / store links on phones, repositioning hero play buttons off wordmarks, swapping hover-only card actions to persistent touch controls, collapsing heavy filter clouds on `390px`, and reserving responsive aspect crops (`portrait` hero on mobile; `sticky top` D ↔ `fixed bottom` M buy bars).
- **Why it works:** Desktop-centric installers, hover-only save icons, tiny landscape crops, and `112px` fixed footer bars turn mobile visits into dead-ends, whereas hardware-honest adaptation preserves conversion and readability without duplicating entire apps.
- **Demonstrated by:** REF-37 (`Send to desktop`, bottom-right play btn), REF-45 (`Send desktop download link`, drops `112px` bar), REF-42 (hover D / persistent touch M, collapsed filter), REF-35 (grid→peek carousel, dropped mood photos), REF-39 (minimal top bar + dual-CTA drawer tray), REF-38 (`sticky top` D ↔ `fixed bottom` M buy bar + portrait hero).
- **User problem solved:** Eliminates mobile dead-ends, hover traps, viewport-eating chrome, and illegible text-over-photo collisions.
- **Where appropriate:** Cross-device SaaS, dev tools, galleries, e-commerce configurators, media publishers.
- **Where NOT appropriate:** Avoid silent route removal (`REF-41` omitted `Submit` on mobile!) or extreme media over-fetching (`REF-41` `10` `.mp4` on mobile; `REF-42` `1920×1200` on `390px` DPR 3).
- **Implementation approach:** Keep route parity across viewports, move persistent mobile card buttons below artwork (never covering corner CTAs), and size image `srcset` caps sensibly by CSS layout width.
- **Related library IDs:** `WDI-UXP-014`, `WDI-LAY-015`, `WDI-INT-015`, `WDI-CMP-019`, `WDI-UXP-001`
- **Confidence:** High (6+ independent `[OBS]` sites across 5 industries).

### CP-018 — Pre-Deploy Governance for Agent Artifacts, Overlay Z-Index & Production Leaks `[DER]`
- **What it is:** Automated CI validation covering (a) UTF-8 `charset`, non-stub content, size budgets, and populated table cells for `/llms.txt` & `.md` twins; (b) strict z-index layer tokens keeping modal dialogs/mobile drawers strictly **above** third-party chat/consent widgets; and (c) automated scans blocking internal Jira/editor tags, compliance notes, dev console logs, and unlocalized ad campaigns from production DOM/ARIA.
- **Why it works:** Batch 4 proved that flagship organizations now leak embarrassing internal artifacts directly into live users' screens, screen readers, and AI agents: REF-44 (`"5. CTA proximity: ..."` + `[INTERNAL-TAG]`/`[EDITOR-TAG]` ARIA tags + `871+` reqs), REF-35 (`281.6 KB` mojibake `llms.txt` + client-side A/B overlay `269` console msgs), REF-37 (`44.8 KB` mojibake `llms.txt` + blank `.md` capability cells), REF-41 (unedited docs starter theme `/llms.txt`), REF-38 (`aria-select`, Korean `"untranslated foreign label"`, third-party chat widget `"stale campaign"` over modal/drawer), REF-36 (third-party chat widget iframe covering mobile drawer), and REF-42 (scrambled advertiser pricing strings!).
- **Demonstrated by (counter-evidence & leaders):** REF-36 (`Agentic 97`), REF-42 (`97/100/100/100` D+M, `0` console errors, `Allow: /mcp`), plus concrete defects across 9 / 11 Batch 4 sites.
- **User problem solved:** Stops third-party widgets from blocking navigation/search, protects screen-reader/agent integrity, and prevents brand-damaging production leaks.
- **Where appropriate:** Universal engineering requirement for every production website shipping third-party scripts, A/B overlays, or `/llms.txt` twins.
- **Where NOT appropriate:** None.
- **Implementation approach:** Define a canonical `--z-` ladder (`chat < backdrop < modal/drawer`), serve `Content-Type: text/plain; charset=utf-8` on `/llms.txt` (target `<50 KB` curated index), run axe + `Agentic Browsing` on both D+M CI checks, and block `\[[A-Z]+-\d+\]` / `aria-select` / `javascript:void` in templates.
- **Related library IDs:** `WDI-UXP-005`, `WDI-UXP-015`
- **Confidence:** High (**9 / 11** Batch 4 sites supplied concrete live evidence!).

---

## Context-Bound Popular Trends (Watchlist — NOT Universal Rules)

Seen across multiple Batch 1 sites, **NOT** automatically appropriate for every project:

- **Pitch-black / OLED dark marketing canvases:** Used by REF-01 (`#08090a`), REF-04 (`#000`), REF-10 (`#000`), REF-03 dark mode (`#030712`), REF-11 — **yet** REF-02 light design system (`#f8fafd`), REF-05 (`#fff`/`#f5f5f7`), REF-08 (`#fff`), REF-06 (`#fffef2`), REF-09 (`#fff`/`#f6f5fa`), and REF-12 (`#fff`/`#1d70b8`) thrive on light grounds! Treat polarity strictly as a context decision.
- **Hairline bento grids:** Effective for SaaS/dev tools (REF-01, REF-04, REF-03, REF-02) — *not* required for editorial retail, travel, entertainment, or civic portals.
- **Monochrome host letting user/partner content carry 100% of color:** Brilliant for REF-01, REF-04, REF-08, and REF-05 — *counterproductive* for bold brand-color systems like REF-09 yellow, REF-10 red, or REF-12 blue!
- **AI-synthesised review/content summaries:** Emerging fast across marketplaces (REF-07, REF-08) — only valuable with high review volume, honest attribution, mixed-sentiment balance, and proper ARIA.
- **3D miniature object icon language:** Used by REF-08, REF-09, and REF-07 — risks looking cheap/toy-like without cohesive bespoke art direction (note REF-09's `Bike-Taxi` mismatch vs photos, REF-08's `Caretaker` shears/broom metaphor drift).
- **`llms.txt` & AI-agent discovery readiness:** Adopted explicitly by REF-02 (`LLM? Read llms.txt`), REF-04, and REF-12 (`/` passed `Agentic 100`), while absent/broken across REF-07, REF-05, REF-10, and REF-11 (`0/100`).
