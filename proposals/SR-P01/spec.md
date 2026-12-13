# SR-P01 — `.st-tag--bold` · spec

## 1 · Options rendered and the choice

Open after the convention stage: the form of the fill. Three were rendered on a 16-row project table with the case C content (an overall status and three sub-status chips per row), beside today's dot-chip, on both brands and both themes: `options/options-<brand>-<theme>.png`.

| Option | Fill and text | What looking showed |
|---|---|---|
| **A · solid** | grade 60, white text (dark theme: grade 40, dark text) | The red rows are found at a glance. Red, amber and green separate clearly |
| B · tint | grade 20, grade 70 text | The convention in the captures. Red and amber tints are nearly the same pale tone; the scan fails |
| C · bright | grade 40, grade 100 text | Between the two. Amber and green are close |

**Choice: A.** One option was clearly best, so no question went to Dong on this.

The same renders hold the two back-link forms (SR-P05), the two compact-stat forms (SR-P06) and the toast action (SR-P02).

## 2 · Anatomy

`span.st-tag.st-tag--bold[.st-tag--<hue>][.st-tag--sm]` containing the state word. Optional leading icon with `.st-tag--icon`. No dot.

## 3 · Tokens

None new. Fill: the palette grade the dot already uses (60 light, 40 dark). Text: `text-inverse` (white in light, neutral-90 in dark).

## 4 · States

Not interactive. No hover, no selected state. Forced colours: the fill is stripped, the border returns (`ButtonText`), the word carries the state.

## 5 · Behaviour

Screen-reader name: the word. Never wraps (inherits `white-space: nowrap`).

## 6 · Reuse

Everything of `.st-tag` except the surface, the border colour and the dot.

## 7 · Deviation record

| Element | Convention | What we do | Reason |
|---|---|---|---|
| Form of the fill | A light tint (Atlassian) or coloured text (Fiori) | A solid fill | The luminance ladder (invariant, protects contrast) pins every hue to one lightness per grade, so tints do not separate by hue. Rendered and looked at |

Budget used: 1 of 2.

## 8 · Changes from the request

In `record.md` §4.
