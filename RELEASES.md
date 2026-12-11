# Release log

One entry each time the **Unreleased** section of `CHANGELOG.md` is closed. A release is a
point consumers can pull and name. There are no version numbers yet: Strata has one maintainer
and its consumers pull from GitHub (decision of 23 Sep 2026). Add numbers when a consumer needs
to pin to one.

Each entry records: the date, the ledger range it contains, the build state of both brands, and
anything experimental it carries.

| Date | Label | Ledger | Build state (both brands) | Experimental in it |
|---|---|---|---|---|
| 2026-12-11 | First release · commit `dc03428` | E-29 | Both brands built on Windows by the SR-2 handover (marked done); 358 checks, 0 AA failing; production check `[full]`, 0 findings | `.st-schematic`, `--st-schematic-columns`, `--st-schematic-lane` |

**Known issue in this release:** the build needs `PYTHONUTF8=1` on Windows. E-30 (MP-1) fixes it.
