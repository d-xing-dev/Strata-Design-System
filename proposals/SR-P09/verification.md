# Verification — E-31 to E-33 (SR-P05 defect, SR-P09, SR-P11)

Run on 13 Dec 2026 in a cloud copy that reproduced the local folder byte for byte (CRLF kept),
with the refreshed MP-1 patch applied first. Environment check passed: Python 3.13,
Playwright, Chromium launches, git.

| Check | Result |
|---|---|
| `build/check_source.py` | ok, 14 files |
| Scaffold build | 358 contrast checks, 0 AA failing, 14 advisory; render check ok; production `[full]`, 0 findings |
| Deloitte build | the same; snapshot 17 files, packaging pages clean (4) |
| `snapshot.py --check` | clean |
| Contrast pairs | 358 before and after: no new pair |
| `.st-crumb` in Chromium, before | inline padding 40px, block margin 12px; trail text at x = 296, heading at x = 256 |
| `.st-crumb` in Chromium, after, both brands | padding 0, margin 0; trail text and heading both at x = 256 |
| `rules.patch` | `git apply --check` passes on a fresh copy at the MP-1 state; the applied result is identical to the tested tree |
| Refreshed `MP-1/encoding.patch` | `git apply --check` passes on the folder as it stood on 13 Dec; differs from the old patch only in the `CHANGELOG.md` hunk |

## Not checked

- **Windows.** Both patches were applied with git on Linux against CRLF files. The method is the one the SR-2 patch used, which worked on Dong's machine.
- **Dark theme and forced-colors for the crumb.** The change removes spacing only; it sets no colour.
- **The reference page's rhythm by eye.** The trail is 24px shorter because the browser margin is gone. The production check passes; nobody has looked at it.
- **Whether agents apply the four tests as written.** The next pipeline test shows that.
