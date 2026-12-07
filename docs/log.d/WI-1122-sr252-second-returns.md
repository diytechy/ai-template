## 2026-12-07 — WI-1122: SR-252 and TC-727 answer the thirty-second sitting

Built on `maint/wi-1122` (cut at `14036d681`) from the spec alone
(`planmode = "none"`), answering the two return lines of the thirty-second
sitting's verdict (WI-1121). The spec's Deliverable holds the per-item
record and the acts owed; the build record,
[docs/plans/WI-1122/record.md](../plans/WI-1122/record.md), holds each
changed cell's before and after text, the audit of SR-252 against LLR-611
to LLR-619 both ways, and the breakage runs.

- **What changed.** SR-252's requirement states the widening rule as
  LLR-611 does: on a stack with a change selector, a selection that cannot
  be trusted (the shared test harness configuration, a test-fixture hook or
  fixture code outside a named helper, an unavailable comparison base) or an
  explicit wide request runs the smoke tier and then the canary set and says
  why, and an unmapped behaviour file is reported, neither widening nor
  failing; the criteria say the same, and add the exit-zero run reporting a
  skipped step to the no-record conditions; "no starter canary set", the
  `fan-out re-stamp:` token and "Where". From the audit, the criteria's
  dangling canary list and the landing setting's refusals are stated as
  LLR-613 and LLR-614 make them. TC-727 states and drives parseable fixture
  code outside a named helper (a new real-repository test), and its unmapped
  run neither widens nor fails. No kit script changed.
- **Rows.** First acceptances owed to one sitting: SR-252 and TC-727
  (returned), both `Drafted`. LLR-611 to LLR-619 and TC-728 to TC-735 stay
  as WI-1121 accepted them, waiting on SR-252; none was changed. No
  `Accepted` row was amended.
- **Tests and breakages.** One new test and one added assertion, each
  passing on the code first, each red under a one-line breakage of the
  iterate step, the file restored and `git status` unchanged.
- **Reported, not fixed.** LLR-611 and LLR-612 disagree on a wide request
  over a change of records alone on a stack with no selector (the code
  follows LLR-612 and still prints the widening reason); LLR-611 does not
  state what a change inside a named fixture helper runs, which TC-727
  states; the old "a change the selection cannot map" wording survives in
  live and shipped prose.
- **Deviations from spec:** none.
- **Byte deltas on budgeted files:** none.
- **Tests:** the commit set: `162 passed, 1 skipped in 99.05s (0:01:39)`;
  `run_menu.py iterate` on commit 1's tree: `74 passed in 35.55s`,
  `iterate: passed`; `trace.py --strict` and `check_trajectory.py --strict`
  exit 0; the docstring-stripped syntax trees under
  `project-trajectory/scripts`: `same 0 differs 0`.
<!-- fig: derived="the build record's section 8 (docs/plans/WI-1122/record.md) carries each figure's command and revision" -->
- Deferred open items: none — the two findings in accepted rows are the
  coordinator's to rule on the build's report, not operator decisions this
  session owes.
