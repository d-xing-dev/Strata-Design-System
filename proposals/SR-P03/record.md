# SR-P03 — `st-list` (rows without a header)

| | |
|---|---|
| ID | SR-P03 |
| From | UX pipeline v2 test review (cases C, D, E), raised by Dong |
| Received | 2026-12-13 |
| Path | Full |
| Status | Stage 2 complete. Waits for stage 3 (precedent capture) and Dong on the fork rule |

## §1 Intake

| Field | Content |
|---|---|
| ID | SR-P03 |
| Proposed name | `st-list` (rows without a header) |
| Job | Let people scan a set of items one by one and open one, when they do not compare values across columns. |
| Why nothing existing serves | `.st-table`. It adds a header row, column alignment and table semantics that suit comparison, not scanning; USAGE "comparable rows are a table" forces it for any repeated rows. A list in a table reads as a spreadsheet. |
| Behaviour required | Rows with a leading visual (disc, avatar, icon), a primary line, a secondary line and an optional trailing value or action; optional group headers; whole row is one target opening the item. Semantics: `ul/li` with a link per row (not a grid). Density: comfortable and compact. Responsive: works at 390 px with 44 px+ touch targets. Usage: **table** when people compare across columns or sort; **list** when they scan and open. |
| Inspiration | see list below |
| Consumers | Case E `set-list.problem-list`; Case D `starters.readiness-list` (PatternFly primary-detail list); Case C none. **2 regions, 2 engagements.** |
| Workaround in force | Case E draws `.st-table` with a header row and group rows. Cost: reads as a spreadsheet, which the founder said it must not be. Case D used a table-like list with declared CSS. |

**Type (proposed for triage):** new part + rule change

**Inspiration (sources):**
  - Material Design 3 — Lists: https://m3.material.io/components/lists/overview
  - Carbon — Structured list vs Data table usage: https://carbondesignsystem.com/components/structured-list/usage/
  - TopLogger, Vertical-Life set lists — captures `set-list--toplogger--1.jpg`, `set-list--vertical-life--1.jpg`

**Precedent images supplied:**
- `precedents/set-list--toplogger--1.jpg`
- `precedents/set-list--vertical-life--1.jpg`
- `precedents/overview--patternfly-primary-detail--1.jpg`

The images are captures from the test engagements. Stage 3 (convention) should still capture
its own precedents and build the convention table; these are a starting point, not the table.

**Decision rights:** New component + rule change — Dong decides on the rule; the maintainer can proceed on the component if one option is clearly best.

## §2 Triage

*Checked against the repo on 13 Dec 2026.*

- **Type and path:** new part + a new fork branch. Full path.
- **The rule is misquoted, and the gap is real.** No sentence says "comparable rows are a table". The actual rule is fork R1 in `RESOLUTION-MAP.md`: R1a table when fields are compared *across*; R1b card list when items are few (about six or fewer) and heterogeneous. Many similar rows that people scan and open have **no branch**, so they fall to the table.
- **So this is a third branch (R1c), not a reversal** of R1a.
- **Scope question for stage 5:** the 390px width and 44px touch targets come from case E, which the batch calls a misfit. Strata has made no phone commitment. Decide there whether the list carries them.
- **Consumers:** case D (enterprise), case E (misfit).
- **Next:** stage 3 with its own captures; the component can proceed under the maintainer if one option is clearly best; the new branch is Dong's.

## §3 Convention
_Pending._

## §4 Verdict
_Pending._
