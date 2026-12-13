# CLAUDE.md — Strata, for Claude Code

Strata is a design system derived from IBM Carbon. `README.md` explains it. This file tells
Claude Code its one job here.

## Your job: execute handovers

Design decisions are made elsewhere: in the Strata project in Claude (Cowork), by the
`update-strata` skill. When that work needs a step only a local session can do (a protected
file, a build on this machine, a git commit), it writes a handover file:

    proposals/<ID>/HANDOVER.md

**At the start of every session, list `proposals/*/HANDOVER.md` and find any with
`Status: pending`.** Tell Dong which are pending. Execute one only when he asks.

## How to execute a handover

1. Read the whole handover file before running anything. Its step 0 is always
   `python build/check_env.py`; if that prints `environment NOT ready`, stop and give Dong
   the fix lines it prints. Do not install anything without his approval.
2. Run every step in order, exactly as written. Do not improvise or "improve" a step.
3. After each step, compare the output with the handover's **Expect** line. A mismatch is a
   stop: report the step, the expected output and the actual output. Do not try a fix unless
   the handover's **If it fails** line says how.
4. Change only the files the handover lists. If `git status` shows anything else changed,
   stop and report.
5. When every step matches, edit the handover file's status line to
   `Status: done <date>`, as part of the same commit, and report the commit hash.

## Rules that always hold

- **Never hand-edit `dist/`.** It is generated. Rebuild instead.
- **Build both brands, scaffold first, then deloitte.** The deloitte run completes the set and
  writes `dist/skill-snapshot/`.
- **Line endings are CRLF.** Keep them. A whole-file diff means line endings changed: stop.
- **Never weaken a check to make it pass**: the contrast audit, role separation, the
  production check and the snapshot check all fail the build for a reason.
- **Do not push.** Commit locally; Dong pushes. **A push is a release to every engagement:**
  since E-33 the UX skills pull `dist/skill-snapshot/` from GitHub `main` at the start of each
  run, so what is pushed is what they render with.

## Commands (Git Bash)

    STRATA_BRAND=scaffold python build/make.py
    STRATA_BRAND=deloitte python build/make.py
    python build/snapshot.py --check
    python build/check_env.py      # Python 3.10+, Playwright, Chromium, git
    python build/check_source.py   # every text read/write names its encoding

If `python` is not found, use `py`. In PowerShell, set the brand first:
`$env:STRATA_BRAND="scaffold"; python build/make.py`.

## Where the rules live

`ENCODE-LEDGER.md` (why each value is what it is), `RESOLUTION-MAP.md`, `USAGE.md`,
`PATTERNS.md`, `CHANGELOG.md`. Read them when a handover asks you to; you do not need them to
execute one.
