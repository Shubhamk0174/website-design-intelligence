# Design Direction: Platen Studio

- **Project Slug:** `platen-studio`
- **Date:** 2026-12-22
- **Chosen Direction:** **Direction C — Dual-Polarity Archival Proofing House**

## Architectural Rhythm (Top to Bottom)

| # | Section | Surface Polarity | Primary Job | Core Feature / Proof |
| :---: | :--- | :---: | :--- | :--- |
| 0 | Sticky Header | `dark` (translucent matte w/ solid border) | Fast orientation & booking | Brand wordmark + 4 concise links + `Hold a Date` sharp CTA + live studio status indicator |
| 1 | Split-Lead Hero (`#top`) | `dark` (`#111113`) | Immediate craft impact + value prop | 50/50 Split-Lead photo-essay (`Instrument Serif` H1 + vertical portrait plate + corner caption toggle `WDI-INT-008` + 3-col hairline studio telemetry strip) |
| 2 | Interactive Stage Pre-Vis Lab (`#previs`) | `dark` (`#0B0B0D` recessed bay) | Wow clients with real lighting & color tech | Lighting preset selector (4 studio rigs) + draggable **Capture vs Calibrated Grade** split slider (`clip-path`, keyboard accessible) + live `<dl>` exposure & rig ledger |
| 3 | The Studio Platform & Workflow (`#tech`) | `paper` (`#F6F3EC`) | Explain website & client-tech advantages | Sticky split-pane editorial rail + shared-hairline 4-step pipeline (`Pre-Vis → Live Tether → Proof & Pin → Archive & Deliver`) with copyable studio spec sheet preview |
| 4 | Interactive Client Proofing Portal (`#proofing`) | `dark` (`#111113`) | Let clients *try* the studio website tech live | Filterable contact sheet (5 categories, real select counters) + click-to-approve toggles + interactive retouch coordinate pins + **Darkroom Loupe Modal** (`<dialog>` / Escape focus restore / full `<dl>` EXIF & Delta-E ledger) |
| 5 | Spaces & Hardware Ledger (`#spaces`) | `paper` (`#F6F3EC`) | Prove physical studio quality & scale | Alternating 2-up showcase (Stage A Daylight Cyclorama + Stage B Color-Grading Bay) + hairline-joined gear matrix (`WDI-LAY-002`) |
| 6 | Live Quote Estimator (`#pricing`) | `paper` (`#ECE7DC` tonal band) | Radical upfront pricing honesty (`CP-006`/`CP-011`) | Monumental `tabular-nums` quote readout (`WDI-CMP-006`), stage/duration/add-on toggles, live `18% GST` math timeline, exact cancellation cutoff (`WDI-UXP-009`), direct `Hold This Estimate` handoff |
| 7 | Client Stories & FAQ (`#faq`) | `paper` (`#F6F3EC`) | Resolve lingering buyer doubt | Sector-grouped hairline quote trio (real roles/deliverables, no fake logo bloat) + clean accessible FAQ accordion |
| 8 | Closing CTA & Footer | `dark` (`#111113`) | Memorable inverted crescendo & utility | Oversized closing `Instrument Serif` CTA (`Hold a Date` + `View Studio Spec`) + grounded Bengaluru studio footer, hours, address, `/llms.txt` link, keyboard-clean landmarks |

## Visual & Interactive Signature Details

- **Optical Crop Registration Marks:** Tiny `1px` L-bracket hairline ticks placed exclusively on active proofing plates and the hero loupe corner (echoing camera ground-glass framing—never decorative floating blobs).
- **Safelight Status Dot:** Calm `6px` square status indicator (`Live on Stage A · Tether Ready`) with subtle reduced-motion-safe presence—echoes darkroom safelight lamps and real studio availability.
- **Zero Card Soup:** Dense data (lighting specs, gear matrix, workflow steps, EXIF ledger) lives on shared `1px` hairline dividers or semantic `<dl>` definition lists, never shadow-stacked rounded cards.
- **Full Dual-Polarity Token Hygiene:** Every section carries `data-surface="dark"` or `data-surface="paper"` so CSS custom properties flip ink, muted ink, rules, focus ring, and accent ink automatically with verified `≥ 4.5:1` contrast.
