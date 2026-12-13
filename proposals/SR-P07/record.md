# SR-P07 — `st-panel` sizes; tab cap as guidance

| | |
|---|---|
| ID | SR-P07 |
| From | UX pipeline v2 test review (cases C, D, E), raised by Dong |
| Received | 2026-12-13 |
| Path | Full |
| Status | **Closed: built, experimental (E-38), two parts changed**. Handover pending in `SR-P05/` |

## §1 Intake

| Field | Content |
|---|---|
| ID | SR-P07 |
| Proposed name | `st-panel` sizes; tab cap as guidance |
| Job | Show a selected record's detail beside the list at a width that fits its content. |
| Why nothing existing serves | `.st-panel` fixed at 320 px; USAGE caps panel tabs at three. |
| Behaviour required | Panel sizes narrow (320 px) and wide (~600 px, or a share of the viewport), resizable optional; below a breakpoint the panel becomes full-screen. Tab count becomes guidance ("prefer three or fewer; more when the record has distinct jobs"), not a cap. |
| Inspiration | see list below |
| Consumers | Case D `app.detail` / `starter-panel.*` (4 tabs). **1 region group, 1 engagement** — candidate for **experimental** build. |
| Workaround in force | Stand-in `rq-panel--wide` (CP-01) and four tabs drawn as V2 (SR-01). Cost: off-system width; worked well in review. |

**Type (proposed for triage):** enhancement (variant) + rule change

**Inspiration (sources):**
  - PatternFly — Drawer / primary-detail (panel widths, resizable): https://www.patternfly.org/components/drawer
  - PatternFly primary-detail capture `overview--patternfly-primary-detail--1.jpg`; case D render `D3.jpg`

**Precedent images supplied:**
- `precedents/overview--patternfly-primary-detail--1.jpg`
- `precedents/D3.jpg`

The images are captures from the test engagements. Stage 3 (convention) should still capture
its own precedents and build the convention table; these are a starting point, not the table.

**Decision rights:** Tab cap is a rule change — Dong decides. One consumer → experimental is likely.

## §2 Triage

*Checked against the repo on 13 Dec 2026.*

- **Type and path:** enhancement (variant) + rule change. Full path.
- **The two parts are one decision.** `USAGE.md` §`.st-shell__panel`: "The cap is three: three fit a 320px column, four are cramped". The cap exists *because of* the width (`--st-shell-panel: 20rem`). A wide panel removes the cap's reason.
- **Origin:** E-28, Dong's pick of 23 Aug 2026.
- **"Resizable" was declined on 6 Sep 2026** (CP-01 resize grip): drag resize needs persistence, a keyboard path and an `aria-valuenow` contract. The request brings no new reason, so that part stays declined.
- **Possible compose verdict for the width:** a product may already set `--st-shell-panel` once. Check at stage 4 whether a named wide size is needed at all.
- **Consumers:** one (case D). Experimental at most.
- **Next:** Dong on the tab cap; then stage 3 (PatternFly drawer).

## §3 Convention

*Evidence labels: **Image** = a capture in `precedents/`; **Doc** = the published page, fetched 13 Dec 2026; **Experience** = not captured.*

| Element | What most products do | Products | Evidence |
|---|---|---|---|
| Panel width | A share of the viewport: 25 / 33 / 50 / 66 / 75 / 100 percent, per breakpoint | PatternFly drawer | Doc, Image |
| Resizable | Optional, with a keyboard step and a labelled splitter | PatternFly | Doc |
| Small screens | All variants behave the same: the panel takes the screen | PatternFly | Doc |
| Tabs inside | Not documented | PatternFly | Doc |

One design system and one engagement: experimental.

## §4 Verdict

**Experimental build. Dong's decision, 13 Dec 2026.**

| Asked for | Built | Why it changed |
|---|---|---|
| Sizes narrow (320) and wide (~600, or a share of the viewport) | `.st-shell__panel--wide`: 40% of the viewport, 320 to 600px | A fixed 600px leaves the list 200px at 1056 with the rail. Measured with 40vw: list 378 / 512 / 728px at 1056 / 1280 / 1584 |
| Tab count becomes guidance | The cap follows the width: three at 320px, four when wide | The cap's reason was the width (E-28). Dong, 13 Dec |
| Resizable optional | Declined | Declined 6 Sep (CP-01): persistence, keyboard path, `aria-valuenow`. No new reason. Revival: a second consumer with one |
| Full-screen below a breakpoint | The existing sheet below 1056px, up to 600px wide | One behaviour for both widths |

Found while verifying: with any panel open below 672px the page was squeezed to 224px. Fixed as E-40.
