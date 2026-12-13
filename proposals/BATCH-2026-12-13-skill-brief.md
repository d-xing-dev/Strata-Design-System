# Skill update brief — UX pipeline skills, from the Strata project

| | |
|---|---|
| Written | 13 Dec 2026, by the Strata project (update-strata) |
| For | The session that maintains the UX pipeline skills |
| Answers | Batch SR-P01 to SR-P10 (UX pipeline v2 test), plus SR-P11 raised in the review |
| Decided by | Dong, 13 Dec 2026 |

## Purpose

The v2 test showed copied, tested designs being changed when they reached Strata. The batch
named one cause: Strata's "always / never" rules. The Strata review found a second cause: **the
skills render from a copy of Strata that is three months old.** This brief asks for five
changes to the skills. Strata's own changes are already written (ledger E-31 to E-40).

You are free to choose where each change lives in the skills. The outcomes under "Done when"
are the requirement; the file names are what the Strata session saw on 13 Dec.

## What Strata decided

| ID | Request | State |
|---|---|---|
| SR-P09 | Rules as defaults | **Accepted with a change.** Departures are allowed only through four tests (Change 2) |
| SR-P11 | Skills link to Strata | **Accepted** (Change 1) |
| SR-P05 | Way back + crumb defect | **Built** (Change 5). `.st-crumb` no longer indents 40px |
| SR-P01, P02, P06, P07, P08 | Filled tag, toast action, compact stat, panel sizes, shell | **Built or accepted, some in part** (Change 5) |
| SR-P04 | Page-title size | New size **declined**. Reopened for a different reason (Change 4) |
| SR-P10 | Product accent | **Declined**, revives when an enterprise engagement asks |
| SR-P03 | List | **Not started.** `.st-meter` already exists (Change 4) |

Each record, with its source check: `proposals/<ID>/record.md` in the Strata repository.

## Change 1 — Pull Strata at the start of each run; hold no copy (SR-P11)

**Now:** `raise-design-fidelity/references/design-system/` holds 15 files copied by hand.
Its stylesheet is 131 KB; the current one is 156 KB. It has no `.st-meter`, no
`.st-schematic`, no `changelog.md`, and its `usage.md` lacks the sentence that gives a page
title `.st-display`. `design-ux-wireframes` and `design-screen-compositions` point at that
folder too.

**Change to:**

1. Delete that folder from the skill package.
2. At the start of a run that touches Strata, get the current snapshot:
   `git clone --depth 1 https://github.com/d-xing-dev/Strata-Design-System`, then use its
   `dist/skill-snapshot/` folder. The repository is public; a cloud session cloned it with no
   credentials on 13 Dec.
3. Only on Dong's computer, when GitHub cannot be reached and the Strata folder is connected:
   use that folder's `dist/skill-snapshot/`, and record that you did.
4. Otherwise, if the pull fails: **stop and say so.** Do not render from memory.
5. Record the commit ID (`git rev-parse HEAD`) in the artefact's manifest and its README.
   With no git, record the SHA-256 of `manifest.json`.
6. Read the pulled `changelog.md` and `README.md` before resolving any component.
7. Replace every path `raise-design-fidelity/references/design-system/<file>` with the pulled
   folder. This includes each call to `production-check.py`.

**Done when:** a search of every skill for `references/design-system` returns nothing; a run
prints the Strata commit it used; a run with the network blocked stops with one clear line.

## Change 2 — A departure from a Strata rule must pass four tests (SR-P09)

Strata's `usage.md` now opens with a section, *How to read a rule*. Read it; it is the source.
In short: a rule is an **invariant** (listed there, absolute) or a **default**. Three rules are
**held as written** until Dong decides them: the dot-chip is the only tag, a toast carries no
action, and the shell regions.

When the chosen design and a default disagree, the Draft may follow the chosen design **only
when all four can be written down**:

1. The rule is not an invariant and is not held.
2. **Precedent:** a shipped product or published design system does it, for a similar job,
   with the captured screen and its source.
3. **Principle:** the named UX principle it serves here. "Cleaner" is not one.
4. **No variant fits:** each existing Strata variant considered, and why it fails here.

If one is missing: draw the default, and raise the gap as a request.

**Change `11-draft/DIFFERENCES.md`** (defined in `design-ux-wireframes/references/render-contract.md`)
so each row carries: the rule and where it is written (file and section, **quoted, not
paraphrased**); what the chosen design does; what was drawn; the precedent; the principle; the
variants rejected; the request ID.

**Done when:** every row of `DIFFERENCES.md` in a test run has all four answers or shows the
default was drawn; no row quotes a rule that is not in the pulled documents.

## Change 3 — A review at the end, by an agent that did not draw (Dong, 13 Dec)

Add one review step after the Draft, and again at each fidelity promotion. A separate agent
runs it. It receives only the rendered screens, the chosen variation's captures, the pulled
Strata snapshot and `DIFFERENCES.md`. The reason: an author's own justification is weak
evidence, because a language model can justify almost any choice.

It checks three things:

1. **Visual consistency across screens.** The same pattern wears the same expression
   everywhere (status, page title, lists, spacing, type classes). Report each inconsistency
   with the two screens that disagree.
2. **Each departure.** The four answers are real: the capture exists, the variant names exist
   in the pulled stylesheet. A departure that fails is redrawn as the default.
3. **Each stand-in and request.** Before raising "Strata lacks X", search the pulled
   stylesheet and `usage.md` for it. A request for something Strata has is a defect in the run,
   not a request.

It then **raises the new variants to Strata**: one request per surviving departure or stand-in,
in the eight-field intake format, with precedent images, as one batch folder like
`strata-proposals-SR-P01-P10.zip`. Reuse a request's ID when a later engagement meets the same gap.

**Done when:** a test run produces a review report and a request batch with no request for an
existing class; two screens with different status expressions are reported.

## Change 4 — Three corrections that need no Strata change

- **Page title:** `usage.md` says `.st-display` (28px); Strata's own reference page draws 15px, which is most likely what case C copied. Until Dong decides (SR-P04), follow `usage.md`. Do not ask for a new size.
- **Meter:** `.st-meter` is a standalone class. Remove the stand-in progress bar.
- **Breadcrumb:** remove any local reset of `.st-crumb` padding once Strata E-31 is pushed.

## Change 5 — Six decisions built into Strata on 13 Dec (E-34 to E-40)

Dong decided the six open requests the same day. **One of them breaks the gate until the
skills change, so do it before Strata is pushed.**

1. **Declare screen depth (required).** Every screen the Draft emits carries
   `data-screen="top"` or `data-screen="detail"`: on `.st-shell__main`, or on each screen
   container in a multi-screen file. `production-check.py` now fails a shell with no declaration.
2. **One way back on every detail screen (required).** Explorer shell: `.st-crumb`. Task shell:
   `.st-back`, named for its destination ("Back to starters"). Never both, never neither. A
   panel is not a detail screen.
3. **Status tag.** Default: the dot-chip. Use `.st-tag--bold` only for the one status column a
   list or table is scanned by. Hue modifiers, not state names: `st-tag--red`, not `--danger`.
4. **Toast.** One optional action (`.st-toast__action` on a ghost button) when ignoring it
   loses nothing, it commits nothing irreversible, and it asks no question. Record where the
   same result stays reachable. The Draft implements the timing if it is interactive.
5. **Shell.** The rail may carry the primary navigation when the chosen frame does; then the
   header has no nav and holds `.st-shell__menu`. Choose once per product and record it with
   the shell variant. `app.work-waiting` is still required when a flow crosses personas.
6. **Panel.** `.st-shell__panel--wide` for a record with four jobs; four tabs at most there,
   three at the standard width. One width per product. No resize.
7. **Stats.** `.st-stat--compact` when the stats are not the screen's anchor. The composition
   decides emphasis.

Read `specimen-list-detail-<brand>.html` in the snapshot before drawing a list with a detail
panel: it shows all seven together. Remove the stand-ins these replace (`rq-panel--wide`, the
stand-in toast, the hand-restored back links).

**One finding for the pipeline's own gate:** `production-check.py --screenshots` captures the
dark theme at once after switching, while buttons and tabs are still changing colour. Treat a
dark capture with an unreadable button or tab as suspect, and re-capture after 0.5 s.

**Done when:** a test Draft passes the pulled `production-check.py` in full mode; no `rq-`
stand-in remains for these seven; `DIFFERENCES.md` no longer lists them.

## What does not change

- The pipeline still copies a tested design first. Nothing here reverses that.
- The misfit path stays: a product that does not fit Strata (case E) takes another design system.
- The eight type classes and the four type sizes.
- `st-list` (SR-P03) is not built yet: keep the declared stand-in and its `DIFFERENCES.md` row.

## Assumptions behind this brief

| Assumption | Label | Confidence | What would change it |
|---|---|---|---|
| The skill's copy of Strata is the pre-6-Sep one | Known: measured in the synced skills, 13 Dec | High | — |
| A cloud session can pull the repository without credentials | Known: done on 13 Dec | High | The repository being made private |
| Every place the skills run can reach GitHub | Inferred | Medium | A locked-down client environment; then step 4 stops the run |
| A subagent is available for the end review wherever the pipeline runs | Filled in | Medium | If not: run the review as a fresh session on the saved artefacts |
| Agents will apply the four tests as written | Filled in | Medium | The next pipeline test |

## Report back to the Strata project

1. The skills changed, and for each "Done when": met, or what differs.
2. The Strata commit ID the first test run printed.
3. Any rule in the pulled documents that an agent still applied literally and wrongly.
