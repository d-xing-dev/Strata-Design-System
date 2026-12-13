# SR-P11 — The UX skills pull Strata; no skill holds a copy

| | |
|---|---|
| ID | SR-P11 |
| From | Review of batch SR-P01 to SR-P10, raised by Dong, 13 Dec 2026 |
| Received | 2026-12-13 |
| Path | Full (changes a stated distribution rule) |
| Ledger | E-33 |
| Status | **Closed: accepted (E-33)**. Strata side built; handover pending. Skill side is in the skill brief |

## §1 Intake

| Field | Content |
|---|---|
| ID | SR-P11 |
| Proposed name | Pull `dist/skill-snapshot/` at run time |
| Job | Make sure every pipeline run renders with the Strata that is published, not with an older copy. |
| Why nothing existing serves | `dist/skill-snapshot/` is a build output, but the skill holds a copy of it at `raise-design-fidelity/references/design-system/`, and nothing makes that copy. It is refreshed only when someone repackages the skill. |
| Behaviour required | At the start of a run the skill gets the current folder from GitHub `main`. If that fails it stops. It records the commit ID in the artefact. No fallback copy inside the skill. |
| Inspiration | The pull decision of 23 Sep 2026 (consumers pull from GitHub, no version tags). Ordinary practice for any shared library: consumers fetch it from its source. |
| Consumers | Every skill that reads Strata: `raise-design-fidelity`, `design-ux-wireframes`, `design-structural-precedents`, `inventory-components`. |
| Workaround in force | Repackage the skill by hand after each Strata change. Cost: it was not done, three times (23 Aug, 6 Sep, this batch). |

## §2 Triage

- **Type:** rule (distribution). **Duplicates:** the standing fix noted on 23 Aug ("make the repackage a build output") is replaced by this request: with no copy there is nothing to repackage.
- **Evidence in this batch:** SR-P04 asked for a page-title size and SR-P06 for a standalone meter. Strata had both.
- **Checked on 13 Dec 2026:** the GitHub repository is **public**, and a cloud session cloned it with no credentials. `dist/` is committed, so a consumer needs no build.
- **Also found:** the local repository was one commit ahead of GitHub (the release commit of 11 Dec was not pushed). Under this request, what the skills see is what is pushed.

## §3 Convention
_Experience only: consumers of a shared library fetch it from its source and record the version they used._

## §4 Verdict

**Accept. Dong's decision, 13 Dec 2026.**

Strata side (this repo): `build/snapshot/README.md` gains *How this folder reaches you*; wording in `README.md`, `CLAUDE.md` and the docstring of `build/snapshot.py`. Nothing the build emits changes.

**Consequences to know:**

1. A push is a release to every engagement, at once. A mistake that is pushed reaches every run.
2. A run with no network access to GitHub stops. A reliability engineer would add a cached copy; that is declined here, because a cached copy is the defect this request removes.
3. One sentence in the Strata project's instructions in Claude still says the snapshot "ships inside `raise-design-fidelity`". Only Dong can change project instructions.
