# Handover — SR-P09 · rules as defaults, snapshot pulled, crumb reset (E-31 to E-33)

Status: done 2026-12-13
Written: 2026-12-13, by the `update-strata` skill (Strata project in Claude)
Why local: final build and commit. The patch also changes `CLAUDE.md` and `build/build.py`.

This one handover carries three small requests of the 13 Dec batch, because they change the
same documents and need one build: SR-P05 (defect part, E-31), SR-P09 (E-32), SR-P11 (E-33).
Overview: `proposals/BATCH-2026-12-13.md`.

## Starting state this handover expects

**MP-1 is done.** HEAD is the commit `E-30: build reads and writes UTF-8 on every platform (MP-1)`.
Untracked: `proposals/SR-P01/` to `proposals/SR-P11/`, `proposals/BATCH-2026-12-13.md`,
`proposals/BATCH-2026-12-13-skill-brief.md`.

## Files this handover may change

- By `rules.patch`: `USAGE.md`, `PATTERNS.md`, `RESOLUTION-MAP.md`, `ENCODE-LEDGER.md`,
  `CHANGELOG.md`, `README.md`, `CLAUDE.md`, `build/build.py`, `build/snapshot.py`,
  `build/snapshot/README.md`
- By the builds: `dist/scaffold/*`, `dist/deloitte/*`, `dist/skill-snapshot/*`
- `proposals/SR-P09/HANDOVER.md` (the status line)

## Files this handover commits

Everything above, plus the untracked paths named under "Starting state" (all files in them).

## Steps

**0 · Check this machine.**

    python build/check_env.py

Expect: four `ok` lines, then `environment ok`.
If it fails: stop. Report the `fix:` lines. Install nothing without Dong's approval.

**1 · Confirm the starting state.**

    git log -1 --format=%s
    git status --short

Expect: the first line is `E-30: build reads and writes UTF-8 on every platform (MP-1)`.
`git status` shows only the untracked paths named under "Starting state".
If it fails: stop and report what differs. If HEAD is still the release commit, the MP-1
handover has not run: say so, and do not continue.

**2 · Check the patch fits.**

    git apply --check --whitespace=nowarn proposals/SR-P09/rules.patch

Expect: no output.
If it fails: stop and report. Do not edit files to make it fit.

**3 · Apply it.**

    git apply --whitespace=nowarn proposals/SR-P09/rules.patch
    git diff --stat
    python build/check_source.py

Expect: the last line of the stat is `10 files changed, 133 insertions(+), 7 deletions(-)`.
A stat of thousands of lines means the line endings changed: stop.
Then `source       ok -- every text read and write in 14 files names its encoding`.

**4 · Build scaffold.**

    STRATA_BRAND=scaffold python build/make.py

Expect, among the output:
- `contrast     358 checks, 0 AA failing, 14 advisory below target`
- `render check ok`
- `production   [full] reference page + specimen, 0 findings` — must say `[full]`

**5 · Build deloitte.**

    STRATA_BRAND=deloitte python build/make.py

Expect: the same three lines, then `snapshot     17 files -> dist/skill-snapshot/ (deloitte, scaffold)`.

**6 · Check the snapshot.**

    python build/snapshot.py --check

Expect: `snapshot     clean -- every file matches its source`.
If it fails **only** on `strata-icons.svg`: continue, and say so in the report (something on
this machine stamps SVG files with a C2PA block after writing; it predates this work).

**7 · Check the three changes reached the output.**

    grep -c "margin: 0; padding-inline: 0; list-style: none;" dist/scaffold/strata.css dist/deloitte/strata.css
    grep -c "How to read a rule" dist/skill-snapshot/usage.md
    grep -c "How this folder reaches you" dist/skill-snapshot/README.md

Expect: `dist/scaffold/strata.css:1`, `dist/deloitte/strata.css:1`, then `2`, then `1`.
If it fails: stop and report the count that differs.

**8 · Check nothing else changed.**

    git status --short

Expect: only files from the lists above.

**9 · Commit.**

Set this file's status line to `Status: done <today>`, stage the files in the lists above, and
commit:

    git commit -m "E-31 to E-33: crumb reset, rules as defaults, snapshot pulled (SR-P05, SR-P09, SR-P11)"

Do not push. **Tell Dong that a push now publishes to the UX skills:** from E-33 they pull
`dist/skill-snapshot/` from GitHub `main` at the start of each run.

## Report back

One line per step: matched, or what differed. The commit hash.
