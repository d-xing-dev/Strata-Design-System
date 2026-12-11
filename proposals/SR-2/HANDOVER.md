# Handover — SR-2 · `.st-schematic` (E-29)

Status: done 2026-12-11
Written: 2026-12-11, by the `update-strata` skill (Strata project in Claude)
Why local: `build/make.py` is protected from remote writes. Everything else for SR-2 is
already on disk, uncommitted.

## Files this handover may change

- `build/make.py` (by the patch)
- `dist/scaffold/*`, `dist/deloitte/*`, `dist/skill-snapshot/*` (by the builds)
- `proposals/SR-2/HANDOVER.md` (the status line)

## Files this handover commits

Everything above, plus the SR-2 files already written but not yet committed:
`CLAUDE.md`, `CHANGELOG.md`, `RELEASES.md`, `ENCODE-LEDGER.md`, `PATTERNS.md`,
`RESOLUTION-MAP.md`, `README.md`, `USAGE.md`, `build/build.py`, `build/check_env.py`, `build/production_check.py`,
`build/snapshot.py`, `build/snapshot/README.md`, `build/specimens.py`, `build/tokens.py`,
`proposals/SR-2/` (all files).

## Steps

**0 · Check this machine.**

    python build/check_env.py

Expect: four `ok` lines (Python 3.10+, playwright package, chromium launches, git), then
`environment ok`.
If it fails: stop. Report the `fix:` lines it prints. Install nothing without Dong's approval.

**1 · Check the patch fits.**

    git apply --check proposals/SR-2/make.py.patch

Expect: no output.
If it fails: stop. `make.py` changed since 2026-12-08; report it.

**2 · Apply the patch.**

    git apply proposals/SR-2/make.py.patch
    git diff --stat build/make.py

Expect: `build/make.py | 13 +++++++++++--` (about 11 lines added, 2 removed). A diff of
~800 lines means the line endings changed: stop.

**3 · Build scaffold.**

    STRATA_BRAND=scaffold python build/make.py

Expect, among the output:
- `specimens    schematic (+ packaging copy)`
- `contrast     358 checks, 0 AA failing, 14 advisory below target`
- `production   [full] reference page + specimen, 0 findings` — it must say `[full]`. Step 0
  proved Playwright works, so `[static]` here is a failure: stop and report.
- `render check ok`

**4 · Build deloitte.**

    STRATA_BRAND=deloitte python build/make.py

Expect: the same three lines, then `snapshot     ... 17 files -> dist/skill-snapshot/ (deloitte, scaffold)`.

**5 · Check the snapshot.**

    python build/snapshot.py --check

Expect: `snapshot     clean -- every file matches its source`.
If it fails **only** on `strata-icons.svg`: continue, and say so in the report. Something on
this machine stamps SVG files with a content-credentials (C2PA) block after they are written;
it predates SR-2.

**6 · Check nothing else changed.**

    git status --short

Expect: only files from the two lists above.

**7 · Commit.**

Set this file's status line to `Status: done <today>`, stage the files in the lists above,
and commit:

    git commit -m "E-29: add .st-schematic (experimental) from request SR-2"

Do not push. (The commit hash is not written into this file: a file cannot contain the hash
of the commit that contains it.)

## Report back

One line per step: matched, or what differed. The commit hash.
