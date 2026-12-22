---
id: WDI-UXP-008
name: URL-Synced Searchable Faceted Directory
category: ux-patterns
epistemic_type: derived
confidence: high
complexity: medium
context_tags:
  - search
  - filter
  - facets
  - url-state
  - catalog
sources:
  - REF-23
  - REF-17
  - REF-19
  - REF-03
  - REF-29
  - REF-35
  - REF-36
  - REF-38
  - REF-44
  - REF-42
last_updated: 2026-12-22
---

# WDI-UXP-008 — URL-Synced Searchable Faceted Directory

> **Epistemic Type:** `derived` — Abstracted across **4 independent `[OBS]` sites**: REF-23 (`/missions/?terms=10828`, `743 → 157` REST endpoint), REF-17 (`Search Brand` / `Search Color` inline boxes w/ remaining counts), REF-19 (live facet counts across 2,877 properties), and REF-03 (URL-backed partner/install filters).

## Core Metadata

1. **Unique ID:** `WDI-UXP-008`
2. **Name:** URL-Synced Searchable Faceted Directory
3. **Category:** `ux-patterns`
4. **Description:** Pairs a sidebar of collapsible attribute facets showing exact live item counts with inline micro-search boxes inside long facets (`>10` values, e.g., `Search Brand`), syncing every selection immediately to URL query parameters (`?terms=...`) backed by a fast JSON/REST endpoint.
5. **Original Reference URL(s):**
   - REF-23 _(`?terms=10828` via `/wp-json/<namespace>/v1/faceted-filter-query`, `97/100/100/100`)_
   - REF-17 _(`Search Brand` `1246 MORE → 910 MORE` + URL-synced `4★+` chips)_
   - REF-19 _(live counts on 18+ groups incl. accessibility filters `Roll-in shower: 59`)_
   - REF-03 _(Batch 1 URL-backed filters)_
6. **Screenshot / Visual Reference:** Not saved to disk — verified live across desktop & mobile snapshots.
7. **What Makes It Effective:** Prevents dead-end zero-result states, eliminates endless checkbox scrolling through 1,000+ values, and makes every filtered catalog view directly bookmarkable and shareable with teammates.
8. **Design Principles Behind It:** Information scent (live counts); URL as application state; progressive facet scalability (inline search).
9. **Intended Use Cases:** Multi-hundred/thousand-item directories, ecommerce SRPs, mission/research databases, travel catalogs, job boards, plugin registries.
10. **Suitable Website Categories:** Ecommerce/marketplaces, travel, public-service databases, developer ecosystems, recruiting.
11. **Unsuitable Use Cases:** Small catalogs (`<20` items) where simple category pills beat heavy sidebars.
12. **Accessibility Considerations:** Wrap facets inside `<form>` / `<aside aria-label="Filters">` (**NEVER** `<form role="region">` — broke REF-19 Agentic to `0`!); keep `<main>` landmark present (missing on REF-23 `/missions/`); announce updated total via `aria-live="polite"`; normalize Unicode apostrophes/case in taxonomy (**prevent REF-23's `"Earth's Moon"` vs `"Earth’s Moon"` duplicate facets!**); prune near-universal noise (`"Toilet paper: 2035"` on REF-19); use real `<a href>` pagination (not `href="#"`).
13. **Responsive Considerations:** Move the facet rail into a slide-over drawer with a sticky bottom `"Show N results"` button on `<900px`, exposing active filter pills horizontally above results.
14. **Implementation Complexity:** `medium` — REST/SQL faceted query + History API `replaceState`/`pushState` + debounced checkbox/search input binding.
15. **Potential Implementation Approach:** Serialize active filters into sorted URL query params; return `{ total, items, facetCounts }` JSON in one round-trip; render inline filter `<input>` whenever a facet group exceeds 10 options with live `"N remaining"` hint.
16. **Related Design Elements:** `WDI-CMP-007` (histogram price slider), `WDI-INT-006` (on-demand compare mode toggle).
17. **Confidence Level:** `high` — **4** independent `[OBS]` implementations spanning government, Indian retail, global travel, and CSS ecosystem.

## Originality & Adaptation Check

- **Transferable principle:** Sync multi-facet counts directly to URL query params via JSON API and embed inline search boxes inside high-cardinality facet groups—normalizing duplicate taxonomy strings cleanly.
- **Source-specific expression (do NOT copy):** Specific facet taxonomies, REST URLs, or third-party branding.

## Revision & Deduplication History

| Date | Change | Details / New Source URL |
| :--- | :--- | :--- |
| 2026-12-22 | created | Derived `[DER]` during Post-Batch 2 synthesis across 4 independent sites |
| 2026-12-22 | merged | Enriched with REF-29 India (`Support Level`, `Cushioning`, `Surface`, `Width`, `Asia/US Sizing` domain-specific performance facets; zero-ad `#F4F4F4` 1:1 grid) |

---

## Batch 4 Enrichment (2026-12-22)

Enriched across 5 Batch 4 sites: REF-35 (`?billing=monthly`), REF-36 (`?cloud=...&region=...` — watch Kafka drop bug!), REF-38 (disabled `0`-match facets), REF-44 (`?currency=USD`, synced contact bands), and REF-42 (SEO single path + sorted multi-facet params + `&scope=archive`).
