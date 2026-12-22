# Website Design Intelligence

An evidence-based, cross-session Agent Skill for designing, building, and auditing original, production-quality websites — powered by a curated knowledge library distilled from **45** anonymized cross-industry live web inspections.

This is **not** a cloning kit, **not** a template pack, and **not** a rigid style guide. It separates **Level A (shared effective practices)** from **Level B (singular differentiators)** so projects stay usable and accessible without converging on generic AI aesthetics.

## What's Inside (`v1.4.1`)

| Layer             | Contents                                                                                                                                                                                                        | Purpose                                                                                      |
| :---------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------- |
| **`knowledge/`**  | **18** `[DER]` common principles · **48** `[OBS]` differentiators · **20** design tensions · **24** `[OBS]` failure classes · 5 domain guides                                                                   | Synthesised cross-site craft, originality rules, trade-offs, and failure prevention          |
| **`library/`**    | **103** deduplicated reusable elements (`77` `observed`, `26` `derived`) across 6 categories (`19` layouts · `20` components · `16` interactions · `13` typography · `17` visual treatments · `18` UX patterns) | Context-preserving building blocks with use cases, counter-cases, responsive, and a11y notes |
| **`workflows/`**  | 4 executable playbooks (`research`, `two-level-synthesis`, `website-creation`, `quality-evaluation`)                                                                                                            | Progressive-disclosure step-by-step instructions loaded only when needed                     |
| **`templates/`**  | 7 standardised Markdown templates                                                                                                                                                                               | Consistent analyses, extractions, briefs, selection logs, and QA audits                      |
| **`scripts/`**    | 3 pure Python 3 stdlib scripts (`validate_skill.py`, `scaffold.py`, `library_search.py`)                                                                                                                        | Zero-dependency integrity checks, scaffolding, and lean library search                       |
| **`references/`** | Anonymized registry (`REF-01`–`REF-45`; `34` complete, `9` partial, `2` blocked)                                                                                                                                | Preserves batch coverage & industry diversity without exposing private source archives       |
| **`progress/`**   | Cross-session state, anonymized synthesis summaries, log, and changelog                                                                                                                                         | Resumable state tracking across long research or build cycles                                |

> **Provenance & privacy:** All source website names, URLs, slugs, and raw capture folders are excluded from this distributable repository. Entries use neutral IDs (`REF-01`–`REF-45`) and generic technical descriptors so every insight stands purely on its design and engineering merit.

## Installation

`SKILL.md` sits at the repository root, making this package compatible with standard Agent Skill installers and coding agents.

### 1. Skill Registries (`skills.sh` / Agent Skills CLI)

Once pushed to GitHub:

```bash
npx skills add shubhamk0174/website-design-intelligence
```

### 2. Google Antigravity

Clone into your workspace or register globally in `~/.gemini/config/skills.json`:

```json
{
  "entries": [
    {
      "path": "<path-to-parent-folder>",
      "include_only": ["website-design-intelligence"]
    }
  ]
}
```

### 3. Manual Install (Claude Code, Codex, Cursor, etc.)

```bash
git clone https://github.com/shubhamk0174/website-design-intelligence.git
```

Place the `website-design-intelligence/` folder inside your agent's skills directory (for example `.agents/skills/` or your global skills root).

## Example Prompts

- **Plan & build a new website:**
  > "Use `website-design-intelligence` to plan and build a website for [product/audience/goal]. Walk me through Phase 1 brief and Phase 2 direction options before implementing."
- **Audit an existing website:**
  > "Use `website-design-intelligence` to run a 9-dimension quality audit on [URL or local project] and propose prioritised fixes."
- **Search patterns selectively:**
  > "Use `website-design-intelligence` to find high-confidence patterns for a multi-step configurator and mobile handoff without repeating generic SaaS clichés."
- **Expand the library with new research:**
  > "Use `website-design-intelligence` to research these URLs: [...], separate Level A common practices from Level B differentiators, and extract valuable non-duplicate elements."

## Repository Structure

```text
website-design-intelligence/
├── SKILL.md               # Progressive-disclosure entrypoint (frontmatter + routing)
├── README.md              # Overview, installation, usage, and validation guide
├── .gitignore             # Excludes caches, OS junk, and private local files
├── workflows/             # Playbooks for research, synthesis, creation, and QA
├── knowledge/             # Level A principles, Level B differentiators, tensions, anti-patterns
├── library/               # 103 deduplicated design elements (WDI-<CAT>-<NNN>)
├── references/            # Anonymized reference archetype index (REF-01..REF-45)
├── projects/              # Cross-project aesthetic diversity tracker (empty by default)
├── progress/              # Current state, changelog, log, and anonymized batch syntheses
├── templates/             # Repeatable templates for research, briefs, and audits
└── scripts/               # Python 3 stdlib helpers (validate, scaffold, search)
```

## Helper Commands

Run from the repository root (Python 3 stdlib only — no `pip install` needed):

```bash
# Validate structure, frontmatter, links, IDs, and registry counts
python scripts/validate_skill.py

# Search the 103-element library without loading every file
python scripts/library_search.py --category layouts --query "gallery"
python scripts/library_search.py --epistemic derived --complexity low

# Scaffold a new reference, library element, or project folder
python scripts/scaffold.py reference example-saas --name "Example SaaS" --url "https://example.com/" --batch "Custom" --category "Product, SaaS & Developer Tools"
python scripts/scaffold.py element layouts asymmetric-editorial-split --name "Asymmetric Editorial Split" --epistemic observed
python scripts/scaffold.py project my-site --name "My Site"
```

## Optional Companion Skills & Plugins

This skill works standalone. If available in your environment, these tools complement specific phases:

| Companion                                            | Best Phase / Use                                                            |
| :--------------------------------------------------- | :-------------------------------------------------------------------------- |
| **Chrome DevTools MCP**                              | Live browser inspection (computed CSS, DOM, console, a11y/LCP) & Phase 4 QA |
| `frontend-design` (`anthropics/skills`)              | Phase 2–3 aesthetic direction, typography, anti-AI-slop calibration         |
| `web-design-guidelines` (`vercel-labs/agent-skills`) | Phase 4 UI/UX & accessibility rule checks                                   |
| `review-animations` & `animation-vocabulary`         | Motion craft review and precise terminology                                 |
| `accessibility` (`addyosmani/web-quality-skills`)    | Deep WCAG 2.2 AA/AAA checklists and landmark/focus verification             |

## Contributing

1. Label every observation honestly (`[OBS]`, `[DER]`, `[ADP]`, `[INF]`, `[N/A]`, `[STD]`).
2. Search with `python scripts/library_search.py` before adding elements — enrich existing IDs instead of duplicating.
3. Preserve Level B differentiators and valid contradictions rather than flattening them into averages.
4. Run `python scripts/validate_skill.py` and confirm `0` errors before opening a pull request.
