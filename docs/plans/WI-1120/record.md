# WI-1120 build record

- **Work item:** WI-1120, the landing step refuses a working tree that
  differs from the staged tree it records, line endings included.
- **Branch / base:** `maint/wi-1120`, cut from `refactor_again` at
  `3fd239e26`; the plan committed at `e08dbe144`
  ([plan.md](plan.md), with the coordinator's answers D1 to D6).
- **Builder:** Claude Opus 5.5 (a builder sub-agent of the queue drill).
- **Box:** Windows 11, Git 2.49.0.windows.1, the system git configuration
  carrying `core.autocrlf = true`, Python 3.11 (the worktree's `.venv`).

Every summary line below is quoted from a run on this box at the commit's
staged tree.

## Commit 1: the eight boolean-literal call sites (D4)

**What changed.** `project-trajectory/scripts/kitlib/landing.py`
`verify_record` builds its eight verdicts with the fields named
(`Verdict(ok=False, refusal=...)` seven times, `Verdict(ok=True,
record=data)` once). No behaviour changed. `RESYNC_PACK.md` gains the
branch's entry, anchored `[since 3fd239e26]` (rewritten in commit 2 to
cover the comparison).

**Checks.**

- The flag axis before (on `3fd239e26`), `flag_axis.py --root .`:
  `flag_axis: project-trajectory/scripts/kitlib/landing.py - 0 flag
  function(s); 8 boolean-literal call site(s): line 288 Verdict, line 290
  Verdict, line 298 Verdict, line 305 Verdict, line 311 Verdict, line 315
  Verdict, line 322 Verdict, line 329 Verdict` and `flag_axis: WARN -
  project-trajectory/scripts/kitlib/landing.py above its stamped reading:
  boolean-literal call sites 0 -> 8 (+8)`. After: no line names the module.
- The readability step as `[step:readability]` declares it
  (`check_readability.py --root .`, the index against HEAD, changes
  staged): `readability: OK - no worsening (index against HEAD)`.
- `run_menu.py iterate`: `iterate: ok 78.3s tests | 261 passed in 77.76s
  (0:01:17)`; `check_resync: OK, 1 shipped path(s) changed; entry anchored
  at 3fd239e265459f28be5e8817ba05689ddc342261`; `check_docs: OK - 3909
  doc(s), 3931 intra-repo link(s), 0 broken.`; trace and check_trajectory
  strict ok. Its focus held `tests/test_landing_checks.py` and
  `tests/test_integrate_station.py` (the two modules importing the landing
  module) and `tests/test_resync_pack.py`.
- Whole-tree tests (`test_import_layers`, `test_module_size_ratchet`,
  `test_complexity_ratchet`, `test_dogfood_sync`, `test_resync_pack`):
  `68 passed, 1 skipped in 5.74s` (the skip is
  `test_dogfood_sync.py:192: got empty parameter set`, as on the base).
- `trace.py --root . --strict`: `Traceability: SN=31 SR=142 LLR=395 TC=475
  orphans=0 integrity=0 ...`; `check_trajectory.py --root . --strict`:
  `check_trajectory: clean (1119 work item(s), 995 done (89%), 37
  cancelled, graph acyclic).`
