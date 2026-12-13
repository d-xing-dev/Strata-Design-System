# SR-P10 — Brand layer: product accent (theme), outside the core

| | |
|---|---|
| ID | SR-P10 |
| From | UX pipeline v2 test review (cases C, D, E), raised by Dong |
| Received | 2026-12-13 |
| Path | Full |
| Status | **Closed: declined, with a revival trigger** (13 Dec 2026, maintainer) |

## §1 Intake

| Field | Content |
|---|---|
| ID | SR-P10 |
| Proposed name | Brand layer: product accent (theme), outside the core |
| Job | Let a product carry its own character (accent colour) while sharing Strata's structure, spacing and accessibility. |
| Why nothing existing serves | Strata has one non-brand accent on the scaffold brand; consumer case E lost all its energy. |
| Behaviour required | A product-level theme that sets the accent role (and its on-accent text) within the luminance ladder; the core stays neutral for enterprise. **Note:** this does not fix case E, which also lacks phone components (tab bar, bottom sheet, thumb action bar) and is a misfit. Under the new misfit path, E should move to another design system; this request is only for enterprise products that need an accent. |
| Inspiration | see list below |
| Consumers | Case E only (misfit). **No enterprise consumer yet.** |
| Workaround in force | Neutral accent. Cost: in E, the product loses its character. |

**Type (proposed for triage):** token / brand

**Inspiration (sources):**
  - Material Design 3 — colour roles and dynamic theming: https://m3.material.io/styles/color/overview
  - TopLogger accent use — capture `set-list--toplogger--1.jpg`

**Precedent images supplied:**
- `precedents/set-list--toplogger--1.jpg`

The images are captures from the test engagements. Stage 3 (convention) should still capture
its own precedents and build the convention table; these are a starting point, not the table.

**Decision rights:** Lowest priority. Expected verdict **decline** until an enterprise consumer exists; revival trigger: a second engagement asking for a product accent.

## §2 Triage

*Checked against the repo on 13 Dec 2026.*

- **Type and path:** token / brand. Full path, stopped at triage.
- **No enterprise consumer.** The only consumer is case E, which is a misfit: by Dong's decision of December 2026 a product that does not fit Strata takes another design system; it is not forced in.
- **Binding constraint if revived:** `check_role_separation()`. An accent is an action role and may not share a hue with a status role or with `focus`.

## §3 Convention
_Not run: closed at triage._

## §4 Verdict

**Decline.**

- **Workaround and its cost:** neutral accent. In case E the product loses its character, and case E should move to another design system.
- **Revival trigger:** a second engagement, an enterprise one, asks for a product accent.
