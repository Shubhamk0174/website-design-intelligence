# Anti-Patterns & Homogenisation Traps

> Distinguishes **baseline craft/accessibility anti-patterns (`[STD]`)** from
> **verified Batch 1 reference-site failure modes (`[OBS]`)**.
>
> **Status:** Baseline `[STD]` guardrails active + **24 verified `[OBS]`
> failure classes** observed across **all 45** live site audits (Batches 1–4 —
> proof that even trillion-dollar brands ship critical live defects!).

## 1. Homogenisation Traps (Always Check in Phase 2 & Phase 4)

- **The AI-slop default bundle:** Dark background + neon purple/indigo gradient + glowing radial blobs + generic glass cards + pill badges above every heading + 3-column icon-card feature rows.
- **Bento-by-habit:** Forcing prose, comparisons, or simple lists into rounded bento tiles with fake micro-widgets when a clean table, split layout, or editorial list communicates better.
- **Hero inflation:** Oversized display heading + vague slogan + 2 identical buttons pushing real substance below the fold on task-oriented sites.
- **Card soup:** Nesting rounded bordered cards inside padded cards instead of using whitespace, alignment, or shared `1px` hairlines (`WDI-LAY-002`).
- **Decorative motion tax:** Fading/sliding every paragraph on scroll, heavy parallax, or blocking page loaders that delay reading without clarifying state.
- **Brand-costume cloning & cross-project repetition:** Borrowing a famous site's palette/motif wholesale or repeating the last project in [../projects/index.md](../projects/index.md) out of inertia.

## 2. Baseline Craft, UX & Accessibility Anti-Patterns (`[STD]`)

- Clickable `<div>`/`<span>` instead of native `<button>`/`<a>`, broken tab order, missing `:focus-visible`, keyboard traps.
- Low-contrast body/muted text (< 4.5:1) or placeholder-only labels.
- Sticky bars covering anchored headings (`scroll-margin-top` missing) or excessive mobile viewport height.
- Horizontal overflow, crushed image ratios, unreserved image/font space (CLS).
- Hover-only essential actions; animations ignoring `prefers-reduced-motion`.
- Dark-pattern UX: deceptive pricing, hidden fees, fake urgency, asymmetric cookie opt-outs.
- Lorem ipsum or placeholder copy shipped as "done".

## 3. Observed Failure Modes From Live Batch 1 Research (`[OBS]`)

1. **The `Agentic Browsing: 0/100` Crisis (6 of 12 Sites!):** Even iconic flagship sites collapsed to `0` (or `33`–`50`) on Lighthouse Agentic Browsing due to **unnamed controls & bad ARIA**:
   - Mobile hamburger lacking `aria-label` (REF-01 `50`).
   - Unnamed icon/replay buttons (REF-02 `50`, REF-11 `0`, REF-04 `50`).
   - `gmp-advanced-marker` map pins lacking labels + `role="none" aria-label="Map"` (REF-08 mobile SRP `0`).
   - `aria-hidden="true"` wrapping focusable links/buttons (REF-05 `0`, REF-10 mobile `0`, REF-04 Analytics).
   - `aria-hidden="<price string>"` & invalid `aria-expanded` on `role="searchbox"` (REF-07 `0` across all 6 audits!).
2. **Hardcoded Accent & Muted-Text Contrast Failures:** `#fff`/`#0099ff` **`2.99:1`** (REF-04), `#00a6f4`/`#fff` **`2.7:1`** (REF-03 light mode), `#62666d`/`#08090a` **`3.45:1`** (REF-01), `#ff6118`/`#ffe0d1` **`2.41:1`** (REF-02 mockups), dimmed peek buttons **`1.64:1`** (REF-05), monthly dimmed perks **`1.54:1`** (REF-04), `#12a139` **`3.39:1`** & `#8c8c8c` **`3.36:1`** (REF-08), `#42454d` **`2.09:1`** (REF-03 dark mode annotations).
3. **Production Rendering & Conversion Bugs:**
   - Blank `Pro` card & sticky header prices on desktop while DOM holds `"$30"` (REF-04 `/pricing`).
   - Raw escaped HTML `<a href="...apply</a>` rendered inside mobile promo toast & `aria-label` (REF-08 mobile PDP).
   - Truncated Captain CTA URL pointing to Customer app prefix (REF-09 `Start Earning`).
   - Dead-end `Plus` nav link → bare auth wall + stale `/partners` copy after REF-28 acquisition (REF-03).
   - Hardcoded macOS ARM64 download on Windows (REF-04 `/agents/`).
   - Live mojibake **`â€`** / **`Â `** encoding glitches + hardcoded legacy `&_ga=` param (REF-12).
4. **Invisible Light Overlay Header Without Media Fallback:** Transparent `#fffef2` nav/logo disappeared completely over empty white when hero photo failed `403` (REF-06).
5. **Viewport-Hijacking Banners, Toasts & Ad Crowding:**
   - Cookie banner eats **`51.4%` (`434px`)** of mobile fold (REF-12) or `~22%` (REF-02).
   - **0 organic mobile results above `844px`** due to Sponsored ad stacking + off-topic unrelated brand/GATE ads (REF-07).
   - Orange pincode tooltip covering header links (REF-07); 4 popups/tooltips in 3–4 views (REF-08).
   - Sticky mobile CTA slicing expanded FAQ text (REF-10).
6. **Zoom Blocking, Tiny Targets & Clipped Focus Rings:**
   - `maximum-scale=1.0` disabling pinch-zoom (REF-10).
   - `8×4px` / `6×3px` arrows & `4px` sliders (REF-07), `22×44px` triggers (REF-05), `18×18px` + `1×1px` adjacent links (REF-04), `19.5px` price buttons (REF-08).
   - Mobile hamburger focus ring clipping off right edge & touching `Sign up` (REF-01, REF-04).
7. **Mid-Migration Design-System Fragmentation:** 3 live systems (REF-02: light design system / legacy marketing stack / secondary UI kit), out-of-sync `/shop/` footer (REF-05), mixed `Arial`/Ember & A11y crash `96 → 64` (REF-07), static+variable double font loads (REF-10), desktop vs mobile model/copy drift (REF-04), US dates/cities on `.co.in` (REF-08).
8. **Placeholder Copy, Typos & CMS Alt-Text Drift Inside Flagship UIs:** *"whole en-route"*, *"referenccers"*, *"insdie"*, *"Diagram? / Maybe not..."* (REF-01); *"Silent Red Swith"*, `wrong-brand` alt on grooming SKU, `apparel item` alt on Men jeans, `marketplace section` repeated 4× (REF-07); *product A* alt on *product B* (REF-06).
9. **Performance, Preload & Crash Hygiene Failures:** `WebGPU Device Lost` with zero fallback + duplicate `?cb=1` preloads + 40+ eager pre-start MP3s (REF-11); 149 adtech requests & >30s genre hub (REF-10); 46–56 unsized lazy images (REF-02, REF-07); aggressive lazy-loading blank cards on fast scroll (REF-09).
10. **Opaque Query-Reset vs Facet Mixing:** Visually identical filter pills hiding that tapping `75%` silently drops the active brand filter `keyboard brand` (REF-07).

## 4. Additional Observed Failure Modes From Live Batch 2 Research (`[OBS]`)

11. **Expanded `Agentic Browsing: 0` Patterns (Desktop ≠ Mobile!):** Batch 2 confirmed **desktop `100` can hide mobile `0`!** REF-23 `/` (`100` D → **`0` M**, 2 unnamed mobile header icon buttons); REF-18 `/` (`50` D → **`0` M**, 6 unlabeled `.mobile-tile-quickadd-btn`); REF-16 (`0` D → **`100` M**); REF-17 (**`0` on ALL 7 audits**, `arialevel="1"` typo!); REF-19 (**`0` on all 3 main pages** from `<form role="region">`); REF-20 (`open.REF-20` `0`, **54 invalid `role="div"`**; `/download/` `0`, `aria-expanded` on `<div>`); REF-21 (HP D+M `0` from `role="feed"` > `button`; `/subscription` `0` from Lottie `<g aria-label>`); `science.REF-23/earth/` (`0` from 3 unnamed social links!). **Always audit BOTH viewports and check `llms.txt`!**
12. **Legal, Security & Compliance Drift From Multi-Stack Fragmentation:** REF-15 (**4 different live CIN footers** across 3+ stacks!); REF-16 (**UK FCA disclosure leaking onto `/in/pricing/`**!); REF-20 (**plain `http://` checkout links** on `/in-en/platinum/` + UK `"Centre"` vs US `"Center"` + `/us/` Newsroom links + `<h1>="Home V2"`!); REF-23 (**plain `http:// inspector-general link`** + external Gravatar on `.gov` + missing `.gov` `usa-banner`!); REF-21 (consent platform `region=eea` on `IN` IP + `ad-slab.woff` ad font leak!).
13. **Dark Patterns, Ethics-Claim Contradictions & Spam Moderation Gaps:**
    - REF-17 **`AD` badge `#fff`/`#cecece` = `1.57:1`** + **3/4 first mobile SRP cards `AD`** directly above a footer claiming **`self-audit compliance claim`**!
    - REF-19 locked Genius anchor prices (`Sign in for this members-only price`), destructive red `#d4111e` scarcity (`"We have 1 left"`), logged-out red profile dot, `"no hidden fees"` vs `+18% GST` drip pricing, and spam `#1`/`#4` listings (`"spam listing"`, phone `[redacted-phone]` baked into photo, score `10` from 2 reviews!).
    - REF-21 `"These top stories are free to read"` → hard **`inert` `registration wall` modal** with zero close button after paragraph 6!
    - Cookie banner completely eclipsing REF-20's bottom `"Sign up free"` bar on `open.REF-20` first paint!
14. **Media Weight, Ad-Reserve Blanks & CMS Data Hygiene Failures:**
    - Raw **`.tif`** fetched on REF-23 homepage + `~30` hidden mega-menu `1024px` thumbnails on `/image-detail/` + raw camera filenames as `alt` (`017A7337.NEF`) + duplicate curly/straight apostrophe facets (`Earth's Moon` vs `Earth’s Moon`)!
    - REF-21 `~270px` blank gray top ad reserve (`~30%` of `1440×900`!) + clipped right-shifted Athletic house leaderboard ad + `579` HP desktop requests!
    - REF-20 Newsroom downloading **12 static font files** vs 1 variable file + blank lazy-image holes; REF-18 `143` homepage reqs, `A/B testing tool` `Snacks`↔`Food & Beer` mismatching `aria-label`, tripled UTMs & non-US Activism cards!
    - REF-17 `r`-prefix autosuggest race, global `user-select: none` breaking copy-paste, rolling odometer exposing **30 raw digits** (`0–9 × 3`) to screen readers, `legacy #2874f0` SRP **204 contrast fails + HTTP 500**!
15. **Broken Focus/Keyboard, Zoom Locks & Contrast Leaks:** `maximum-scale=1` returning on **both** `REF-14` and `open.REF-20`; `Escape` failing to close REF-23's `Multimedia` dropdown; REF-19 44 `label-content-name-mismatch` & 14 `14×14px` targets; REF-20 identical `aria-label="Checkout for Premium Standard"` on **both** recurring & prepaid buttons; REF-21 ticker fade `1.02–1.03:1`, `8×24px` nav carets, `#fff`/`#4D88F9` `3.38:1`, `#E14E5B` `3.85:1`; REF-18 `#fff`/`#0096b0` `3.5:1` + marketing widget/Chat corner collisions; REF-17 `#4bb550` `2.61:1`; REF-13 `wip-internal-slug` slug leak & mobile toast over H1!
16. **Edge WAF / Anti-Bot Discoverability Blocking:** `REF-06` (CF `403`, Batch 1) and `REF-22` (CF Turnstile `403`, `challenge ray ID redacted`, Batch 2) completely block automated inspection and agentic browsing on root URLs.

## 5. Additional Observed Failure Modes From Live Batch 3 Research (`[OBS]`)

17. **Critical Cross-Locale Safety, Regulatory & White-Label Leaks:**
    - **Safety emergency error:** REF-31 India `/in/en/drive/` tells Indian drivers **`"The Emergency Button calls 911"`** (US number, NOT India `112`!), promotes **`foreign delivery promo`** while `regional delivery subdomain` returns **HTTP `410`**, cites US **`foreign security partner`**, and shows an **11-digit `+91 999999 99999`** mask!
    - **White-label leak:** `REF-29` → `REF-29` (third-party white-label retailer) displays **`"Go to partner-retailer home"`**, loads **`wrong-vertical-asset.png`**, ships **`##111111`**, omits PDP reviews/fit slider, and fires **`FB PDP View Fired` ×4**!
    - **Other Batch 3 leaks:** REF-27 UK Pricing links to **Lithuania `/en-LT/`** + **`€5,400`** on `£25k` frame; REF-28 `/in/pricing` mixes lakh/Western digits + **US foreign deposit insurer/foreign bank partner** + **foreign city** checkout mockup; REF-34 **`"incl. VAT"` vs `"Including GST"`** + `design system beta` in prod; REF-30 **`en_AU`** App Store links, **`foreign serial example`**, EU cookie directive, **`stale-campaign-slug`/`stale-promo-slug`** paths!
18. **Live Numeric, Template & Asset-Swap QA Bugs:**
    - **Unrendered template link:** REF-33's #1 featured case study `featured case study` links to **`/%7B%20props.url%20%7D`**!
    - **Swapped customer logos:** REF-25 homepage renders **`client-a.svg` for `monday.com`** and **`client-b.svg` for `checkout.com`**!
    - **Financial/stat contradictions:** REF-28 **`$1.6T` vs `$1.1T` GMV** (`$500B` gap!); REF-32 **`1 WEEK` vs `4 WEEKS`** & **`30.3M` vs `18.5M`**; REF-30 `floor-cleaner SKU` **`₹2,704 × 24 = ₹64,896` vs `₹66,390`** (`₹1,494` off!); REF-27 FX **`£5,001,000`** input mask + **`£1.1947` vs `1.19730`**; REF-24 Fortune 500 counter frozen at **`45%` beside `95%`**; raw **`<feesLink>`** JSX leak on REF-27; `href="/"` on 3 REF-24 `"Contact sales"` links!
    - **Plain `http://` links:** REF-25 `http:// signup link`, REF-31 `http:// reserve link` & `http:// business-help link`, REF-32 blog `http:// root link`.
19. **Expanded `Agentic Browsing: 0` & Extreme Contrast/A11y Regressions:**
    - REF-30 (**`0` on all 5 ecommerce monolith pages** vs **`50`** on legacy ASP.NET `support.REF-30`! `25` empty `<a>`, `javascript:void(0)` ATC → SEO `50`), REF-29 (**`0`** Home D+M, PLP, PDP; `Check` `1.63:1`), REF-24 `/design/` (`0` from dangling `useId()` `aria-controls`), REF-27 (`0` D from empty footer links), REF-31 (`0` on `/drive/` & `/business/`), REF-32 (`0` M; **`94` contrast fails**, `#58CC02`/`#fff` `2.08:1`), REF-28 (`50` M from checkbox `<label role="button">`), REF-26 `/pricing` (`63` from **26 `tabindex="0" aria-hidden="true"` tooltips**).
    - **Extreme visual illegibility:** REF-33 `FILTER` at **`opacity: 0.1` (`~1.2:1`)** + **`8px`** `#5c5b5b` mobile prompt; REF-27 **`#717173`** failing on all 4 pages; REF-26 `#61646b`/`#000` `3.54:1` & mobile `22px` `4.26:1`; REF-24 `developers.` DocSearch `2.27:1`.
    - **Zoom locks returned:** `maximum-scale=1` / `user-scalable=no` on **REF-29 (all 6 pages)**, **REF-32 (D+M)**, and **REF-33 (D+M)**!
20. **React Hydration Errors, Heavy Embeds & Multi-Layer Overlay Collisions:**
    - React **`#418`/`#423`/`#425`** hydration mismatches on REF-27 `/business/`, REF-31 `/drive/`, and REF-25 hosted docs platform `/home`.
    - **839** requests on REF-24 HP (`17` Vimeo iframes, `8×` unused Rive `.wasm`), **524** on REF-30 HP, **319** on REF-34 HP, **305** on REF-25 HP, **284** through REF-33 case study (`6` simultaneous 1080p MP4s + `26` `.mp3` w/ 8 dupes + `80` eager mobile posters!), **8× `zombie.REF-32` 404 polling**.
    - **Chrome collision:** REF-30 4-layer PDP stack (promo + survey modal + sticky buy card + AI orb over `Add to Cart`); REF-28 PiP video overlapping merchant showcase card; REF-29 mobile carousel dots overlapping `Shop` pill; REF-27 `~255px` (`30%`) stacked mobile chrome; `prefers-reduced-motion: reduce` ignored by **REF-29**, **REF-30**, and **REF-26** hero loops!

## 6. Additional Observed Failure Modes From Live Batch 4 Research (`[OBS]`)

21. **Internal Compliance Notes, Jira Tags & Debug Leaks Live in Production:**
    - REF-44 homepage `*Disclaimers` item 5 literally prints **internal CTA-proximity compliance note**; ARIA labels leak **`[INTERNAL-TAG]`** & **`[EDITOR-TAG]`**; REF-35 client-side A/B overlay prints **269 console msgs** w/ Mongo IDs & `DBX-005..269`; REF-38 leaks **`aria-select="false"`**, Korean **`"untranslated foreign label"`**, literal **`"null"`**, **`alt="alt"`**, `verbose debug log`, & `styled debug log`; REF-42 `/sponsorship` scrambles 5 button strings into gibberish!
22. **Broken, Bloated, Mojibake & Starter-Stub Agent Artifacts (`/llms.txt` & `.md`):**
    - REF-35 **`281.6 KB`** uncurated SEO dump + mojibake (`â€“`/`â€™`, no `charset=utf-8`); REF-44 **`527 KB`** (drops `/pricing/` Agentic `100 → 50`); REF-37 **`44.8 KB`** mojibake + Desktop LH timeout (`Agentic 50`) + **blank capability matrix cells in `/docs/overview.md`**; REF-41 unedited docs starter theme stub (`"Welcome to your new docs starter theme docs."`); REF-45 & REF-45 successor **`404`**; REF-36 `/.well-known/ard.json` `404` despite `ard-schema: 0.9`!
23. **Third-Party Overlay Z-Index Takeovers, Unlabeled Color Swatches & Ad/Tracker Explosion:**
    - **Chat/cookie covering navigation & modals:** REF-36 third-party chat widget iframe covering mobile drawer; REF-38 third-party chat widget covering **Search modal backdrop + mobile drawer + hero + MRP** + cookie bar covering `"Explore more"` + **`"stale campaign"` vs `"Holiday"` campaign drift**; REF-44 `"Chat with Sales"` over mobile drawer & dropdowns; REF-39 **`Escape`** failing to close `More` + **DoubleClick ads inside `PREMIUM` articles**!
    - **Unlabeled color swatches & `Agentic 0`/`50`:** REF-43 **`90`** unnamed Color swatch buttons; REF-40 **`27`** unlabeled Color swatches; REF-35 **`84`** invalid ARIA tooltip spans + `[object Object]` alt; REF-39 **`Agentic 0`** across all main pages; REF-38 **`68 D / 62 M`, `Agentic 50`** on legacy flagship Buy (`38` unnamed mobile buttons + unnamed Cart link!).
    - **Extreme tracker/script payloads:** REF-44 **`871+` reqs** (incl. OpenAI `ad-sdk.min.js`, session-replay script `widget frame` `TypeError`); REF-39 **`570 → 657` reqs** (`240` scripts, Datadog Replay); REF-38 **`221–341` reqs** (`3–4×` duplicate `.woff2`, `http:// sustainability link`, **zero Indian lakh commas**); REF-41 **`22` simultaneous `.mp4`** on `/posts/` w/ **0 posters & 0 pause buttons**; REF-40 **2 GA4 + legacy UA + 2 Meta Pixels**, `14–17s` reloads, hardcoded **`-58%`**, raw `&nbsp;`; REF-42 **legacy `[legacy-id]` + 12–17y `http://` links + `1920×1200` on `390px` DPR 3**!
24. **CSS Cascade Leaks, Production A/B Locale Injection & Cross-Entity Contradictions:**
    - REF-41 `:root[data-theme=dark] .sidebar-link { color: #777 !important; }` defeating `.active` (`4.11:1`) + unlayered `.prose` overriding REF-03 v4; REF-35 `.dwg-text { overflow-wrap: anywhere; }` splitting **`US$12/user/mont` `h*`** + client-side A/B overlay `en-US` `"organize"` onto `en-GB` + **`AI partner card`→`cursor.com`**; REF-36 `.font-body` `font-family: var(--font-body)` bug + `81`/`80` slider desync + **`8`/`12`/`10`/`15` products** & **`5`/`6`/`7` clouds**; REF-44 **`250` vs `500` Free**, **`97%`/`58%`/`2x`**, **`$299` in `₹ INR`**, duplicate FAQs; REF-38 EMI **`₹6,552.53` vs `₹6,817.78`** + `[AAT] EU` on India; REF-45 **4-way drift + FAQ 4 vs 6 export paths + parent software company disclosed on `/security` only**; REF-43 **Turnstile `403`** breaking normal Filter modal JSON!
