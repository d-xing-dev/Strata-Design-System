# SR-2 · Build and verify — 2026-12-08

## Build

| Check | Scaffold | Deloitte |
|---|---|---|
| Contrast audit | 358 checks, 0 AA failing, 14 advisory | 358 checks, 0 AA failing, 14 advisory |
| Role separation | pass | pass |
| Render check (reference page) | ok | ok |
| Production check, full mode (reference + specimen) | 0 findings | 0 findings |
| Snapshot | — | 4 packaging pages clean; `--check` clean |

Five audit pairs were added (marked title, marked meta, selected edge on the fill, type label
on a tile, lane label on its field), × 2 themes = 348 → 358.

## Gate change, tested both ways

`production_check.py` first reported the roving tabindex as 16 unreachable buttons. After the
change:

- the specimen (one tabbable button per grid): **0 findings**;
- a trap page (a grid whose buttons are all `tabindex="-1"`): **2 findings**, as before.

## Keyboard (Chromium, deloitte specimen)

- Tab order: skip to the strip link → board (c1) → lane (c11) → next board. One stop per grid.
- In the board: Right → c2, Right → c3, Down → c5, End → c5, Home → c3, Ctrl+End → c7, Left → c4.
- Enter on c4 sets `aria-selected="true"` on its cell; the border follows.

## Accessible name

Each button's name is its content, badges included — for example
"Text How to use this page Text written by the page builder uses it: Salary Cost GBP no note".
The Draft's `aria-label` on the button had replaced this and hidden every badge.

## Widths (deloitte specimen)

| Width | Page overflow | Chips cut or escaping | Tracks | Narrowest box |
|---|---|---|---|---|
| 1584 | no | 0 | 12 | 437 |
| 1280 | no | 0 | 12 | 335 |
| 1056 | no | 0 | 12 | 261 |
| 900 | no | 0 | 12 | 209 |
| 672 | no | 0 | 1 (list) | 580 |
| 480 | no | 0 | 1 (list) | 388 |

## Not checked

- **axe-core** — not available in this session. Run it on both specimen pages, both themes.
- **A real screen reader** — the accessibility tree was read; nothing was heard.
- **Screenshots of the Anaplan builder** — the convention table rests partly on experience.
- **A looking test inside the real UX-03 screen** with the rail and panel open.
