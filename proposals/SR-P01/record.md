# SR-P01 — `st-tag--bold` (status, bold appearance)

| | |
|---|---|
| ID | SR-P01 |
| From | UX pipeline v2 test review (cases C, D, E), raised by Dong |
| Received | 2026-12-13 |
| Path | Full |
| Status | **Closed: built (E-35)**. Handover pending in `SR-P05/` |

## §1 Intake

| Field | Content |
|---|---|
| ID | SR-P01 |
| Proposed name | `st-tag--bold` (status, bold appearance) |
| Job | Show a record's status so that people can find every item in one state by scanning a long list, without reading each row. |
| Why nothing existing serves | `.st-tag` dot-chip. It fails at scanning: the state is carried by a small dot and a word, so at 20+ rows a person must read row by row. USAGE rule "one tag everywhere" forbids any filled appearance. |
| Behaviour required | Filled background in the state colour, plus the state word (never colour alone), optional leading icon. Same states as `.st-tag` (success / warning / danger / info / neutral). Not interactive by default; the interactive form follows `.st-tag--interactive`. Contrast of word on fill meets AA in both brands and both themes. Usage: **bold** when status is the scanning key of a list or table; **subtle** (current dot-chip) inside text, facts and dense secondary positions. |
| Inspiration | see list below |
| Consumers | Case C `portfolio.project-list` (overall + 3 sub-RAG columns), `project.history`, `summary.went-red`; Case D `starters.readiness-list`, `starter-panel.task-list`. **5 regions, 2 engagements.** |
| Workaround in force | Neutral dot-chip with a word (case C, D). Cost: the colour scan that is the dominant job in C is lost; the Draft scans slower than the reference. Does not block, but it is the most visible regression in the test. |

**Type (proposed for triage):** enhancement (variant) + rule change

**Inspiration (sources):**
  - Atlassian Design System — Lozenge, "subtle" and "bold" appearances: https://atlassian.design/components/lozenge
  - Atlassian Projects portfolio list (filled status per row) — capture `portfolio--atlassian-projects--1.jpg`
  - SAP Fiori list report (semantic status colour) — capture `overview--fiori-list-report--1.jpg`

**Precedent images supplied:**
- `precedents/portfolio--atlassian-projects--1.jpg`
- `precedents/overview--fiori-list-report--1.jpg`
- `precedents/C3.jpg`

The images are captures from the test engagements. Stage 3 (convention) should still capture
its own precedents and build the convention table; these are a starting point, not the table.

**Decision rights:** Rule change ("one tag everywhere") — Dong decides before work continues.

## §2 Triage

*Checked against the repo on 13 Dec 2026.*

- **Type and path:** enhancement (variant) + rule change. Full path.
- **The rule exists as quoted.** `USAGE.md` §Appearance axes ("one tag, everywhere"), `PATTERNS.md` governing rules, `RESOLUTION-MAP.md` row `status-indicator`. It is also a project invariant.
- **Origin of the rule:** ledger E-09 records the dot-chip as "Dong's locked pick". Never-colour-alone is noted there as still holding; it is not given as the cause. So the batch's assumption of an accessibility origin is **not supported** by the ledger. This is a visual-language decision, and reopening it is Dong's call.
- **Not the retired pill.** E-09 retired a *tinted* pill. This request is a *solid* fill with a word. It is still a second tag expression.
- **Evidence seen:** `precedents/C3.jpg` shows the loss plainly: the copied design's RAG column scans by colour, the Draft's column must be read.
- **Under E-32** this rule is held as written until decided.
- **Duplicates:** none.
- **Next:** Dong decides the rule. Then stage 3 (capture Atlassian lozenge, Fiori status, Carbon tag) and new contrast pairs for word-on-fill, both brands, both themes.

## §3 Convention

*Evidence labels: **Image** = a capture in `precedents/`; **Doc** = the published page, fetched 13 Dec 2026; **Experience** = not captured.*

| Element | What most products do | Products | Evidence |
|---|---|---|---|
| Status in a long list | Colour on the status itself, with a word | Atlassian Projects, SAP Fiori list report | Image |
| Form of the colour | **A light tint** behind a word (Atlassian), or **coloured text** with no fill (Fiori). Neither capture shows a solid fill | Atlassian, Fiori | Image |
| A stronger form for emphasis | A "bold" solid variant beside the subtle one | Atlassian Design System lozenge | Experience (the page did not render) |
| Tag colours | A palette of fills; no status guidance | Carbon | Doc |
| Never colour alone | A word in every chip | all | Image |

**Mapping to Strata:** word in a chip — exists (`.st-tag`). Colour on the chip itself — missing. **Rule conflict:** "one tag everywhere" (E-09, Dong's locked pick). Taken to Dong; decided 13 Dec.

**Open element after the sweep:** the form of the fill. The request said "filled"; the captures show a tint. Rendered in stage 5.

## §4 Verdict

**Build. Dong's decision, 13 Dec 2026:** a second tag expression, only where status is the key a list is scanned by. Spec and renders: `spec.md`, `options/`.

| Asked for | Built | Why it changed |
|---|---|---|
| `st-tag--bold`, states success / warning / danger / info / neutral | `.st-tag--bold` with the existing **hue** modifiers (`--green`, `--amber`, `--red`, `--blue`, `--teal`, `--magenta`) and a neutral | `.st-tag` has hue modifiers, not state names. One vocabulary |
| "The interactive form follows `--interactive`" | Never combined with `--interactive` | A filter is a dot-chip; the hover of an interactive tag would erase the fill |
| Bold wherever status is a scanning key, including sub-status columns | One bold status column per table; sub-status chips may use `--sm` | Two solid columns compete and neither scans |

**Deviation from convention (1 of a budget of 2):** solid fill, not the tint the captures show. Reason: the luminance ladder, an invariant that protects contrast, gives every hue one lightness per grade, so tints of red and amber did not separate when rendered.

**Not checked:** a looking test inside case C's real screen; colour-vision simulation.
