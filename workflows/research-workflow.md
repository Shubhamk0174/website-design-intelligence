# Research Workflow

Use this workflow whenever researching a collection of reference websites (new
URLs or queued batches from [../progress/pending-work.md](../progress/pending-work.md)).

## 1. Batch Sizing & Wave Execution

- **Recommended research batch:** 8–12 websites spanning distinct industries,
  audiences, and visual philosophies (smaller or larger batches are supported
  when requested).
- **Parallel subagent wave size:** **2–4 websites at a time.** Do not fan out
  10+ browser subagents in one shot; smaller waves preserve inspection depth,
  prevent throttling, and allow checkpointing between waves.
- Example 12-site batch: 3 waves of 4 sites (or 4 waves of 3 sites).

## 2. Pre-Wave Preparation

1. Read [../progress/current-state.md](../progress/current-state.md) and
   [../references/index.md](../references/index.md) to confirm which sites are
   already `complete`, `partial`, `blocked`, or `pending`. Never redo completed
   sites unless the user explicitly requests a refresh (e.g. major redesign).
2. Scaffold a folder for each site in the current wave:
   ```powershell
   python scripts/scaffold.py reference <slug> --name "<Name>" --url "<URL>" --batch "<Batch>" --category "<Category>"
   ```
   This creates:
   - `references/websites/<slug>/analysis.md`
   - `references/websites/<slug>/extracted-elements.md`
   - `references/websites/<slug>/screenshots/`
3. Prepare one [../templates/subagent-research-brief.md](../templates/subagent-research-brief.md)
   per site in the wave.

## 3. Live Browser Inspection Standard

Dispatch the wave's 2–4 `browser` subagents in parallel (using
`invoke_subagent` with `TypeName: "browser"` and a distinct task-specific
`Role` per site, e.g. `"Researcher: REF-01"`).

Every site **must** be inspected across:

### A. Context & Purpose (Before Judging Visuals)
- Target audience, business model, positioning, primary value proposition.
- Intended primary user journey(s) (e.g. discover → compare → configure → buy;
  learn → read docs → adopt; search → filter → book).
- Brand voice and emotional register.

### B. Multi-Page Coverage (Never Homepage Alone)
Explore as many of these as exist and are publicly accessible:
1. Homepage (full scroll, top to footer — not just above the fold)
2. Product / service / feature detail page(s)
3. Pricing or plans page (if applicable)
4. About / company / story / editorial page
5. Documentation, help, search, or catalog/listing page (if applicable)
6. Primary conversion flow (signup entry, booking/cart entry, form UX — stop
   before submitting real personal data or payments)
7. Header navigation (including dropdowns/mega-menus) and footer architecture

### C. Responsive Viewports
Whenever browser resizing is available, inspect:
- **Desktop:** ~1440×900 (plus note behavior at ~1280px if tight)
- **Mobile:** ~390×844 (navigation collapse, stacking, typography scaling, touch
  targets, sticky bars, horizontal overflow, mobile-only features)
- **Tablet (optional/recommended for grid-heavy sites):** ~768–1024px

### D. Interaction, Motion & Technical Behavior
Observe and record concretely (no vague adjectives):
- Navigation hover/focus/open/close behavior, sticky/hide-on-scroll headers.
- Scroll-triggered reveals, parallax, sticky scrollytelling, section snaps.
- Hover states on links, cards, buttons; active tabs/accordions/toggles.
- Search, autocomplete, filters, sorting, and state feedback (where applicable).
- Loading states, skeletons, page/route transitions.
- Keyboard focus visibility, skip links, reduced-motion cues, and contrast
  checks where observable via DOM/computed styles.
- Computed typography (font family, sizes, weights, line heights) and color
  tokens **only** if actually inspected via DevTools/DOM — never guessed.

## 4. Access Failures, Anti-Bot Rules & Fallbacks

Follow this strict fallback ladder:

| Situation | Required Action | Label |
| :--- | :--- | :--- |
| CAPTCHA, "verify you are human", Cloudflare Turnstile, anti-bot gate | **STOP immediately.** Do not attempt to solve, click through, wait out, or bypass. Record limitation and move to next page/site. | `[N/A: anti-bot/CAPTCHA]` |
| Login wall, paywall, account-only dashboard | Inspect public pages only; never invent gated UI. | `[N/A: auth-required]` |
| Geo-redirect or region-locked content (e.g. `.in` / `.com`) | Record the final URL and region observed. | `[OBS: region=<X>]` |
| Heavy 3D/WebGL or hardware-limited interaction | Record what rendered and note frame/capability limits. | `[OBS]` + limitation note |
| Network block, timeout, or HTTP error | Retry once only if clearly transient; otherwise mark blocked. | `[N/A: unreachable/HTTP <code>]` |
| Browser tools unavailable in this environment | **Do NOT fabricate visual, layout, motion, or responsive findings.** If user consents, gather text-only positioning context via web search, marked `[LOW-CONFIDENCE / TEXT-ONLY]`, and leave site status `pending-live-inspection`. | `[N/A: no-browser]` |

> **Browser subagent note:** The REF-37 `browser` subagent has no shell or
> filesystem tools. It returns structured observations (and, where supported,
> visual descriptions of rendered state). Only claim screenshot files exist in
> `references/websites/<slug>/screenshots/` if an image file was actually saved
> there; otherwise record `"Screenshots: not saved (tool limitation)"` cleanly.

## 5. Recording & Reviewing Subagent Findings

When each subagent replies:

1. **Audit for epistemic cleanliness.** Flag any vague or unsupported claim
   (e.g. "smooth 60fps spring animation" when only a static frame was seen, or
   named fonts without computed-style evidence). Downgrade unverified claims to
   `[INF]` or remove them.
2. **Verify Level A vs Level B completeness.** Confirm the site's `analysis.md`
   documents:
   - What the site shares with good craft (candidate Level A), AND
   - What makes the site *distinctively itself* (Level B differentiators).
3. **Populate `references/websites/<slug>/analysis.md`** and
   **`references/websites/<slug>/extracted-elements.md`** with candidate elements
   only — do **not** dump trivial or generic components (e.g. "a blue button").
4. **Update site status** honestly in [../references/index.md](../references/index.md):
   - `complete` — Homepage + ≥ 2 inner pages + desktop & mobile inspected (or
     single-page site inspected top-to-bottom + mobile).
   - `partial` — Homepage or desktop only, or key journeys gated/blocked.
   - `blocked` — Could not access main experience (CAPTCHA/error/geo-block).
   - `pending` — Not yet started.
5. **Checkpoint after every wave:** Update
   [../progress/current-state.md](../progress/current-state.md),
   [../progress/research-log.md](../progress/research-log.md), and
   [../progress/pending-work.md](../progress/pending-work.md) *before* starting
   the next wave so progress survives session interruptions.

## 6. Post-Batch Handoff

Once all waves of the batch finish (or at a user-requested pause with ≥ 3
completed sites), proceed immediately to
[two-level-analysis-and-synthesis.md](./two-level-analysis-and-synthesis.md)
to deduplicate elements, populate `library/`, and update `knowledge/`.
