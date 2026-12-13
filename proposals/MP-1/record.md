# MP-1 · Build text I/O names its encoding — request record

| Field | Value |
|---|---|
| ID | MP-1 (maintainer namespace: raised by the first local handover run, not by an engagement) |
| From | Claude Code's report on the SR-2 handover, 11 Dec 2026, via Dong |
| Path | Light (defect) |
| Ledger | E-30 |
| Status | Patch ready; handover pending |

## Intake

The SR-2 build crashed on Windows at `make.py:737` with `UnicodeEncodeError: 'charmap' codec
can't encode character '→'`, leaving `dist/scaffold/index.html` at 0 bytes. SR-2 was then
committed (19:16:40, 11 Dec), most likely with `PYTHONUTF8=1`; the source is unchanged.

## Triage

- **Cause:** every text `open()` / `read_text()` / `write_text()` in the build uses the
  platform default encoding: UTF-8 on Linux, cp1252 on Windows. The `→` and `≈` that crash it
  were already in `make.py`'s guide page before SR-2, so the build has most likely never
  completed on Windows without help.
- **Silent half of the defect:** characters cp1252 *does* have (—, ’) would be written as
  cp1252 bytes into pages that declare UTF-8: corrupt output, no error.
- **Gate half:** `production_check.py` read pages with the platform default and
  `errors="replace"`, so on Windows it could pass a page it had not read correctly.
- **Scope:** 22 sites — `build/` (17) and `demo/build.py` (5). Found by a new AST check,
  `build/check_source.py`, not by grep, so the list is complete by construction.

## Fix

- `encoding="utf-8"` on all 22 sites. `newline` left as it is, so outputs keep CRLF on Windows.
- `production_check.py` reads strictly (no `errors="replace"`): a non-UTF-8 page now fails.
- `build/check_source.py` added; fails the run if any text I/O lacks an encoding.
- `__pycache__/` added to `.gitignore`.
- E-30 in the ledger; two changelog lines; `README.md` and `CLAUDE.md` mention both checks.

## Verification (cloud copy, simulating the Windows default)

A `sitecustomize.py` made every text open without an encoding use cp1252.

| Run | Result |
|---|---|
| Old source, scaffold | `UnicodeEncodeError` on `→`; `index.html` 0 bytes — the reported failure, reproduced |
| New source, scaffold + deloitte | 358 checks, 0 AA failing; render check ok; production `[full]`, 0 findings; snapshot clean |
| All 32 text outputs | valid UTF-8 |
| `check_source.py` | ok on new source; lists all 22 sites on old source |
| `encoding.patch` | applies cleanly to the committed files; result byte-identical; refuses a second apply |
