# Changelog

What changed in Strata that a consumer must know about, newest first. One line per change:
**Added / Changed / Deprecated / Removed / Fixed**, the class or token, and the ledger ID that
holds the reason. The *why* lives in `ENCODE-LEDGER.md`; this file is the *what*.

Entries collect under **Unreleased** until a release is cut (`update-strata`, "cut a
release"), which moves them into a dated section and adds a line to `RELEASES.md`.

**Experimental** items may change without a deprecation period. They are promoted to stable
when a second consumer uses them, and the promotion is its own entry.

## Unreleased

Nothing yet.

## 2026-12-15 — third release (commit 573abaf)

- **Changed** the panel rule is "never empty" instead of "never persistent". By default the panel still opens on selection and closes on dismiss. E-41 · MP-2
- **Added (experimental)** `data-record="parent"` / `"part"` on `.st-shell__panel--wide`: for a picture of one record and its parts, the panel shows the parent when nothing is selected, Esc goes up one level, the dismiss button always closes, and a toggle in the page head reopens it on the parent. Five tabs are allowed on a parent record. E-41 · MP-2
- **Changed — action needed** `production-check.py` now fails a panel whose tabs are over the cap (three standard, four wide, five wide on a parent record) or do not fit the panel's width beside the page at 1056px (320px standard, 422px wide). Shorten the labels or drop a tab. E-41 · MP-2
- **Added** `specimen-page-panel-<brand>.html` in the snapshot: the panel on a page record, with the reference script for Esc, close and reopen. E-41

## 2026-12-13 — second release (commit e710652)

- **Changed — action needed** every document with a shell must declare `data-screen="top"` or `data-screen="detail"` on `.st-shell__main` (or on each screen container), and every detail screen must show one way back. `production-check.py` fails otherwise. E-34 · SR-P05
- **Added** `.st-back` — the back link for a detail screen in the task shell, where `.st-crumb` is hidden. Never both on one screen. E-34 · SR-P05
- **Added** `.st-tag--bold` — the solid status tag, only when status is the key a list or table is scanned by. The dot-chip stays the default. E-35 · SR-P01
- **Added (experimental)** `.st-toast__action` — one optional action on a toast, when ignoring it loses nothing, it commits nothing irreversible and it asks no question. The consumer implements the timing. E-36 · SR-P02
- **Changed** the rail may carry the primary navigation, chosen once per product; the header then holds `.st-shell__menu`. `app.work-waiting` stays required when flows cross personas. E-37 · SR-P08
- **Added (experimental)** `.st-shell__panel--wide` and token `--st-shell-panel-wide` (320 to 600px, 40% of the viewport). Four tabs are allowed at this width; three stays the cap at 320px. E-38 · SR-P07
- **Added (experimental)** `.st-stat--compact`, for stats that are not the screen's anchor. Rule: the screen's composition decides emphasis. E-39 · SR-P06
- **Added** `specimen-list-detail-<brand>.html` in the snapshot: a list and its detail, drawn with all of the above. E-34 to E-39
- **Fixed** with the panel open below 672px, the page is no longer squeezed beside an empty rail column. E-40
- **Changed** every usage rule is now an invariant or a default. `USAGE.md`, *How to read a rule*, lists the invariants and the four tests a departure must pass (not an invariant, a real precedent, a named UX principle, no existing variant fits). Record each departure in `DIFFERENCES.md`. E-32 · SR-P09
- **Changed** `dist/skill-snapshot/` is pulled from GitHub `main` at the start of each run; no skill holds a copy. Stop if the pull fails, and record the commit ID in the artefact. E-33 · SR-P11
- **Fixed** `.st-crumb` no longer carries the browser's list indent (40px) and block margin. Remove any local reset an engagement added. E-31 · SR-P05
- **Fixed** the build writes and reads every text file as UTF-8, whatever the machine's default; on Windows it crashed or wrote corrupt pages. `production_check.py` now reads pages as strict UTF-8. E-30
- **Added** `build/check_env.py` (Python 3.10+, Playwright, Chromium, git) and `build/check_source.py` (no text I/O without an encoding). Run both before a build on a new machine. E-30

## 2026-12-11 — first release (commit dc03428)

- **Added (experimental)** `.st-schematic` with `__page`, `__board`, `__row`, `__cell`, `__lane`, `__lanelabel`, `__slide`, `__slidelabel`, `__type`, `__meta`, `__badges`, modifier `--list`, state `[data-marked]` — a read-only picture of another product's page. E-29 · SR-2
- **Added (experimental)** tokens `--st-schematic-columns` (12) and `--st-schematic-lane` (168px). E-29
- **Changed** `.st-tile--selected` also applies to `[aria-selected="true"] > .st-tile`. Existing markup is unaffected. E-29
- **Added** `dist/<brand>/specimen-schematic.html`, generated and gated; packaging copies ship in `dist/skill-snapshot/`. E-29
- **Changed** `production_check.py` accepts `tabindex="-1"` inside an ARIA composite (`grid`, `listbox`, `toolbar`, `tablist`, `menu`, `menubar`, `radiogroup`, `tree`, `treegrid`) when the composite has one tabbable element; a composite with none is still reported. E-29
- **Known issue** building on Windows fails with `UnicodeEncodeError` unless `PYTHONUTF8=1` is set. Fixed by E-30 (MP-1), in the next release.

## Before 8 Dec 2026

Not recorded here. `ENCODE-LEDGER.md` E-01 to E-28 and P-1 to P-4 hold every earlier change
with its reason.
