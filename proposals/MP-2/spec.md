# MP-2 — spec: the panel on a parent record (E-41, experimental)

## Anatomy

No new element and no new class. The variant is a state attribute on the existing panel:

    aside.st-shell__panel.st-shell__panel--wide   data-open, data-record="parent" | "part"
      .st-panel__head
        span.st-label            "Page"  |  "Card on <a.st-link data-to-parent>Salary uplift</a>"
        h2.st-panel__title       the record's name
        button.st-panel__dismiss aria-label="Close page details" — always closes
      .st-tablist                five tabs (parent) or four (part)
      .st-panel__body            one tabpanel per tab

    In the page head:  button.st-btn.st-btn--tertiary.st-btn--sm  "Page details"
                       aria-controls=<panel id>  aria-expanded

The panel's own rules use child combinators (`.st-shell__panel > .st-tablist`), so a record is
never wrapped in an extra element: changing record replaces the head, tabs and body.

## Tokens

None added. Uses `--st-shell-panel-wide` (E-38).

## States and behaviour

| Event | Result |
|---|---|
| Screen loads at 1056px or wider | Open, `data-record="parent"` |
| Screen loads below 1056px | Closed (the panel is a sheet over the picture) |
| A part is selected | Open, `data-record="part"`, the part's head links to the parent |
| Esc on a part | The parent; the part is deselected |
| Esc on the parent | Closed; focus to "Page details" |
| Dismiss button, any record | Closed; focus to "Page details"; next open shows the parent |
| The parent link in a part's head | The parent |
| "Page details" | Toggles; opening always shows the parent |

## Tab rule

Cap: three standard, four `--wide`, five `--wide` with `data-record="parent"`. Fit: tab widths
plus the tab row's padding must not exceed the panel's narrowest width beside the page —
`--st-shell-panel` (320px) or `--st-shell-panel-wide` at 1056px (422px). Both are read from the
tokens by the gate.

## ARIA

Tabs: the APG tabs pattern (arrow keys, Home, End; one tab stop). The panel is a
`complementary` landmark (`aside`) whose `aria-label` names the record ("Page: Salary uplift",
"Card: Uplift by business unit"). The toggle carries `aria-expanded` and `aria-controls`.

## Responsive

Unchanged from E-38: side by side from 1056px; a sheet below. Starts closed below 1056px.

## Reuses

`.st-shell__panel`, `--wide`, `.st-panel__*`, `.st-tablist`, `.st-tab`, `.st-link`, `.st-btn`,
`.st-kv`, `.st-table`, `.st-schematic`.

## Deviation record (budget two; one used)

1. **The dismiss button always closes**, where the request asked for it to return to the
   parent. Inspector products have no dismiss button at all (they hide the side panel with a
   separate control); Strata requires one (E-28), so it keeps one meaning. Principle: no mode
   errors; recognition over recall (the visible parent link).

## Changes from the request

| Asked | Built | Why |
|---|---|---|
| Dismiss or Esc returns to the parent | Esc does; dismiss closes; a parent link | Deviation 1 |
| Never closes from the parent | Closes; reopened from the page head | The page picture is a list below ~1584px with the panel open |
| Five tabs | Five, with a measured fit | The cap's reason is width |
| "More" overflow | Not built | Not needed |
