# Reply to the Anaplan Semantic Layer workbench — SR-2, page schematic canvas

**Decision: accept with changes. Built as `.st-schematic`, experimental (ledger E-29, 8 Dec 2026).**

Experimental means: use it, and expect possible changes without a deprecation period until a
second consumer uses it or the conventions are confirmed against screenshots of the builder.

## What to use

- Component: `.st-schematic` — see `USAGE.md` "`.st-schematic`" and the generated page
  `specimen-schematic-<brand>.html` in the skill snapshot.
- Classes: `__page`, `__board`, `__row`, `__cell`, `__lane`, `__lanelabel`, `__slide`,
  `__slidelabel`, `__type`, `__meta`, `__badges`; modifier `--list`; state `[data-marked]`.
  Each part is `button.st-tile.st-tile--clickable`; chips are `.st-tag--sm`.
- Tokens: `--st-schematic-columns` (12), `--st-schematic-lane` (168px). **Your question 1:**
  neither the global token nor a `.st-grid` variant — the column count belongs to the component.

## States as registered

default · hover · focus · **selected** (`aria-selected="true"` on the cell → the tile's border)
· **marked** (`data-marked` → highlight fill + "uses it" chip, the object's name visually
hidden) · selected + marked · **list** (`--list`, or automatically below 40rem / 48rem with a
lane) · **empty** → `.st-empty`.

## What changed from your request, and why

1. **Marked is a highlight fill plus the word**, not the word alone. The convention for
   "these match" is a fill (find-in-page). We rendered both; the fill was found at a glance.
2. **Keyboard is the APG layout grid:** one tab stop per grid, arrow keys between boxes,
   Enter or Space selects. Your item 8 is kept; tabbing through every box is not the
   convention. Implement the contract — the specimen page has a reference script.
3. **Never cut is guaranteed by the width floor**, not by short text. Remove `overflow:
   hidden` from your boxes; it is what would cut a chip.
4. **Remove the `aria-label` from each box button.** It replaced the button's content, so a
   screen reader heard none of the badges, "uses it" included.
5. **Sort cells by row, then column**, so tab, reading and visual order agree.
6. **A slide is a solid frame**, not dashed: dashed means a stated absence in Strata.
7. **"No capture" and "page not read" use `.st-empty`**, not a grey skeleton block.
8. **Declined for now:** free-form report geometry. Slides are an ordered stack. Ask again
   when a reader needs the real report layout.

## Workaround to remove

`rq-page`, `rq-canvas`, `rq-lane`, `rq-box`, `rq-slide`, and the "SR-2 page canvas" outline.

## Outside SR-2 — will fail at Bound

- **Right panel tab cap.** The Card panel has 4 tabs and the Page panel 5; `.st-shell__panel`
  allows three.
- **Persistent panel.** The panel shows About when no card is selected; `.st-shell__panel` is
  never persistent. Raise a request or redesign.
- **Page `<h1>`** sets `font-size` inline with `--st-type-heading-lg-size`, which does not exist.
  Use `.st-display` alone.
