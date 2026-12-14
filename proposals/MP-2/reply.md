# Reply to the Anaplan Semantic Layer workbench — MP-2, the parent-record panel

**Decision: accepted with changes. Built as an experimental variant of the panel (ledger E-41,
15 Dec 2026). Dong decided both rule changes.** Status: decided and built in a test copy; it
reaches you when the handover is committed and pushed (third release).

Experimental: use it, and expect possible changes without a deprecation period until a second
consumer uses it.

## What to use

- `aside.st-shell__panel.st-shell__panel--wide` with `data-record="parent"` when it shows the
  page, `data-record="part"` when it shows a card. No new class.
- Specimen with the reference script: `specimen-page-panel-<brand>.html` in the snapshot.
- Rules: `USAGE.md`, *The panel on a parent record*; `SHELL-SPEC.md`, `app.detail`.

## Behaviour to implement

- At 1056px and wider the screen loads with the panel open on the page. Below 1056px it loads
  closed.
- Selecting a card shows the card. Its head says "Card on *<page name>*", and the page name is
  a link back to the page.
- **Esc goes up one level:** card → page → closed.
- **The dismiss button always closes the panel.**
- A "Page details" button in the page head (`aria-expanded`, `aria-controls`) reopens it, always
  on the page. When the panel closes, focus moves to that button.

## What changed from your request, and why

1. **The panel can close from the page.** You asked that it never close. With the wide panel
   open, the main area is 378 to 728px wide at 1056 to 1584px, and the schematic becomes its
   list below 640px (768 with the lane). So while the panel is open, the picture of the page
   shows only from about 1584px. Closing the panel is how a person gets the picture back.
2. **Dismiss closes; it does not return to the page.** One button with one meaning. Esc and
   the page link return to the page.
3. **Five tabs, with a measured fit, and no "More" menu.** About / Objects / All notes /
   History / Agent need 394px; the panel has 422px at 1056px. If you lengthen a label, re-check.
4. **The production check now measures panel tabs** (count over the cap, or wider than the
   panel at 1056px) and fails the screen at Bound.

## What to remove

The Draft's always-open panel: add the close and reopen behaviour, and `data-record`.

## Outside the request, will fail at Bound

The card panel (Card, Note, History, Agent) is four tabs. That passes only on the wide panel.
If any region draws it at the standard width, it now fails the new check.

## The "uses it" fill

No change from Strata. It was built on 8 Dec as part of SR-2 (E-29): a highlight fill plus the
words "uses it", never a border. Strata's maintainer recommends accepting it.
