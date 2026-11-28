## 2026-11-28 — WI-1078: each assumption-gate step names the registries it reads that the tree lacks

Built on `maint/wi-1078` (cut from `refactor_again` at `8c534943e`) under the
plan [`docs/plans/WI-1078/plan.md`](../plans/WI-1078/plan.md). The coordinator
approved it on 2026-11-28 before any build, with rulings on D1 (the
step-to-registries map sits directly beside the step's reads) and D5
(narrowed: IF-230's `data` keeps its command form and its `notes` the policy
key, each amended only to add the new line). The spec's Deliverable holds
the per-item record, the red-first lines and the acts owed.

- **What changed.** A step run on a tree lacking a registry it reads prints
  one unlabelled line before its summary line, `<step>: absent, read as
  empty: <path>, ...`, in one fixed order. Presence is judged through the
  carrier's own resolution, and the observation records by their directory.
  The line is no finding: findings, labels, the count and the exit code are
  unchanged. A tree holding every registry a step reads prints as before;
  this repository's output is byte-identical. The census pins each step's
  phrase, and a new driven case shows the enabled gate's failure kept on a
  tree with no assumptions registry.
- **Rows.** IF-230 (`Drafted`) amended in `data` and `notes`; TC-639 (new,
  `Drafted`, verifying LLR-242, which constrains IF-230). Each is owed a
  first acceptance.
- **Review round 1:** Hydrogen APPROVE; Sol one MINOR (TC-639 repeated
  IF-230 in `verifies`), adopted: IF-230 dropped. Round 2 (narrow): Sol
  APPROVE.
  No `Accepted` row is amended.
- **Deviations from the spec:** the spec's table listed the frame among
  `assumption-evidence`'s reads; the code does not read it (its framed
  override discards the crossings), so the step does not name it.
  `check_assumption_gate.py` 184 -> 267 lines; `main` cognitive 8 -> 9.
- **Byte deltas on budgeted files:** none (no budgeted file touched).
- **Tests:** red first `4 failed, 6 passed in 3.26s`; after, the new tests
  and the gate's census cases `10 passed in 4.75s`; the module set `335
  passed, 2 skipped in 240.70s (0:04:00)`; `trace.py --strict` and
  `check_trajectory.py --strict` exit 0; `run_menu.py smoke` exit 0, the
  smoke tier `4023 passed, 3 skipped, 17 warnings in 135.09s (0:02:15)`
  (4,026 collected of 4,060; CPU 638.0 s over 540, reported only).
  The unfiltered suite is the coordinator's, before the merge.

<!-- fig: cmd="python -m pytest -q -p no:cacheprovider --basetemp D:/rt1078/pt/red|green <the new module, the census table module and the gate's three driven census cases>; python -m pytest -q -n 4 -p no:cacheprovider --basetemp D:/rt1078/pt/modules <the eleven modules>; python project-trajectory/scripts/run_menu.py smoke" rev="884b66a72 plus the uncommitted tests (red), 43b950c22's tree (after, modules) and the close-out tree (smoke), 2026-11-28" -->
- Deferred open items: none — the operator owes no decision from this row;
  the amended and new rows go to the next sitting as owed acts.
