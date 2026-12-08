## 2026-12-08 — WI-1130: SR-253 and its returned rows answer the thirty-sixth sitting

Built on `maint/wi-1130` (cut at `3ffdf3f22`) from the spec alone
(`planmode = "none"`), answering every return line of the thirty-sixth
sitting's verdict (WI-1129). The spec's Deliverable holds the per-item
record and the acts owed; the build record,
[docs/plans/WI-1130/record.md](../plans/WI-1130/record.md), holds each
changed cell's before and after text, the clause-to-test tables, the
breakage runs and the dry run.

- **What changed.** One protected set throughout, "the requirement,
  architecture, open-items and test-case registries, and the authored runtime
  flows", in SR-253, LLR-633, LLR-634 and the shipped audit-critique skill
  (its two agent copies byte for byte); SR-253's criteria refuse with no
  launch when the pool holds no eligible route, as its requirement says, and
  it records `SECURITY`; LLR-628's leave-out condition gains "no module in no
  component"; LLR-631 states its excerpt bound, 20,000 characters; LLR-633
  records `INTEGRITY-RECOVERABILITY`. TC-749, TC-751, TC-753 and TC-754
  state and drive the cases the sitting named. No kit script changed.
- **Rows.** First acceptances owed to one sitting: SR-253, LLR-628,
  LLR-631, LLR-633, LLR-634, TC-749, TC-751, TC-753 and TC-754 (returned),
  all `Drafted`. LLR-627, LLR-629, LLR-630, LLR-632, TC-747, TC-748, TC-750
  and TC-752 stay as WI-1129 accepted them, waiting on SR-253; none was
  changed. No `Accepted` row was amended.
- **Tests and breakages.** One new test per new case, and three existing
  tests asserting more, each passing on the code first; eleven one-line
  breakages, each red, the file restored.
- **RESYNC.** One text-only entry anchored at `3ffdf3f22`: the skill's spine
  rule names the whole protected set.
- **Deviations from spec:** none.
- **Byte deltas on budgeted files:** none (the audit-critique skill, 4,394 to
  4,715 bytes, and `RESYNC_PACK.md` are unbudgeted).
- **Tests:** the new and strengthened tests on the code first, `6 passed, 24 deselected
  in 11.42s`; the commit set, 12 modules, `201 passed, 1 skipped in 37.33s`;
  `run_menu.py iterate` `255 passed in 73.73s (0:01:13)`, `iterate: passed`
  (and `255 passed in 103.99s (0:01:43)` after the hook's one `ruff format`
  refusal, formatting only); every module naming a changed registry, the
  skill or its index, 88 modules, `3436 passed, 2 skipped, 7 warnings in
  4031.20s (1:07:11)`; `trace.py --strict` and `check_trajectory.py
  --strict` exit 0; the docstring-stripped syntax trees of the kit scripts:
  `same 0 differs 0` (none changed); the dry run with every chain row flipped
  and the act's copy written: exit 0, no finding.
<!-- fig: derived="the build record's section 9 (docs/plans/WI-1130/record.md) carries each figure's command and revision" -->
- **Review:** round 1, Sol (whole diff) one MINOR (LLR-633's tier refusal
  applies only when the run names no entry), Gemini Hydrogen high (prose)
  one NIT (the record's section references); both fixed `0e036d0ad`. Round
  2, narrow: both APPROVE.
- Deferred open items: none — the spec's Context settled both open values,
  and the two findings (an unresolved import alone keeps the suggestion
  section; three code texts still name the old set) are candidates for later
  rows, not decisions owed.
