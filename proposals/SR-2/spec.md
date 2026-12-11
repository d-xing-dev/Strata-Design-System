# SR-2 · Specify — `.st-schematic` (experimental)

## Options rendered and the choice

Only one element of the form was open after the convention stage: how a **marked** box looks.
Two options were rendered with the UX-03 sample on both brands and both themes
(`options/option-A-vs-B-*.png`).

| Option | What it is | Result when looking |
|---|---|---|
| **A** | `--st-highlight` fill on the box + a "uses it" chip first in the badge row | The three marked boxes are found at a glance, in both brands and both themes |
| B | No fill; the "uses it" chip in a fixed top-right slot | The chip has the same shape as every status chip; the marked boxes are found only by reading |

**A is clearly better**, so under Dong's rule of 2026-12-08 the maintainer proceeded without
asking. A also follows the convention (find-in-page fills matches); B was the maintainer's own
invention in the first SR-2 answer and is withdrawn.

## Anatomy

```
.st-schematic                 container (inline-size) — the width floor is measured here
  .st-schematic__page         grid: board | lane (lane only when present)
    .st-schematic__board      recessed field; role="grid" aria-label
      .st-schematic__row      role="row"; a 12-track grid (--st-schematic-columns)
        .st-schematic__cell   role="gridcell"; --col, --span; aria-selected; [data-marked]
          button.st-tile.st-tile--clickable   tabindex 0 on one, -1 on the rest
            .st-label.st-schematic__type      Grid / Chart / KPI / Action / Image / Text / Table / Field
            .st-tile__title.st-body-sm        card title
            .st-helper.st-schematic__meta     source line and object count
            .st-schematic__badges             .st-tag--sm chips; the row wraps, a chip never does
    .st-schematic__lane       side-panel lane; p.st-label.st-schematic__lanelabel + its own grid
  (report) .st-schematic__slide  solid frame; h3.st-label.st-schematic__slidelabel + its own grid
```

## Tokens

| Token | Value | Provenance |
|---|---|---|
| `--st-schematic-columns` | 12 | added; Anaplan boards are 12 columns; deliberately not `--st-grid-columns` |
| `--st-schematic-lane` | 168px | added; the Draft's measured lane width |
| `--st-highlight` | existing (primary 20 / 90) | new use; already "range fills" (date range), same meaning: inside the chosen set |

## States

| State | Expression | Source |
|---|---|---|
| Default | `.st-tile` | existing |
| Hover | `.st-tile--clickable:hover` (border + lift) | existing |
| Focus | focus ring (own role and hue) | existing |
| Selected | `aria-selected="true"` on the cell → `.st-tile--selected` border | existing, selector joined |
| Marked | `[data-marked]` → highlight fill + "uses it" chip with the object name visually hidden | new |
| Selected + marked | both | — |
| List | `--list`, or the container below 40rem (48rem with a lane) | new |
| Empty | `.st-empty` | existing |

## Deviations from the convention (budget: 2)

1. **No dimming of unmarked parts.** The convention in lineage and BI tools often dims the
   rest. The engagement ruled it out because it depends on colour and contrast; the fill is
   additive and the word carries the meaning. Reason: accessibility (WCAG 1.4.1, use of colour).
2. **Cards never span rows.** Source products allow tall cards; the capture records no row
   span. Reason: data constraint. Revisit if the capture adds one.

## Declined

Free-form report geometry (each element's box on the slide). No consumer has asked for it.
