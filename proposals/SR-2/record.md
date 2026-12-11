# SR-2 · Page schematic canvas — request record

This file is the persistent record of one request. Every stage of `update-strata` writes
its output here, so the request can be resumed in a later session without re-reading the
thread.

| Field | Value |
|---|---|
| ID | SR-2 (engagement namespace; kept as raised — the raising stage owns numbering) |
| From | Anaplan Semantic Layer workbench, UX-03 page screen, approved by the product owner 2026-12-08 |
| Received | 2026-12-08 |
| Path | Full (new component) |
| Status | **Built, experimental** — E-29, 2026-12-08 |

## 1 · Intake (normalised to the eight fields)

| Field | Content | Source |
|---|---|---|
| Proposed name | "Page schematic canvas" → **`st-schematic`** | Request |
| Job | Show how another surface arranges its parts, read-only, so a person recognises it by its layout and can select one part. Pattern name: **`arrangement-schematic`** | Request §WHAT THE SCREEN DOES |
| Why nothing existing serves | `.st-grid` is our own page structure: 16 columns, collapses below 672px. `.st-tile` has the box but no placement. No lane, no slide frame, no marked state | UX-03 §7; checked against `build.py` |
| Behaviour required | Row × column-span placement on 12 columns; side-panel lane; report slides; states default, hover, selected, marked, selected+marked; badge row that wraps whole chips; ordered-list fallback; click / Enter selects; read-only | Request items 1–8 |
| Inspiration | Anaplan New UX page builder in designer mode (help pages 7182b769, 747e7785, c4c27b0f, 5f6ed2f2) | Request; UX-03 §4.6 |
| Consumers | `workbench.page-layout` (8 states); drives `workbench.card-detail` and `workbench.page-uses` | Request |
| Workaround in force | `rq-page`, `rq-canvas`, `rq-lane`, `rq-box` in the Draft, outlined in magenta | Request |
| **Gap** | Inspiration is text only: no screenshot of how the builder draws a card, a selected card or a highlighted card | Intake check |

## 2 · Triage

- Type: **new component** (plus two layout tokens and one small extension of `.st-tile--selected`).
- Path: **full**.
- Duplicates: none. The withdrawn SR-1 (tree) and SR-3 (linked selection) are not this. The open tree request of 2026-09-08 is unaffected.

## 3 · Convention

**Evidence limit, stated first.** The skill asks for screenshots. This run could not store
any: the Anaplan help text describes behaviour, not form (the Boards page mentions only
that "context selectors outline in blue" on hover), and image search results were not
retrievable as files. Conventions marked *Experience* below come from the maintainer's
knowledge of the named products, not from captured images. **Re-check them against
screenshots when the engagement can capture the builder.**

| Element | What most products do | Products | Evidence |
|---|---|---|---|
| Placement | Parts keep the source's proportions; nothing reflows | Anaplan board designer; Figma frames; Power BI report canvas; Tableau dashboard layout | Anaplan help ("cards can be rearranged and resized" on a board); *Experience* |
| Selected part | A solid outline in the accent colour | Figma, Power BI report editor, Tableau dashboard editor, Anaplan designer (blue outline on hover of selectors) | *Experience*; Anaplan help (hover outline) |
| Hover | A lighter outline or lift | Same | *Experience* |
| "These parts match" | A **fill highlight** on the matching items; the rest unchanged or dimmed | Browser find-in-page, code editor search, Tableau highlight action, Power BI lineage highlight | *Experience* |
| Part label | Type, then title | Anaplan designer cards; Power BI visual headers | UX-03 A3 |
| Narrow / no layout | An ordered list | Figma layer list; Power BI selection pane; Tableau item hierarchy | *Experience* |
| Keyboard | One tab stop; arrow keys move between parts; Enter or Space acts | WAI-ARIA APG Grid pattern, "layout grid" | **Known** — APG: "grouping with a grid can dramatically reduce the number of tab stops"; a cell holding one button is the recommended design |

### Mapping to Strata

| Element | Strata | Action |
|---|---|---|
| Box | `button.st-tile.st-tile--clickable` | **Exists** — reuse (fork R1b collection card) |
| Selected | `.st-tile--selected` (2px `border-interactive`) | **Exists** — join `[aria-selected="true"] > .st-tile` to the same rule, so the ARIA state and the look cannot drift |
| Hover | `.st-tile--clickable:hover` | **Exists** |
| Focus | `.st-tile--clickable:focus-visible` | **Exists** |
| Badges | `.st-tag--sm`, nowrap (P-2) | **Exists** |
| Match highlight | `--st-highlight` (primary 20 / 90), "Range fills, text highlight" | **Exists as a token**; new use |
| Placement grid, lane, slide, list fallback | — | **Missing** → build |
| Empty | `.st-empty` | **Exists** |

### Rule conflicts

None for SR-2. (The Draft's right panel conflicts with the `.st-shell__panel` rules — tab
cap of three, never persistent — but that is outside this request; it is reported in the
reply.)

## 4 · Verdict — **build, experimental**

- **Useful:** one consumer region (count of one). Real evidence, narrow base.
- **Unique:** no existing part places items on a foreign grid without reflow.
- **Fits the invariants:** yes — no new colour, reads density through `.st-tile`, uses the dot-chip.
- **Experimental** because the evidence is one engagement and the convention table rests partly on experience, not captured images. Promote to stable when a second consumer uses it or the screenshots confirm the conventions.

Decided by: maintainer, under Dong's rule of 2026-12-08 (one option clearly best → proceed).

## 5 · Specify — see `spec.md`

## 6–7 · Build and verify — see `verification.md`

## 8–9 · Record and reply — see `reply.md`
