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
| 2 | `297796d85` | This record, the spec's Deliverable, the spec moved to `docs/archive/work/complete/` and the log fragment. |
| 3 | `606d3206e` | Review round 1 (section 8): the round test over every registry the round reads through the carrier, LLR-076's clause and TC-076's method and expected naming them, TC-076's evidence regenerated, S1 and S3 amended by the coordinator's ruling, the RESYNC entry and the catch's comment widened, the regenerated views. |
| 4 | the commit after it | Round 1 recorded: this record's section 8, the Deliverable and the log fragment. |

Sections 2 to 7 record the build as first closed; section 8 records review
round 1, which widened the page and the rows to every registry the round
reads, and its text supersedes section 5's "after" text.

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

## 8. Review round 1

Over `94db2e10b..297796d85`. Reviewers: OpenAI Sol (low) and Gemini Hydrogen
(high). Hydrogen: APPROVE. Sol: one finding.

> [MINOR] project-trajectory/scripts/plan_runner.py:425 -> the unconditional
> SystemExit catch also converts malformed open-items, external and
> assumptions registry refusals into PAGE (the watermark's off-spine id read
> during allocation reads them); this changes behaviour beyond the three
> registries S3 permitted -> restrict paging to the designated registries,
> preserve other refusals' prior behaviour, add regression coverage.

**The coordinator's ruling.** The wider page is the right behaviour: a
refusal escaping the round is the defect, and narrowing the catch to three
registries by reading the refusal's message would keep that defect for the
others. So the scope widens and the catch stays. The spec's S1 now reads "the
round pages cleanly when any registry it reads cannot be read", and S3's
coverage "the carrier's refusal on any registry the round reads before its
brief", the PROCESS.md §6 bound and the hand-edited watermark kept outside;
the watermark reader's own refusal (an absent or malformed mark) stays out of
scope, as ruled. Both amendments are marked in the spec.

### 8.1 Every registry the round reads before its brief, from the code

| Where | Registries read | On a registry that cannot be read |
|---|---|---|
| The surface read (`plan_briefs.build_surface`) | the requirement registry, the interface registry | the carrier refuses; the round pages "the planning context is unusable: ..." (already so at `94db2e10b`) |
| The surface read's hats (`_hat_slots`, only when the planner template declares the hats slot) | the perspective roster; with a roster, the needs and requirement registries for the row's parent needs | the roster's reader refuses and the round pages the same way; LLR-168 states that page |
| The component-context gatherer (`_context_slots`) | the rows, the component headers and the contract bodies | caught; the block is one line naming what could not be read; no page (LLR-639) |
| The routing (`_dp_routes`) | the routing roster (`docs/agents.toml`, `docs/agents-enabled`) | with routing opted in, pages "routing: ..." (LLR-336); with routing off a malformed roster is ignored and the round runs (a scratch run: `session failed at PLAN A`, a round directory made) |
| The allocation's watermark read (`trace.read_watermark`) | `docs/id-watermark` | its own `ValueError`, out of scope as ruled; escapes the round, as before |
| The allocation's watermark raise (`trace.bump_watermark`, the live id sweep `trace.live_ids`) | the requirement, design and test-case registries (`_spine_ids`); the open-items, interface, component, frame (`external.toml`: its external-party, boundary and relation tiers), needs (its stakeholder tier) and assumptions registries (`_offspine_ids`); the needs registry (`_sn_ids`); every CSV under `docs/requirements/` and `docs/test/` (`_csv_ids`); the work-item spec filenames and the round directories' names | the carrier refuses for each registry it reads; the round now pages "the planning context is unusable: ..." with no round directory and the mark unmoved. The CSV sweep reads with replacement and never refuses; the filenames and directory names are not read for content |

So the registries whose unreadability now pages through the carrier are nine:
the requirement and interface registries at the surface read, and the design,
test-case, component, needs, open-items, frame and assumptions registries,
first read whole at the allocation's watermark raise.

### 8.2 The test

The round test is renamed
`test_an_unreadable_registry_the_round_reads_pages_and_leaves_no_round` and
parametrized over the nine, each unreadable in turn while the others read:
`[requirement]`, `[interface]`, `[design]`, `[test-case]`, `[component]`,
`[needs]`, `[open-items]`, `[frame]`, `[assumptions]`. Each asserts the same
things as before: `PAGE`, the reason "the planning context is unusable: "
naming the registry's path, no planner brief composed and no session
launched, nothing under `docs/plans/`, the watermark's bytes unchanged. At
`606d3206e`: `9 passed in 0.53s`. Run over the two scripts as they stood at
`94db2e10b` (copied in, run, copied back): `7 failed, 2 passed in 0.47s`, the
requirement and interface cases passing (they paged at the surface read
already) and the seven allocation cases failing on the escaping refusal.

The perspective roster is not a case: its page is LLR-168's, and TC-076
verifies LLR-076. The routing roster is not a case: it does not page with
routing off, and its page with routing opted in is LLR-336's, with its own
reason.

### 8.3 The breakage proofs

Each a byte-exact one-line replace in the committed tree (`606d3206e`), the
one parametrized test run, the file restored, `git status --porcelain` empty
after each (`D:/rt1136/breakage2.py`). Every case is red under at least one.

**B, the allocation's catch narrowed** (`plan_runner.py`,
`    except SystemExit as exc:` to `    except KeyError as exc:`):

```
PASSED ...[requirement]
PASSED ...[interface]
FAILED ...[design]
FAILED ...[test-case]
FAILED ...[component]
FAILED ...[needs]
FAILED ...[open-items]
FAILED ...[frame]
FAILED ...[assumptions]
7 failed, 2 passed in 0.66s
E   SystemExit: spine_carrier: D:\rt1136\pt\break2\test_an_unreadable_registry_th0\docs\requirements\low-level-requirements.toml does not parse as TOML — refusing to report an unreadable registry as an empty one
git status --porcelain after restore: ''
```

**S, the surface read's catch narrowed** (`plan_runner.py`,
`    except (plan_briefs.HatsError, SystemExit) as exc:` to
`    except plan_briefs.HatsError as exc:`):

```
PASSED ...[design], [test-case], [component], [needs], [open-items], [frame], [assumptions]
FAILED ...[requirement]
FAILED ...[interface]
2 failed, 7 passed in 0.70s
E   SystemExit: spine_carrier: D:\rt1136\pt\break2\test_an_unreadable_registry_th0\docs\requirements\system-requirements.toml does not parse as TOML — refusing to report an unreadable registry as an empty one
E   SystemExit: spine_carrier: D:\rt1136\pt\break2\test_an_unreadable_registry_th1\docs\requirements\interfaces.toml does not parse as TOML — refusing to report an unreadable registry as an empty one
git status --porcelain after restore: ''
```

**A, the allocation's removal** (`plan_artifacts.py`, `        round_dir.rmdir()`
to `        pass`):

```
PASSED ...[requirement]
PASSED ...[interface]
FAILED ...[design], [test-case], [component], [needs], [open-items], [frame], [assumptions]
7 failed, 2 passed in 0.66s
E   AssertionError: assert [WindowsPath(...DP-001-wi-9')] == []
git status --porcelain after restore: ''
```

### 8.4 The rows (text only; both stay `Accepted`)

No class phrase is exact for "a registry the round reads": the routing
roster is read and, with routing off, ignored; the perspective roster is read
only when the planner template declares its slot, and its page is LLR-168's;
the CSV sweep never refuses. So the rows name the nine registries by what
they are. The accepted ("before") text is in section 5.

#### LLR-076, `detail`

- round 1's text (superseded): ... An unreadable design, test-case or component registry pages with a reason naming that registry before any planner brief is composed, leaving no round directory and the identifier watermark unchanged.
- after: Runs planners, cross-critiques, bounded revisions and position-swapped arbiters as fresh sessions; selects only true-plan agreement. The complete round runs unattended with fresh session identities; position bias, a missing rubric or no available route pages honestly rather than selecting. When the requirement, design, test-case, interface, component, needs, open-items, frame or assumptions registry cannot be read, the round pages with a reason naming that registry before any planner brief is composed, leaving no round directory and the identifier watermark unchanged.

#### TC-076

- **method**, after: Run the full fresh-session dual-plan round including fallback and position-swapped arbitration, and run the round once with each of the requirement, design, test-case, interface, component, needs, open-items, frame and assumptions registries unreadable in turn while the others read.
- **expected**, after: True-plan agreement selects and files; runtime nonresponse falls back once; position bias, missing rubric, or no route pages; with each of those registries unreadable in turn, the round pages with a reason naming it, composing no planner brief and leaving no round directory and the identifier watermark unchanged.
- **evidence**, regenerated (`trace: evidence regenerated for TC-076`): the
  round-1 test's node replaced by
  `tests/test_dual_plan_routing.py::test_an_unreadable_registry_the_round_reads_pages_and_leaves_no_round`.

The three row rules hold as in section 5: no code name in either row's prose
(each registry named by what it is); each clause of the sentence asserted by
each of the nine cases; the page comes before any evidence exists, so
neither row exceeds or contradicts SR-155, and TC-076's expected states
LLR-076's clause and nothing more.

### 8.5 The rest of the round

The RESYNC entry is retitled and widened ("The dual-plan round pages on an
unreadable registry it reads and leaves no empty round directory [since
94db2e10b]"; `check_resync: OK, 2 shipped path(s) changed; entry anchored at
94db2e10b0874a3b2efcc21f6afb818a16a70870`), and the round's catch names the
seven registries in its comment. No behaviour changed in round 1.

### 8.6 The tests run

Before commit 3 (after `trunk_step.py --root . --regen`):

- The modules importing `plan_runner` or `plan_artifacts`, TC-076's modules
  and the whole-tree modules: `474 passed, 1 skipped in 66.87s (0:01:06)`.
- `run_menu.py iterate`: `check_resync: OK`, `check_docs: OK - 3966 doc(s),
  3952 intra-repo link(s), 0 broken.`, `trace.py --strict` ok,
  `check_trajectory: clean (1133 work item(s), 1012 done (89%), 37 cancelled,
  graph acyclic).`, tests `469 passed in 75.10s (0:01:15)`; `iterate: passed
  in 76.0s wall.` It reported `UNMAPPED docs/test/test-cases.toml (named by
  47 test files: too broad to focus)`: those 47 ran whole at commit 1
  (section 7); this round changed only TC-076's text and evidence cell, and
  the nine of them that judge test-case evidence, tags, cells and the
  derived stage (`test_evidence_join`, `test_test_evidence`, `test_gen_cases`,
  `test_llr_trace_cells`, `test_cell_classes`, `test_spine_rules`,
  `test_trajectory_arch`, `test_traj_views`, `test_derive_stage`) ran again:
  `405 passed, 7 warnings in 113.82s (0:01:53)`.
- The commit hook's checks: `RESULT: PASS`.

Before commit 4 (records only):

- `run_menu.py iterate`: `iterate: no test - the change is records or
  lint-held state`; `check_resync: OK`, `check_docs: OK - 3966 doc(s), 3952
  intra-repo link(s), 0 broken.`, `trace.py --strict` ok, `check_trajectory:
  clean (1133 work item(s), 1012 done (89%), 37 cancelled, graph acyclic).`;
  `iterate: passed in 25.0s wall.`
- `trace.py --root . --strict`: exit 0, `Traceability: SN=31 SR=144 LLR=409
  TC=489 orphans=0 integrity=0 ...`; `check_trajectory.py --root . --strict`:
  exit 0, `check_trajectory: clean (1133 work item(s), 1012 done (89%), 37
  cancelled, graph acyclic).`
- The modules importing `plan_runner` or `plan_artifacts`, TC-076's modules
  and the whole-tree modules: `474 passed, 1 skipped in 70.59s (0:01:10)`.

## Review round 2

Review round 2, narrow, over `297796d85..a273c9c9f`: Sol APPROVE, Gemini Hydrogen high APPROVE.
