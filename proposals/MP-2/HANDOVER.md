# Handover — MP-2 · the panel on a parent record, panel tabs gated (E-41), and the third release

Status: done 2026-12-15
Written: 2026-12-15, by the `update-strata` skill (Strata project in Claude)
Why local: `source.patch` changes `build/make.py`, which is protected from remote writes; the
final build, two commits and the push. **Dong asked for this handover to commit, release and
push (15 Dec 2026).** Step 12 is that push; it is the one exception to "Do not push" in
`CLAUDE.md`, for this handover only.

Overview: `proposals/MP-2/record.md` (decision), `spec.md`, `verification.md`, `reply.md`.

## Starting state this handover expects

HEAD is `Release 2026-12-13: E-30 to E-40 (second release)` (`72ca9c9`) on `main`, level with
`origin/main`. `git status --short` shows only `?? proposals/MP-2/`.

## Files this handover may change

- By `source.patch`: `ENCODE-LEDGER.md`, `RESOLUTION-MAP.md`, `SHELL-SPEC.md`, `USAGE.md`,
  `build/build.py`, `build/make.py`, `build/production_check.py`, `build/snapshot.py`,
  `build/snapshot/README.md`, `build/specimens.py`
- By `release.patch` and step 10: `CHANGELOG.md`, `RELEASES.md`
- By the builds: `dist/scaffold/*`, `dist/deloitte/*`, `dist/skill-snapshot/*` (new files:
  `specimen-page-panel*.html`, two per brand folder and two in the snapshot)
- `proposals/MP-2/HANDOVER.md` (the status line)

## Steps

**0 · Check this machine.**

    python build/check_env.py

Expect: four `ok` lines, then `environment ok`.
If it fails: stop. Report the `fix:` lines. Install nothing without Dong's approval.

**1 · Confirm the starting state.**

    git log -1 --format=%s
    git status --short
    git fetch origin
    git status -sb

Expect: `Release 2026-12-13: E-30 to E-40 (second release)`; only `?? proposals/MP-2/`; the
last line starts `## main...origin/main` with no `ahead` or `behind`.
If it fails: stop and report what differs.

**2 · Check both patches fit.**

    git apply --check --whitespace=nowarn proposals/MP-2/source.patch
    git apply --check --whitespace=nowarn proposals/MP-2/release.patch

Expect: no output.
If it fails: stop and report. Do not edit files to make it fit.

**3 · Apply the source patch.**

    git apply --whitespace=nowarn proposals/MP-2/source.patch
    git diff --stat -- . ":!proposals"
    python build/check_source.py

Expect: the last stat line is `10 files changed, 349 insertions(+), 18 deletions(-)`. A stat of
thousands of lines means the line endings changed: stop.
Then `source       ok -- every text read and write in 14 files names its encoding`.

**4 · Build scaffold.**

    STRATA_BRAND=scaffold python build/make.py

Expect, among the output:
- `specimens    schematic, list-detail, page-panel (+ packaging copies)`
- `contrast     376 checks, 0 AA failing, 14 advisory below target`
- `render check ok`
- `production   [full] reference page + 3 specimens, 0 findings` — must say `[full]`

**5 · Build deloitte.**

    STRATA_BRAND=deloitte python build/make.py

Expect: the same contrast and production lines, then
`snapshot     [full] packaging pages clean (8)` and
`snapshot     21 files -> dist/skill-snapshot/ (deloitte, scaffold)`.

**6 · Check the snapshot.**

    python build/snapshot.py --check

Expect: `snapshot     clean -- every file matches its source`.
If it fails **only** on `strata-icons.svg`: continue, and say so in the report (a C2PA stamp
on this machine; it predates this work).

**7 · Check the changes reached the output.**

    grep -c "THE CAP FOLLOWS THE WIDTH" dist/scaffold/strata.css dist/deloitte/strata.css
    ls dist/skill-snapshot | grep -c "specimen-page-panel"
    grep -c "data-record" dist/scaffold/specimen-page-panel.html

Expect: `dist/scaffold/strata.css:1`, `dist/deloitte/strata.css:1`, then `2`, then `3`.

**8 · Check nothing else changed.**

    git status --short

Expect: only files from the lists above (modified files under `dist/`, the new
`specimen-page-panel*` files, and `proposals/MP-2/`).

**9 · Commit the change.**

    git add -A -- . ":!CHANGELOG.md" ":!RELEASES.md"
    git commit -m "E-41: parent-record panel, panel tabs measured by the gate (MP-2)"
    git rev-parse --short HEAD

Expect: one commit; note the short hash. This is the hash the release names.

**10 · Write the release notes.**

    git apply --whitespace=nowarn proposals/MP-2/release.patch
    python -c "import pathlib,subprocess; h=subprocess.check_output(['git','rev-parse','--short','HEAD']).decode().strip(); [pathlib.Path(p).write_bytes(pathlib.Path(p).read_bytes().replace(b'RELEASE_COMMIT', h.encode())) for p in ('CHANGELOG.md','RELEASES.md')]"
    grep -c "RELEASE_COMMIT" CHANGELOG.md RELEASES.md
    grep -n "third release" CHANGELOG.md
    git diff --stat

Expect: `CHANGELOG.md:0`, `RELEASES.md:0`; the `third release` line shows the hash from step 9;
the stat shows only `CHANGELOG.md` (7 lines added) and `RELEASES.md` (3 lines added).
If the stat is a whole-file change: stop (line endings).

**11 · Commit the release.**

Set this file's status line to `Status: done <today>`, then:

    git add CHANGELOG.md RELEASES.md proposals/MP-2/HANDOVER.md
    git commit -m "Release 2026-12-15: E-41 (third release)"
    git status --short

Expect: `git status` shows nothing.

**12 · Push (Dong asked for it, 15 Dec 2026).**

    git push origin main
    git status -sb

Expect: the push succeeds; the last line starts `## main...origin/main` with no `ahead`.
If it fails: stop and report the error. Do not force-push, pull or rebase.

## Report back

One line per step: matched, or what differed. Both commit hashes. Then remind Dong: from this
push, every engagement's next run renders with E-41, and `production-check.py` fails a panel
with more tabs than its cap or tabs that do not fit at 1056px. The UX-03 Draft fails until it
adds `data-record="parent"` and the close and reopen behaviour (`proposals/MP-2/reply.md`).
