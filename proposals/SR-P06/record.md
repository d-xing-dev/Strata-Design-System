# SR-P06 — `st-stat--compact` + precedence rule

| | |
|---|---|
| ID | SR-P06 |
| From | UX pipeline v2 test review (cases C, D, E), raised by Dong |
| Received | 2026-12-13 |
| Path | Full |
| Status | **Closed: rule accepted, variant built, experimental (E-39)**. Handover pending in `SR-P05/` |

## §1 Intake

| Field | Content |
|---|---|
| ID | SR-P06 |
| Proposed name | `st-stat--compact` + precedence rule |
| Job | Show summary figures without competing with the screen's main region. |
| Why nothing existing serves | `.st-stat` (28 px figure). On case C's summary the stat cards became louder than the anchor; Strata's anatomy and the composition contract ("the anchor is the loudest thing") contradicted each other. |
| Behaviour required | A compact stat: figure at body-large size, label, optional meter. Add a precedence rule to USAGE: **the screen's composition decides emphasis; a component's default size never overrides the screen's anchor.** Also expose `.st-stat__meter` as a standalone meter (case D used a stand-in progress bar, CP-02). |
| Inspiration | see list below |
| Consumers | Case C `summary.at-a-glance`, `portfolio.count-strip`; Case D `starter-panel.facts` (meter). **3 regions, 2 engagements.** |
| Workaround in force | Neutral stat cards (case C) and a stand-in meter (case D). Cost: wrong emphasis on C's summary; off-system meter in D. |

**Type (proposed for triage):** enhancement (variant) + rule

**Inspiration (sources):**
  - Asana portfolio progress (small figures beside the list) — capture `summary--asana-progress--1.jpg`
  - PatternFly dashboard summary cards — capture `summary--patternfly--1.jpg`

**Precedent images supplied:**
- `precedents/summary--asana-progress--1.jpg`
- `precedents/summary--patternfly--1.jpg`

The images are captures from the test engagements. Stage 3 (convention) should still capture
its own precedents and build the convention table; these are a starting point, not the table.

**Decision rights:** Precedence rule is a rule change — Dong decides. Variant: maintainer.

## §2 Triage

*Checked against the repo on 13 Dec 2026.*

- **Type and path:** enhancement (variant) + rule. Full path.
- **One part is already shipped.** `.st-meter` exists as a standalone class (CSS: `.st-meter, .st-stat__meter`, shipped 6 Sep 2026). Case D drew a stand-in because the skill's copy of Strata was older. No Strata change; see SR-P11.
- **The stat's own usage rule already limits it:** "the one number a person reads before anything else. Rows of two to four." On case C's summary the stats are not the anchor, so the use was arguably outside "Applies to".
- **Compact variant:** `.st-stat__figure` uses the display tokens (28px). A compact figure must use an existing type class; no new size.
- **Precedence rule** ("the screen's composition decides emphasis") is a rule change: Dong decides. It would be written in the E-32 form.
- **Next:** Dong on the rule; stage 3 for the variant.

## §3 Convention

*Evidence labels: **Image** = a capture in `precedents/`; **Doc** = the published page, fetched 13 Dec 2026; **Experience** = not captured.*

| Element | What most products do | Products | Evidence |
|---|---|---|---|
| Summary figures beside a list | Small figures, quieter than the list | Asana portfolio progress | Image |
| Summary cards on a dashboard | Larger figures where the cards are the page | PatternFly dashboard | Image |

Two sources only, and they agree that size follows the role of the figures on the screen. Thin evidence: experimental.

## §4 Verdict

**Rule accepted (Dong, 13 Dec 2026); `.st-stat--compact` built as experimental.**

| Asked for | Built | Why it changed |
|---|---|---|
| "Figure at body-large size" | Figure at the `heading-md` step (15px / 600) | No new type size; the ramp has four |
| Expose `.st-stat__meter` as a standalone meter | Nothing | `.st-meter` has existed since 6 Sep 2026 |

Two forms were rendered: inline (figure and label on one line) and stacked. The stacked form keeps the stat's parts, so the meter, delta and `--unavailable` still apply. **Promotion:** a second consumer.
