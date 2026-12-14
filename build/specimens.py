#!/usr/bin/env python3
"""Emit the specimen pages: dist/<brand>/specimen-schematic.html for `.st-schematic`, and
(below, E-34 to E-39) dist/<brand>/specimen-list-detail.html for a list and its detail.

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


# ---------------------------------------------------------------------------
# [E-34 to E-39, 2026-12-13] Second specimen: a list and its detail.
#
# Six requests of the December batch changed how an ordinary list-and-detail screen
# is drawn, and none of them has a home on the reference page (an explorer shell with
# header navigation and a 320px panel). This page is the other common frame, taken
# from the onboarding test engagement: a task shell whose RAIL carries the primary
# navigation, a table scanned by status (bold tags), compact stats that are not the
# anchor, a wide panel with four tabs, a toast with one optional action, and a detail
# screen with its way back. Every class on it is a system class.
# ---------------------------------------------------------------------------

STARTERS = [
    ("Aisha Rahman", "Data Analyst", "Mon 21 Dec", "red", "Off track", "Laptop: awaiting stock"),
    ("Ben Okafor", "Site Engineer", "Thu 17 Dec", "red", "Off track", "Building pass: 5-day lead time"),
    ("Chloe Nguyen", "Payroll Officer", "Mon 4 Jan", "amber", "At risk", "Tax file declaration overdue"),
    ("Daniel Ruiz", "Account Manager", "Mon 4 Jan", "amber", "At risk", "Week-one plan not started"),
    ("Emma Walsh", "UX Designer", "Mon 11 Jan", "amber", "At risk", "Desk allocation overdue 1 day"),
    ("Farid Haddad", "Graduate Accountant", "Mon 11 Jan", "green", "On track", "Nothing waiting"),
    ("Grace Okafor", "Billing Analyst", "Mon 11 Jan", "green", "On track", "Nothing waiting"),
    ("Hugo Lindqvist", "Field Technician", "Mon 18 Jan", "", "Not started", "Contract not yet received"),
]

PANEL_TASKS = [
    ("Contract received from Workday", "HR", "green", "Done"),
    ("Welcome email and invite sent", "HR", "green", "Done"),
    ("Laptop ordered and imaged", "IT", "red", "Overdue"),
    ("Tax file declaration", "Starter", "amber", "Due Fri"),
]


def build_list_detail(css_href: str = "strata.css") -> str:
    rows = "\n".join(
        f'<tr class="st-table__rowlink"{" aria-selected=" + chr(34) + "true" + chr(34) if i == 0 else ""}>'
        f'<td class="st-nowrap"><a href="#">{E(n)}</a><br><span class="st-helper">{E(role)}</span></td>'
        f'<td class="st-nowrap">{E(start)}</td>'
        f'<td><span class="st-tag st-tag--bold{" st-tag--" + hue if hue else ""}">{E(state)}</span></td>'
        f'<td class="st-truncate">{E(why)}</td></tr>'
        for i, (n, role, start, hue, state, why) in enumerate(STARTERS))
    tasks = "\n".join(
        f'<tr><td>{E(t)}</td><td>{E(owner)}</td>'
        f'<td><span class="st-tag st-tag--sm st-tag--{hue}">{E(state)}</span></td></tr>'
        for t, owner, hue, state in PANEL_TASKS)
    return f"""<!doctype html>
<html lang="en" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Strata specimen — a list and its detail</title>
<link rel="stylesheet" href="{css_href}">
</head>
<body>
<a class="st-skip" href="#main">Skip to main content</a>
<div class="st-shell st-shell--task" data-density="comfortable">

  <header class="st-shell__header" data-region="app.identity">
    <button class="st-btn st-btn--ghost st-btn--sm st-shell__menu" type="button"
            aria-controls="nav" aria-expanded="false" aria-label="Open navigation">
      <svg viewBox="0 0 16 16" aria-hidden="true"><path fill="currentColor" d="M2 3h12v1.5H2zM2 7.25h12v1.5H2zM2 11.5h12V13H2z"/></svg>
    </button>
    <a class="st-shell__brand" href="#">Onboarding <small>new starters</small></a>
    <a class="st-waiting" href="#" data-region="app.work-waiting">
      <span class="st-waiting__count">2</span>
      <span class="st-waiting__label">starters waiting on you</span>
    </a>
    <span class="st-shell__account" data-region="app.account">
      <span class="st-shell__avatar" aria-hidden="true">LP</span>
      <span>Lena Park</span>
    </span>
  </header>

  <nav class="st-shell__rail" id="nav" data-region="app.primary-nav" aria-label="Primary">
    <div class="st-rail__group">
      <a class="st-rail__link" href="#" aria-current="page">Starters <span class="st-rail__meta">31</span></a>
      <a class="st-rail__link" href="#">Tasks by team</a>
      <a class="st-rail__link" href="#">Task templates</a>
    </div>
  </nav>

  <main class="st-shell__main" id="main" tabindex="-1">
    <div class="st-container"><div class="st-page"><div class="st-stack" style="--gap:var(--st-space-07)">

      <section class="st-stack" style="--gap:var(--st-space-05)" id="starters" data-screen="top">
        <div class="st-page__head"><div>
          <h1 class="st-display st-page__title">Starters</h1>
          <p class="st-body-md st-page__sub">Everyone starting in the next 4 weeks, most at risk first. The status column is the key people scan by, so it takes the bold tag.</p>
        </div></div>
        <div class="st-row" style="--gap:var(--st-space-04)">
          <div class="st-stat st-stat--compact"><div class="st-stat__figure">31</div><div class="st-stat__label">starting in 4 weeks</div></div>
          <div class="st-stat st-stat--compact"><div class="st-stat__figure">2</div><div class="st-stat__label">off track</div></div>
          <div class="st-stat st-stat--compact"><div class="st-stat__figure">8 of 14</div><div class="st-stat__label">tasks done, selected starter</div>
            <div class="st-stat__meter"><i style="width:57%"></i></div></div>
        </div>
        <div class="st-table-wrap">
        <table class="st-table" data-region="starters.readiness-list">
          <caption class="st-helper" style="text-align:left; padding: var(--st-space-04)">8 of 31 starters shown, ordered by readiness.</caption>
          <thead><tr><th scope="col">Starter</th><th scope="col">Starts</th><th scope="col">Readiness</th><th scope="col">What is holding it up</th></tr></thead>
          <tbody>
{rows}
          </tbody>
        </table>
        </div>
      </section>

      <section class="st-stack" style="--gap:var(--st-space-04)" id="starter" data-screen="detail">
        <div>
          <a class="st-back" href="#starters" data-region="app.locator">Back to starters</a>
          <h1 class="st-display st-page__title">Aisha Rahman</h1>
          <p class="st-body-md st-page__sub">The same record as a full screen. The task shell hides the breadcrumb, so a detail screen carries a back link in the same place. One way back, never both.</p>
        </div>
      </section>

    </div></div></div>

    <div class="st-toasts" data-region="app.transient">
      <div class="st-toast st-toast--success" role="status">
        <div class="st-toast__body"><div class="st-toast__title">Nudge sent to Jordan Lee</div>
          It is also listed in the starter's history.</div>
        <button class="st-btn st-btn--ghost st-btn--sm st-toast__action" type="button">Undo</button>
        <button class="st-toast__close" aria-label="Dismiss">&#10005;</button>
      </div>
    </div>
  </main>

  <aside class="st-shell__panel st-shell__panel--wide" data-region="app.detail" data-open="true"
         aria-label="Aisha Rahman">
    <div class="st-panel__head">
      <div style="flex:1;min-width:0">
        <span class="st-label st-text-secondary">Data Analyst &middot; Melbourne</span>
        <h2 class="st-panel__title">Aisha Rahman</h2>
      </div>
      <button class="st-panel__dismiss" aria-label="Close panel">
        <svg viewBox="0 0 16 16" width="16" height="16" aria-hidden="true">
          <path fill="currentColor" d="M4 3l9 9-1 1-9-9zM13 4l-9 9-1-1 9-9z"/></svg>
      </button>
    </div>
    <div class="st-tablist" role="tablist" aria-label="Starter sections">
      <button class="st-tab" role="tab" id="lt-tasks" aria-controls="lp-tasks" aria-selected="true">Tasks</button>
      <button class="st-tab" role="tab" id="lt-details" aria-controls="lp-details" aria-selected="false" tabindex="-1">Details</button>
      <button class="st-tab" role="tab" id="lt-week" aria-controls="lp-week" aria-selected="false" tabindex="-1">Week one</button>
      <button class="st-tab" role="tab" id="lt-history" aria-controls="lp-history" aria-selected="false" tabindex="-1">History</button>
    </div>
    <div class="st-panel__body">
      <div role="tabpanel" id="lp-tasks" aria-labelledby="lt-tasks">
        <div class="st-note st-note--warning" style="margin-bottom:var(--st-space-04)">
          <div class="st-body-sm"><b>Off track: the laptop is holding it up.</b> Due Wed 16 Dec; Aisha starts Mon 21 Dec.</div>
        </div>
        <div class="st-table-wrap">
        <table class="st-table">
          <caption class="st-helper" style="text-align:left; padding: var(--st-space-04)">4 of 14 tasks shown. Inside the panel the status is secondary, so it stays the dot-chip.</caption>
          <thead><tr><th scope="col">Task</th><th scope="col">Owner</th><th scope="col">Status</th></tr></thead>
          <tbody>
{tasks}
          </tbody>
        </table>
        </div>
      </div>
    </div>
    <div class="st-panel__foot">
      <div class="st-btn-group">
        <button class="st-btn st-btn--primary st-btn--md" type="button">Nudge Jordan Lee</button>
        <button class="st-btn st-btn--tertiary st-btn--md" type="button">Change due date</button>
      </div>
    </div>
  </aside>
</div>
</body>
</html>
"""


# ---------------------------------------------------------------------------
# [E-41, 2026-12-15, EXPERIMENTAL] Third specimen: the panel on a parent record.
#
# Request MP-2 (Anaplan Semantic Layer, UX-03). The main area is a picture of ONE page
# (`.st-schematic`) and the panel documents it: with nothing selected it shows the page
# itself, with a part selected it shows the part. The panel is never empty, so it may be
# open with nothing selected. It can still close, because with the wide panel open the
# picture drops to its list form below about 1584px (E-29 width floor).
#
# The script at the end is the REFERENCE for the contract, like KEYBOARD_JS above:
# select a card -> the part; Esc or the "on page" link -> the page; Esc on the page, or
# the close button -> closed; "Page details" in the page head reopens it on the page.
# ---------------------------------------------------------------------------

PAGE_NAME = "Salary uplift"
# The panel's rules use child combinators (`.st-shell__panel > .st-tablist`), so a record
# is never wrapped: the panel holds its head, tabs and body directly, and changing record
# replaces those three. The part record waits in a <template>, as a product's would.
PAGE_TABS = ["About", "Objects", "All notes", "History", "Agent"]
PART_TABS = ["Card", "Note", "History", "Agent"]
PAGE_OBJECTS = [
    ("SAL03 Salary Cost", "Module", "3 cards"),
    ("Salary Cost GBP", "Line item", "3 cards"),
    ("Uplift %", "Line item", "2 cards"),
    ("Business Unit", "List", "4 cards"),
    ("Import Employee Roster", "Action", "1 card"),
]

PANEL_JS = r"""
// Reference implementation of the parent-record panel contract (E-41, experimental).
(() => {
  const panel = document.getElementById('page-panel');
  const toggle = document.getElementById('page-details');
  const records = {parent: document.getElementById('record-parent').content,
                   part: document.getElementById('record-part').content};
  const cells = () => [...document.querySelectorAll('.st-schematic [role="gridcell"]')];
  const show = (record, title) => {
    panel.replaceChildren(records[record].cloneNode(true));
    panel.setAttribute('data-record', record);
    panel.setAttribute('aria-label', (record === 'parent' ? 'Page: ' : 'Card: ')
                       + (title || panel.querySelector('.st-panel__title').textContent));
    if (record === 'part') panel.querySelector('.st-panel__title').textContent = title;
    else cells().forEach(c => c.setAttribute('aria-selected', 'false'));
    wireTabs();
  };
  const open = yes => {
    panel.setAttribute('data-open', yes ? 'true' : 'false');
    toggle.setAttribute('aria-expanded', yes ? 'true' : 'false');
  };
  document.addEventListener('click', e => {
    const card = e.target.closest('.st-schematic button[data-card]');
    if (card) { open(true); show('part', card.querySelector('.st-tile__title').textContent); return; }
    if (e.target.closest('[data-to-parent]')) { e.preventDefault(); show('parent'); return; }
    if (e.target.closest('.st-panel__dismiss')) { open(false); show('parent'); toggle.focus(); return; }
    if (e.target.closest('#page-details')) {
      const isOpen = panel.getAttribute('data-open') === 'true';
      if (!isOpen) show('parent');
      open(!isOpen);
    }
  });
  document.addEventListener('keydown', e => {
    if (e.key !== 'Escape' || panel.getAttribute('data-open') !== 'true') return;
    if (panel.getAttribute('data-record') === 'part') show('parent');
    else { open(false); toggle.focus(); }
    e.preventDefault();
  });
  // Tabs: the APG tabs pattern, wired again each time the record changes.
  function wireTabs() { panel.querySelectorAll('[role="tablist"]').forEach(tl => {
    const tabs = [...tl.querySelectorAll('[role="tab"]')];
    const select = t => {
      tabs.forEach(x => { const on = x === t; x.setAttribute('aria-selected', on);
        x.tabIndex = on ? 0 : -1;
        const pnl = document.getElementById(x.getAttribute('aria-controls'));
        if (pnl) pnl.hidden = !on; });
      t.focus();
    };
    tl.addEventListener('click', e => { const t = e.target.closest('[role="tab"]'); if (t) select(t); });
    tl.addEventListener('keydown', e => {
      const i = tabs.indexOf(document.activeElement); if (i < 0) return;
      const n = {ArrowRight: i + 1, ArrowLeft: i - 1, Home: 0, End: tabs.length - 1}[e.key];
      if (n === undefined) return;
      e.preventDefault(); select(tabs[(n + tabs.length) % tabs.length]);
    });
  }); }
  wireTabs();
  // Below 1056px the panel is a sheet over the picture, so the screen loads with it closed.
  if (window.innerWidth < 1056) open(false);
})();
"""


def _tabs(prefix: str, names: list[str], label: str) -> str:
    out = []
    for i, n in enumerate(names):
        key = n.lower().replace(" ", "-")
        out.append(f'<button class="st-tab" role="tab" id="{prefix}t-{key}" aria-controls="{prefix}p-{key}" '
                   f'aria-selected="{"true" if i == 0 else "false"}"{"" if i == 0 else " tabindex=" + chr(34) + "-1" + chr(34)}>'
                   f'{E(n)}</button>')
    return f'<div class="st-tablist" role="tablist" aria-label="{E(label)}">{"".join(out)}</div>'


def _tabpanels(prefix: str, names: list[str], bodies: dict) -> str:
    out = []
    for i, n in enumerate(names):
        key = n.lower().replace(" ", "-")
        out.append(f'<div role="tabpanel" id="{prefix}p-{key}" aria-labelledby="{prefix}t-{key}"'
                   f'{"" if i == 0 else " hidden"}>{bodies.get(n, "")}</div>')
    return "".join(out)


def build_page_panel(css_href: str = "strata.css") -> str:
    objects = "".join(f'<tr><td>{E(n)}</td><td>{E(t)}</td><td class="st-nowrap">{E(u)}</td></tr>'
                      for n, t, u in PAGE_OBJECTS)
    page_bodies = {
        "About": (
            '<div class="st-panel__section">'
            '<p class="st-body-sm">Planners set the salary uplift for each business unit here before the '
            'budget is locked. The grid feeds the salary cost chart below it.</p>'
            '<p class="st-helper">Page note by the model builder, 2 Dec 2026.</p></div>'
            '<div class="st-panel__section"><dl class="st-kv">'
            '<dt>App</dt><dd>Workforce plan</dd>'
            '<dt>Cards</dt><dd class="st-num">7</dd>'
            '<dt>Model objects</dt><dd class="st-num">9</dd>'
            '<dt>Notes</dt><dd>2 of 7 cards</dd></dl></div>'),
        "Objects": (
            '<div class="st-table-wrap"><table class="st-table">'
            '<caption class="st-helper" style="text-align:left; padding: var(--st-space-04)">'
            '5 of 9 model objects this page uses.</caption>'
            '<thead><tr><th scope="col">Object</th><th scope="col">Type</th><th scope="col">Used by</th></tr></thead>'
            f'<tbody>{objects}</tbody></table></div>'),
    }
    part_bodies = {
        "Card": ('<dl class="st-kv"><dt>Type</dt><dd>Grid · input</dd>'
                 '<dt>Source</dt><dd>SAL03 Salary Cost</dd>'
                 '<dt>Objects</dt><dd class="st-num">9</dd></dl>'),
    }
    dismiss = ('<button class="st-panel__dismiss" type="button" aria-label="Close page details">'
               '<svg viewBox="0 0 16 16" width="16" height="16" aria-hidden="true">'
               '<path fill="currentColor" d="M4 3l9 9-1 1-9-9zM13 4l-9 9-1-1 9-9z"/></svg></button>')
    parent_html = (
        '<div class="st-panel__head"><div style="flex:1;min-width:0">'
        '<span class="st-label st-text-secondary">Page</span>'
        f'<h2 class="st-panel__title">{E(PAGE_NAME)}</h2></div>{dismiss}</div>'
        f'{_tabs("pg", PAGE_TABS, "Page sections")}'
        f'<div class="st-panel__body">{_tabpanels("pg", PAGE_TABS, page_bodies)}</div>\n')
    part_html = (
        '<div class="st-panel__head"><div style="flex:1;min-width:0">'
        f'<span class="st-label st-text-secondary">Card on <a class="st-link" href="#" data-to-parent>{E(PAGE_NAME)}</a></span>'
        '<h2 class="st-panel__title">Card</h2></div>'
        f'{dismiss}</div>'
        f'{_tabs("cd", PART_TABS, "Card sections")}'
        f'<div class="st-panel__body">{_tabpanels("cd", PART_TABS, part_bodies)}</div>\n')
    return f"""<!doctype html>
<html lang="en" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Strata specimen — the panel on a parent record (experimental)</title>
<link rel="stylesheet" href="{css_href}">
</head>
<body>
<a class="st-skip" href="#main">Skip to main content</a>
<div class="st-shell st-shell--task" data-density="comfortable">

  <header class="st-shell__header" data-region="app.identity">
    <button class="st-btn st-btn--ghost st-btn--sm st-shell__menu" type="button"
            aria-controls="nav" aria-expanded="false" aria-label="Open navigation">
      <svg viewBox="0 0 16 16" aria-hidden="true"><path fill="currentColor" d="M2 3h12v1.5H2zM2 7.25h12v1.5H2zM2 11.5h12V13H2z"/></svg>
    </button>
    <a class="st-shell__brand" href="#">Model workbench <small>Workforce plan</small></a>
    <span class="st-shell__account" data-region="app.account">
      <span class="st-shell__avatar" aria-hidden="true">DX</span>
      <span>Dana Xu</span>
    </span>
  </header>

  <nav class="st-shell__rail" id="nav" data-region="app.primary-nav" aria-label="Primary">
    <div class="st-rail__group">
      <a class="st-rail__link" href="#">App pages <span class="st-rail__meta">12</span></a>
      <a class="st-rail__link" href="#">Model objects</a>
      <a class="st-rail__link" href="#">Captures</a>
    </div>
  </nav>

  <main class="st-shell__main" id="main" tabindex="-1" data-screen="detail">
    <div class="st-container"><div class="st-page"><div class="st-stack" style="--gap:var(--st-space-05)">
      <div>
        <a class="st-back" href="#" data-region="app.locator">Back to app pages</a>
        <div class="st-page__head">
          <div>
            <h1 class="st-display st-page__title">{E(PAGE_NAME)}</h1>
            <p class="st-body-md st-page__sub">How this page is built. Select a card to see what it uses; the panel shows the page itself when nothing is selected.</p>
          </div>
          <button class="st-btn st-btn--tertiary st-btn--sm" type="button" id="page-details"
                  aria-controls="page-panel" aria-expanded="true">Page details</button>
        </div>
      </div>
      {board(selected=None, marking=False, label="Page layout")}
    </div></div></div>
  </main>

  <aside class="st-shell__panel st-shell__panel--wide" id="page-panel" data-region="app.detail"
         data-open="true" data-record="parent" aria-label="Page: {E(PAGE_NAME)}">
{parent_html}  </aside>
</div>
<template id="record-parent">
{parent_html}</template>
<template id="record-part">
{part_html}</template>
<script>{KEYBOARD_JS}{PANEL_JS}</script>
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
