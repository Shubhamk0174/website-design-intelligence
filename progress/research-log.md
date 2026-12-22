# Research Log (Chronological, Append-Only)

Record every research wave, batch synthesis, and setup milestone here. Never
mark work as complete unless it was actually executed and verified.

---

## 2026-12-21 — Session 0: System Initialisation & Validation

- **Type:** Setup (no live website research performed)
- **Actions:**
  - Inspected project specification, external reference collection, and
    Antigravity skill discovery docs (`agy-customizations`).
  - Created `website-design-intelligence/` skill package and workspace
    `.agents/skills.json`.
  - Queued 45 reference websites across 4 balanced cross-industry batches
    (Batch 1 = 12 priority sites; Batches 2–4 = 11 sites each).
  - Created 7 templates, 4 workflow playbooks, 10 knowledge files (zero
    fabricated observations), 6 library category folders + index, and 3 Python
    utility scripts (`validate_skill.py`, `scaffold.py`, `library_search.py`).
  - Verified structure, links, dry-run workflow simulation (in scratch space,
    not in `knowledge/` or `library/`), and validator pass.
- **Sites Researched:** 0
- **Elements Extracted:** 0
- **Next:** Begin Batch 1, Wave 1 (REF-01, REF-02, REF-03, REF-04).

## 2026-12-21 — Session 1: Batch 1, Wave 1 Complete

- **Type:** Live browser research (4 parallel `browser` subagents, Chrome DevTools MCP)
- **Sites Inspected:**
  - `REF-01` — `complete` (5 URLs D+M; Lighthouse `/` A11y 99 desktop / 93 mobile)
  - `REF-02` — `complete` (4 URLs D+M, redirected to `/in`; Lighthouse `/in` A11y 92, SEO 67)
  - `REF-03` — `partial` (8 URLs D+M, `/plus` auth-walled; found Sept 9, 2026 REF-28 acquisition notice)
  - `REF-04` — `partial` (4 URLs, mobile on `/` & `/pricing`; found live blank-price desktop `/pricing` bug)
- **Candidate Elements Queued:** 20 raw candidates (5 per site; held in `references/websites/<slug>/extracted-elements.md` until Post-Batch 1 deduplication & synthesis)
- **Tool Limitation Observed:** `evaluate_script` denied by policy; `get_css_styles`, `list_network_requests`, `take_snapshot`, `take_screenshot`, and `lighthouse_audit` (`snapshot`) supplied verified CSS/font/contrast/audit evidence.
- **Next:** Launch Batch 1, Wave 2 (`REF-05`, `REF-06`, `REF-07`, `REF-08`).

## 2026-12-21 — Session 1 (cont.): Batch 1, Wave 2 Complete

- **Type:** Live browser research (4 parallel `browser` subagents, Chrome DevTools MCP)
- **Sites Inspected:**
  - `REF-05` — `complete` (4 URLs, Holiday 2026; Lighthouse `/` A11y 86 D / 92 M, Agentic 0)
  - `REF-06` — `blocked` (Cloudflare Managed Challenge `403` on subresources; stopped cleanly, zero bypass; HTTP `200` CSS/fonts/DOM/JSON-LD preserved)
  - `REF-07` — `complete` (Home/SRP/PDP D+M; A11y drops 92/96 → 81/82 → 64/81, Agentic 0 on all 6 audits)
  - `REF-08` — `complete` (`.co.in`, Home/Goa/Bengaluru/PDP D+M; `/` scored **100/100/100/100**, mobile SRP Agentic 0; live escaped-HTML promo bug caught)
- **Candidate Elements Queued:** 19 new raw candidates (39 total across Waves 1 & 2).
- **Next:** Launch Batch 1, Wave 3 (`REF-09`, `REF-10`, `REF-11`, `REF-12`).

## 2026-12-21 — Session 1 (cont.): Batch 1, Wave 3 + Full Batch 1 Synthesis Complete

- **Type:** Live browser research (resumed 4 Wave 3 subagents cleanly after transient `16:48Z` DNS hiccup) + Two-Level Analysis & Synthesis
- **Sites Inspected (Wave 3):**
  - `REF-09` — `partial` (Home D+M, `100/100/100/100` D+M, inner pages timed out waiting for Chrome remote debugging approval; caught truncated Captain `Start Earning` URL bug)
  - `REF-10` — `complete` (6 URLs D+M, `/in` & `/in-hi/`; `Step 1` plan selector, `help.REF-10`; caught `maximum-scale=1.0` & mobile sticky CTA overlap)
  - `REF-11` — `partial` (`folio-2025` WebGPU/Rapier r187; caught `WebGPU Device Lost` crash, `?cb=1` duplicate preload, mobile `"CLICK T / START"` clip, `A11y 74 / Agentic 0`)
  - `REF-12` — `complete` (5 URLs D+M, `v6.3.0` `#1d70b8` refresh, `100/100/100/100` on `/` D+M & Passport Renew; caught `434px` mobile cookie banner, live mojibake `â€`, stale `&_ga=` param)
- **Batch 1 Totals:** 12 / 12 inspected (7 `complete`, 4 `partial`, 1 `blocked`), 58 raw candidates reviewed → **24** curated elements promoted into `library/` (20 `observed`, 4 `derived`), **8** `[DER]` common principles, **16** `[OBS]` differentiators, **8** context-matrix tensions, **10** `[OBS]` anti-pattern classes.
- **Synthesis Record:** [syntheses/batch-1.md](./syntheses/batch-1.md)
- **Next:** Batch 2 Wave 1 (or real website design/build project).

## 2026-12-21 — Session 2: Batch 2, Wave 1 Complete

- **Type:** Live browser research (4 parallel `browser` subagents, Chrome DevTools MCP)
- **Sites Inspected (all `complete`):**
  - `REF-13` — 5 URLs D+M; dual `notionNeueLayout` (`neo-grotesque` + `editorial serif`) vs legacy blue; 2-group pricing super-card + Pull-Quote; `wip-internal-slug` leak; empty anchors Agentic `33`
  - `REF-14` — 5 URLs D+M; live `.md` twin (`REF-14/.md`); `geometric sans` wt `400/450` `-0.06em`; monochrome timelines; `/backends` unnamed link Agentic `30` D / `63` M; `maximum-scale=1`
  - `REF-15` — 6 URLs D+M; `/` **`100/100/100/100`** D; `/docs/home` Agentic **`100`** (`Copy prompt`/CLI/MCP/`llms.txt`); 3-stack drift causing 4 different legal CIN footers live!
  - `REF-16` — 5 URLs D+M; `#9FE870`/`#163300` AAA dual polarity; `52px` calc input; honest `WU #1 vs REF-16 #2` comparison; 4 stacks leaking UK FCA on `/in/pricing/`; desktop Agentic `0` → mobile `100`
- **Candidate Elements Queued:** 20 new raw candidates (held for Post-Batch 2 synthesis).
- **Major Cross-Batch Insight:** Multi-stack fragmentation (REF-02, REF-16, REF-13, REF-15, REF-05, REF-07, REF-04) is the single biggest driver of real-world legal, token, localization, and `Agentic Browsing` regressions across top tech companies!
- **Next:** Batch 2, Wave 2 (`REF-17`, `REF-18`, `REF-19`, `REF-20`).

## 2026-12-22 — Session 3: Batch 2, Wave 2 Saved (3/4); Wave 3 Blocked on Chrome Remote Debugging

- **Type:** Verbatim recovery & checkpointing of Wave 2 subagent outputs + Wave 3 launch attempt
- **Sites Saved (`complete`, 15 new raw candidates queued):**
  - `REF-17` — Home/SRP/PDP D+M incl. true Android Pixel 8 UA; `batman-returns` → legacy `#2874f0` SRP (A11y 51, 204 contrast fails, HTTP 500) → `batman-returns` PDP; Agentic `0` on all 7 audits; `AD` badge `1.57:1` vs Dark Pattern Self-Audit PDF
  - `REF-19` — Home/SRP/PDP (desktop + 390px desktop-UA) + isolated Reviews Drawer **`100/100/100/100`**; histogram price slider, `Compare` mode toggle, room matrix; dark-pattern Genius locked anchors, `#d4111e` scarcity, spam #1/#4 listings, `<form role="region">` Agentic `0`
  - `REF-20` — 6 URLs D+M (`/in-en/`); zero-cookie root→`open.REF-20`; `custom variable title grotesque` `94.4px` `156.25%`; Standard `#1ED760` / Platinum `#F3FF46` / Student `#96F0B6`; 3+ stacks, `http://` Platinum checkout links, `54` invalid `role="div"`, Newsroom `<h1>="Home V2"`, `llms-txt` failing across all 6 URLs
- **Pending / Blocked:**
  - Wave 3 (`REF-21`, `REF-22`, `REF-23`) — scaffolded; browser subagents stopped immediately on `Could not find DevToolsActivePort` (`chrome://inspect/#remote-debugging` required).
- **Wave 2 Completed (4/4 `complete`, 21 raw candidates queued):**
  - `REF-18` — report compiled cleanly from 205-step live capture (6 URLs: `/home/` D+M + Lighthouse `97/100/83/50` D / `92/100/67/0` M, PLP, PDP `25543`, `/worn-wear/`, `/activism/`, `/ownership/`); `Shop New` vs `Shop Used $56–$70`, `#f3f4ef` vs `#EFE8D9` parchment, `editorial serif` + `brand sans` (`10px` root), pilling honesty & 2-star-first review, `143` homepage reqs, 6 unlabeled mobile Quick Adds, `#fff`/`#0096b0` `3.5:1`, A/B testing tool `Snacks`↔`Food & Beer` drift, PDP `4× TypeError`, Activism geo-mismatch & tripled UTMs.
- **Next:** Ask user to open Chrome with remote debugging enabled for Wave 3, then run Post-Batch 2 synthesis across all 11 sites.

## 2026-12-22 — Session 3 (cont.): Batch 2, Wave 3 + Full Batch 2 Synthesis Complete

- **Type:** Live browser research (3 parallel `browser` subagents after Chrome connected) + Two-Level Analysis & Synthesis
- **Sites Inspected (Wave 3):**
  - `REF-21` — `partial` (6 views D+M Pixel 8 UA; article body past para 6 behind `registration wall` `inert`; 5-voice serif, broadsheet hairline grid, `newsgraphics`, `#4D88F9` Games, `270px` blank ad reserve, clipped Athletic leaderboard, HP D+M Agentic `0`)
  - `REF-22` — `blocked` (HTTP `403` Cloudflare Turnstile `"Verify you are human"`, `challenge ray ID redacted`; stopped immediately, zero fabricated data)
  - `REF-23` — `complete` (7 views D+M Android 14 UA + `science.REF-23/earth/`; `/` D & NIAC **`100/100/100/100`**, live-verified `prefers-reduced-motion: reduce` auto-pause, `#17171b` darkroom ledger, `DM Mono` `3.5px` ls; mobile `/` Agentic `0`, raw `.tif`, `.NEF` alts, duplicate apostrophe facets, `http:// inspector-general link`)
- **Batch 2 Totals:** 11 / 11 inspected (9 `complete`, 1 `partial`, 1 `blocked`), **53** exact raw candidates reviewed → **+26** new curated library IDs (**24** `observed`, **2** `derived`: `WDI-INT-005`, `WDI-UXP-008`), **8** Batch 1 IDs enriched (4 promoted to `derived`), **15** kept local in `references/`.
- **Cumulative Totals:** **23 / 45** sites (`16 complete`, `5 partial`, `2 blocked`, `22 pending`), **50** library elements (`40 observed`, `10 derived`), **12** `[DER]` common principles, **26** `[OBS]` differentiators, **12** context-matrix tensions, **16** `[OBS]` anti-pattern classes.
- **Synthesis Record:** [syntheses/batch-2.md](./syntheses/batch-2.md)
- **Next:** Batch 3 (`REF-24`, `REF-25`, `REF-26`, `REF-27`, `REF-28`, `REF-29`, `REF-30`, `REF-31`, `REF-32`, `REF-33`, `REF-34`) or real website design/build project.

## 2026-12-22 — Session 4: Batch 3, Wave 1 Complete (4/4 `complete`)

- **Type:** Live browser research (4 parallel isolated `browser` subagents; all 4 delivered full 9-section reports cleanly before 429 quota hit at `13:59Z`)
- **Sites Saved (`complete`, 24 raw candidates queued for Post-Batch 3 synthesis):**
  - `REF-24` — 6 views D+M (iOS 17.5); `/` **`100/100/100/100` D+M**; single `.woff2` serving `custom variable sans`+`custom variable mono` (`wdth 96/98`, `wght 320/330`); dashed `#000` canvas focus ring; federated `developers.REF-24/llms.txt`; `/design/` Agentic `0` (dangling `useId()` `aria-controls`); `839` HP reqs; `Contact sales` `href="/"`; Fortune 500 `45%` mid-count
  - `REF-27` — 4 views D+M (iOS 18); `90°` collapsible comparison rails; wireframe phone overlay; fair-usage FX calc; `#717173` contrast fails across all 4 pages; `<feesLink>` raw leak; `/en-LT/` UK Pricing link; masked input `£5,001,000`; React `#418`/`#423` on `/business/`
  - `REF-28` — 5 views `/in` D+M (iOS 17.4) + `REF-28 dev-docs llms.txt`; forced dark `#02090a` `/in` & pricing; `"Start with your agent"` → `SKILL.md`; 8-agent CLI installer (incl. `agent CLI`); single `.woff2` `custom variable grotesque` (`300/330/450/550`); `100` D → `50` M Agentic; `$500B` GMV drift & mixed lakh/Western digits
  - `REF-32` — 9 routes D+M (Pixel 8); `4px` 3D bottom lip; `custom rounded variable sans` variable + `feather` `ru/uk/vi` swap; Eclipse `#000437` trial timeline; `94` contrast fails (`#58CC02`/`#fff` `2.08:1`), `user-scalable=no`, `Agentic 0` M, `1 WEEK` vs `4 WEEKS` & `30.3M` vs `18.5M` drift, `zombie.REF-32` 404s
- **Next:** Launch Batch 3, Wave 2 (`REF-25`, `REF-29`, `REF-31`, `REF-34`).

## 2026-12-22 — Session 4 (cont.): Batch 3, Wave 2 Complete (3 `complete`, 1 `partial`)

- **Type:** Live browser research (4 parallel isolated `browser` subagents after Chrome approval)
- **Sites Saved (24 new raw candidates; 48 total Batch 3 queued):**
  - `REF-25` — `partial` (7 views D+M iOS 18.5; click/hover timed out on interactive panels); `/` **`100/100/100/100` D** / `100/100/83/50` M; `"Ask AI about us"` evaluator row; `#146ef5` ASCII CLI card; `monday.com`→`client-a.svg` & `checkout.com`→`client-b.svg` swap; `http:// signup link`; hosted docs platform + Astro stack
  - `REF-31` — `complete` (8 routes `/in/en/`); May 2026 `#000` hero + regional transit bridge; `911`/`foreign delivery promo`/`foreign security partner` India leaks (`regional delivery subdomain` **HTTP `410`**!), 11-digit `+91`, hardcoded UK `developer.REF-31`, `Agentic 0` on `/drive/` & `/business/`
  - `REF-34` — `complete` (7 surfaces / **6 stacks** + `designsystem.REF-34/v4/`!); design system `4.12/4.10.1/4.8` + **`4.0.0-beta.2`** in prod; `light-dark()` tokens (`#d5001c` swatch-only!); `Adjust scene` configurator; zero `tabular-nums`; `"incl. VAT"` vs `"Including GST"`
  - `REF-29` — `complete` (geo-redirected `REF-29` **third-party white-label retail partner**); `"Go to partner-retailer home"`, `wrong-vertical-asset.png`, `##111111`, `Check` `1.63:1`, `maximum-scale=1` all 6 pages, `Agentic 0` Home D+M/PLP/PDP, 4× `FB PDP View Fired`, zero PDP reviews/fit slider
- **Next:** Launch Batch 3, Wave 3 (`REF-26`, `REF-30`, `REF-33`), then run full Post-Batch 3 synthesis.


## 2026-12-22 — Session 4 (cont.): Batch 3, Wave 3 + Full Batch 3 Synthesis Complete

- **Type:** Live browser research (3 parallel isolated `browser` subagents) + Two-Level Analysis & Synthesis
- **Sites Inspected (Wave 3 — 3/3 `complete`, 17 raw candidates):**
  - `REF-26` — `REF-26` → `REF-26` (parent cloud platform / managed database); D+M iOS 17.4 + `.md`/`llms.txt`/`/.well-known/mcp/docs-server-card.json`; `#00e599` → `#34d59a`, `#000 ↔ #e4f1eb` mint, hatched autoscaling chart, 5 synced presets; `26` `tabindex="0" aria-hidden="true"` tooltips → `/pricing` Agentic `63`, `$345,966` a11y-invisible counter
  - `REF-30` — `REF-30` ecommerce monolith + legacy ASP.NET `support.REF-30` (9 routes D+M Pixel 8); `155px w400` rating, `#79b928` w/ `#333` `0px` CTA, 7-col matrix + 4-Q quiz; `Agentic 0` all 5 ecommerce monolith pages vs `50` legacy, `25` empty `<a>`, `javascript:void(0)` SEO `50`, 4-layer PDP collision, `₹2,704×24` EMI mismatch, `stale-campaign-slug`/`en_AU`/`foreign serial example` leaks
  - `REF-33` — `REF-33` (8 views D+M iOS 17; `three.js r84` / `jQuery 2.1.4` / `Backbone 1.1.0` / `GSAP 1.17.0`, `0` `.woff2`); capability-tiered WebGL manifest, obsidian prism, sector client matrix; `featured case study` broken `href="%7B%20props.url%20%7D"`, `FILTER` `opacity: 0.1`, `8px` prompt, `user-scalable=no`, `26` `.mp3` w/ 8 dupes, `80` eager mobile posters
- **Batch 3 Totals:** 11 / 11 inspected (**10** `complete`, **1** `partial` [`REF-25`], **0** `blocked`), **65** exact raw candidates reviewed → **+25** new library IDs (**23** `observed`, **2** `derived`: `WDI-LAY-012`, `WDI-TYP-010`), **8** Batch 1/2 IDs enriched (**4** promoted to `derived`), **18** kept local in `references/`.
- **Deduplication Fix:** Cleaned accidental `edit_file` multi-replacements in `knowledge/common-principles.md` (`223 → 190` lines, `CP-001..CP-015` exact) and `knowledge/differentiators.md` (`1697 → 378` lines, `DF-001..DF-037` + 1 `REF-22` exact); regenerated `library/index.md` directly from all **75** YAML frontmatters.
- **Cumulative Totals:** **34 / 45** sites (**26** `complete`, **6** `partial`, **2** `blocked`, **11** `pending`), **75** library elements (**59** `observed`, **16** `derived`, **0** `adaptation`), **15** `[DER]` common principles, **37** `[OBS]` differentiators, **16** context-matrix tensions, **20** `[OBS]` anti-pattern classes.
- **Synthesis Record:** [syntheses/batch-3.md](./syntheses/batch-3.md)
- **Next:** Batch 4 (final 11 sites) or real website design/build project.


## 2026-12-22 — Session 5: Batch 4, Wave 1 Complete (3 `complete`, 1 `partial`)

- **Type:** Live browser research (4 parallel isolated `browser` subagents; 24 raw candidates queued for Post-Batch 4 synthesis)
- **Sites Saved:**
  - `REF-36` — `complete` (8 routes D+M iOS 17.5); Remix + Docusaurus; `Agentic 97` across all 5 audits, `/docs/` `A11y 100`, Claimable PG API, selective-illumination stack diagram; third-party chat widget iframe over mobile drawer, calculator `81`/`80` desync, 4 product counts (`8`/`12`/`10`/`15`), cloud counts (`5`/`6`/`7`), consent platform `2.74:1`, `#5ffa74` `1.36:1` delta, stale Dec 16 webinar
  - `REF-38` — `complete` (5 routes D+M iOS 17.5); modern storefront template `/` & PLP `A11y 97 / Agentic 100` vs legacy `legacy configurator template` Buy `68 D / 62 M / SEO 50 / Agentic 50`; `Available on REF-38` exclusive swatches, `Live Video Demo`, EN/HI TV Simulator; `aria-select`, Korean `"untranslated foreign label"`, zero lakh commas, EMI/rewards drift, third-party chat widget `"stale campaign"` vs `"Holiday"`, `221–341` reqs, `3–4×` duplicate `.woff2`
  - `REF-35` — `partial` (7 routes + `llms.txt`, M on `/`); `dash.REF-35` retiring Feb 12, 2027; 4 stacks (client-side A/B overlay, marketing design system, Legacy marketing design system, REF-25); client-side A/B overlay `en-US` `"organize"` leak onto `en-GB` (`269` console msgs), `overflow-wrap: anywhere` mid-word pricing wrap, `84` ARIA tooltips → `Agentic 50`, `[object Object]` alts, `281.6 KB` mojibake `llms.txt`, `AI partner card`→`cursor.com`
  - `REF-37` — `complete` (9 routes D+M iOS 17.5); Astro + Starlight; `A11y 100 / BP 100` D+M (`Agentic 100` M / `50` D `llms.txt` timeout); `custom variable sans` `w450`, `Send to desktop` mobile handoff, Cloud Run live version chips, 2×3 docs surface previewer, `Ctrl+K` scoped search; double `<main>`, blank `.md` capability cells, `44.8 KB` mojibake `llms.txt`, `--icon-size-9xl: 112;`
- **Next:** Launch Batch 4, Wave 2 (`REF-39`, `REF-44`, `REF-45`, `REF-40`).


## 2026-12-22 — Session 5 (cont.): Batch 4, Wave 2 Complete (3 `complete`, 1 `partial`)

- **Type:** Live browser research (4 parallel isolated `browser` subagents; 24 raw candidates queued; 48 total Batch 4 so far)
- **Sites Saved:**
  - `REF-45` — `complete` (**historic Dec 22, 2026 sunset farewell!** → `REF-45 successor`, `REF-45 parent domain`, `resources.REF-45`); parent software company ownership confirmed on `REF-45 successor /security` only; `38` signatures + torn SVG edge, `Workspaces→Profiles`, sliding pill + rotary dial, `"Send desktop download link"`; 4-way drift, `17 D / 15 M` contrast fails, `llms.txt` `404` on both domains, FAQ 4 vs 6 export mismatch
  - `REF-39` — `partial` (8 routes; registration wall/paywall); `570→657` reqs (`240` scripts), `Agentic 0` across all main pages, `#ffcc00` structural punctuation, `50/50` SplitLead, article-only `long-form reading serif`, DoubleClick ads on `PREMIUM` story, 4+ stitched stacks, `http://` links on `REF-39 TV subdomain`
  - `REF-40` — `complete` (7 routes D+M iOS 17.5); neutral `#F8F8F8` borderless cards, adaptive floating dock, outlier-dimmed jury vote table, 9×3 palette filter, `tight grotesque` `.ttf`, `Agentic 50`, `59` M contrast fails (`DEV` `2.24:1`), raw `&nbsp;`, `$12` vs `€11.50`, hardcoded `-58%`, `2` Meta Pixels + UA, `14s–17s` reloads
  - `REF-44` — `complete` (7 routes + `527 KB` `llms.txt`); `871+` reqs (incl. OpenAI `ad-sdk.min.js`), leaked live item 5 disclaimer + `[INTERNAL-TAG]`/`[EDITOR-TAG]` ARIA tags, `250` vs `500` Free, `97%`/`58%`/`2x` click-rate drift, MCP `"Free"` vs `"Standard/Premium"`, `$299` in `₹ INR`, duplicate FAQs, 3-era brand collision on `/resources/`
- **Next:** Launch final Wave 3 (`REF-41`, `REF-42`, `REF-43`), then run full Post-Batch 4 synthesis completing all **45 / 45** websites!


## 2026-12-22 — Session 5 (cont.): Batch 4, Wave 3 + Final Post-Batch 4 Synthesis Complete (45 / 45!)

- **Type:** Live browser research (3 parallel isolated `browser` subagents) + Final Two-Level Analysis & Synthesis
- **Sites Inspected (Wave 3 — 2 `complete`, 1 `partial`, 18 raw candidates):**
  - `REF-41` — `complete` (9 routes D+M iOS 17.4); Astro + docs starter theme (`/llms.txt` stub), `0` `.woff2`, `A11y 93/BP 100/SEO 100/Agentic 100`, mobile glass dock, visual bento search, D+M anatomy + lazy `Sections` tab; **`10→22` `.mp4` w/ zero posters/pause**, `#777 !important` active bug (`4.11:1`), `CafÃ©s` mojibake
  - `REF-42` — `complete` (10 routes D+M iOS 17.5); Next.js + REF-03 v4; **`97/100/100/100` D+M, `0` console errors**; `neutral grotesque w400`, `@container` matte grid, unframed D+M contact sheet, `&scope=archive`, 851-typeface `/fonts`, `Allow: /mcp`; `34pographic` overlap, `8×8px` red dot, scrambled `/sponsorship` strings, 12–17y `http://` links, `[legacy-id]`
  - `REF-43` — `partial` (D `/` + p.2 + Filters modal; **stopped cleanly on Cloudflare Turnstile `403`** for `/api/filter-counts` & inner routes); `0` `.woff2`, `A11y 89/BP 100/SEO 67/Agentic 50`, `REF-01()` spring tokens, 6-card visual scope strip, redesign-history badge, `90` unnamed Color swatches, Row 1 display ad
- **Batch 4 Totals:** 11 / 11 inspected (**8** `complete`, **3** `partial`, **0** `blocked`), **66** exact raw candidates reviewed → **+28** new library IDs (**22** `observed`, **6** `derived`), **9** Batch 1–3 IDs enriched (**4** promoted `observed → derived`), **15** kept local in `references/`.
- **FINAL Cumulative Totals (ALL 4 BATCHES — 100%):** **45 / 45** sites (**34** `complete`, **9** `partial`, **2** `blocked`, **`0` `pending`**), **103** library elements (**77** `observed`, **26** `derived`, **0** `adaptation`; counts `19 / 20 / 16 / 13 / 17 / 18`), **18** `[DER]` common principles, **48** `[OBS]` differentiators, **20** context-matrix tensions, **24** `[OBS]` anti-pattern classes.
- **Synthesis Record:** [syntheses/batch-4.md](./syntheses/batch-4.md)
- **Next:** Ready to build/audit real websites using the complete 103-element library — or optionally retry blocked/partial sites (`REF-06`, `REF-22`, `REF-43` inner routes, `REF-25` interactive panels).
