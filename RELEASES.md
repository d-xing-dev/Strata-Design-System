# Release log

One entry each time the **Unreleased** section of `CHANGELOG.md` is closed. A release is a
point consumers can pull and name. There are no version numbers yet: Strata has one maintainer
and its consumers pull from GitHub (decision of 23 Sep 2026). Add numbers when a consumer needs
to pin to one.

Each entry records: the date, the ledger range it contains, the build state of both brands, and
anything experimental it carries.

| Date | Label | Ledger | Build state (both brands) | Experimental in it |
|---|---|---|---|---|
| 2026-12-15 | Third release · commit `573abaf` | E-41 | Both brands built on Windows by the MP-2 handover (marked done); 376 checks, 0 AA failing; production check `[full]`, reference page + 3 specimens, 0 findings; snapshot 21 files, clean | `data-record` on `.st-shell__panel--wide` (the parent-record panel) |
| 2026-12-13 | Second release · commit `e710652` | E-30 to E-40 | Both brands built on Windows by the MP-1, SR-P09 and SR-P05 handovers (marked done), without `PYTHONUTF8`; 376 checks, 0 AA failing; production check `[full]`, reference page + 2 specimens, 0 findings; snapshot 19 files, clean | `.st-toast__action`, `.st-shell__panel--wide`, `--st-shell-panel-wide`, `.st-stat--compact` |
| 2026-12-11 | First release · commit `dc03428` | E-29 | Both brands built on Windows by the SR-2 handover (marked done); 358 checks, 0 AA failing; production check `[full]`, 0 findings | `.st-schematic`, `--st-schematic-columns`, `--st-schematic-lane` |

**Known issue in the 2026-12-11 release:** the build needs `PYTHONUTF8=1` on Windows. Fixed in the 2026-12-13 release by E-30 (MP-1).

**Action needed with the 2026-12-13 release:** `production-check.py` fails every document with a shell that does not declare `data-screen` (E-34). The UX skills must emit it (skill brief of 13 Dec, Change 5).

**Action needed with the 2026-12-15 release:** `production-check.py` now fails a panel with more tabs than its cap, or with tabs that do not fit at 1056px (E-41). An engagement Draft with four tabs in a standard panel, or five in a wide one that is not a parent record, fails at Bound.
