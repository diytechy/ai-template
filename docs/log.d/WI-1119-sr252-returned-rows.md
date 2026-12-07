## 2026-12-07 — WI-1119: SR-252 and its returned rows answer the thirty-first sitting

Built on `maint/wi-1119` (cut at `8b308aecb`) from the spec alone
(`planmode = "none"`), answering every return line of the thirty-first
sitting's verdict (WI-1118). The spec's Deliverable holds the per-item
record and the acts owed; the build record,
[docs/plans/WI-1119/record.md](../plans/WI-1119/record.md), holds each
changed cell's before and after text, the clause-to-test tables and the
breakage runs.

- **What changed.** SR-252's refusal is bounded to the landing step and the
  merge slot wherever a landing suite is declared, with the merge slot's one
  exemption (an adjudication branch, whose refresh runs no checks); the
  commit hook's report is advisory; the canary-list refusal is qualified for
  a stack with no selector declaring a stack-native canary command;
  "capped" throughout; the scaffold clause added with `FIRST-RUN-ADOPTER`.
  LLR-611 states its breadth limit (twelve test files) and hub threshold
  (150 test functions), fixed values the shipped iterate step holds. LLR-613
  keeps the canary configuration and checks; the scaffold obligation moved
  to LLR-619 (new) and TC-735 (new). LLR-616's merge gate triggers where the
  lane declares a landing suite, with the in-slot refresh and the
  adjudication exemption, its reader in contract voice. TC-727 to TC-734
  drop the interfaces their rows constrain and gain the cases the sitting
  named. No behaviour changed.
- **Rows.** First acceptances owed to one sitting: SR-252, LLR-611,
  LLR-613, LLR-616, TC-727 to TC-734 (returned), LLR-619 and TC-735 (new),
  all `Drafted`. LLR-612, LLR-614, LLR-615, LLR-617 and LLR-618 stay as
  WI-1118 accepted them, waiting on SR-252; none was changed. No `Accepted`
  row was amended.
- **Tests and breakages.** Eight new or rewritten tests, each passing on the
  code first; twelve one-line breakages, each red, the file restored. The
  values twelve and 150 are now stated as literals in their tests.
- **RESYNC.** One comment-only entry anchored at `8b308aecb`: the
  scaffolder's two `Implements:` lines cite LLR-619.
- **Deviations from spec:** none.
- **Byte deltas on budgeted files:** none (`RESYNC_PACK.md` is unbudgeted).
- **Tests:** the commit set, 31 modules: `954 passed, 1 skipped in
  915.90s (0:15:15)`; `run_menu.py iterate` on the committed tree: `617
  passed in 168.91s (0:02:48)`, `iterate: passed`; `trace.py --strict` and
  `check_trajectory.py --strict` exit 0; the docstring-stripped syntax trees
  of the changed kit scripts: `same 1 differs 0`.
<!-- fig: derived="the build record's section 8 (docs/plans/WI-1119/record.md) carries each figure's command and revision" -->
- **Review round 1** (`8b308aecb..400bbefc6`): Neon low (`gemini-4-neon-low`
  via `agy`) APPROVE, no findings; Sol low (`gpt-6.1-sol` via `codex exec`)
  one MINOR, TC-732's cells claiming the wrong-typed records were driven
  through the verification mode, which only the shared reader's test does.
  Ruled by the coordinator: narrow the cells to the evidence, no test added.
  Fixed in "WI-1119: review round 1: TC-732 states the wrong-typed records'
  evidence as the shared reader's" (the shared reader for the corrupt, red
  and wrong-typed records; the verification mode for the absent, green,
  moved-tree and named-tree ones).
- Deferred open items: none — the spec's Context settled every choice this
  row carried, and the two findings (the slot's second reading needs a lane
  worktree; "fixed-size" in prose) are candidates for later rows, not
  decisions owed.
