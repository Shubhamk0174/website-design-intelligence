# UX Patterns Synthesis

> **Status:** Populated from **Batch 1** (12 cross-industry sites).

## Verified Findings (Batch 1)

### Information Architecture & Discovery
- **3-column documentation shell:** REF-03 pairs auto-scrolled left sidebar + `672px` prose + scroll-spy right TOC (dropping right rail when 2-col installation split steps need width!).
- **Lifecycle/lens mega-menus:** REF-01 (`Plan → Build → Review → Other`), REF-02 (`By stage / use case / industry / ecosystem`), REF-04 (`Creators / Marketing / Code / Business`).
- **Two-sided persona separation:** REF-09 separates Rider hero from deep-blue Captain band, dual-app modal (honest Android-only vs Android/iOS), and split Customer/Captain legal columns in footer.
- **Curated `"Best Bet"` search expansion:** REF-12 expands result #1 into a 2-col sub-guide shortcut matrix with exact fee snippets (`£102`), cutting an intermediate click.
- **Icon-strip chapter nav:** REF-05 `/iphone/` places uniform-baseline product silhouettes right below `80px` title for instant sibling hopping.
- **Dual-audience developer bridges:** REF-02 (`LLM? Read llms.txt`, `4242` card + CLI hero `WDI-UXP-003`) and REF-04 (`/agents/` prompt playbook `WDI-UXP-004`, live MCP terminal switcher).

### Search, Filters & Comparison
- **Keyboard command palette (`Ctrl K`):** REF-03 DocSearch with underlined substring matches, categorized groups, and `ArrowDown`/`Enter`/`Esc`.
- **Inverted-bolding autocomplete + polite live status:** REF-07 bolds the *untyped completion* behind a scrim; REF-12 caps at 5 matches and announces count via `aria-live="polite"`; REF-09 uses Kong-backed live Places combobox (`~106ms`).
- **Mobile filter compression:** REF-07 pairs 2-row chip ribbon + searchable split-pane drawer ending in live `"Show 302 results"` CTA.
- **Human-jargon `"Suggested Filters"` caution:** REF-07's RAG chips (`75%`, `Hot Swappable`) beat raw database attributes (`Polybutylene Terephthalate`), **but** silently mixing query-reset links with additive facet toggles breaks user expectations!
- **URL-backed filters & shareable views:** REF-01 `/customers/<sector>`, REF-03 `/docs/installation/<stack>` & `/partners#<cat>`, REF-08 destination-aware topology (`Goa` vs `Bengaluru`).

### Conversion, Pricing & Trust
- **Upfront all-in pricing & breakdowns:** REF-08 (`Prices include all fees` + inline popover) and REF-07 (`Inclusive of all taxes`, EMI/GST carousel, pincode ETA, seller clarity).
- **Honest negative disclosure builds trust:** REF-08 crosses out absent `Smoke alarm`/`CO alarm`; REF-12 states disqualifiers & offline Post Office routes ahead of `Start now` (`WDI-LAY-003`).
- **AI review synthesis (`WDI-CMP-002`):** REF-07 `"Customers say"` + REF-08 `"Guests mention"` turn hundreds of reviews into mention-counted balanced topic pills (disclose cross-region reviews + use `aria-pressed`!).
- **Dual-placement 1-field capture:** REF-10 hero + post-FAQ email form (caveat: disclose entry-tier device limits like `₹149` mobile-only 480p!).
- **Ethical equal-weight cookie consent (`WDI-UXP-002`):** REF-12's symmetric `Accept`/`Reject` + in-place confirmation (keep height compact on mobile — max `~160–180px`, not `434px`!).

### Onboarding, Forms & Feedback
- **Progressive-disclosure configurator (`WDI-UXP-001`):** REF-05 steps `Finish → Storage → Trade In → Payment → Carrier → device protection` with inline `+` helper modals and sticky price bar.
- **Zero-login utility before signup:** REF-02 Docs (`4242` + CLI), REF-04 (`/agents/` copy-paste prompts), REF-09 (web pickup/drop autocomplete before OTP).
- **Continuous feedback telemetry + print support:** REF-12 inline `Yes`/`No`/`Report` strip with SR context suffixes + `/print` full-guide link.
- **Multi-modality controls documentation:** REF-11 switches `Keyboard / Touch / Gamepad` keycap tabs cleanly.
- **Regional localization best practices:** REF-02 localizes mockups to INR/JPY/USD; REF-10 swaps poster artwork on `/in-hi/` and collapses `<select>` to `文A ▾` on mobile; REF-05 uses a *dismissible* locale bar instead of a forced geo-redirect! *(Watch out for REF-08's mixed US/Indian date formats & US cities on `.co.in`, and REF-02's invite-only vs instant-signup contradiction!)*

## Verified Additions (Batch 2)

- **Dual-track human + agent onboarding (`WDI-UXP-005`, enriched `WDI-UXP-003`/`004`):** REF-14 serves canonical `.md` twins (`REF-14/.md`, `Accept: text/markdown`); REF-15 `/docs/home` hits Agentic **`100`** with AI search, localized `UPI`/`GST` `Copy prompt` cards, CLI, MCP, and `llms.txt`!
- **URL-synced searchable faceted directories (`WDI-UXP-008` `derived`):** REF-23 (`?terms=10828`, `743→157` REST API), REF-17 (`Search Brand` / `Search Color` inline boxes w/ live remaining counts), REF-19 (live counts incl. `Roll-in shower: 59`). *Normalize Unicode apostrophes & prune universal noise (`Toilet paper: 2035`)!*
- **Histogram range filtering (`WDI-CMP-007`):** REF-19 embeds inventory-density bars behind dual-thumb slider *(enforce strict per-night vs stay-total unit parity!)*.
- **Radical honesty & risk reversal (`WDI-CMP-005`, `WDI-CMP-008`, `WDI-UXP-006`, `WDI-UXP-009`):** REF-16 `#2` honest competitor ranking + lifecycle fees; REF-18 `Shop Used $56–$70` beside `Shop New` + pilling caveat + 2-star-first review reply; REF-19 exact cancellation deadlines & commission disclosures; REF-20 prepaid `"One-time payment"` beside recurring plan.
- **Article utility action bar (`WDI-UXP-007`):** REF-21 bundles `Listen · 6:13 min`, Gift pill, Share, Save, Comments cleanly at `600px`.
- **Workspace-sidebar social proof (`WDI-CMP-010`):** REF-13 replaces logo clouds with inspectable customer sidebar trees.
- **Annotated plan dropdowns:** REF-20 adds concise account-count subtitles (`1 account`, `up to 3`) inside nav & mobile drawer.

## Verified Additions (Batch 3)

- **Frontier AI-agent onboarding & discovery (`WDI-UXP-005` enriched, `WDI-CMP-011`, `WDI-UXP-010`):** REF-28 `"Start with your agent"` (`SKILL.md`) + `REF-28 dev docs` **8-agent CLI installer** (incl. `agent CLI`!); REF-24 **federated 4-sub-index `llms.txt`**; REF-26 `complementary "Agent directive"` + `.md` parity + **no-auth Docs MCP Server Card** (`/.well-known/mcp/docs-server-card.json`); REF-25 **`"Ask AI about us"`** pre-filled evaluator links + Cloudflare `Content-Signal:`.
- **Decision-support pairings:** REF-26 **5 synced full-backend presets** (`WDI-UXP-011`), REF-30 **7-col spec matrix + 4-Q `"Help me choose"` quiz** (`WDI-UXP-013`), REF-32 **`Today → Day 28 → Day 30` trial timeline** (`WDI-UXP-012`), REF-29 **`Support/Cushioning/Surface/Width`** facets (`WDI-UXP-008` enriched), REF-34 **vehicle-silhouette drawer** (`WDI-CMP-013`), REF-31 **dot-to-square route inputs** (`WDI-CMP-014`).
- **Regional trust & ethics (`WDI-UXP-009` enriched):** REF-27 multi-entity PRA/FCA footer + FSCS + non-blocking geo banner; REF-30 WhatsApp/toll-free + importer/CIN + anti-scam alerts; REF-25 consent platform `Reject all` focused first!

## Verified Additions (Batch 4)

- **Device-smart mobile handoff (`WDI-UXP-014` `derived`):** REF-37 (`App Store` + `Send to desktop`) & REF-45 (`Send desktop download link`, dropping `112px` fixed desktop bar).
- **Guided command-palette & visual bento search (`WDI-UXP-015` `derived`):** REF-37 `Ctrl+K` (10 facets + 2×2 quick-jumps + `TRY SEARCHING`), REF-41 visual bento `search-data.json` (favicon dock + 4-col preview cards), REF-38 dual-state modal search (`Popular`/`Recommended` → fuzzy `Suggested`/`Related` + `aria-live`).
- **Gallery & research trust mechanics:** REF-40 trimmed-mean jury vote table (`WDI-UXP-016`), REF-42 24-month recent vs `&scope=archive` temporal toggle (`WDI-UXP-017`) + 851-typeface `/fonts` index + OAuth MCP, REF-43 redesign-history corner badges (`WDI-UXP-018`).
- **Agent-first infrastructure maturity (`WDI-UXP-005`, `WDI-CMP-011` `derived`):** REF-36 zero-signup `POST /v1/claimable/project` + tabbed docs `Agent prompt` / `CLI` (`Agentic 97`), REF-37 `Markdown ⌄` + `.md`, REF-42 `Allow: /mcp` + REST/tRPC, REF-44 MCP server card *(vs mojibake/stub/404 failure modes in `CP-018`)*.
- **Commerce & URL hygiene (`WDI-UXP-008` enriched):** REF-38 `Available on REF-38` exclusive swatches (`WDI-CMP-016`), inline PLP micro-configurator (`WDI-CMP-017`), disabled `0`-match facets, Live Video Demo + repair/spare-part rate transparency; REF-37 `?os=mac` live Cloud Run installer picker (`WDI-CMP-018`).
