# SR-P02 — `st-toast` with one action

| | |
|---|---|
| ID | SR-P02 |
| From | UX pipeline v2 test review (cases C, D, E), raised by Dong |
| Received | 2026-12-13 |
| Path | Full |
| Status | **Closed: built, experimental (E-36)**. Handover pending in `SR-P05/` |

## §1 Intake

| Field | Content |
|---|---|
| ID | SR-P02 |
| Proposed name | `st-toast` with one action |
| Job | Confirm a quick action and let the person reverse it immediately, without leaving the screen. |
| Why nothing existing serves | `.st-toast`. USAGE says a toast is never actionable, so Undo had to move elsewhere or be dropped. |
| Behaviour required | At most **one** action, limited to Undo or View. A toast with an action does not auto-dismiss before about 10 s and pauses on hover and focus (WCAG 2.2.1 timing). The action is reachable by keyboard and announced (`role="status"`, action as a real button). The same outcome must also be reachable somewhere permanent (for example the record's history), so missing the toast never loses the ability. One toast at a time. |
| Inspiration | see list below |
| Consumers | Case E `app.transient` on `problem` (log a top/flash/try); Case D `app.transient` (nudge sent; undo nudge). **2 regions, 2 engagements.** |
| Workaround in force | Case E draws a declared stand-in toast with a ghost Undo button (CP-02). Cost: off-system markup; without it, a mis-tap on a one-handed log has no quick recovery. |

**Type (proposed for triage):** enhancement (variant) + rule change

**Inspiration (sources):**
  - Material Design 3 — Snackbar (single optional action, typically Undo): https://m3.material.io/components/snackbar/overview
  - TopLogger quick-log bar (Flash / Top / Try), the one-tap action that needs a quick undo — capture `quick-log--toplogger--1.jpg` (the capture shows the action, **not** an Undo toast; the Undo in `E3.jpg` is the case E variation's adaptation, following Material's snackbar). Stage 3 should capture a real snackbar-with-Undo precedent.

**Precedent images supplied:**
- `precedents/quick-log--toplogger--1.jpg`
- `precedents/E3.jpg`

The images are captures from the test engagements. Stage 3 (convention) should still capture
its own precedents and build the convention table; these are a starting point, not the table.

**Decision rights:** Rule change ("toasts are never actionable") — Dong decides. Likely origin of the rule is accessibility (timing); the behaviour above is meant to meet that concern, so check the rule's history first.

## §2 Triage

*Checked against the repo on 13 Dec 2026.*

- **Type and path:** enhancement (variant) + rule change. Full path.
- **The rule, with its own reason:** `USAGE.md` §`.st-note` vs `.st-toast`: "Never an error, never anything actionable. If it needs a response, it must not be able to disappear before the response."
- **The reason is narrower than the rule.** It covers a response that is *required*. Undo is optional: missing it loses a convenience, not the outcome, provided the same outcome is reachable somewhere permanent (the request already requires that). This is the pattern of the E-26 amendment: a rule wider than the reason given for it.
- **Precedent gap:** neither supplied image shows a real Undo toast. Stage 3 must capture one.
- **Consumers:** case D (enterprise) and case E (a misfit by the batch's own note). One enterprise consumer, so **experimental** is the likely verdict.
- **Under E-32** this rule is held as written until decided, because its origin is a timing risk (WCAG 2.2.1).
- **Next:** Dong decides the rule; then stage 3.

## §3 Convention

*Evidence labels: **Image** = a capture in `precedents/`; **Doc** = the published page, fetched 13 Dec 2026; **Experience** = not captured.*

| Element | What most products do | Products | Evidence |
|---|---|---|---|
| Number of actions | One | Carbon; Material snackbar | Doc (Carbon); Experience (Material: the page did not render) |
| Kind of action | Short, optional; Undo is the usual one | Material; Gmail "Undo send" | Experience |
| Duration with an action | **No convention.** Carbon keeps an actionable notification until dismissed; Material uses a longer timeout | Carbon, Material | Doc; Experience |
| Outcome reachable elsewhere | Yes | Carbon ("users should be able to find the information elsewhere") | Doc |
| The action as a real button, keyboard reachable | Yes | Carbon | Doc |

**No captured Undo toast exists** (the supplied TopLogger image shows the action, not the toast). That limits the verdict to experimental.

## §4 Verdict

**Experimental build. Dong's decisions, 13 Dec 2026:** allow one action, and do not limit it to named verbs.

| Asked for | Built | Why it changed |
|---|---|---|
| Action limited to Undo or View | Any action that passes three tests: optional, safe, not a decision | Dong: a list of verbs limits options too much. The tests protect the old rule's reason directly |
| A CSS variant | `.st-toast__action` on the existing ghost button | The button exists; only its place in the toast is new |
| Timing built in | Timing written as a contract (about 10 s, paused on hover and focus) | Strata ships no JavaScript |

**Promotion:** a second enterprise consumer, or a captured precedent for the timing.
**Where another discipline disagrees:** Carbon keeps an actionable notification until dismissed. Accepted because test 1 means a missed toast loses nothing.
