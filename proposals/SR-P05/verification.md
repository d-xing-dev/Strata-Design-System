# Verification — E-34 to E-40 (SR-P01, P02, P05, P06, P07, P08)

Run on 13 Dec 2026 in a cloud copy that reproduced the local folder byte for byte (CRLF kept),
with the MP-1 and SR-P09 patches applied first. A second, fresh copy was then built from
`components.patch` alone, with the same results.

## Environment
- [x] `build/check_env.py`: environment ok (Python 3.13, Playwright, Chromium launches, git)

## Build (both brands)
- [x] Scaffold: **376** contrast checks (358 before), 0 AA failing, 14 advisory
- [x] Deloitte: the same
- [x] Role separation passes
- [x] Production check, full mode: 0 findings on the reference page and both specimens
- [x] `snapshot.py --check`: clean; 19 files (17 before); the two new specimen copies are in the plan
- [x] New audit pairs: bold-tag label on fill, 7 fills x 2 themes; toast action on toast; back link on page

## The new gate condition (nine pages, five negative)

| Page | Expected | Result |
|---|---|---|
| Shell, no `data-screen` | finding | finding |
| Task shell, detail, breadcrumb only | finding (the trail is hidden) | finding |
| Task shell, detail, back link | clean | clean |
| Explorer shell, detail, breadcrumb | clean | clean |
| Explorer shell, detail, breadcrumb and back link | finding | finding |
| Hidden detail screen with no way back | finding | finding |
| Hidden detail screen with a back link | clean | clean |
| Top-level screen | clean | clean |
| `data-screen="child"` | finding | finding |

## Behaviour (Playwright, `specimen-list-detail.html`)
- [x] Tab order follows the visual order; the tablist is one stop; the menu button is not a stop at 672px and wider, where it is hidden
- [x] Every interactive element has a name
- [ ] Arrow keys in the tablist: **not checked** — Strata ships no JavaScript and this specimen carries no script
- [ ] Toast timing (10 s, pause on hover and focus): **not checked** — a contract for the consumer

## Layout (scaffold; page overflow is 0 at every width)

| Width | Rail | Main | Panel | Mode |
|---|---|---|---|---|
| 1584 | 256 | 728 | 600 | side by side |
| 1280 | 256 | 512 | 512 | side by side |
| 1056 | 256 | 378 | 422 | side by side; the table scrolls inside its wrap |
| 900 | 256 | 644 | 600 | sheet over the list |
| 672 | 256 | 416 | 416 | sheet |
| 480 | hidden, menu button shown | 480 | 480 | sheet, full width (224 before E-40) |

## Looking
- [x] Options rendered on both brands and both themes: `proposals/SR-P01/options/`
- [x] The specimen at 1280, 1584 and 480: `proposals/SR-P05/options/`
- [x] Each state was found by looking: the red rows in the bold column, the back link, the selected tab

## axe-core 4 (installed for this run)
- [x] `specimen-list-detail.html`: **0 violations**, both brands, both themes
- [x] `reference.html`: 1 moderate, existing and outside the product markup (the review note sits outside a landmark)

## Found, and not fixed here
1. **The reference page draws its page title at 15px** (`.st-heading-md`) while `USAGE.md` gives a page title `.st-display`. Decision for Dong: `SR-P04/record.md`.
2. **The looking-gate's dark captures can be wrong.** `production-check.py --screenshots` switches the theme and captures at once, while buttons and tabs are still in their colour transition. In my own first dark capture the selected tab label was invisible for this reason. Not changed: it needs its own request.
3. **The reference page overflows below 1024px** (80px at 672, 47px at 480). The gate renders from 1024px, so it has never been seen.
4. **Below 1056px a toast covers the panel's action row.** E-28 chose this; it is more visible with a wide sheet.
5. `demo/build.py` was not given `data-screen`; its outputs are not gated and were not rebuilt.

## Usually not available
- A real screen reader: not run
- A looking test inside an engagement's real screen: not run
- Windows: the patch was applied with git on Linux against CRLF files
