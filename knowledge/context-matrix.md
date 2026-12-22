# Context Matrix & Design Tensions

> **Purpose:** Prevent homogenisation by mapping *project context* to **valid
> divergent design choices**, and by preserving legitimate disagreements
> between exceptional websites instead of flattening them into false rules.
>
> **Status:** Populated with **20 verified `[OBS]` contradictions** across
> **all 45** reference websites (Batches 1–4 complete!).

## 1. Core Tensions (Verified With Batch 1 `[OBS]` Evidence)

| Design Question | Pole A | Pole B | Decision Signals (Context) | Verified Batch 1 Examples |
| :--- | :--- | :--- | :--- | :--- |
| **Information density** | Sparse, single-focal pacing | Dense, simultaneous comparisons & metadata | Brand prestige, emotional persuasion, urgent single-task → A; huge catalogs, multi-facet buying, SKU pricing → B | **A:** REF-05, REF-06, REF-01 `/method`, REF-12 `/` · **B:** REF-07 (33 facets), REF-02 `/in/pricing` |
| **Visual polarity** | Light / warm archival / civic daylight | Dark / OLED / cinematic canvas | Reading, public utility, daylight mobile retail, trust banking → A; media immersion, pro dark tools, theatrical launches → B | **A:** REF-02 light design system (`#f8fafd`), REF-05, REF-08, REF-06 (`#fffef2`), REF-09, REF-12 · **B:** REF-01, REF-04, REF-10, REF-11 *(REF-02 bridges both via dark Dev chapter!)* |
| **Motion budget** | Zero / instant determinism (`--duration: 0s`) | Rich scroll choreography, live toys, or WebGPU 3D | High-frequency/civic tasks, low-end phones, stressed visitors → A; creative portfolios, motion-product demos, flagship stories → B | **A:** REF-12 (`0s`), REF-09 (`150ms`), REF-01 (`100–250ms`) · **B:** REF-11 (WebGPU), REF-04 (sticky inspector), REF-03 (live toys), REF-05 (`StaggeredFadeIn`) |
| **Hero scale arc** | Monumental Hero `<h1>` (`64–96px`) | Compact Hero `<h1>` (`44px`) → Monumental Closing `<h2>` (`72px`) | Brand statement, no live UI yet, utility banner → A; playable/interactive product proof must fit inside fold → B | **A:** REF-03 (`96px`), REF-05 (`/iphone/` `80px`), REF-12 (`64px`) · **B:** REF-01 (`44px` hero → `72px` closing CTA) |
| **Pricing disclosure** | Immediate exhaustive transparency | Progressive / withheld tier matrix | B2B buyers, modular APIs, regulatory trust, anxious comparison → A; high-brand consumer impulse reducing step-0 paralysis → B | **A:** REF-02 (`/in/pricing`), REF-01 (`/pricing`), REF-12 (`£102`/`£14`), REF-08 (`Prices include all fees`) · **B:** REF-10 `/` (withholds 4-tier matrix until title/`Step 1`!) |
| **Geometry & radius** | Crisp architectural `0px`–`4px` | Soft friendly pills `980px`–`9999px` | Print/luxury, civic authority, drafting grids, engineering precision → A; approachable consumer, touch-first mobile, tactile warmth → B | **A:** REF-12 (`0px`), REF-06 (`0px`), REF-02 light design system (`4px`), REF-10 CTA (`4px`) · **B:** REF-05 (`980px`), REF-01 pills, REF-08 (`50px`) *(REF-09 mixes `8px` + `rounded-br-none`!)* |
| **Navigation visibility** | Ultra-minimal chrome / canvas escape-hatch | Multi-tier mega-menus, sidebars, search-first | Single narrative or 3D world → A; broad catalogs, docs, public portals, complex SaaS → B | **A:** REF-11 (2 HUD buttons), REF-10 `/` (2 controls) · **B:** REF-03 docs (3-col + `Ctrl K`), REF-02, REF-07, REF-12 (`Menu` + search) |
| **Conversion posture** | Direct task-first action (no storytelling delay) | Guided narrative before asking for commitment | Familiar urgent category (rides, gov tasks, docs, search) → A; novel/premium/high-consideration product → B | **A:** REF-09 (`Book Ride`), REF-12, REF-02 Docs (`4242` + CLI), REF-16 (`52px` calc), REF-20 (`open.REF-20` root!) · **B:** REF-05 (`/iphone/`), REF-04 (`/agents/`), REF-06, REF-20 `/in-en/premium/` |
| **Root-domain role** | Marketing brochure explaining value | Live product / app shell preview on root | Complex B2B or paid-only gate → A; freemium public catalog / calculator → B | **A:** REF-13, REF-14, REF-15, REF-10 (email wall) · **B:** REF-20 (`REF-20` → `open.REF-20` zero-cookie!), REF-16 (live hero calculator) |
| **Trust strategy** | Urgency / scarcity / social-proof pressure | Radical honesty & anti-self-bias candor | Flash-sale commodity retail (if ethical & transparent) → A; high-consideration fintech, sustainable DTC, comparison → B | **A:** REF-19 (`#d4111e` `"1 left"`, Genius locked), REF-17 (`WOW! DEAL`) · **B:** REF-16 (`#2` honest rank!), REF-18 (pilling + 2-star-first!), REF-12 (disqualifiers) |
| **Public-sector voice** | Radical zero-photo utility (`17` reqs, `0s`) | Cinematic darkroom gallery & editorial awe | Urgent stressed citizen task (passports, tax, benefits) → A; public inspiration, science archives, media outreach → B | **A:** REF-12 (`v6.3.0`, `100/100/100/100` D+M) · **B:** REF-23 (`#17171b` darkroom, `100/100/100/100` D, `422 IMAGES` bento) |
| **Editorial structure** | Enclosed rounded cards / bento tiles | Open print-derived hairline rules (0 card boxes) | Interactive widgets/SaaS/product catalogs → A; high-density journalism, digests, research fronts → B | **A:** REF-13, REF-15, REF-20 `/premium/`, REF-21 games (`#4D88F9`) · **B:** REF-21 Broadsheet (`WDI-LAY-005`), REF-01 `/method` |
| **Configurator topology** | linear stepped wizard (1 variable at a time) | Parallel `65/35` workspace + fuzzy search + lighting | 2–5 clean SKU choices (phones, plans) → A; 50–100+ interdependent options (cars, kitchens) → B | **A:** REF-05 (`WDI-UXP-001`) · **B:** REF-34 (`WDI-LAY-011`, `Adjust scene` + `fuzzy search` + `shareable build code`) |
| **Usage-pricing estimator** | Custom numeric calculator / editable sliders | Narrative real-world workload presets | Clear single-variable rate (FX amount, transfer) → A; multi-dimensional infra (CU + GB + branches) → B | **A:** REF-16 (`WDI-CMP-006`), REF-27 FX · **B:** REF-26 (`WDI-UXP-011`, 5 synced full-backend presets) |
| **Focus ring expression** | Institutional yellow filled highlight | Domain-native minimalist outline / dashed marquee | High-stress civic forms & low-vision readability → A; precision design/creative tools & dual themes → B | **A:** REF-12 (`WDI-VIS-001` `#ffdd00`), REF-23 (`4px #2491ff`) · **B:** REF-24 (`WDI-VIS-009` `2px dashed #000`) |
| **Creative WebGL strategy** | Full-bleed WebGPU diorama / zero-chrome play | Capability-tiered `desktop/basic/mobile` manifest | Desktop-showcase art piece w/ fallback needed → A; agency portfolio serving mobile + low-GPU buyers → B | **A:** REF-11 (`WDI-INT-002`, crashed WebGPU) · **B:** REF-33 (`WDI-INT-012`, `0` `.mp3` on iOS!) |

| **Gallery curation chrome** | Award-scored, badge-rich editorial (`REF-40`) | Single-weight, zero-score Swiss archive (`REF-42`) | Competition prestige, jury scrutiny, agency leads → A; timeless visual study & anti-homogenisation → B | **A:** REF-40 (`40/30/20/10`, `DEV`) · **B:** REF-42 (`w400`, 1 red dot), REF-41 (`#000`/`#fff`) |
| **Gallery media format** | Static normalized crops (`2:3`, `4:3`, `0` `.mp4`) | Living autoplaying video stream (`10–22` `.mp4`) | Conversion/landing-page anatomy & low bandwidth → A; micro-interaction/motion craft showcase → B | **A:** REF-42, REF-43 (`600×900` WebP) · **B:** REF-41 (`/posts/` `22` `.mp4`, needs posters+pause!) |
| **Pricing anchor order** | Low-to-high PLG climb (`Free → Pro → Ent`) | High-to-low enterprise anchor (`Premium → Std → Free`) | Self-serve dev adoption & low sticker shock → A; SMB/mid-market value framing + guided quiz → B | **A:** REF-36, REF-35, REF-37 · **B:** REF-44 (`Premium→Standard→Essentials`, `"Find my plan"`) |
| **Sunset / pivot posture** | Hard redirect or silent sunset banner | Signature-wall farewell + 1:1 concept-mapping migration | Low-attachment utility endpoints → A; deeply loved tools migrating power users → B | **A:** REF-35 companion search tool banner (`dash.REF-35`) · **B:** REF-45 (`38` signatures, `Workspaces→Profiles`, REF-45 successor import) |

## 2. Project-Type Anti-Default Guardrails

Before choosing a visual language in Phase 2, check the common **cliché trap**
for the project's category (replace habit with justification):

| Project Category | Cliché Default to Question | Alternative Questions (Informed by Batch 1) |
| :--- | :--- | :--- |
| Developer tool / SaaS | Dark void + glowing purple/blue gradient + bento grid | Is this clearer in light mode (REF-02 light design system), drafted with zero photos (REF-03 light mode), or anchored by a real interactive composer (REF-01)? |
| Fintech / payments | Teal bank stock photos + shield icons | Can trust come from live fee catalogs (`WDI-LAY-004`), dual UI+SDK proof, or crisp light-weight typography (`WDI-TYP-001`)? |
| Luxury / editorial | Blank white screen + microscopic low-contrast serif | Does restraint still stay readable (≥`15–16px` body), have dark hero fallbacks (REF-06 lesson!), and offer fast shopping? |
| Ecommerce / marketplace | Pop-up wheels + loud countdown badges + ad spam | How do users verify trust (`WDI-CMP-002`, crossed-out negatives) and find items without 0 organic mobile results (REF-07 lesson)? |
| Portfolio / agency | Full-screen loader + hijacked scroll + empty a11y tree | Can you preserve 3D/creative delight *with* a real `<h1>`, semantic Start button, muted option, and WebGL-loss fallback (REF-11 lesson)? |
| Public / informational | Bureaucratic PDF dumps or marketing hero banners | What is the top task a stressed citizen must finish in 15 seconds (`WDI-LAY-003`, `WDI-VIS-001`), with compact ethical consent? |

## 3. Verified Site-to-Site Contradictions (Batch 1)

- **REF-01 (`#08090a` monochrome + `44→72px` inverted arc) vs. REF-02 light design system (`#f8fafd` light + wt `300` inline two-tone):** Both are gold-standard B2B infrastructure sites — proving dark vs. light and `590` vs. `300` weights are *voice choices*, not universal rules.
- **REF-12 (`0px`, `0s`, 17 reqs, 0 photos) vs. REF-11 (WebGPU, 207+ reqs, full 3D game):** Both achieve mastery of their brief — REF-12 wins on `100/100/100/100` task speed; REF-11 wins on creative awe and course credibility (while illustrating exact a11y/resilience costs).
- **REF-08 (region 5-col no-map vs city split-map) vs. REF-07 (uniform 33-facet SRP + ad-heavy mobile):** Proves spatial/context-adaptive topology beats one rigid template across every query.
- **REF-06 (`"Add to cabinet"` literary lexicon, `0px`) vs. REF-09 (`"Book Ride"`, `#f9c935` yellow, instant combobox):** Same retail/transactional universe, diametrically opposite emotional pacing and vocabulary.

## 4. Verified Site-to-Site Contradictions (Batch 2)

- **REF-12 (zero photos, `0px`, `0s`, `17` reqs) vs. REF-23 (darkroom `#17171b`, cinematic photography, `109–192` reqs, MP4 loops):** Both are exemplary public-sector portals hitting `100/100/100/100` desktop—proving mission (urgent service vs scientific wonder) governs aesthetic polarity!
- **REF-08 (single-unit whole-home booking card, calm pricing, map-first city) vs. REF-19 (combinatorial hotel room matrix, histogram rail, on-demand compare, urgency chrome):** Same travel category, fundamentally different inventory complexity and trust posture.
- **REF-10 (closed root email wall, single red `#E50914`, restrained FAQ) vs. REF-20 (zero-cookie root→`open.REF-20`, multi-chroma `#1ED760`/`#F3FF46`/`#96F0B6`, `156.25%` variable stretch, `Wide↔Narrow` Newsroom):** Both streaming giants, opposite acquisition and visual-voice philosophies.
- **REF-17 (retail-media `AD` density, `WOW! DEAL`, UPI net price, `2×2` portrait gallery) vs. REF-18 (`Shop Used` parity, pilling caveat, 2-star-first reviews, parchment `#EFE8D9`):** Polar opposites on retail persuasion vs lifecycle stewardship.
- **REF-16 (`#9FE870` lime/`#163300` forest, `#2` honest rank, lifecycle fees) vs. REF-15 (blue enterprise suites, sticky stacked deck, `<what html?>` humor, hosted docs platform AI docs):** Distinct regional/audience fintech archetypes — consumer transparency vs developer+SMB platform breadth.
- **REF-14 (`#000` + `geometric sans` wt `400/450` `-0.06em`, `1px` monochrome diagrams, `.md` twin) vs. REF-13 (`notionNeue` `"spot illustrations"` B&W illustrations, sidebar mockups, warm editorial pull-quotes):** Two elite late-2026 SaaS benchmarks proving dark geometric calm and warm illustrated humanity are equally viable.

## 5. Verified Site-to-Site Contradictions (Batch 3)

- **REF-24 (`#fff` monochrome, `wght 320–330`, dashed focus ring) vs. REF-25 (`#080808` dark, `#146ef5` ASCII CLI, persona marquee) vs. REF-28 (`#02090a` obsidian, `48px` sheet stack, `SKILL.md`):** Three elite 2026 web/agent platforms using wildly divergent visual voices while converging on AI-agent discoverability.
- **REF-26 (`#000 ↔ #e4f1eb` mint, 5 synced backend presets, no-auth MCP Card) vs. REF-27 (metallic tier cards, `90°` collapsible rails, FX calculator):** Both simplify multi-parameter pricing—REF-26 via *narrative scenarios*, REF-27 via *column subtraction*.
- **REF-05 (linear 6-step configurator) vs. REF-34 (`65/35` parallel workspace + `Adjust scene` Day/Night + `fuzzy search`):** Option-count threshold (`~5` vs `100+`) dictates topology!
- **REF-30 (`#000` lab ↔ `#fff` retail, `155px` rating, `7-col matrix + 4-Q quiz`) vs. REF-29 (`REF-29` monochrome `1:1` zero-ad PLP, ZERO PDP reviews/fit slider):** Proves how white-label outsourcing (`partner retailer`) strips flagship retail decision support.
- **REF-32 (`4px` tactile 3D lip, playful cast, `100%` mascot warmth) vs. REF-34 (chromeless monochrome luxury, `#d5001c` swatch-only, zero UI color):** Opposite emotional registers executing equal material discipline *(REF-32's contrast must be fixed to match REF-34's `100` A11y!)*.
- **REF-31 (May 2026 `#000` hero, dot-to-square route geometry, regional transit bridge) vs. REF-09 (`#f9c935` daylight utility, `100/100/100/100` D+M):** Global super-app power vs lean hyperlocal reliability (REF-31 leaked `911` & `foreign delivery promo` into India!).

## 6. Verified Site-to-Site Contradictions (Batch 4)

- **REF-42 (`neutral grotesque w400`, `24px` `h1`, 1 red dot, `97/100/100/100` D+M, `0` errors) vs. REF-40 (scored jury tables, `126.7px` display, `Agentic 50`, `14–17s` reloads) vs. REF-41 (`10–22` `.mp4` streams, bottom glass dock, `0` filter bar on `/websites/`) vs. REF-43 (`2:3` crops, history badges, Row 1 Carbon ad + Turnstile `403`):** Four distinct gallery philosophies proving neutral framing works while exposing real trade-offs between motion richness, editorial neutrality, monetization blending, and access.
- **REF-37 (light `#fff` + spectral particles, `custom variable sans w450`, `Send to desktop`) vs. REF-36 (`#05080f` brutalist grid, purple highlighters, Claimable PG API, `Agentic 97`):** Opposite visual polarities executing equal developer-and-agent-first distribution.
- **REF-38 (`Available on REF-38` exclusive swatches, Live Video Demo, EN/HI repair transparency, modern storefront template `97/100` vs legacy Buy `68/62/50`) vs. REF-30 (lab `#000 ↔ #fff`, `155px` rating, ecommerce monolith `Agentic 0` vs ASP.NET `50`):** Both show modern marketing layers drifting dangerously far ahead of revenue/configurator templates.
- **REF-35 (`#f7f5f2` documentary photo + floating `.webm` collage, neutral AI ecosystem hub) vs. REF-44 (`high-contrast editorial serif`, `#e7b75f` ochre, ink illustrations, `Premium→Free` anchoring, `#ffe01b` offset pills):** Two mature SaaS leaders balancing human visual storytelling against multi-stack acquisition debt (`4` live stacks & `871+` reqs!).
- **REF-39 (`#ffcc00` `0px` punctuation, `#000` SplitLead, `657` reqs, `Agentic 0`, ads on `PREMIUM`) vs. REF-21 (open broadsheet hairlines, `registration wall` after para 6, `579` reqs):** Distinct media giants illustrating why ad-tech + gated templates remain the #1 enemy of modern `Agentic Browsing`.
- **REF-45 Dec 22, 2026 Farewell (`38` signatures, `Workspaces→Profiles`, `Agentic 100`) vs. REF-45 successor (`ambient-shadow-bg.webp`, `Google Ads` remarketing, parent software company disclosed on `/security` only):** Emotional transition craft juxtaposed against abrupt ownership/tracking continuity drift.
- **Curated `llms.txt` (`REF-36`, `REF-42 Allow: /mcp`, `REF-24`) vs. Broken/Bloated `llms.txt` (`REF-35 281.6 KB` mojibake, `REF-44 527 KB`, `REF-37 44.8 KB` timeout + blank `.md` cells, `REF-41` docs starter theme stub, `REF-45`/`REF-45 successor` `404`):** Publishing an `llms.txt` file is no longer a differentiator—**curated, UTF-8-clean, valid `.md` parity** is!
