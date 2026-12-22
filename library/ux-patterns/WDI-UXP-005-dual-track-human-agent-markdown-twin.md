---
id: WDI-UXP-005
name: Dual-Track Human & Agent Markdown Twin
category: ux-patterns
epistemic_type: derived
confidence: high
complexity: medium
context_tags:
  - ai-agent
  - markdown
  - llms-txt
  - developer-docs
  - content-negotiation
sources:
  - REF-14
  - REF-24
  - REF-26
  - REF-28
  - REF-36
  - REF-37
  - REF-42
last_updated: 2026-12-22
---

# WDI-UXP-005 — Dual-Track Human & Agent Markdown Twin

> **Epistemic Type:** `observed` — Directly verified live on REF-14 (`REF-14` Markdown twin + `Accept: text/markdown` + `View as AI agent` toggle!).

## Core Metadata

1. **Unique ID:** `WDI-UXP-005`
2. **Name:** Dual-Track Human & Agent Markdown Twin
3. **Category:** `ux-patterns`
4. **Description:** Serves both human visitors and coding/AI agents from one canonical website by exposing clean Markdown twins of key marketing/docs routes (via `.md` suffix and `Accept: text/markdown` content negotiation), paired with a subtle `"View as AI agent"` / human-or-agent onboarding toggle and `llms.txt` index.
5. **Original Reference URL(s):** REF-14 _(inspected 2026-12-21; `REF-14` live; analysis: `references/websites/REF-14`)_
6. **Screenshot / Visual Reference:** Not saved to disk — captured in subagent session artifacts.
7. **What Makes It Effective:** Cuts token waste, parsing fragility, and hallucination errors for AI coding assistants (Cursor, Claude Code, Codex, research agents) *without* forcing human visual marketing pages to look like plain-text READMEs.
8. **Design Principles Behind It:** Progressive machine readability; single canonical source of truth; content negotiation over scraping hacks.
9. **Intended Use Cases:** Developer platforms, API/SDK docs, design systems, technical SaaS, pricing/changelog sites, public-service knowledge portals.
10. **Suitable Website Categories:** Dev tools, B2B SaaS, fintech APIs, public documentation.
11. **Unsuitable Use Cases:** Purely visual art galleries or ephemeral interactive games with no textual reference content.
12. **Accessibility Considerations:** Keep the `"View as AI agent"` / `.md` link keyboard-reachable and clearly labeled (`"View Markdown version of this page"`); ensure the *primary HTML page* itself still passes `agent-accessibility-tree` & WCAG AA (never use `.md` as an excuse to ship inaccessible HTML!).
13. **Responsive Considerations:** Tuck the agent/Markdown toggle cleanly into the footer, docs toolbar, or utility menu on mobile so primary hero CTAs stay focused.
14. **Implementation Complexity:** `medium` — Build-time or middleware renderer emitting clean semantic Markdown (headings, tables, links, canonical URLs) whenever URL ends in `.md` or request includes `Accept: text/markdown`, plus `/llms.txt` sitemap.
15. **Potential Implementation Approach:** Generate `.md` twins from the exact same CMS/MDX content graph as HTML (preventing stale drift!); include `<link rel="alternate" type="text/markdown" href="/.md">` in `<head>`.
16. **Related Design Elements:** `WDI-UXP-003` (zero-login CLI/sandbox docs hero), `WDI-UXP-004` (task-indexed copy-prompt playbook).
17. **Confidence Level:** `high` — Live `.md` twin verified directly during REF-14 Batch 2 research.

## Originality & Adaptation Check

- **Transferable principle:** Expose a canonical Markdown twin (`.md` + `Accept: text/markdown` + `/llms.txt`) generated from the same content source alongside crisp visual HTML pages.
- **Source-specific expression (do NOT copy):** REF-14's proprietary copy, pricing figures, or branding.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-22 | created | Batch 2 extraction from REF-14 |
| 2026-12-22 | merged | Promoted to `derived` (`Batch 3`): enriched with REF-24 (`developers.REF-24` federated root + 4 sub-indexes + MCP section), REF-26 (`complementary "Agent directive"`, `/pricing.md`, `/.well-known/mcp/docs-server-card.json` no-auth MCP, `Copy page / View as Markdown / Set up agent`), and REF-28 (`REF-28 dev-docs llms.txt` + `agents.md` + `WebMCP` + `SKILL.md`!) |

---

## Batch 4 Enrichment (2026-12-22)

Enriched with Batch 4 leaders: REF-36 (`Agentic 97`, `/llms.txt`, `.md`, zero-signup `POST /v1/claimable/project`), REF-37 (`Markdown ⌄`, `.md`, `llms.txt` — watch blank `.md` cells & mojibake!), REF-42 (`Allow: /mcp`, REST/tRPC, OAuth MCP). Counter-evidence: REF-35 `281.6 KB` mojibake, REF-44 `527 KB`, REF-41 docs starter theme stub, REF-45 successor `404`.
