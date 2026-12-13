# SR-P05 — Invariant: every detail screen shows a way back

| | |
|---|---|
| ID | SR-P05 |
| From | UX pipeline v2 test review (cases C, D, E), raised by Dong |
| Received | 2026-12-13 |
| Path | Full |
| Status | **Closed: defect fixed (E-31), invariant built (E-34)**. Handover pending in `SR-P05/` |

## §1 Intake

| Field | Content |
|---|---|
| ID | SR-P05 |
| Proposed name | Invariant: every detail screen shows a way back |
| Job | Make sure a person on any detail or task screen can see where they are and return to the screen they came from. |
| Why nothing existing serves | `st-shell--task` hides `.st-crumb`, and no rule requires a replacement. Separate defect: `.st-crumb` does not reset list padding (40 px indent, case C SR-C12; case D). |
| Behaviour required | Add to the invariants: a screen below the top level shows a breadcrumb **or** a back link (`.st-back` if a back-link part is needed). The shell variant may swap one for the other but never remove both. The production check flags a non-top-level screen with neither. Fix the `.st-crumb` padding defect. |
| Inspiration | see list below |
| Consumers | Case D `app.locator` (starter panel), Case E `app.locator` (problem), Case C `app.locator` (project). **3 regions, 3 engagements.** |
| Workaround in force | Cases D and E restored a link by hand after the review found it missing. Cost: nothing flagged the loss; only a human-style review caught it. |

**Type (proposed for triage):** rule (invariant) + defect

**Inspiration (sources):**
  - GOV.UK Design System — Back link: https://design-system.service.gov.uk/components/back-link/
  - SAP Fiori object page (breadcrumb on detail) — capture `record--fiori-object-page--1.jpg`
  - TopLogger / Boulder Creator app frame (back on detail) — capture `frame--boulder-creator--1.jpg`

**Precedent images supplied:**
- `precedents/record--fiori-object-page--1.jpg`
- `precedents/frame--boulder-creator--1.jpg`

The images are captures from the test engagements. Stage 3 (convention) should still capture
its own precedents and build the convention table; these are a starting point, not the table.

**Decision rights:** Invariant change — Dong decides. The padding defect is light path and can go ahead.

## §2 Triage

*Checked against the repo on 13 Dec 2026.*

- **Type and path:** two parts. Defect: light path, done. Invariant: full path.
- **Defect, measured.** The documented markup is `<ol class="st-crumb">` and the rule never reset the list. In Chromium: 40px inline padding and a 12px block margin, so the trail sat 40px right of the heading below it. After E-31: 0px, and the trail and the heading share one edge (x = 256 for both, both brands).
- **The invariant request is stronger than written.** `SHELL-SPEC.md` contradicts itself: the region table says `app.locator` is present "Always"; the variant table says "Hidden — there is no hierarchy to be lost in" for the task shell; and the CSS has `.st-shell--task .st-crumb { display: none; }`.
- **Nothing exists yet:** no `.st-back` class, and no condition in `production_check.py` for a way back.
- **Open design question for stage 5:** how the gate knows a screen is below the top level. It needs a declared fact (for example a depth attribute on the shell, or the region register), not an inference.
- **Under E-32** the shell regions are held as written until decided.
- **Next:** Dong decides the invariant; then stage 3 (GOV.UK back link, Fiori object page).

## §3 Convention

*Evidence labels: **Image** = a capture in `precedents/`; **Doc** = the published page, fetched 13 Dec 2026; **Experience** = not captured.*

| Element | What most products do | Products | Evidence |
|---|---|---|---|
| A way back on a detail screen | Always present | Fiori object page, Boulder Creator, GOV.UK | Image, Image, Doc |
| Which one | A breadcrumb where there is a hierarchy; a back link in a linear or task journey | Fiori (breadcrumb), Boulder Creator and GOV.UK (back) | Image, Doc |
| Both together | **Never** | GOV.UK ("never together with the Breadcrumbs component") | Doc |
| Placement | Top of the page, above the title | GOV.UK, Boulder Creator | Doc, Image |
| Link text | "Back"; names the destination in complex services | GOV.UK | Doc |
| Form | A chevron that scales with the text, then the words | GOV.UK | Doc |

**Mapping to Strata:** breadcrumb — exists. Back link — missing (`.st-link` exists and is reused). A check — missing.

## §4 Verdict

**Build. Dong's decision, 13 Dec 2026.**

| Asked for | Built | Why it changed |
|---|---|---|
| "The shell variant may swap one for the other" | Explorer: `.st-crumb`. Task: `.st-back`. Never both | GOV.UK convention; the task shell keeps hiding the trail |
| The gate "flags a non-top-level screen with neither" | The screen **declares** `data-screen="top"` or `"detail"`; a shell with no declaration is itself a finding | Depth cannot be inferred from markup. A check that guesses can be satisfied by accident |
| — | A hidden detail screen (another route in one file) is judged by structure; a visible one must show its way back | Multi-screen artefacts |

Two forms of the back link were rendered (`SR-P01/options/`): link colour, and a quiet secondary colour. The quiet one read as a caption, not a link. Proof of the gate: nine test pages, five negative, listed in `verification.md`.

**Consequence:** every artefact with a shell fails the gate until it declares `data-screen`. This is in the skill brief.
