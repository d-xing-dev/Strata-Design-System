# SR-P08 — Shell spec: only landmarks are required

| | |
|---|---|
| ID | SR-P08 |
| From | UX pipeline v2 test review (cases C, D, E), raised by Dong |
| Received | 2026-12-13 |
| Path | Full |
| Status | **Closed: accepted in part (E-37)**. Handover pending in `SR-P05/` |

## §1 Intake

| Field | Content |
|---|---|
| ID | SR-P08 |
| Proposed name | Shell spec: only landmarks are required |
| Job | Let each product keep the frame it copied, while every screen keeps its accessibility landmarks. |
| Why nothing existing serves | SHELL-SPEC.md: primary navigation belongs in the header; the rail is for within-section routes; `app.work-waiting` is required when flows cross personas. Neither the Atlassian nor the PatternFly reference has these. |
| Behaviour required | Required: landmarks (banner, navigation, main, complementary where present) and the way-back invariant (SR-P05). Everything else — header vs rail for primary navigation, work-waiting badge, utility placement — becomes a documented **pattern with "use when"**, not a requirement. The rail component may carry primary navigation. |
| Inspiration | see list below |
| Consumers | Case C `app.primary-nav` (rail, 3 screens), Case D `app.primary-nav` (rail) and missing `app.work-waiting` (SR-03). **2 regions, 2 engagements.** |
| Workaround in force | Rail drawn with the secondary-nav component (SR-02); work-waiting not drawn (SR-03). Cost: misuse of a component for its documented purpose. |

**Type (proposed for triage):** rule change (SHELL-SPEC.md)

**Inspiration (sources):**
  - Atlassian Projects app frame (primary navigation in a left rail) — capture `portfolio--atlassian-projects--2.jpg`
  - PatternFly page layout with vertical nav — capture `overview--patternfly-primary-detail--0.jpg`
  - WAI-ARIA landmark regions: https://www.w3.org/WAI/ARIA/apg/practices/landmark-regions/

**Precedent images supplied:**
- `precedents/portfolio--atlassian-projects--2.jpg`
- `precedents/overview--patternfly-primary-detail--0.jpg`

The images are captures from the test engagements. Stage 3 (convention) should still capture
its own precedents and build the convention table; these are a starting point, not the table.

**Decision rights:** Rule change — Dong decides.

## §2 Triage

*Checked against the repo on 13 Dec 2026.*

- **Type and path:** rule change to `SHELL-SPEC.md`. Full path.
- **The rules exist as described.** Region table: `app.primary-nav` is `.st-shell__nav` (header), "Always"; `app.secondary-nav` is the rail, when navigation depth is 2 or more; `app.work-waiting` when any flow crosses personas.
- **This is the largest change in the batch.** `SHELL-SPEC.md` says `app.work-waiting` "is the one that justifies the whole approach". Making it optional reverses the stated centre of the shell.
- **Evidence seen:** `precedents/C3.jpg` and SR-P07's `D3.jpg` both show the Draft carrying primary navigation in the rail, against the spec.
- **Depends on SR-P05** (the way-back invariant).
- **Under E-32** the shell regions are held as written until decided.
- **Next:** Dong decides; then stage 3 (Atlassian, PatternFly, Fiori frames).

## §3 Convention

*Evidence labels: **Image** = a capture in `precedents/`; **Doc** = the published page, fetched 13 Dec 2026; **Experience** = not captured.*

| Element | What most products do | Products | Evidence |
|---|---|---|---|
| Primary navigation | A left rail | Atlassian Projects, PatternFly page layout | Image |
| Landmarks | banner, navigation, main, complementary | WAI-ARIA APG landmark regions | Experience (not fetched today) |
| A surface for work handed to me | Not present in either frame | Atlassian, PatternFly | Image |

## §4 Verdict

**Accepted in part. Dong's decision, 13 Dec 2026.**

| Asked for | Decided | Why |
|---|---|---|
| The rail may carry primary navigation | **Yes.** Default stays the header; the rail when the copied frame uses one or the routes do not fit at 1024px. One place per product | Both reference frames do it |
| `app.work-waiting` becomes optional | **No.** Required whenever a flow crosses personas | It is the one region this shell derives; no evidence that removing it helps users |
| Utility placement becomes a pattern | Yes; the cap of four stays | — |
| — | `.st-shell__menu` added | A rail hidden below 672px must stay reachable |

**Declined part, with its revival trigger:** optional work-waiting. Revive with evidence from user testing that the indicator is ignored or harmful in a product whose flows cross personas.
