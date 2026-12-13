# SR-P09 — USAGE.md: rewrite rules as defaults

| | |
|---|---|
| ID | SR-P09 |
| From | UX pipeline v2 test review (cases C, D, E), raised by Dong |
| Received | 2026-12-13 |
| Path | Full |
| Status | **Closed: accepted with a change (E-32)**. Handover pending |

## §1 Intake

| Field | Content |
|---|---|
| ID | SR-P09 |
| Proposed name | USAGE.md: rewrite rules as defaults |
| Job | Keep products consistent while letting a copied, tested design keep what makes it work. |
| Why nothing existing serves | USAGE.md and PATTERNS.md use "always / never" sentences written before the convention-before-invention method. Agents apply them literally, so each one silently overrides copied designs (all three test cases). |
| Behaviour required | Every usage rule takes the form: **Default:** X. **Use Y instead when** Z. **Other departures:** record them with a reason (the engagement's DIFFERENCES file). Rules that protect accessibility or the invariants stay "always/never" and are marked as invariants. Each rewritten rule is checked against convention (stage 3) as it is touched; rules with no convention and no fundamental behind them are dropped. |
| Inspiration | see list below |
| Consumers | Every engagement; in this test 9 rules across cases C, D, E (see the batch README). **All regions.** |
| Workaround in force | The UX pipeline now records each clash in DIFFERENCES.md and draws the copied design's way, raising the clash. Cost: every engagement re-raises the same rules until USAGE changes. |

**Type (proposed for triage):** rule change (documentation, all rules)

**Inspiration (sources):**
  - GOV.UK Design System guidance format ("When to use / When not to use"): https://design-system.service.gov.uk/components/
  - Material Design 3 usage pages (defaults with alternatives): https://m3.material.io/
  - update-strata itself: "When a Strata rule blocks a convention, the rule might be wrong."

**Precedent images supplied:**
- (none — documentation change)

The images are captures from the test engagements. Stage 3 (convention) should still capture
its own precedents and build the convention table; these are a starting point, not the table.

**Decision rights:** Rule change across the document — Dong decides the format once; then each rule follows it.

## §2 Triage

*Checked against the repo on 13 Dec 2026.*

- **Type and path:** rule change (documentation, all rules). Full path.
- **Partly already true:** `USAGE.md` is already written as "Applies to / Does not apply to / When it almost fits", and it already says "build what you need, and report it". What was missing: which "never" is absolute, and what a departure must prove.
- **Conflict found:** `RESOLUTION-MAP.md` says a fork that fits neither branch is "a finding for the map, not a local judgement call". Kept, and joined to the new rule: the engagement may draw a departure that passes the tests, and it raises the finding either way.
- **Duplicates:** none.

## §3 Convention
_Experience only; see the verdict._

## §4 Verdict

**Build (documentation). Dong's decision, 13 Dec 2026.**

Convention (stage 3) rests on **experience**, not captures: GOV.UK ("When to use / When not to use"), Material and Carbon usage pages all state a default and its named alternatives. No image applies to a documentation format.

| Asked for | Built | Why it changed |
|---|---|---|
| "Other departures: record them with a reason" | A departure must pass **four tests**: not an invariant; a real precedent with its capture; a named UX principle; a reason why no existing variant fits | Dong, 13 Dec: keep departures, make them precise. A free-text reason can justify anything |
| Rewrite every rule now | One section, *How to read a rule*: every rule not in the invariant list **is read as a default** from today, and is rewritten when next touched | The request itself says each rule is checked against convention as it is touched |
| Accessibility and invariant rules "stay always/never" | An explicit invariant list of nine rows | "Marked as invariants" needs one place to look |
| — | Three rules **held as written** until their own request is decided (SR-P01, SR-P02, SR-P05/P08) | Each may have an accessibility or invariant origin; they should not open by a side door |
| — | A departure is also a request, raised by the pipeline's end review | Dong, 13 Dec; without it every engagement argues the same case again |

Files: `USAGE.md`, `PATTERNS.md`, `RESOLUTION-MAP.md`. Ledger E-32. The skill side is in `proposals/BATCH-2026-12-13-skill-brief.md`.

**Not checked:** whether agents in a real run apply the four tests as written. The next pipeline test shows that.
