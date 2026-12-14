# MP-2 — verification (cloud copy of the repo, 15 Dec 2026)

`check_env.py` in the cloud copy: Playwright and Chromium present, so the gate ran `[full]`.

| Check | Result |
|---|---|
| `source.patch` + `release.patch` apply to HEAD `72ca9c9` (CRLF originals, `git apply --check`) | Clean; source patch: 10 files, 349 insertions, 18 deletions |
| `check_source.py` | ok, 14 files |
| Scaffold build | 376 checks, 0 AA failing, 14 advisory; render check ok; production `[full]` reference + 3 specimens, 0 findings |
| Deloitte build | Same; snapshot `[full]` packaging pages clean (8); 21 files |
| `snapshot.py --check` | clean |
| Behaviour (Playwright, 1584px) | load → parent, open · select card → part · Esc → parent · Esc → closed, focus on toggle · toggle → parent · parent link → parent · dismiss on a part → closed · arrows move between tabs |
| Below 1056px (1024) | loads closed, the schematic shows 736px wide; the toggle opens the sheet |
| Gate, negative pages | five tabs without `data-record="parent"` → cap finding · long labels → fit finding (467 > 422) · six tabs on a parent → cap and fit findings · four tabs in a standard panel (list-detail without `--wide`) → cap and fit findings (330 > 320) · the specimen itself → 0 |
| Looking | `options/`: parent state at 1056 / 1280 / 1584 (scaffold light), 1584 in both brands and dark, part state at 1584, the sheet at 1024. The page picture is the list form wherever the panel is open below 1584px, as measured |

**Not checked:** a screen reader pass; the engagement's own Draft against the new gate.
