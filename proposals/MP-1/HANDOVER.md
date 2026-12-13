# Handover — MP-1 · Build reads and writes UTF-8 (E-30)

Status: done 2026-12-13
Written: 2026-12-11, by the `update-strata` skill (Strata project in Claude)
Patch refreshed: 2026-12-13. The `CHANGELOG.md` hunk no longer applied, because the release
commit changed that file after the patch was written (its heading now names commit `dc03428`,
and the file has LF line endings). Only that hunk changed. The new patch was tested against
the folder as it stood on 13 Dec, and both brands were built from the result.
Why local: the patch changes `build/make.py`, which is protected from remote writes; the
builds must run on Windows to prove the fix.

## Background

The SR-2 handover crashed at its build step with `UnicodeEncodeError ... '→'`. SR-2 was
then committed. This handover fixes the cause in the source, so no environment variable is
needed. Full record: `proposals/MP-1/record.md`.

Answers to the last report:
- The `→` was not from SR-2: `make.py` already had twelve `→` and one `≈`.
- `production_check.py` reads: yes, UTF-8, and strict. A page that is not valid UTF-8 now
  fails the gate instead of being checked in altered form.
- `PYTHONUTF8=1`: these builds run with it explicitly unset, to prove the source works alone.
- `__pycache__/`: added to `.gitignore` by the patch.

## Starting state this handover expects

HEAD is the commit `Release 2026-12-11: E-29 (first release)`. Untracked:
`proposals/MP-1/`, `proposals/SR-2/encoding.patch` (a stray copy, removed in step 2),
possibly `build/__pycache__/`, and the batch of 13 Dec: `proposals/SR-P01/` to
`proposals/SR-P11/` and two files named `proposals/BATCH-2026-12-13*.md`. The batch stays
untracked in this handover; the SR-P09 handover commits it.

## Files this handover may change

- By `encoding.patch`: `build/make.py`, `build/build.py`, `build/production_check.py`,
  `build/reference.py`, `build/specimens.py`, `demo/build.py`, `.gitignore`,
  `ENCODE-LEDGER.md`, `CHANGELOG.md` (two lines under Unreleased), `README.md`, `CLAUDE.md`, and the new
  `build/check_source.py`
- By the builds: `dist/scaffold/*`, `dist/deloitte/*`, `dist/skill-snapshot/*`
- `proposals/MP-1/HANDOVER.md` (the status line)
- `proposals/SR-2/encoding.patch` (deleted)

## Files this handover commits

Everything above, plus `proposals/MP-1/` (all files).

## Steps

**0 · Check this machine.**

    python build/check_env.py

Expect: four `ok` lines, then `environment ok`.
If it fails: stop. Report the `fix:` lines. Install nothing without Dong's approval.

**1 · Confirm the starting state.**

    git log -1 --format=%s
    git status --short

Expect: the first line is `Release 2026-12-11: E-29 (first release)`.
`git status` shows only the untracked paths named under "Starting state".
If it fails: stop and report what differs.

**2 · Remove the stray copy.**

    rm proposals/SR-2/encoding.patch

Expect: no output. (An identical copy lives in `proposals/MP-1/`; the SR-2 one was written
there by mistake and was never committed.)

**3 · Check the patch fits.**

    git apply --check --whitespace=nowarn proposals/MP-1/encoding.patch

Expect: no output.
If it fails: stop and report. Do not edit files to make it fit.

**4 · Apply it.**

    git apply --whitespace=nowarn proposals/MP-1/encoding.patch
    python build/check_source.py

Expect: `source       ok -- every text read and write in 14 files names its encoding`.
(`--whitespace=nowarn` only stops git reading the CRLF line endings as trailing whitespace.)

**5 · Build scaffold, without the workaround.**

    env -u PYTHONUTF8 STRATA_BRAND=scaffold python build/make.py

Expect, among the output:
- `specimens    schematic (+ packaging copy)`
- `contrast     358 checks, 0 AA failing, 14 advisory below target`
- `render check ok`
- `production   [full] reference page + specimen, 0 findings` — must say `[full]`

If it fails with `UnicodeEncodeError` or `UnicodeDecodeError`: stop and report the file and
line. Do not set `PYTHONUTF8`.

**6 · Build deloitte, without the workaround.**

    env -u PYTHONUTF8 STRATA_BRAND=deloitte python build/make.py

Expect: the same four lines, then `snapshot     17 files -> dist/skill-snapshot/ (deloitte, scaffold)`.

**7 · Check the snapshot.**

    python build/snapshot.py --check

Expect: `snapshot     clean -- every file matches its source`.
If it fails **only** on `strata-icons.svg`: continue, and say so in the report (something on
this machine stamps SVG files with a C2PA block after writing; it predates this work).

**8 · Check the outputs are UTF-8.**

    python -c "import pathlib; [p.read_bytes().decode('utf-8') for p in pathlib.Path('dist').rglob('*') if p.suffix in ('.html','.css','.json','.md')]; print('utf-8 ok')"

Expect: `utf-8 ok`. A `UnicodeDecodeError` means an output is not UTF-8: stop and report.

**9 · Check nothing else changed.**

    git status --short

Expect: only files from the lists above, plus the untracked batch paths named under
"Starting state". `build/__pycache__/` must no longer appear.

**10 · Commit.**

Set this file's status line to `Status: done <today>`, stage the files in the lists above
(including the deletion), and commit:

    git commit -m "E-30: build reads and writes UTF-8 on every platform (MP-1)"

Do not push. MP-1 goes out in the next release, cut when Dong pushes.

## Report back

One line per step: matched, or what differed. The commit hash. And one line on how SR-2's
build got through on 11 Dec (with `PYTHONUTF8=1`, or otherwise), so the record is accurate.
