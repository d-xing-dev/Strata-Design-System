# Handover — SR-P05 · way back, bold tag, toast action, shell, wide panel, compact stat (E-34 to E-40)

Status: done 2026-12-13
Written: 2026-12-13, by the `update-strata` skill (Strata project in Claude)
Why local: the patch changes `build/make.py`, which is protected from remote writes; final
build and commit.

This one handover carries the six requests Dong decided on 13 Dec, because they change the
same files and are shown together on one new specimen page: SR-P05 (E-34), SR-P01 (E-35),
SR-P02 (E-36), SR-P08 (E-37), SR-P07 (E-38), SR-P06 (E-39), and a defect found on the way
(E-40). Overview: `proposals/BATCH-2026-12-13.md`.

## Starting state this handover expects

**The SR-P09 handover is done.** HEAD is the commit
`E-31 to E-33: crumb reset, rules as defaults, snapshot pulled (SR-P05, SR-P09, SR-P11)`.
`git status --short` shows nothing, or only files under `proposals/` that were written after
that commit.

## Files this handover may change

- By `components.patch`: `USAGE.md`, `SHELL-SPEC.md`, `PATTERNS.md`, `RESOLUTION-MAP.md`,
  `ENCODE-LEDGER.md`, `CHANGELOG.md`, `build/build.py`, `build/tokens.py`, `build/make.py`,
  `build/production_check.py`, `build/reference.py`, `build/specimens.py`, `build/snapshot.py`,
  `build/snapshot/README.md`
- By the builds: `dist/scaffold/*`, `dist/deloitte/*`, `dist/skill-snapshot/*` (two new files in
  each brand folder and two in the snapshot: `specimen-list-detail*.html`)
- `proposals/SR-P05/HANDOVER.md` (the status line)

## Files this handover commits

Everything above, plus any file under `proposals/` not yet committed.

## Steps

**0 · Check this machine.**

    python build/check_env.py

Expect: four `ok` lines, then `environment ok`.
If it fails: stop. Report the `fix:` lines. Install nothing without Dong's approval.

**1 · Confirm the starting state.**

    git log -1 --format=%s
    git status --short

Expect: the first line is
`E-31 to E-33: crumb reset, rules as defaults, snapshot pulled (SR-P05, SR-P09, SR-P11)`.
`git status` shows nothing outside `proposals/`.
If it fails: stop and report what differs. If HEAD is an earlier commit, the MP-1 or SR-P09
handover has not run: say which, and do not continue.

**2 · Check the patch fits.**

    git apply --check --whitespace=nowarn proposals/SR-P05/components.patch

Expect: no output.
If it fails: stop and report. Do not edit files to make it fit.

**3 · Apply it.**

    git apply --whitespace=nowarn proposals/SR-P05/components.patch
    git diff --stat -- . ":!proposals"
    python build/check_source.py

Expect: the last line of the stat is `14 files changed, 521 insertions(+), 48 deletions(-)`.
A stat of thousands of lines means the line endings changed: stop.
Then `source       ok -- every text read and write in 14 files names its encoding`.

**4 · Build scaffold.**

    STRATA_BRAND=scaffold python build/make.py

Expect, among the output:
- `specimens    schematic, list-detail (+ packaging copies)`
- `contrast     376 checks, 0 AA failing, 14 advisory below target`
- `render check ok`
- `production   [full] reference page + 2 specimens, 0 findings` — must say `[full]`

**5 · Build deloitte.**

    STRATA_BRAND=deloitte python build/make.py

Expect: the same contrast and production lines, then
`snapshot     [full] packaging pages clean (6)` and
`snapshot     19 files -> dist/skill-snapshot/ (deloitte, scaffold)`.

**6 · Check the snapshot.**

    python build/snapshot.py --check

Expect: `snapshot     clean -- every file matches its source`.
If it fails **only** on `strata-icons.svg`: continue, and say so in the report (something on
this machine stamps SVG files with a C2PA block after writing; it predates this work).

**7 · Check the changes reached the output.**

    grep -c "st-shell-panel-wide: clamp(20rem, 40vw, 37.5rem)" dist/scaffold/strata.css dist/deloitte/strata.css
    grep -c "\.st-tag--bold { " dist/scaffold/strata.css
    ls dist/skill-snapshot | grep -c "specimen-list-detail"

Expect: `dist/scaffold/strata.css:1`, `dist/deloitte/strata.css:1`, then `1`, then `2`.
If it fails: stop and report the count that differs.

**8 · Check nothing else changed.**

    git status --short

Expect: only files from the lists above.

**9 · Commit.**

Set this file's status line to `Status: done <today>`, stage the files in the lists above, and
commit:

    git commit -m "E-34 to E-40: way back, bold tag, toast action, shell choices, wide panel, compact stat (SR-P01, P02, P05, P06, P07, P08)"

Do not push. **Tell Dong before he pushes:** after this push, `production-check.py` fails
every artefact with a shell that does not declare `data-screen`. The UX skills must be updated
first, or in the same hour (see `proposals/BATCH-2026-12-13-skill-brief.md`, Change 5).

## Report back

One line per step: matched, or what differed. The commit hash.
