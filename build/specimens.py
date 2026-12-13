#!/usr/bin/env python3
"""Emit dist/<brand>/specimen-schematic.html — the specimen page for `.st-schematic`.

[E-29, 2026-12-08, EXPERIMENTAL] The schematic is not on the reference page: that page
transmits the composition of one review screen and has no captured layout to draw. A
component with no home on the reference page still needs a page that faces the gate,
so this one is generated and checked by make.py like the reference page is.

It teaches the harder cases, per reference.py's rule: a narrow 4-of-12 box carrying a
marked chip and a status chip; a box that is selected AND marked; a card with no title;
the side-panel lane; a report drawn slide by slide; the list the schematic becomes when
positions were not captured; and the empty state, which is `.st-empty`, not a variant.

The content is the UX-03 sample from the Anaplan Semantic Layer engagement (a fictional
workforce-planning app), so the specimen looks like the screen that asked for it.

The small script at the end is the REFERENCE for the keyboard contract (WAI-ARIA APG
layout grid: one tab stop per grid, arrow keys move, Home/End, Ctrl+Home/End; Enter or
Space activates the button). Strata ships no JavaScript; consumers implement the
contract, and this is what "implemented" looks like.
"""

from __future__ import annotations
import html
import os

E = html.escape

# (key, type label, title, (row, col, span) or None, meta, badges, uses_marked_object)
BOARD = [
    ("c1", "Text", "How to use this page", (1, 1, 4),
     "Text written by the page builder", ["no note"], True),
    ("c2", "Grid · input", "Uplift by business unit", (1, 5, 8),
     "Source: SAL03 Salary Cost · 9 objects", ["note", "hidden from the agent"], True),
    ("c3", "Action", "Load the roster", (2, 1, 4),
     "Runs: Import Employee Roster", ["no note"], False),
    ("c5", "Image", "(no title)", (2, 5, 8),
     "Uses no model object", ["no note"], False),
    ("c4", "Chart", "Salary cost by month", (3, 1, 12),
     "Source: SAL03 Salary Cost · 3 objects", ["no note"], True),
    ("c7", "Grid", "One line item by unit and month", (4, 1, 12),
     "Source: SAL03 Salary Cost · 3 objects", ["no note", "1 not resolved"], False),
]
LANE = [
    ("c11", "Field", "Uplift for the selected unit", None,
     "Source: SAL03 Salary Cost · 2 objects", ["no note"], False),
]
REPORT = [
    ("Summary", [
        ("c8", "Text", "Headcount this month", None, "Text written by the page builder", ["no note"], False),
        ("c9", "KPI", "Total headcount", None, "Source: SAL03 Salary Cost · 1 object", ["no note"], False),
    ]),
    ("By business unit", [
        ("c10", "Table", "Headcount by unit", None, "Source: SAL03 Salary Cost · 2 objects", ["note"], False),
    ]),
]
MARKED_OBJECT = "Salary Cost GBP"

BADGE_HUE = {"note": "st-tag--teal", "no note": "st-tag--outline",
             "1 not resolved": "st-tag--amber", "hidden from the agent": ""}


def _badge(text: str) -> str:
    return f'<span class="st-tag st-tag--sm {BADGE_HUE.get(text, "")}">{E(text)}</span>'


def cell(card, *, selected: str | None, marking: bool, tab0: str | None) -> str:
    key, typ, title, pos, meta, badges, uses = card
    marked = marking and uses
    style = f' style="--col:{pos[1]}; --span:{pos[2]}"' if pos else ""
    attrs = ' data-marked' if marked else ''
    sel = "true" if key == selected else "false"
    tabindex = "0" if key == tab0 else "-1"
    mark = (f'<span class="st-tag st-tag--sm">uses it'
            f'<span class="st-visually-hidden">: {E(MARKED_OBJECT)}</span></span>') if marked else ""
    chips = mark + "".join(_badge(b) for b in badges)
    return (f'<div class="st-schematic__cell" role="gridcell" aria-selected="{sel}"{attrs}{style}>'
            f'<button class="st-tile st-tile--clickable" type="button" tabindex="{tabindex}" data-card="{key}">'
            f'<span class="st-label st-schematic__type">{E(typ)}</span>'
            f'<span class="st-tile__title st-body-sm">{E(title)}</span>'
            f'<span class="st-helper st-schematic__meta">{E(meta)}</span>'
            f'<span class="st-schematic__badges">{chips}</span>'
            f'</button></div>')


def board(*, selected=None, marking=False, list_mode=False, label="Page layout") -> str:
    rows = {}
    for c in BOARD:
        rows.setdefault(c[3][0], []).append(c)
    first = BOARD[0][0]
    body = "".join(
        f'<div class="st-schematic__row" role="row">'
        + "".join(cell(c, selected=selected, marking=marking, tab0=first) for c in cs)
        + "</div>" for _, cs in sorted(rows.items()))
    lane = ("<div class=\"st-schematic__lane\">"
            '<p class="st-label st-schematic__lanelabel" id="lane-{0}">Side panel</p>'
            '<div role="grid" aria-labelledby="lane-{0}">'.format(label.replace(" ", ""))
            + "".join(f'<div class="st-schematic__row" role="row">'
                      f'{cell(c, selected=selected, marking=marking, tab0=LANE[0][0])}</div>' for c in LANE)
            + "</div></div>")
    mod = " st-schematic--list" if list_mode else ""
    return (f'<div class="st-schematic{mod}"><div class="st-schematic__page">'
            f'<div class="st-schematic__board" role="grid" aria-label="{E(label)}">{body}</div>'
            f'{lane}</div></div>')


def report() -> str:
    slides = []
    for i, (name, cards) in enumerate(REPORT, 1):
        rows = "".join(f'<div class="st-schematic__row" role="row">'
                       f'{cell(c, selected=None, marking=False, tab0=cards[0][0])}</div>' for c in cards)
        slides.append(f'<section class="st-schematic__slide" aria-labelledby="slide-{i}">'
                      f'<h3 class="st-label st-schematic__slidelabel" id="slide-{i}">Slide {i} · {E(name)}</h3>'
                      f'<div role="grid" aria-labelledby="slide-{i}">{rows}</div></section>')
    return ('<div class="st-schematic"><div class="st-schematic__page">'
            f'<div class="st-schematic__board">{"".join(slides)}</div></div></div>')


EMPTY = ('<div class="st-empty"><p class="st-empty__title">This page was not read in the last capture</p>'
         '<p class="st-empty__body">No cards are known, and nothing has been removed. '
         'Run the capture again from the model home to read it.</p></div>')

KEYBOARD_JS = r"""
// Reference implementation of the .st-schematic keyboard contract (WAI-ARIA APG layout grid).
// One tab stop per grid; arrows move; Home/End within the row; Ctrl+Home/End within the grid.
document.querySelectorAll('.st-schematic [role="grid"]').forEach(grid => {
  const items = () => [...grid.querySelectorAll(':scope [role="gridcell"] > button')]
    .filter(b => b.closest('[role="grid"]') === grid);
  grid.addEventListener('keydown', e => {
    const list = items(), i = list.indexOf(document.activeElement);
    if (i < 0) return;
    const row = document.activeElement.closest('[role="row"]');
    const inRow = list.filter(b => b.closest('[role="row"]') === row);
    let t = null;
    if (e.key === 'ArrowRight' || e.key === 'ArrowDown') t = list[Math.min(i + 1, list.length - 1)];
    else if (e.key === 'ArrowLeft' || e.key === 'ArrowUp') t = list[Math.max(i - 1, 0)];
    else if (e.key === 'Home') t = e.ctrlKey ? list[0] : inRow[0];
    else if (e.key === 'End') t = e.ctrlKey ? list[list.length - 1] : inRow[inRow.length - 1];
    if (!t) return;
    e.preventDefault();
    list.forEach(b => b.tabIndex = -1); t.tabIndex = 0; t.focus();
  });
  grid.addEventListener('click', e => {
    const b = e.target.closest('button'); if (!b) return;
    document.querySelectorAll('.st-schematic [role="gridcell"]').forEach(c => c.setAttribute('aria-selected', 'false'));
    b.parentElement.setAttribute('aria-selected', 'true');
  });
});
"""


def build_page(css_href: str = "strata.css") -> str:
    sec = lambda title, lede, body: (
        f'<section class="st-section"><div class="st-section__head">'
        f'<h2 class="st-heading-sm">{E(title)}</h2></div>'
        f'<p class="st-body-sm st-text-secondary">{E(lede)}</p>{body}</section>')
    note = ('<div class="st-note" role="status"><div><b>Showing the 3 cards on this page that use '
            f'{E(MARKED_OBJECT)}.</b> <a href="#">Open {E(MARKED_OBJECT)}</a></div></div>')
    return f"""<!doctype html>
<html lang="en" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Strata specimen — schematic (experimental)</title>
<link rel="stylesheet" href="{css_href}">
</head>
<body>
<main class="st-container"><div class="st-page"><div class="st-stack" style="--gap:var(--st-space-07)">
<div><h1 class="st-display">Schematic</h1>
<p class="st-body-md st-text-secondary">Experimental (E-29). A read-only picture of how another product arranges a page, where each part can be selected. Request SR-2.</p></div>
{sec("Board, a card selected, cards marked",
     "Boxes at their captured row and 12-column span. The selected card has the accent border; the three cards that use the chosen object carry a highlight fill and the words “uses it”.",
     '<div class="st-stack" style="--gap:var(--st-space-04)">' + note
     + board(selected="c3", marking=True, label="Board, cards marked") + '</div>')}
{sec("Selected and marked at once",
     "Both states hold on one box: the fill says it matches, the border says it is the one open in the panel.",
     board(selected="c2", marking=True, label="Board, selected and marked"))}
{sec("Report, slide by slide",
     "Each slide is a solid frame with its own label, and its cards in order.", report())}
{sec("Positions not captured",
     "The same boxes and states as an ordered list. The schematic also becomes this list by itself when it is too narrow to keep the proportions.",
     board(selected=None, marking=True, list_mode=True, label="Cards in layout order"))}
{sec("Nothing captured", "The empty case is .st-empty, never a grey block.", EMPTY)}
</div></div></main>
<script>{KEYBOARD_JS}</script>
</body>
</html>
"""


def skill_href() -> str:
    import build as B
    return f"strata-{B.ACTIVE_BRAND}.css"


if __name__ == "__main__":
    import build as B
    with open(os.path.join(B.DIST, "specimen-schematic.html"), "w", encoding="utf-8") as f:
        f.write(build_page())
    print("specimen  ->", os.path.join(B.DIST, "specimen-schematic.html"))
