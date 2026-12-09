## 2026-12-08 — WI-1136: the dual-plan round pages on an unreadable design, test-case or component registry and leaves no empty round directory

Deferred open items: none.

Built on `maint/wi-1136` (cut at `94db2e10b`) from the spec alone
(`planmode = "none"`), test-first, then widened in review round 1 by the
coordinator's ruling. The spec's Deliverable holds the per-item record and
the rows owed; the build record,
[docs/plans/WI-1136/record.md](../plans/WI-1136/record.md), holds the
red-first failures, the breakage runs, the rows' before and after text, the
registries the round reads (listed from the code) and the tests run.

- **What changed.** The design, test-case, component, needs, open-items,
  frame and assumptions registries are first read whole when the dual-plan
  round allocates its round directory and raises the id watermark. The
  allocation now removes the directory it just created when that raise
  fails, then re-raises, so the mark does not move; the round catches the
  carrier's refusal there as it does at its surface read (where the
  requirement and interface registries already paged) and pages "the
  planning context is unusable: " with the refusal naming the registry,
  before any planner brief. Before, the refusal escaped the round and left an
  empty round directory. The watermark reader's own refusal (an absent or
  malformed mark) is kept and stays out of scope, as ruled. The round's
  budget read moved to a helper so its C901 score stays at its baseline; its
  cognitive row re-stamped down, 90 to 89.
- **Review round 1** (OpenAI Sol low, Gemini Hydrogen high). Hydrogen
  APPROVE; Sol one MINOR: the catch also pages a malformed open-items, frame
  or assumptions registry, beyond the three S3 named; narrow it. The
  coordinator ruled the wider page right (a refusal escaping the round is the
  defect) and widened the scope instead: S1 and S3 amended on the branch.
  The round test now runs over the nine registries the round reads through
  the carrier, each unreadable in turn (`9 passed in 0.53s`; over the scripts
  at `94db2e10b`, `7 failed, 2 passed`). Breakages, each restored clean: the
  allocation's catch narrowed `7 failed, 2 passed in 0.66s`; the surface
  read's catch narrowed `2 failed, 7 passed in 0.70s`; the allocation's
  removal `7 failed, 2 passed in 0.66s`; every case red under at least one.
- **Rows.** LLR-076's detail states the page for the nine registries, named
  by what they are, and TC-076's method and expected its nine cases (text
  only; both stay `Accepted`); TC-076's evidence regenerated from the tags.
  Owed to an amendment sitting: LLR-076 and TC-076.
- **RESYNC.** One entry: the two scripts to overwrite, no forced migration.
- **Deviations from spec:** the budget read's move to a helper (behaviour
  unchanged), to hold the C901 ratchet; S1 and S3 widened by the
  coordinator's ruling on round 1.
- **Byte deltas on budgeted files:** none.
- **Tests:** the first build's cases `3 passed in 0.38s`; `run_menu.py
  iterate` `493 passed in 254.55s (0:04:14)` before the first commit; the 62
  modules importing the round's scripts, holding TC-076's tests, naming the
  unmapped test-case registry and the whole-tree modules `1 failed, 2626
  passed, 1 skipped, 7 warnings in 6054.82s (1:40:54)` (the C901 ratchet,
  answered by the helper), then the round's importers, TC-076's modules and
  the whole-tree modules `314 passed, 1 skipped in 36.77s`; before the
  close-out commit, `iterate: passed in 22.2s wall.` and `468 passed, 1
  skipped in 45.25s`; before round 1's commit, `474 passed, 1 skipped in
  66.87s (0:01:06)`, `run_menu.py iterate` `469 passed in 75.10s (0:01:15)`
  and the nine registry-naming modules judging evidence, tags, cells and the
  derived stage `405 passed, 7 warnings in 113.82s (0:01:53)`; before round
  1's record commit, `iterate: passed in 25.0s wall.`, `trace.py --strict`
  and `check_trajectory.py --strict` exit 0, and `474 passed, 1 skipped in
  70.59s (0:01:10)`.

Review round 2, narrow, over `297796d85..a273c9c9f`: Sol APPROVE, Gemini Hydrogen high APPROVE.
