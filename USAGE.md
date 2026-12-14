# Usage rules

For each component: when it applies, when it does not, and **what to do when it almost fits**.

That third column is the one that matters. Design systems erode at the seams, not the centre.
Nobody restyles a button; they need a card that is slightly different, make one, and within a
month half the product runs on the shadow primitive. In one measured engagement a bespoke card
was used **47 times against `.st-tile`'s 4** — inside a single session, by an agent that knew the
risk. That is not carelessness. It is what happens when a real need meets a component that does
not stretch, and nothing tells you which way to bend.

**The standing rule when something almost fits: build what you need, and report it.** The
invention is often correct. What is never correct is it being invisible. Reported, it becomes a
usage rule or a new variant; unreported, it becomes the next project's starting point.
Since E-32 that rule has four tests, in the next section.

---

## How to read a rule — invariants, defaults and departures

*(E-32, 13 Dec 2026, request SR-P09.)* This document holds two kinds of rule. Know which kind
you are reading before you apply it.

**An invariant is absolute.** It protects accessibility, a guarantee of the build, or a choice
that must be the same in every product. The invariants are listed at the end of this section.
Nothing overrides one.

**Every other rule is a default**, even where its sentence still says "always" or "never".
Those words were written before this section existed, and agents applied them literally: a
design copied from a tested product was changed by the wording of a rule, not by its reason.
Each rule is rewritten in the form below when it is next touched. Until then, read it in this
form:

- **Default:** do X.
- **Use Y instead when:** a named condition applies. Y is a class or variant Strata already has.
- **Departure:** anything else. Allowed only when all four tests below pass, and always recorded.

### The four tests for a departure

A departure is drawn only when the agent can write down all four. One missing answer means the
default is drawn and the gap is raised as a request.

1. **Not an invariant.** The rule is not in the list below.
2. **Precedent.** A shipped product or a published design system does it this way, for people
   doing a similar job. Give the captured screen and its source. "Common practice" with no
   capture is not a precedent.
3. **Principle.** Name the fundamental UX principle the departure serves here: for example
   error recovery, recognition instead of recall, scanning a long list, or visible system
   status. "Cleaner", "more modern" and "more consistent" are not principles.
4. **No variant fits.** Name each existing Strata variant that was considered, and say what it
   fails to do for this region. "None fits" with no names is not an answer.

**Record it** as one row in the engagement's `DIFFERENCES.md`: the rule, what was drawn, the
precedent, the principle, and the variants rejected.

**A departure is also a request.** The review at the end of the pipeline run checks every
recorded departure and raises each one to the Strata project in the intake format. When Strata
accepts it, the departure becomes a named "Use Y instead when" line, so the next engagement
finds a variant and does not argue the case again. A departure seen once stays a departure.

### The invariants

| Invariant | What it protects |
|---|---|
| A state is never carried by colour alone: a word or an icon carries it | Accessibility |
| Colour comes from tokens only, and no pair ships below its contrast target | Accessibility, and the brand swap |
| Eight type classes, and `font-size` is never set directly. Emphasis is weight or colour | The four-size ramp |
| Density is declared once on the shell and never compressed by hand | One product, one density |
| The appearance config is chosen once per product | Screens that belong to one product |
| A row that navigates holds a real `<a>`, an action is a real `<button>`, and a composite widget follows the WAI-ARIA Authoring Practices keyboard pattern | Accessibility |
| A message that needs a response must not be able to disappear. An error is never a toast | Accessibility (timing) |
| A screen below the top level shows one way back: a breadcrumb or a back link, never neither, never both (E-34) | Orientation; the gate checks it |
| A shell carries its landmarks: banner, navigation, main, and complementary where a panel is open | Accessibility |
| Focus, action and status keep separate hues, and no screen reassigns one | Role separation |
| Nothing in `dist/` is edited by hand, and a local rule that redefines a system class is declared | The build's guarantees |

**Decided on 13 Dec 2026 (E-34 to E-39).** The rules that were held here have their answers
and are written in the default form in their own sections: the tag (dot-chip by default, bold
for one named case), the toast (one optional action), the way back, where primary navigation
sits (`SHELL-SPEC.md`), the panel width and its tabs, and what decides a stat's emphasis.

---

## Containers

### `.st-tile` — a record

**Applies to** a bounded record or object you might select, click through, or compare against its
siblings. It enforces `__title` / `__body` because that structure is what makes a row of tiles
scannable.

**Does not apply to** a headed panel containing mixed content — a form section, a chart with a
legend, a table with a toolbar. **This was the 47-use failure.** `.st-tile`'s structure fought
that job, so a shadow card appeared beside it.

**When it almost fits:** you want a headed panel, not a record. Use `.st-section` with
`.st-section__head`, which is the layout primitive for exactly that and carries no card chrome.
If you need the panel to look contained, put `.st-section` inside a `.st-tile` — do not build a
third thing.

### `.st-section` / `.st-page`

**Applies to** every page. `.st-page` owns the vertical rhythm; `.st-section` separates bands of
content within it.

**Does not apply** inside a modal, which owns its own padding.

**When it almost fits:** if you want a section to feel heavier, that is a `--gap` change or a
`.st-hr`, not a new wrapper.

---

## Layout

### `.st-grid` + `.st-col`

**Applies to** any multi-column arrangement. Sixteen columns, spans set with custom properties:

```html
<div class="st-grid">
  <div class="st-col" style="--span:16; --span-lg:10">…</div>
  <div class="st-col" style="--span:16; --span-lg:6">…</div>
</div>
```

**Every child needs `.st-col`** — or at least a `--span`. A child with neither used to auto-place
into one column of sixteen and render as a sliver, which looks like a CSS bug rather than a
missing class. That is now defended: an unclassed child renders full-width, which is obviously
wrong rather than mysteriously wrong. Use `.st-col--half`, `--third`, `--two-thirds` or
`--quarter` for the common splits so the ordinary case needs no inline style at all.

**Does not apply to** a row of controls or a toolbar — that is `.st-row`. The grid is for page
structure, not for putting three things next to each other.

**A page narrower than the shell** is `.st-container--narrow` (45rem), for form-heavy and prose
pages. `.st-container` caps the frame and `.st-page__sub` caps one measure; before this, a page
that wanted to be narrower than the whole shell had to set `max-width` inline.

**When it almost fits:** you want a two-up that is not on the grid. Use `.st-row` with
`.st-fill`, or `.st-compare` if the two things are genuinely being compared.

### `.st-stack` / `.st-row`

**Applies to** everything else. These two cover most bespoke layout CSS people write.

**When it almost fits:** the gap is wrong. Set `--gap` on the instance. Do not write a new class
for a spacing variant — that is how 24 structural classes happen.

---

## Density

**Declare it once on the shell**, never per surface:

```html
<div class="st-shell" data-density="compact">
```

**Never compress by hand.** Components read `--st-density-control`, `--st-density-row` and
`--st-density-pad`. If a surface genuinely differs — one dense table in an otherwise comfortable
product — set `data-density="compact"` on that surface, not on its cells.

**When it almost fits:** if compact is still too loose, that is a finding for the system, not a
local override. Two density modes is a decision; five hand-compressed surfaces is an accident.

---

## Appearance axes

**One `data-appearance` attribute on the shell root is the only mechanical way to vary the
product's look** -- space-separated values: `chrome-coloured` (blue-90 chrome; default is white),
`table-head-tint` | `table-head-strong` (default is grey). Together with the shell variant and
density, these form the product's **appearance config**: chosen ONCE per product at the binding
decision, recorded in the ledger, held on every screen. A product that mixes coloured and light
chrome screen-by-screen has un-chosen the choice. The tag is deliberately not an axis: the
dot-chip is the default in every product, and the bold tag has one named use (see *Status and
action*).

**When it almost fits:** a product with a real reason for two chromes (admin vs end-user areas)
declares two zones in its config -- an extension, not a per-screen exception.

---

## Type

**Eight tokens, eight classes, and never set `font-size` directly.** (The T1 ramp replaced
the twelve-token scale on 20 Aug 2026 -- four sizes, 12 / 13.5 / 15 / 28, weight-led. The
classes are `st-label`, `st-helper`, `st-body-sm`, `st-body-md`, `st-heading-sm`,
`st-heading-md`, `st-display`, `st-code`. If something needs emphasis, change its weight or
colour, never its size -- that rule is what keeps the ramp at four sizes.)

**When it almost fits:** there is no class for the size you want. That is a finding. Do not write
a literal — one literal legitimises the rest, and the measured cost of partial coverage was 109
hardcoded pixel values in a single product.

**The six retired names are gone, not aliased, and a retired name styles NOTHING.**
`.st-heading-lg`, `.st-heading-xs`, `.st-heading-compact`, `.st-body-compact`, `.st-label-md`
and `.st-label-sm` were retired by E-02. An alias is a second name for the same decision and
second names are how twelve sizes happen — so there is no fallback, and `.st-heading-lg` on a
page title renders **body text**. A page title takes `.st-display`; a section head takes
`.st-heading-sm`; a small caps label takes `.st-label`. This is not a preference. An artefact
reached Bound in September using three of the retired names, with every heading on every screen
unstyled, and no check saw it — the class check only ever flagged names that do not begin with
`st-`. `production-check.py` now fails on any `st-` class no stylesheet defines.

**All eight set `margin-block: 0`.** A type class sets a font and never a space: spacing belongs
to the composition layer, `--gap` on a stack or a component's own padding. Before this, the same
class on a `<p>` and on a `<span>` produced different vertical rhythm, and a measured gap
hierarchy inverted — 44px under a table where unrelated blocks sat at 32.

---

## Status and action

### `.st-tag` vs `.st-btn` vs `.st-note`

Roles are separated by **form** as well as colour, and the form is what survives greyscale and a
brand whose action and status colours sit close together:

| Form | Means |
|---|---|
| Filled rectangle with a verb | An action |
| Bordered chip with a hue dot and a state word | A status |
| Solid chip in the state hue with a state word (`.st-tag--bold`) | A status that is the key people scan a list by |
| Left-ruled band with an icon | A notification |
| Outlined panel with an attribution line | A version |

**When it almost fits:** you want a status that is clickable. That is a filter — use
`.st-tag--interactive`. You want an action that looks quiet — that is `.st-btn--ghost`. Do not
make a tag clickable to avoid a button.

### `.st-tag--bold` — status as the scanning key *(E-35)*

- **Default:** the dot-chip, `.st-tag` with a hue modifier.
- **Use `.st-tag--bold` instead when:** status is the key a person scans a long list or table
  by — they look for every row in one state without reading each row. One status column per
  table takes it; a small group of sub-status chips beside it may take `--sm`.
- **Keep the dot-chip** inside text, in a key-value list, in a panel, a card or a filter bar,
  and for any second status on the same row. Two solid columns compete and neither scans.

```html
<span class="st-tag st-tag--bold st-tag--red">Off track</span>
```

**Rules that matter.** The word stays: the fill is the second channel, never the only one.
Same hue modifiers as the dot-chip; with no modifier the fill is neutral. Never combine with
`--interactive`: a filter is a dot-chip. Not for counts or categories, only for a state.

**Why solid and not a tint.** Three fills were rendered on a 16-row table. The reference
products use a light tint, but Strata's luminance ladder gives every hue the same lightness at
one grade, so a red tint and an amber tint did not separate at a glance. The solid fill did.

### `.st-note` vs `.st-toast`

**`.st-note` is the default.** It persists until dismissed, which is the safe behaviour.

**`.st-toast` is for confirmations of something the person just did**, where the information is
genuinely disposable. **Never an error** (invariant): if it needs a response, it must not be
able to disappear before the response.

**One optional action (E-36, experimental).**

- **Default:** a toast carries no action.
- **Use `.st-toast__action` when all three are true:** (1) *optional* — ignoring the toast
  loses nothing, and the same result stays reachable somewhere permanent, such as the record's
  history; (2) *safe* — the action deletes, sends or commits nothing that cannot be reversed;
  (3) *not a decision* — the toast asks no question. Undo, View, Open pass. Retry fails: it
  implies an error. Delete fails.

```html
<div class="st-toast st-toast--success" role="status">
  <div class="st-toast__body"><div class="st-toast__title">Nudge sent to Jordan Lee</div></div>
  <button class="st-btn st-btn--ghost st-btn--sm st-toast__action" type="button">Undo</button>
  <button class="st-toast__close" aria-label="Dismiss">&#10005;</button>
</div>
```

**Fixed conditions, because they are accessibility requirements (WCAG 2.2.1).** One action at
most; two make it a dialog. A toast with an action stays for about 10 seconds and pauses while
the pointer is over it or focus is inside it. The action is a real `<button>` a keyboard
reaches. One toast at a time. Strata ships no JavaScript: the consumer implements the timing.

**When it almost fits:** the action is required, or it is a choice. It is not a toast. Use
`.st-note` inline, or `.st-modal` if nothing else may happen first.

---

## The new components

### `.st-stat` — a figure at a glance

**Applies to** the one number a person reads before anything else. Rows of two to four.

**Does not apply to** a chart, or to a number inside a table. Since 20 Aug 2026 (E-14) the
stat **is** a card -- hairline surface, caps label, display figure -- because on the white canvas
a bare figure floats. The row-of-four-panels risk the old no-border rule guarded against is now
owned by the composition layer's gap hierarchy, not by the component.

**Rules that matter:** the label is required and is not a tooltip; a bare figure is not
information. `--unavailable` renders smaller and italic, because a missing figure must never look
like a zero.

**When it almost fits:** you want five or more. That is a table.

**The screen's composition decides emphasis (E-39).** A component's default size never
overrides the screen's anchor. If the stats are not what the person reads first on this
screen, they must not be the loudest thing on it.

- **Default:** `.st-stat`, when the figure is the first thing the person reads.
- **Use `.st-stat--compact` instead when** *(experimental)*: the figures support the screen's
  anchor (a table, a record) and do not lead it. Same parts, figure at the `heading-md` step,
  no elevation. `--lead`, `--unavailable`, the delta and the meter all still apply.
- A bare progress bar with no figure is `.st-meter`, not a stat.

### `.st-search`

**Applies to** narrowing a set too large to scroll. **The count is the component**, not the
field. Idle state carries the total. Put `aria-live="polite"` on `.st-search__count`.

**Does not apply to** filtering by a known dimension — that is `filter-set`.

### `.st-disclose`

**Applies to** content that is available but not always wanted. Native `<details>`, so keyboard
operation and find-in-page come free.

**The whole summary row is the control.** A 12px chevron hit target is a defect. `--empty` means
the control is **absent**, not disabled — a disabled expander implies there is content behind it.

**When it almost fits:** you are using several as a menu. That is legitimate, and `__meta` is
what makes it work: a collapsed section stating its own size lets a person choose without
opening it.

### `.st-steps`

**Applies to** a short ordered sequence a person moves through once.

**Does not apply to** peer surfaces you may revisit freely — that is `.st-tablist`. The two
differ on revisitability, order and what "current" implies, which is why a modifier would have
been wrong.

**`--failed` is not optional.** Sequences fail.

**Expression since 20 Aug 2026 (E-13):** border-top state coding -- a 2px leading edge plus text
weight carries the state; the number circles are retired and `__pos` states position in words,
which was always the accessible channel.

### `.st-lineage` — a directed dependency walk

**Applies to** a set where a change to one element propagates to others and **distance changes
the decision.** Data lineage, formula auditing, build dependencies, permission inheritance.

**Distance is the structure, not an inference from indentation.** Each hop is a `<section>` with
a real heading and its own count, so a screen-reader user gets "Hop 2, 7 items" as a landmark.
Nodes are a `<ul>`, so the count is announced. Expansion is a `<button>`, not a click handler.

**`__horizon` is a band, not a footnote.** The chain always exists; only the view is staged. Same
for `__more` within a band — a band that shows part of a set states the rest, inside the
component. See the governing rule in `patterns.md`.

**`__node--restricted` and `__horizon` wear `.st-empty`'s dashed `border-strong` edge**, because
they are the same semantic: a stated hole. That is what keeps them from reading as an error,
since `.st-empty--error` separates failure by going solid in `support-error`.

**Never `.st-truncate` on `__desc`.** The description is what makes the chain meaningful rather
than structural. Above 672px it shares the row; below it takes its own line and wraps.

**When it almost fits:** the set is small and distance is irrelevant. That is a flat neighbour
list — a `collection`. A `.st-disclose` answers what is *inside* something; a walk answers what a
change *reaches*.

### `.st-lineage--path` — one route, end to end

**Applies to** tracing a single value through the calculations that produce it: this line item,
into that formula, into that total, out to the number somebody reads. The hop bands answer *what
is one step away and how far does this reach*; the path answers *how does this number get made*.
A dependency trace says what is connected, and only a calculation trace explains a figure.

**Each `__step` carries its `__rule` — the formula, verbatim — and its `__via`**, which names how
the value enters the next one. "Summed into" and "multiplied by the monthly rate into" are
different facts, and a chain that says only "connected to" has not explained anything.

**Both ends are marked, and both are findings.** `--terminal` downstream is an output nothing
consumes; `--origin` upstream is an input nothing feeds. Say so in words as well — the dot is a
second channel, never the only one.

**When it almost fits:** you want `.st-steps`. It has the same shape and the wrong meaning — a
stepper encodes *your progress through a task*, with things done, current and not yet reachable,
where every node in a route is equally settled and none is current. Wearing it would inherit
revisit semantics that are false here.

### `.st-schematic` — a picture of another product's page *(experimental, E-29)*

**Applies to** a read-only picture of how **another** product arranges a page — an Anaplan
board, worksheet or report captured for documentation — where each part can be selected to
open its detail. People recognise the page by its layout, so the layout is the content.

**It is not page layout.** `.st-grid` is our own structure and reflows at breakpoints; a
schematic keeps the source's proportions or becomes a list. Never use it to lay out our own
screens, and never change `--st-grid-columns` to imitate a source grid — the schematic owns
`--st-schematic-columns` (12) for exactly that reason.

```html
<div class="st-schematic"><div class="st-schematic__page">
  <div class="st-schematic__board" role="grid" aria-label="Page layout">
    <div class="st-schematic__row" role="row">
      <div class="st-schematic__cell" role="gridcell" aria-selected="false" data-marked
           style="--col:1; --span:4">
        <button class="st-tile st-tile--clickable" type="button" tabindex="0">
          <span class="st-label st-schematic__type">Text</span>
          <span class="st-tile__title st-body-sm">How to use this page</span>
          <span class="st-helper st-schematic__meta">Text written by the page builder</span>
          <span class="st-schematic__badges">
            <span class="st-tag st-tag--sm">uses it<span class="st-visually-hidden">: Salary Cost GBP</span></span>
            <span class="st-tag st-tag--sm st-tag--outline">no note</span>
          </span>
        </button></div>
      …
    </div>
  </div>
  <div class="st-schematic__lane"> <p class="st-label st-schematic__lanelabel">Side panel</p> … </div>
</div></div>
```

**One board row is one `role="row"`**, and cards sit in it by `--col` and `--span`. Cards
never span rows — the capture records none. **Sort cells by row, then column**, so tab order,
reading order and visual order are the same.

**The states are the tile's, plus one.** Hover, focus and selected are `.st-tile`'s own;
selected is `aria-selected="true"` on the cell, which wears `.st-tile--selected`'s border.
**Marked** (`data-marked` on the cell) is the parts that use a chosen object: a
`--st-highlight` fill **and** a "uses it" chip carrying the object's name as visually hidden
text. Never a border — the border is selection's, and a box can be both. Put a visible strip
above the schematic naming the object and the count ("Showing the 3 cards that use X"), so the
name is on screen, not only on hover.

**Keyboard is the APG layout grid, and the consumer implements it.** One tab stop per grid
(`tabindex="0"` on one button, `-1` on the rest); arrow keys move through the cells in order;
Home/End within the row; Ctrl+Home/End within the grid; Enter or Space selects. The specimen
page (`specimen-schematic.html`) carries the reference script. A button's accessible name is its
content — never put an `aria-label` on it, or the badges disappear from it.

**It becomes a list by itself.** Below 40rem (48rem with a lane) the container query drops
placement and the same cells stack in order. When positions were not captured, add
`.st-schematic--list`. A report is `__slide` frames, each with an `h3.st-schematic__slidelabel`
and its own grid; a slide is a solid frame, never dashed, because dashed means a stated
absence. Nothing captured is `.st-empty`, not a variant.

**When it almost fits:** the arrangement does not matter to the reader — then it is a
`collection`. If the parts are our own records, it is a card list (fork R1b), not a schematic.

### `.st-codeblock` — machine text, as a block

**Applies to** a formula, a payload, a config fragment, an error response quoted verbatim —
anything monospaced that occupies its own line or more.

**`.st-code` is the inline one and does not substitute.** It sets a font, a size and a letter
spacing, and nothing else: no surface, no gutter, no scroll. A six-line payload wearing it reads
as prose in a monospace font, which was measured as the least readable thing in an artefact.

**Caption it with `__head`.** Machine text with no label is a puzzle — the reader has to work out
what they are looking at before they can begin reading it. `__meta` takes the size or the count.

**Keys inside a payload take `<b>` and get weight, never colour.** A syntax palette inside a
product that also uses colour for meaning is two vocabularies competing for one channel.

**`--line` for a single expression**, which wraps rather than scrolls, because one line has
nowhere to scroll to.

### `.st-pager` — position in a set that cannot be scrolled

**Applies to** any collection too large to scroll through: 312 modules, 68,402 list members. A
scroll bar is not a position — you cannot return to "about two thirds down", quote it to a
colleague, or tell whether the set ended or the fetch did.

**State a RANGE and a total, never a page number alone.** "1–5 of 312" answers a question that
"page 1 of 63" does not. `__position` is the anchor: it is the middle of the row, it is centred,
and it reserves its width so the row cannot reflow as the numbers change — the whole point is
that Next is still under the cursor when you go to press it again.

**A set still being counted is a real state**, not an error. `__position--counting` says the
position is known and the total is not yet.

**When it almost fits:** the list has forty rows. Then it scrolls, and a pager is furniture.

### `.st-shell__panel` — the dismissible reveal pane

**Applies to** a list whose rows carry more than a row can hold, where **losing your place in the
list is a real cost.** A queue of 247 is the case that names it.

**Region `app.detail`. Never empty** *(E-41, 15 Dec 2026; this rule read "never persistent"
until then)*.

- **Default:** the panel opens on selection and closes on dismiss. The grid column does not
  exist unless something is selected, which is the whole difference between this and the
  right panel the shell spec declines.
- **Use the parent-record panel instead when:** the main area is a picture of ONE record and
  its parts (a `.st-schematic` of a page, for example), so with nothing selected there is
  still a record to show: the parent. See *The panel on a parent record* below. The panel
  may then be open with nothing selected, because it is never empty.

**The dismiss control is required.** A pane that opens on selection and cannot be closed is a
third column wearing a panel's clothes.

**Body scrolls, head and foot hold** — the same anatomy `.st-modal` uses, because it is the same
problem: a fixed-height surface whose middle grows.

**Below 1056px it becomes a sheet stacked in `grid-area: main`**, so it covers the list and leaves
the header, status band and rail reachable. A product whose users habitually work narrow is
therefore choosing to cover the thing they were comparing — that is a frame decision, not a
component one.

**It is tabbed, and the tabs are the modifier.** When the situation changes, the panel gains or
loses a tab rather than changing arrangement — one anatomy, every situation. **The number of
tabs follows the width and the record**: three at the standard width, four with `--wide`, and
five with `--wide` on a parent record (E-41). A fifth tab on an ordinary record is the point at
which a panel is being asked to be a page; on a parent record the record *is* a page, so that
reason does not apply. A situational tab counts.

**Every tab must fit without scrolling** at the panel's narrowest width beside the page: 320px
standard, 422px wide (40% of 1056px). `.st-tablist` scrolls, so a tab that does not fit is
hidden with no sign that it exists. **The production check measures this** and reports both the
count and the fit (E-41). Shorten the labels or drop a tab; do not add an overflow menu.

**Width (E-38, experimental).**

- **Default:** 320px (`--st-shell-panel`).
- **Use `.st-shell__panel--wide` instead when:** the record has four distinct jobs, or content
  that 320px cannot hold (a table, a form). The width is `--st-shell-panel-wide`: 40% of the
  viewport, never under 320px or over 600px. Below 1056px it is the same sheet as the standard
  panel, up to 600px wide.
- **One width per product**, chosen with the shell variant and recorded with it. A panel that
  changes width between screens moves the list under the person's eyes.
- **Not resizable.** Drag resize needs persistence, a keyboard path and an `aria-valuenow`
  contract (declined 6 Sep 2026, CP-01). A second consumer with a reason revives it.

**The panel on a parent record (E-41, experimental).** For a picture of one record and its
parts: a page and its cards is the case that named it (request MP-2). Specimen:
`specimen-page-panel-<brand>.html`.

- **Markup:** `data-record="parent"` or `data-record="part"` on `.st-shell__panel`, always with
  `--wide`. Five tabs are allowed only with `data-record="parent"`.
- **Nothing selected:** the panel shows the parent. At 1056px and wider it is open when the
  screen loads. Below 1056px the panel is a sheet that covers the picture, so it starts closed.
- **A part selected:** the panel shows the part. Its head names the parent with a link:
  "Card on *Salary uplift*". The link returns to the parent.
- **Esc goes up one level:** from a part to the parent, then from the parent to closed. This
  is the inspector convention (Figma, Power Apps).
- **The dismiss button always closes the panel.** One control, one meaning: it never means
  "back to the parent" on one record and "close" on another.
- **A "Page details" toggle in the page head reopens it** (`aria-expanded`, `aria-controls`),
  always on the parent. Focus moves to that toggle when the panel closes.
- **Why it can close:** with the wide panel open, the main area is 378 / 512 / 608 / 728px at
  1056 / 1280 / 1440 / 1584px. `.st-schematic` becomes its list below 640px (768px with a
  lane), so the picture of the page appears only from about 1584px. Closing the panel brings
  the picture back at every width. That is the person's choice to make, so the panel must be
  closable.
- **Never empty.** If no parent record exists, this is not the variant: use the default.

**A tab holding something unanswered carries `data-attention`, and the panel opens on it.** The
amber dot is the second channel; the tab's own label is the first, which is why the label must name
the thing ("Decision") rather than being a glyph. Opening on some other tab would put the decision
behind a click, which is the whole objection to tabbing it in the first place.

**`.st-panel__box` is for the ONE fragment that must read as an object** — a formula, a quoted
definition under review, a withheld value. Not every section: three borders in a 320px column is
what makes a panel unreadable. It is **recessed** (`layer-accent-01`, no elevation, radius-md)
where `.st-tile` is **raised** (white, `elevation-01`, radius-xl), because a tile means *a record*
and a box means *a fragment*. If you want a title on it rather than a caps label, you wanted a tile.

**When it almost fits:** the detail must be decided before anything else can happen. A panel has
no scrim and cannot compel, so that is `.st-modal`.

### `.st-keycode`

**Applies to** a machine-readable string a person has to read aloud or transcribe — a pairing
code, a one-time passcode, a short reference ID. Monospace, wide tracking, slashed zero,
tabular figures, because the requirement is that it survives being read down a phone line.

**Does not apply to** an identifier the person only ever copies. That is `.st-code`.

### `.st-compare` / `.st-cmp-*`

**Prose** (`.st-compare`) for two whole versions where a person picks one. The attribution line —
who wrote it, when, against which version — is what makes it a comparison rather than two cards.

**Tabular** (`.st-cmp-*`) for before-and-after on a shared key, inside an ordinary `.st-table`.
Cell modifiers rather than a component, because the table already carries sorting, striping and
row height.

**An unchanged row renders.** Hiding it makes "no change" and "not included" look identical.
`--unread` exists because a blank cell reads as zero.

---

## Links inside coloured surfaces

**Inside any surface that already carries its own semantic colour, a link inherits that colour
and carries an underline.** The system does this for you on `.st-statusband`, `.st-note`,
`.st-toast`, `.st-empty`, `.st-step__text` and `.st-tag`.

The reason is worth knowing, because it is the third time one bug appeared in three different
places. An unstyled `<a>` takes `--st-link-primary`. On a green-primary brand, a link inside a
*blocked* status therefore renders in the action hue — a failure that reads as an action. That
is the role collision the token layer was fixed to remove, walking back in at composition level.

**When it almost fits:** you want the link to stand out inside a notification. It should not.
The surface is already carrying the emphasis; a second emphasis competes with it, and on a
status surface the competition is with meaning rather than with attention.

---

## Utilities

Five, and the number is the point: **a utility may only express something the token layer already
contains.** No new values, no new colours, nothing that is a design decision wearing a utility's
clothes. Every one came from measured field use rather than from anticipation.

| Class | Use it for |
|---|---|
| `.st-num` | Tabular numerals on any cell or figure. Columns of numbers that do not align are the most common way a dense product stops looking like a system |
| `.st-truncate` | Single-line truncation with an ellipsis |
| `.st-text-secondary` | Secondary emphasis **inside** a sentence — the eight type classes set size and weight, never colour |
| `.st-text-helper` | The same, one step quieter |
| `.st-visually-hidden` | A name that is read and not drawn — a checkbox or actions column header. Added 23 Aug 2026 (E-22) after the technique was found hardcoded in exactly one place |

**When it almost fits:** the utility you want is not here. That is a finding, not a licence.
An open-ended colour-utility set is how a token system becomes a class soup, which is why there
are two text colours and not six.

## The way back *(E-34)*

**Invariant.** A screen below the top level shows one way back, and the gate checks it.

- **Declare the depth.** Put `data-screen="top"` or `data-screen="detail"` on
  `.st-shell__main`, or on each screen container when one file holds several screens. The gate
  does not guess; a shell with no declaration is a finding.
- **Explorer shell:** the breadcrumb, `.st-crumb`, an `<ol>` inside `<nav aria-label="Breadcrumb">`.
- **Task shell:** the back link, `.st-back`, in the same place. That shell hides the trail,
  because a queue has no hierarchy to be lost in; so there only the back link counts.
- **Never both on one screen**, and never neither.

```html
<a class="st-back" href="/starters">Back to starters</a>
```

**Rules that matter.** Name the destination ("Back to starters"); a bare "Back" is for a
linear form of one journey. It returns the person to the screen as they left it: the same
filter, the same scroll position. It sits above the page title, where the trail would be.
A panel is not a detail screen: it closes with its dismiss control and needs no way back.

## Tables that navigate

`.st-table__rowlink` styles a row that navigates — cursor, focus ring, and a full-row hit area
from the link inside it.

**It styles the pattern; it does not create it.** The row must contain a real `<a>`. A row made
clickable with a JavaScript handler and no link is unreachable by keyboard and invisible to a
screen reader, and the class will happily make it *look* correct, which is worse than it looking
broken.

`.st-table__sort` is the button inside `th[aria-sort]`. Without it, native button chrome shows
through a styled header cell.

---

## Reporting an invention

This applies to a departure that passed the four tests in *How to read a rule*. The pipeline's
final review raises it, so nobody has to remember to.

When you build something beside a component that almost fit, send it to the Strata project with:
the semantic pattern it resolves, which regions consume it and how many, the markup and CSS as
built, the rules that matter and why, and an honest assumptions table — including whether you
checked the inventory first.

Price it knowing the CSS is the small half. Every component needs contrast pairs, dark-theme
verification, `forced-colors` handling, an axe pass, a resolution-map row and a provenance block.
Budget 2–3× the CSS.
