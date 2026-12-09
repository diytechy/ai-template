# WI-1136: the build record

The dual-plan round pages on an unreadable design, test-case or component
registry and leaves no empty round directory. Built on `maint/wi-1136`, cut at
`94db2e10b`, from the spec alone (`planmode = "none"`: its Context settles the
fix), test-first, with the commit hooks on. No id was minted, no status moved,
no snapshot was taken, and there is no decisions record: every choice is the
spec's, or stated below.

## 1. The commits

| # | Commit | What changed |
|---|---|---|
| 1 | `5930b9cf3` | The three red-first test cases, the fix in the allocation and the round, the round's budget read moved to a helper (section 3), the round's cognitive-complexity row re-stamped down, LLR-076's detail and TC-076's method and expected amended (text only), TC-076's evidence regenerated from the tags, the RESYNC entry and the regenerated views. |
| 2 | the commit after it | This record, the spec's Deliverable, the spec moved to `docs/archive/work/complete/` and the log fragment. |

## 2. Red first

One parametrized test in `tests/test_dual_plan_routing.py`, the round's
in-process test module (TC-076's by its module tag; the test carries its own
`Implements: TC-076` tag too),
`test_an_unreadable_registry_at_the_allocation_pages_and_leaves_no_round`,
with three cases: `[design]`, `[test-case]` and `[component]`. Each builds a
repository whose requirement and interface registries read, beside a goal
brief, the plan rubric and a zeroed id watermark, and writes the registry
under test (`docs/requirements/low-level-requirements.toml`,
`docs/test/test-cases.toml`, `docs/requirements/components.toml`) as
malformed TOML. It records every planner brief composed (a wrapper over the
brief assembler) and every session launched (the round's session call
replaced), runs the round, and asserts: outcome `PAGE`; the reason starts
"the planning context is unusable: " and names the registry's path; no brief
composed and no session launched; nothing under `docs/plans/`; the watermark's
bytes unchanged.

A scratch run over the same fixture with every registry readable
(`D:/rt1136/scratch/sanity.py`) reaches the brief, so the "no brief" assertion
is not vacuous: `('PAGE', 'session failed at PLAN A')`,
`composed ['DUALPLAN-PLANNER'] launched 1`, `['DP-001-wi-9']`.

On the code at `94db2e10b` all three failed, the refusal escaping the round:

```
E           SystemExit: spine_carrier: D:\rt1136\pt\red\test_an_unreadable_registry_at0\docs\requirements\low-level-requirements.toml does not parse as TOML — refusing to report an unreadable registry as an empty one
E           SystemExit: spine_carrier: D:\rt1136\pt\red\test_an_unreadable_registry_at1\docs\test\test-cases.toml does not parse as TOML — refusing to report an unreadable registry as an empty one
E           SystemExit: spine_carrier: D:\rt1136\pt\red\test_an_unreadable_registry_at2\docs\requirements\components.toml does not parse as TOML — refusing to report an unreadable registry as an empty one
FAILED tests/test_dual_plan_routing.py::test_an_unreadable_registry_at_the_allocation_pages_and_leaves_no_round[design]
FAILED tests/test_dual_plan_routing.py::test_an_unreadable_registry_at_the_allocation_pages_and_leaves_no_round[test-case]
FAILED tests/test_dual_plan_routing.py::test_an_unreadable_registry_at_the_allocation_pages_and_leaves_no_round[component]
3 failed, 15 deselected in 2.04s
```

Each traceback runs from the round's allocation through the watermark raise
and its live sweep into the carrier's load. Each case left an empty round
directory behind (`find docs/plans -mindepth 1` in each case's tree):

```
test_an_unreadable_registry_at0: test_an_unreadable_registry_at0/docs/plans/DP-001-wi-9
test_an_unreadable_registry_at1: test_an_unreadable_registry_at1/docs/plans/DP-001-wi-9
test_an_unreadable_registry_at2: test_an_unreadable_registry_at2/docs/plans/DP-001-wi-9
```

After the fix, at `5930b9cf3`: `3 passed in 0.38s`.

## 3. The fix

As the spec settles it, two parts.

- **(a) The allocation** (`plan_artifacts.allocate_round_dir`): the watermark
  raise after the directory's creation is wrapped; when it fails, the
  directory just created is removed (`rmdir`, which removes only an empty
  directory) and the refusal re-raised. The raise writes the mark only after
  its live sweep, so a sweep that refuses leaves the mark where it was. The
  docstring states the behaviour.
- **(b) The round** (`plan_runner.run_dual_plan_round`): the allocation is
  wrapped in a catch of the carrier's refusal (`SystemExit`, the type the
  surface read's catch already takes), which returns `PAGE` with the same
  reason form, "the planning context is unusable: {refusal}"; the refusal's
  text names the registry's path.

**The complexity ratchets.** The new `except` arm took the round's C901 score
from its baseline of 30 to 31 (`tests/test_complexity_ratchet.py`: "complexity
grew ... plan_runner.py:run_dual_plan_round baseline 30 -> now 31"). The
ratchet asks for simplification before a bump, so the round's budget read
(its own `try`/`except ValueError`, unchanged in behaviour) moved to a helper,
`_round_budget`, and the score is 30 again. The cognitive-complexity census
then fell 90 -> 89 for the round, and the commit hook asked for the downward
re-stamp (`check_complexity: FAIL - ... run_dual_plan_round cognitive 90 -> 89.
RE-STAMP DOWNWARD`); that one row of `docs/complexity-baseline` was re-stamped
by hand with its reason (the tool's `--restamp` also rewrote 24 unrelated rows'
informational line counts, so it was not used).

**The allocation's deliberate refusal on an absent or malformed watermark is
kept, and the round does not page it.** The watermark reader raises a
`ValueError` for an absent or malformed `docs/id-watermark`, before the
directory is created; the round's new catch takes the carrier's refusal
(`SystemExit`), as the spec settles, so that refusal still escapes the round
exactly as before, and no directory is created on that path either way.
Paging it too would widen the catch past the spec's settled fix, and the
spec's S3 bound puts a hand-edited watermark outside the coverage. The build
brief expected the round now to page it; it does not, and whether it should
is left to the coordinator.

## 4. The breakage proofs

Each a byte-exact one-line replace in the committed tree (`5930b9cf3`), one
case run, the file restored, `git status --porcelain` empty after each
(`D:/rt1136/breakage.py`).

**Breakage A, the allocation's removal:** `project-trajectory/scripts/plan_artifacts.py`,
`        round_dir.rmdir()` replaced by `        pass`. Each case goes red on
the round directory left behind:

```
[design]    E   AssertionError: assert [WindowsPath(...DP-001-wi-9')] == []
            FAILED tests/test_dual_plan_routing.py::test_an_unreadable_registry_at_the_allocation_pages_and_leaves_no_round[design]
            1 failed in 0.30s
[test-case] E   AssertionError: assert [WindowsPath(...DP-001-wi-9')] == []
            FAILED tests/test_dual_plan_routing.py::test_an_unreadable_registry_at_the_allocation_pages_and_leaves_no_round[test-case]
            1 failed in 0.33s
[component] E   AssertionError: assert [WindowsPath(...DP-001-wi-9')] == []
            FAILED tests/test_dual_plan_routing.py::test_an_unreadable_registry_at_the_allocation_pages_and_leaves_no_round[component]
            1 failed in 0.33s
git status --porcelain after each restore: ''
```

**Breakage B, the round's catch:** `project-trajectory/scripts/plan_runner.py`,
`    except SystemExit as exc:` replaced by `    except KeyError as exc:`. Each
case goes red on the refusal escaping the round:

```
[design]    E   SystemExit: spine_carrier: D:\rt1136\pt\break\test_an_unreadable_registry_at0\docs\requirements\low-level-requirements.toml does not parse as TOML — refusing to report an unreadable registry as an empty one
            FAILED tests/test_dual_plan_routing.py::test_an_unreadable_registry_at_the_allocation_pages_and_leaves_no_round[design]
            1 failed in 0.33s
[test-case] E   SystemExit: spine_carrier: D:\rt1136\pt\break\test_an_unreadable_registry_at0\docs\test\test-cases.toml does not parse as TOML — refusing to report an unreadable registry as an empty one
            FAILED tests/test_dual_plan_routing.py::test_an_unreadable_registry_at_the_allocation_pages_and_leaves_no_round[test-case]
            1 failed in 0.31s
[component] E   SystemExit: spine_carrier: D:\rt1136\pt\break\test_an_unreadable_registry_at0\docs\requirements\components.toml does not parse as TOML — refusing to report an unreadable registry as an empty one
            FAILED tests/test_dual_plan_routing.py::test_an_unreadable_registry_at_the_allocation_pages_and_leaves_no_round[component]
            1 failed in 0.33s
git status --porcelain after each restore: ''
```

## 5. The rows (text only; both stay `Accepted`)

Both read whole before the edit (LLR-076 in
`docs/requirements/low-level-requirements.toml`, TC-076 in
`docs/test/test-cases.toml`); every clause kept, one sentence or clause
added to each cell named, no other cell touched, both rows still `Accepted`.

#### LLR-076 (SR-155), `detail`

- before: Runs planners, cross-critiques, bounded revisions and position-swapped arbiters as fresh sessions; selects only true-plan agreement. The complete round runs unattended with fresh session identities; position bias, a missing rubric or no available route pages honestly rather than selecting.
- after: Runs planners, cross-critiques, bounded revisions and position-swapped arbiters as fresh sessions; selects only true-plan agreement. The complete round runs unattended with fresh session identities; position bias, a missing rubric or no available route pages honestly rather than selecting. An unreadable design, test-case or component registry pages with a reason naming that registry before any planner brief is composed, leaving no round directory and the identifier watermark unchanged.

#### TC-076 (verifies SR-155, LLR-076)

- **method**
  - before: Run the full fresh-session dual-plan round including fallback and position-swapped arbitration.
  - after: Run the full fresh-session dual-plan round including fallback and position-swapped arbitration, and run the round once with each of the design, test-case and component registries unreadable while the requirement and interface registries read.
- **expected**
  - before: True-plan agreement selects and files; runtime nonresponse falls back once; position bias, missing rubric, or no route pages.
  - after: True-plan agreement selects and files; runtime nonresponse falls back once; position bias, missing rubric, or no route pages; each unreadable design, test-case or component registry pages with a reason naming that registry, composing no planner brief and leaving no round directory and the identifier watermark unchanged.
- **evidence**, regenerated (`trace.py --root . --regen-evidence`: `trace:
  evidence regenerated for TC-076`): gained
  `tests/test_dual_plan_routing.py::test_an_unreadable_registry_at_the_allocation_pages_and_leaves_no_round`,
  lost none (the module part `tests/test_dual_plan_routing.py` stays, from
  its module tag).

**Against the three row rules.**

1. No code names: neither row's prose cells name a file, module, function,
   symbol, flag or test, before or after; the evidence cell is the generated
   column of test node ids, as every case's is.
2. One obligation, every clause tested: LLR-076 stays the round's one runner
   obligation, its new sentence one more honest page beside the three it
   lists. Each clause of the sentence is asserted by each of the three cases:
   it pages (`PAGE`), the reason names the registry (its path, after the
   planning-context prefix), before any planner brief is composed (none
   assembled, no session launched), no round directory (nothing under
   `docs/plans/`) and the watermark unchanged (its bytes equal). TC-076's
   added method and expected are those three cases and those assertions.
3. Parent and child: SR-155 asks that a round surface through the declared
   acceptance level and that "PAGE preserves the round's evidence". The new
   page is a refusal on the way in, like the missing rubric's: it comes
   before any planner brief, so the round has no evidence yet, and the
   directory removed is the empty one the allocation had just created; the
   page reaches the declared acceptance level through the same caller every
   page does. LLR-076 neither exceeds nor contradicts SR-155; TC-076's
   expected states LLR-076's new clause and nothing more. The design row says
   no "shall", and its sentence states a standing obligation, not the change.

Both are amendments of `Accepted` rows (text only), owed to an amendment
sitting; the regenerated re-acceptance brief (`docs/ratify/CURRENT.md`) lists
both, TC-076 marked "accepted — re-acceptance owed".

## 6. RESYNC

`scripts/check_resync.py --root .` refused the change at first
(`check_resync: REFUSED project-trajectory/scripts/plan_runner.py: no
RESYNC_PACK.md entry added for this change`, and the same for
`plan_artifacts.py`). The entry added, "The dual-plan round pages on an
unreadable design, test-case or component registry and leaves no empty round
directory [since 94db2e10b]", names the two kit-owned scripts to overwrite and
no forced migration: `check_resync: OK, 2 shipped path(s) changed; entry
anchored at 94db2e10b0874a3b2efcc21f6afb818a16a70870`.

## 7. The tests run

Every run with `-p no:cacheprovider`, `--basetemp` under `D:/rt1136/pt/`, at
most `-n 6`; `PYTEST_DEBUG_TEMPROOT` was unset.

Before commit 1:

- `run_menu.py iterate` (its last run, on the staged tree): `check_resync: OK`,
  `trace.py --strict` ok, `check_docs: OK - 3964 doc(s), 3950 intra-repo
  link(s), 0 broken.`, tests `493 passed in 254.55s (0:04:14)`;
  `check_trajectory.py --strict` failed with one error, `R-E WI-1136: open WI
  has no SpecRef`: the queued spec's own empty `specref`, which commit 1 did
  not touch and the close-out's move clears. It reported
  `UNMAPPED docs/test/test-cases.toml (named by 47 test files: too broad to
  focus)`.
- The 62 modules: every module importing `plan_runner` or `plan_artifacts`
  (`test_accounts`, `test_component_context`, `test_dogfood_widening`,
  `test_dual_plan_routing`, `test_hats`, `test_id_watermark`,
  `test_plan_artifacts`, `test_rule_sync`, `test_trunk_step`), TC-076's
  modules (`test_dual_plan_round`, `test_dual_plan_routing`), the 47 modules
  naming the unmapped test-case registry, and the whole-tree modules
  (`test_import_layers`, `test_module_size_ratchet`,
  `test_complexity_ratchet`, `test_dogfood_sync`, `test_resync_pack`):
  `1 failed, 2626 passed, 1 skipped, 7 warnings in 6054.82s (1:40:54)`, the
  one failure the C901 ratchet (section 3).
- After the budget helper, the modules importing `plan_runner`, TC-076's
  modules and the whole-tree modules: `314 passed, 1 skipped in 36.77s`. The
  other modules of the 62 import neither the round nor the helper, and the
  registries they read did not change after their run.
- `trace.py --root . --strict`: exit 0, `Traceability: SN=31 SR=144 LLR=409
  TC=489 orphans=0 integrity=0 ...`.
- The commit hook's checks: `RESULT: PASS` (after the cognitive re-stamp).

Before commit 2 (the close-out, records only; after `trunk_step.py --root .
--regen`, which regenerated `PROJECT_STATE.html`, `docs/stage` and
`docs/status.md`):

- `run_menu.py iterate`: `iterate: no test - the change is records or
  lint-held state`; `check_resync: OK`, `check_docs: OK - 3966 doc(s), 3952
  intra-repo link(s), 0 broken.`, `trace.py --strict` ok, `check_trajectory:
  clean (1133 work item(s), 1012 done (89%), 37 cancelled, graph acyclic).`;
  `iterate: passed in 22.2s wall.`
- `trace.py --root . --strict`: exit 0, `Traceability: SN=31 SR=144 LLR=409
  TC=489 orphans=0 integrity=0 ...`; `check_trajectory.py --root . --strict`:
  exit 0, `check_trajectory: clean (1133 work item(s), 1012 done (89%), 37
  cancelled, graph acyclic).`
- The modules importing `plan_runner` or `plan_artifacts`, TC-076's modules
  and the whole-tree modules: `468 passed, 1 skipped in 45.25s`.
