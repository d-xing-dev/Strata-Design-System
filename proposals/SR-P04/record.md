# SR-P04 — Type token: page-title step

| | |
|---|---|
| ID | SR-P04 |
| From | UX pipeline v2 test review (cases C, D, E), raised by Dong |
| Received | 2026-12-13 |
| Path | Full |
| Status | **Reopened 13 Dec 2026: waits for Dong.** The decline of the new size stands |

## §1 Intake

| Field | Content |
|---|---|
| ID | SR-P04 |
| Proposed name | Type token: page-title step |
| Job | Give each page a clear top-level heading so the eye has one entry point. |
| Why nothing existing serves | `.st-heading-md` (15 px), the largest heading step; the ramp has no page-title size and "never set font size" forbids a local one. |
| Behaviour required | One added step on the type ramp for page titles, about 24 px, weight from the existing heading family; one per page; both brands, both themes; scales down on narrow viewports. |
| Inspiration | see list below |
| Consumers | Case C page headings on portfolio, project, summary; Case D `starters.page-heading`. **4 regions, 2 engagements.** |
| Workaround in force | 15 px titles. Cost: no top-level hierarchy; noted as raise in case C. |

**Type (proposed for triage):** token

**Inspiration (sources):**
  - Atlassian Projects, Asana, PatternFly page titles (24 px class) — captures `portfolio--atlassian-projects--1.jpg`, `portfolio--asana--2.jpg`, `overview--patternfly-primary-detail--1.jpg`
  - PatternFly typography (page title sizes): https://www.patternfly.org/design-foundations/typography

**Precedent images supplied:**
- `precedents/portfolio--asana--2.jpg`
- `precedents/overview--patternfly-primary-detail--1.jpg`

The images are captures from the test engagements. Stage 3 (convention) should still capture
its own precedents and build the convention table; these are a starting point, not the table.

**Decision rights:** Token change — full path; Dong is informed, not blocked, unless it touches an invariant.

## §2 Triage

*Checked against the repo on 13 Dec 2026.*

- **Type and path:** token. Full path, stopped at triage.
- **The stated gap does not exist.** `USAGE.md` §Type says: "A page title takes `.st-display`". That class is 28px / 600 (`--st-type-display-*`). The request names `.st-heading-md` (15px) as the largest heading step.
- **What happened instead:** the case C Draft drew its page title at 15px. Strata was not the cause; the pipeline did not apply `.st-display`. The fix belongs in the skills and is in the skill brief.
- **A 24px step would be a fifth size**, which breaks the four-size ramp (E-02), an invariant.

## §3 Convention
_Not run: closed at triage._

## §4 Verdict

**Decline.** Strata already has the page-title size, so there is nothing to add.

- **Workaround and its cost:** none once the Draft uses `.st-display` for the page title.
- **Revival trigger:** captures showing that 28px is wrong for a page title in this kind of product. That would be a request to change the *value* of the display token, and it must account for `.st-stat__figure` and `.st-keycode`, which use the same token.

## Reopened, 13 Dec 2026 — Strata says two things about a page title

The decline above said the fault was outside Strata. That was incomplete, and it is corrected here.

- `USAGE.md` §Type: "A page title takes `.st-display`" (28px).
- `build/reference.py` line 210, the reference page: `<h1 class="st-heading-md st-page__title">` (15px). `demo/build.py` does the same.

The reference page is the artefact the skills are told to read before any layout. Case C's 15px title most likely copied it. So the request found a real defect: not a missing size, but a contradiction.

**Still declined:** a fifth type size.
**Decision for Dong:** which is right. *Recommendation:* the page title takes `.st-display`, and the reference page changes to match. Reason: the three captures in `precedents/` show page titles clearly larger than body text, and a 15px title gives a page no entry point. *Cost:* it changes the look of the reference page that was approved on 20 Aug.
