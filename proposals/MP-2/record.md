# MP-2 — parent-record panel (open with nothing selected; five tabs)

| | |
|---|---|
| ID | MP-2 (the engagement supplied no ID; drop it if one arrives) |
| From | Anaplan Semantic Layer, UX-03 page screen. Follows the SR-2 note "Outside SR-2, reported back" (RESOLUTION-MAP.md) |
| Received | 2026-12-15 |
| Path | Full |
| Status | **Closed: built, experimental (E-41). Dong accepted both recommendations, 15 Dec 2026.** Handover: `HANDOVER.md` |

## §1 Intake

| Field | Content |
|---|---|
| Proposed name | `.st-shell__panel`: a parent-record mode |
| Job | Read-only documentation of a page. Nothing selected: "how is this page built, which model objects does it use?" A part selected: "what does this part use, what is it for?" |
| Why nothing existing serves | `.st-shell__panel` is "never persistent" (USAGE.md, SHELL-SPEC.md). The page record has five jobs (About, Objects, All notes, History, Agent); E-38 caps the wide panel at four |
| Behaviour required | A. Nothing selected: panel shows the parent; select a part: panel shows the part; dismiss or Esc returns to the parent, never closed. B. Five tabs with `--wide` only (fallback asked: a "More" overflow). C. Width, sheet below 1056px, one width per product, not resizable: unchanged |
| Inspiration | Figma Dev Mode inspect; Power Apps Studio properties pane; Coalesce Catalog details panel; Chrome DevTools Elements side tabs. Documentation links only |
| Precedent images | **None.** Gap: the convention table below rests on Doc and Experience |
| Consumers | 2 regions, 1 engagement: `workbench.page-layout` (5 tabs), `workbench.app-pages` (3 tabs) |
| Workaround in force | The Draft draws the panel open with five tabs. Fails at Bound |

## §2 Triage

- **Type:** rule change ("never persistent"; the tab cap of E-38) plus a variant. Full path.
- **Both rules are defaults under E-32**, not invariants. The relevant invariant is the complementary landmark when a panel is open; an always-open panel satisfies it.
- **Expected:** RESOLUTION-MAP.md already recorded both conflicts at SR-2 (8 Dec) and asked for this request.
- **Decision rights:** Dong (rule changes). One engagement: experimental at most.

## §3 Convention

*Evidence: Doc = published page cited by the engagement; Experience = not captured.*

| Element | What most products do | Products | Evidence |
|---|---|---|---|
| Inspector beside a canvas, nothing selected | Shows the container (file, page, screen) instead of disappearing | Figma (design and Dev Mode), Power Apps Studio, Webflow, Xcode | Doc (Figma, Power Apps), Experience (others) |
| Esc / click empty canvas with a part selected | Deselects; the inspector shows the container | Figma, Power Apps | Experience |
| Hiding the inspector | The person can hide the whole side panel to get width back | Figma (hide UI), Power Apps (collapse pane), VS Code side bar | Experience |
| Many tabs in a side pane | Tabs that do not fit go into an overflow control | Chrome DevTools | Experience |

### Measured (cloud render, 15 Dec 2026, both brands identical)

- **Five tabs fit the wide panel at every width.** Labels About / Objects / All notes / History / Agent need 362px; with the tab row's own padding (2 × 16px) that is 394px. The panel is 422px at 1056 (the narrowest), 512 at 1280, 600 at 1584. 28px spare at the worst case. *Corrected 15 Dec: the first reading said 59px spare because it left out the padding; the conclusion holds.* Render: `options/five-tabs-wide-1056.png`. The request's assumption 4 is now Known.
- **An always-open wide panel removes the page picture at common widths.** Main content width with the wide panel open: 378 / 512 / 608 / 728px at 1056 / 1280 / 1440 / 1584. `.st-schematic` becomes a list below 640px (768px with a lane), E-29. So with the panel open the 12-column picture is shown only from about 1584px, and never with a lane below about 1650px. With the panel closed: 800 / 1024 / 1184 / 1328px, picture shown at every width.

## §4 Verdict

**Dong accepted both recommendations on 15 Dec 2026.** The table below is what was recommended; §5 records what was built.

**Experimental build, with one change from the request.**

| Asked for | Recommended | Why |
|---|---|---|
| Nothing selected: panel shows the parent | **Yes.** The rule becomes "never empty" instead of "never persistent" | The rule's own reason is "a persistent empty panel is an invitation". A panel that always holds the parent record is never empty. Same reasoning as the E-26 amendment |
| Dismiss/Esc from a part returns to the parent | **Yes** | Matches the inspector convention (deselect shows the container) |
| From the parent, the panel can never close | **Changed: from the parent, dismiss closes the panel; a "Page details" control in the page header reopens it.** The panel opens on the parent by default | Measured above: an always-open panel turns the page picture into a list at 1056 to 1440px, and the picture is the main answer to "how is this page built". Inspector products let the person hide the panel for the same reason |
| Five tabs when wide | **Yes, for the parent record only, when the labels fit the tab row at 1056 without scrolling** | The cap's reason since E-38 is width; five measured labels fit with 59px spare. The "panel asked to be a page" reason does not apply when the record is a page. A fit test, not a count, prevents a sixth tab silently scrolling out of view (`.st-tablist` has `overflow-x: auto`) |
| "More" overflow as fallback | **Not needed** | No overflow pattern exists in Strata, and the measurement removes the problem it would solve |

**Open for stage 5:** the dismiss control's label in each state (part: return to page; parent: close), and whether the class is `.st-shell__panel--parent` or a data attribute.

### Load-bearing assumptions

| # | Assumption | Label | Confidence | What would change it |
|---|---|---|---|---|
| 1 | UX-03's main area is `.st-schematic` with the E-29 floor of 40rem / 48rem | Inferred (from SR-2) | High | The page screen uses another main region |
| 2 | People view UX-03 at 1056 to 1440px often | Filled in | Medium | Engagement says users work on wide screens only |
| 3 | The engagement will keep these five labels | Inferred | Medium | Longer labels; re-run the fit test |
| 4 | The inspector convention holds as described | Experience, partly Doc | Medium | Captured screenshots contradict it |

## §5 Specify, build, verify

Full spec: `spec.md`. Checks: `verification.md`. Reply: `reply.md`.

**Built (E-41, experimental):** `data-record="parent"` / `"part"` on `.st-shell__panel--wide`; the
rule "never empty" in `USAGE.md` and `SHELL-SPEC.md`; a fit-and-cap condition in
`production_check.py`; `specimen-page-panel.html` per brand, gated and shipped in the snapshot.
No CSS rule changed, so the contrast audit is unchanged at 376 checks.

**One element was left open by the convention stage and decided by the maintainer:** what the
dismiss button does on a part. The request said it returns to the parent. Built: it always
closes; the part's head names the parent with a link ("Card on *Salary uplift*"), and Esc goes
up one level. Reason: a button that means "back" on one record and "close" on another is a mode
error, and the link makes the way to the parent visible instead of remembered. The two options
look the same in a render (one link of difference), so the choice rests on behaviour, not on
the picture. Dong can reverse it.

**Found outside the request, not fixed:** `.st-panel__body` has no top padding, so in every
tabbed panel the first line of content sits directly on the tab row's border. It is in the
reference page, the list-detail specimen and this one. A small defect for a later light-path
change.
