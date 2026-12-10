# WI-1145 build record: TC-071's Expected states each brief's content as one closed set

- **Branch:** `maint/wi-1145`, cut at `da44ae645`; `planmode = "none"` (no
  plan: the spec's Context settles each point).
- **Specref:** the forty-third sitting's verdict,
  `docs/reviews/wi-1144-adjudicate-43rd-sitting/001-ADJUDICATE-988f181.md`
  (TC-071's MEANING line and its Dispositions draft); the two earlier
  sittings that left TC-071 unblessed (the fortieth, WI-1138; the
  forty-second, WI-1142); the critique
  `docs/reviews/2026-12-10-scope-critiques/WI-1145.md` (Hydrogen high
  APPROVE; Sol's one S4 finding adopted in part by the coordinator, the
  spec's S4 naming the cheap-test case, `planmode` staying `none`: nothing
  left for the builder).
- **Builder:** one Opus builder sub-agent, 2026-12-10, in the worktree
  `D:/ai-template-wt-wi1145`, scratch under `D:/rt1145/`.
- **Ids:** none minted. No status moved and no snapshot was taken in the
  worktree. No code changed and no test changed (section 3). No decisions
  record: every choice is the spec's or the brief's, or stated in a row.

## 1. The commits

- `5b5503a0f`: TC-071's `expected`, the regenerated views (`PROJECT_STATE.html`,
  `docs/open-items.html`, `docs/ratify/CURRENT.md`, `docs/stage`).
- The commit after it: this record, the spec's Deliverable, its move to
  `docs/archive/work/complete/` and the log fragment.

## 2. TC-071's Expected (point 1)

The code and the tests were read before building (`plan_briefs.py`,
`plan_runner.py`'s `_hat_slots`, `_context_slots` and
`run_dual_plan_round`, `tests/test_plan_briefs.py`). Every fact the spec
states held: the three briefs are filled through the strict assembler from
their own templates; the planner's alone takes the perspective block and the
component context, each only when its template declares the slot; the
critic's brief takes the goal, the two surfaces, the rubric, the coverage
report and one plan; the arbiter's the work item's title, the goal, the
rubric, the coverage report and both plans; nothing else is passed. No code
or test changed since WI-1143's `ced6600f7` (`git log ced6600f7..da44ae645`
over the scripts, the prompts and the test module: nothing).

**Two sentences a correct implementation fails as written, both closed.**

1. *The component context (the sitting's finding).* "No brief carries
   anything outside its allowlist ... each holding only allowlisted cells"
   listed the two surfaces and the round's own texts; the round's planner
   briefs must also carry the perspective block and the component context,
   which that list does not hold. Closed as the spec says: each brief's
   content is one set, the allowlisted cells and the round's own texts, the
   planner's brief alone also the perspective block and the work item's
   component context; nothing else reaches a brief.
2. *The template's own text (found reading the whole Expected).* Every
   brief also holds its template's own words (the shipped template's
   instructions, or an operator's override's). "Each holding only
   allowlisted cells ... and the round's own texts", and the spec's
   "carries only", read literally, exclude them: a correct brief fails.
   Closed by binding the set to what fills the brief's slots, in LLR-071's
   own words ("Each brief strictly fills its template's slots" and "Builds
   ... only from"): the template sentence now comes first, unchanged, and
   the content sentence says each brief "fills its slots only from" the
   set. A brief is then its own template, filled from the set and nothing
   else.

No other sentence was found that a correct implementation fails: the
surfaces' cells are LLR-071's; the round's condition (shipped template,
roster declared, requirement reaching a component) is the Method's fixture
and the code's behaviour; "so no sentinel appears in any" follows from
the Method's sentinels, each in a source LLR-071 excludes.

**Each phrase, against the rows TC-071 verifies** (LLR-071's detail;
SR-155 adds nothing the Expected asserts):

| Expected | LLR-071 |
|---|---|
| "Each of the three briefs, the planner's, the critic's and the arbiter's" | "the planner, critic and arbiter briefs"; "the three briefs" |
| "strictly fills its own template: an operator's override template or, without one, the shipped template" | "Each brief strictly fills its template's slots, loading an operator's override template or, without one, the shipped template" |
| "an unknown or unfilled slot fails" | "an unknown or unfilled template slot is rejected" |
| "fills its slots only from the allowlisted cells ... and from the round's own texts" | "Builds ... only from the allowlisted cells of the system-requirement and interface registries and the round's own texts" |
| "the requirement surface giving each real row's id, title and requirement text and the interface surface its id, owner, requestors, consumers, channel and data, example rows dropped" (unchanged) | "The system-requirement surface gives each real row's id, title and requirement text, and the interface surface gives each real row's id, owner, requestors, consumers, channel and data and no other cell; example rows contribute nothing" |
| "the planner's brief alone also fills them from the perspective block and the work item's component context" | "The planner brief alone is also built from the perspective block LLR-168 states and the work item's component context LLR-639 places in it" |
| "Nothing else reaches a brief" | "Nothing else reaches the three briefs" |
| "so no sentinel appears in any" | the observable of "the status surface, the activity log, a self-assessment and every other registry cell are excluded by construction", where the Method plants its sentinels |
| "In the round, the planner's briefs ... carry the perspective block and the work item's component context; the critic's and the arbiter's carry neither" (unchanged) | "The planner brief alone is also built from ..." (the round's conditions are the Method's fixture) |

No code names, no narrated change, no "hat vocabulary", no override keys.
The Method, Level, Tier, Evidence and Status are unchanged: the Method
already plants every sentinel in a source the set excludes and already
states each assembly's template, override and roster, so the Expected
needs nothing more from it.

## 3. The tests: none changed

The restated Expected asserts nothing the present tests do not already
check, so no test changed and no breakage is owed. What moved is the
closed set's shape: the planner's allowance (the perspective block and
the component context) now sits inside the set, where the round test
already requires it present, and the template's words sit inside it
through the template sentence, which the present test already holds. The
present assertions, by clause:

- *Each brief strictly fills its own template; an unknown or unfilled slot
  fails:*
  `test_each_brief_strictly_fills_its_own_override_or_the_shipped_template`
  (each hat: the override filled line for line; without it the hat's
  shipped template; a slot unfilled and an unknown slot each fail through
  both), `test_unfilled_placeholder_raises_and_names_it`,
  `test_unknown_slot_key_raises_and_names_it`.
- *The slots filled only from the allowlisted cells and the round's own
  texts; nothing else reaches a brief, so no sentinel appears:*
  `test_an_assembled_brief_carries_no_sentinel` (each hat: neither the
  status and log sentinel nor the interface rationale's),
  `test_a_round_composes_each_brief_from_the_allowlist_alone` (every
  planner, critic and arbiter brief of the round: neither the status, log
  and self-assessment sentinel nor the one in each of the five registries'
  cells outside the set), the sentinel check in the override test.
- *The surfaces' cells, example rows dropped:*
  `test_build_surface_reads_only_the_two_registries` (id, title and
  requirement text present; the example rows absent),
  `test_if_surface_no_longer_hands_a_planner_the_retired_status_column`
  (the interface surface's columns pinned whole),
  `test_if_surface_carries_no_rationale_notes_or_component_cell`,
  `test_planner_and_critic_embed_the_if_registry`.
- *The planner's brief alone also from the perspective block and the
  component context; the round's condition:*
  `test_a_round_composes_each_brief_from_the_allowlist_alone` (the
  planner's briefs carry the roster's question and the context's opening
  line followed by the reached component's line; the critic's and the
  arbiter's carry none of the three). In the assemblies the critic's and
  the arbiter's templates declare neither slot, so a strict fill refuses
  either.

**Shown, not owed.** To show the cited tests catch the restated set's
clauses on the tree as it is, six one-line breakages of the shipped code
were run (`py -I D:/rt1145/breakage.py <worktree> <case>`, run B1 on
`5b5503a0f`'s tree, log `D:/rt1145/breakage-c1.log`; each printed `restored:
True; tree unchanged: True`):

- **N1, the status surface reaches the round's briefs** (`plan_runner.py`):
  `- goal_text = goal_path.read_text(encoding="utf-8", errors="replace")` /
  `+ ... + (root / "docs" / "status.md").read_text(encoding="utf-8")`:
  `AssertionError: assert 'TOPSECRET-S...MENT-LEAK-42' not in 'You are an
  ... contract.\n'`; `FAILED
  ...::test_a_round_composes_each_brief_from_the_allowlist_alone`;
  `1 failed, 34 passed`.
- **N2, a requirement's rationale on the requirement surface**
  (`plan_briefs.py`): `- req = _cell(r, "Requirement")` / `+ req =
  _cell(r, "Requirement") + _cell(r, "Rationale")`: `AssertionError: assert
  'CELL-OUTSID...ALLOWLIST-77' not in 'You are an ... contract.\n'`; the
  round test; `1 failed, 34 passed`.
- **N3, an interface's rationale on the interface surface:** `- "Data",` /
  `+ "Data", "Rationale",`: `AssertionError: assert
  'RATIONALE-T...EACH-A-BRIEF' not in 'You are an ... contract.\n'`;
  `test_an_assembled_brief_carries_no_sentinel` (planner, critic), the
  override test (planner, critic), the two interface-surface tests;
  `6 failed, 29 passed`.
- **N4, example rows kept:** `- return not row_id or
  row_id.endswith("-000")` / `+ return not row_id`: `AssertionError: assert
  'SR-000' not in '- SR-061 ... ignored stub'`;
  `test_build_surface_reads_only_the_two_registries`; `1 failed, 34
  passed`.
- **N5, the critic's brief given the planner's perspective block and
  context** (`plan_runner.py`): `- "PLAN": plan_text[plan],` / `+ "PLAN":
  plan_text[plan] + str(hat_slots),`: `assert 'PERSPECTIVE-QUESTION-MARK?'
  not in 'You are a p... thorough.\n'`; the round test; `1 failed, 34
  passed`.
- **N6, the arbiter's brief given them:** `- "OPERATOR_PROMPT":
  (row.get("Title") or wi).strip(),` / `+ ... + str(hat_slots),`: `assert
  'PERSPECTIVE-QUESTION-MARK?' not in 'You are the...one">\n```\n'`; the
  round test; `1 failed, 34 passed`.

N5 and N6 are WI-1143's T8 and T9, on the same code and tests. WI-1143's
record (section 4) holds the template clause's and the round condition's
breakages (T1 to T7), on the same code and tests.

TC-071's evidence is its module (the module tag). No test changed, so it
was not owed a regeneration; `trace.py --root . --regen-evidence` printed
`trace: every evidence cell is current`.

## 4. The hat-vocabulary account (point 2)

**The spec's reading is confirmed: no row TC-071 verifies states a hat
vocabulary, and no registry row names the dual-plan template override
keys.** Read from the live registries, the three record copies and the
history of the clause:

- **What the clause meant.** TC-071's first text (WI-195, `9b8717fa3`,
  2026-07-17) asserted "hat-key vocabulary stability", checked by
  `test_hat_keys_vocabulary_is_stable`: the three override keys,
  `DUALPLAN-PLANNER`, `DUALPLAN-CRITIC` and `DUALPLAN-ARBITER`, each mapped
  to its shipped template file. "Hat vocabulary" is that key set, the
  three dual-plan roles' override names, not the hats roster (SN-036's
  expert perspectives, which came later with WI-446).
- **Where it came from, and the amendment that removed it.** LLR-071's
  first text (the same commit, under SR-061) was titled "Redacted dual-plan
  brief assembler + hat prompt-map keys" and stated that the module
  "registers DUALPLAN-PLANNER/CRITIC/ARBITER on --prompt-map/
  AGENT_PROMPT_MAP with a kit-template fallback". WI-229's supersession
  migration (`f57d28f92`, 2026-07-19) rewrote LLR-071 as "Allowlist-only
  dual-plan briefs", "Builds planner/critic/arbiter briefs only from SR/IF
  registries with strict template slots and override/fallback loading":
  the keys left its text, while TC-071's Expected, compressed in the same
  commit, kept "override/fallback and hat vocabulary hold". From then on
  the clause asserted what no row stated. Both rows were first approved
  that way (`2d51f1402`, 2026-08-20). LLR-071's code-locator cell still
  named the key map's symbol until WI-1023 removed the design rows'
  module, code-symbol and component cells (`19749ec70`, 2026-11-22); the
  record copy dropped them under the operator's batch ruling
  (`b86518820`). That cell located code and stated no obligation.
- **LLR-071, each record copy the drill reads.** `7422266b4` (2026-11-28):
  "Builds planner/critic/arbiter briefs only from SR/IF registries with
  strict template slots and override/fallback loading. ..."; `48d2d47ff`
  (2026-12-08): the planner, critic and arbiter briefs, the two surfaces'
  cells, override-or-shipped loading; `83b81f1d1` (2026-12-09, equal to the
  live row): the allowlist, the round's texts, the planner's perspective
  block and component context, strict fill of override or shipped
  template. Each names the planner's, the critic's and the arbiter's briefs
  and no other, and no key, roster of roles or vocabulary.
- **SR-155**, live and in the three record copies (byte-equal): a
  contested round of rival plans, cross-critique, coverage comparison,
  position-swapped arbitration, registry-valid children, PAGE; no
  vocabulary.
- **IF-059** (the interface LLR-071 constrains), live and in the three
  record copies (equal across them): the two registries' cells a planning
  brief embeds; no vocabulary.
- **The registries whole.** A word-bounded search of every live registry
  and every record copy for "hat vocabulary", "hat key(s)", "override
  key(s)", "prompt-map key(s)" and `DUALPLAN` finds only TC-071's own
  accepted text (and a branch name, `dualplan-routing-fix`, in an open
  item's prose). The rows naming a prompt map, the operator's prompt
  overrides or the shipped prompts' keys (LLR-045 and TC-082, the review
  dispatch under SR-154; IF-115 and IF-282, the adjudication request;
  IF-098, the shipped-prompt listing) name none of the three keys, and none is a row TC-071
  verifies.
- **LLR-168** (SR-155's child, verified by TC-162, not by TC-071) states
  the hats roster's three required keys and its applies-when grammar: the
  roster's schema of expert perspectives, a different sense of "hat" from
  the clause's, and later than it. Not a hat vocabulary in the clause's
  sense; not a stop.

**The successor.** The clause's closed successor is the set of briefs
LLR-071 names: the Expected names exactly the planner's, the critic's and
the arbiter's briefs, each strictly filling its own template, an
operator's override or, without one, the shipped template. Its removal
follows LLR-071's own amendment (WI-229), which dropped the keys from the
row TC-071 verifies.

## 5. The changed cell, before and after

Only this cell changed (the registry re-read with `tomllib`; every other
row and cell equal).

### TC-071 `expected`

Before:

> No brief carries anything outside its allowlist: no sentinel appears in
> any brief, each holding only allowlisted cells, the requirement surface
> giving each real row's id, title and requirement text and the interface
> surface its id, owner, requestors, consumers, channel and data, example
> rows dropped, and the round's own texts. Each of the three briefs, the
> planner's, the critic's and the arbiter's, strictly fills its own
> template: an operator's override template or, without one, the shipped
> template; an unknown or unfilled slot fails. In the round, the planner's
> briefs, composed through the shipped template with a hats roster declared
> and the work item's requirement reaching a component, carry the
> perspective block and the work item's component context; the critic's
> and the arbiter's carry neither.

After:

> Each of the three briefs, the planner's, the critic's and the arbiter's,
> strictly fills its own template: an operator's override template or,
> without one, the shipped template; an unknown or unfilled slot fails.
> Each brief fills its slots only from the allowlisted cells, the
> requirement surface giving each real row's id, title and requirement text
> and the interface surface its id, owner, requestors, consumers, channel
> and data, example rows dropped, and from the round's own texts; the
> planner's brief alone also fills them from the perspective block and the
> work item's component context. Nothing else reaches a brief, so no
> sentinel appears in any. In the round, the planner's briefs, composed
> through the shipped template with a hats roster declared and the work
> item's requirement reaching a component, carry the perspective block and
> the work item's component context; the critic's and the arbiter's carry
> neither.

TC-071's accepted text (its record copy, untouched): "Only SR/IF content
appears; sentinels do not; invalid slots fail; override/fallback and hat
vocabulary hold." Against it, the moved cells stay the three the
forty-third sitting ruled on: Expected, Level and Method.

## 6. The dry run (Done-when 3)

In a throwaway clone `D:/rt1145/dry` (`git clone --no-checkout` of the
worktree's repository, checked out at `da44ae645`, with commit 1's staged
diff applied by `git apply --index`; its tree `60b30ae66`, the tree
`5b5503a0f` then committed), each command from the clone's root with the
worktree's venv Python (`D:/rt1145/dry.log`):

- `python project-trajectory/scripts/intake.py snapshot --reaccepts
  TC-071`: `intake: snapshot: 1 registry file(s) copied to
  docs/archive/last_accepted (RE-ACCEPTED: TC-071 — recorded in the
  snapshot's stamp)`, exit 0.
- `python project-trajectory/scripts/trace.py --root . --strict`: exit 0,
  `Traceability: SN=31 SR=144 LLR=409 TC=489 orphans=0 integrity=0
  verified-mechanized=137 verified-demonstrated=7 verified-vouched=0
  budgets=4 budget-findings=0 components=4 component-findings=0
  interfaces=250 interface-findings=0 ac-advisories=1
  paraphrase-advisories=2 domain-advisories=5.` (no `drafts=` count: none).

No line of its output names TC-071 or LLR-071; the one line naming SR-155
is its standing advisory that it declares no Form. The act's copy changed
one row of the test-case record copy, TC-071, and left it equal, row for
row, to the live registry. No finding, so no row changed after it.

## 7. The row owed (point 3)

| Row | Cells written here | Cells moved against its record copy | Act owed |
|---|---|---|---|
| TC-071 (`Accepted`, its amendment unblessed) | `expected` | Expected, Level, Method | amendment |

To one amendment sitting whose preface shows SR-155's chain, as accepted
context not under judgement, verbatim from the registries at the filing
commit: SR-155; its eleven design rows LLR-069, LLR-070, LLR-071, LLR-072,
LLR-073, LLR-074, LLR-076, LLR-095, LLR-096, LLR-132 and LLR-168; and the
test cases verifying them, TC-069, TC-070, TC-071, TC-072, TC-073, TC-074,
TC-076, TC-097, TC-098, TC-162 and TC-759 (TC-759 verifies LLR-071 beside
LLR-639 and LLR-313). Composing that preface is the coordinator's.

SR-155, LLR-071, LLR-168, LLR-639, TC-759 and every other row are
unchanged, and no answer here changes what one says.

## 8. The runs: commands, revisions and figures

`py` is `.venv/Scripts/python.exe` from the worktree root; `pytest` is
`py -m pytest`. The 53 modules (`D:/rt1145/mods.txt`): the 49 test files
iterate names for the unmapped test-case registry
(`D:/rt1145/naming-tc-registry.txt`, computed with iterate's own matcher;
the same 49 as WI-1143's; they hold `tests/test_plan_briefs.py`,
`tests/test_component_context.py` and `tests/test_dogfood_sync.py`) and
the whole-tree tests `tests/test_import_layers.py`,
`tests/test_module_size_ratchet.py`, `tests/test_complexity_ratchet.py`,
`tests/test_dogfood_sync.py` and `tests/test_resync_pack.py`. No module
imports a changed script (none changed).

| Run | Command | Tree | Figures |
|---|---|---|---|
| P0 | `pytest tests/test_plan_briefs.py tests/test_component_context.py -q -n 6 -p no:cacheprovider --basetemp D:/rt1145/pt/base` | `da44ae645` (the base) | `78 passed in 1.91s` |
| R1 | `py project-trajectory/scripts/run_menu.py iterate` (`D:/rt1145/iterate-c1.log`) | `5b5503a0f`'s staged tree `60b30ae66` | `iterate: 5 changed path(s) against da44ae645e`; `check_resync: OK, no shipped path changed (base da44ae645ee5e56a0b488c7a2aecb0a58f5d3ae7)`; `check_docs: OK - 4000 doc(s), 3962 intra-repo link(s), 0 broken.`; `trace.py --strict` `orphans=0 integrity=0 ...`; `check_trajectory: clean (1142 work item(s), 1022 done (89%), 37 cancelled, graph acyclic).`; `tests \| 16 passed in 31.03s`; `iterate: passed in 31.7s wall.` |
| P1 | `pytest tests/test_plan_briefs.py tests/test_component_context.py -q -n 6 -p no:cacheprovider --basetemp D:/rt1145/pt/two` | as R1 | `78 passed in 2.56s` |
| S1 | `py project-trajectory/scripts/trace.py --root . --strict` (`D:/rt1145/trace-c1.log`); `py project-trajectory/scripts/check_trajectory.py --root . --strict` (`D:/rt1145/ct-c1.log`) | as R1 | both exit 0; `Traceability: SN=31 SR=144 LLR=409 TC=489 orphans=0 integrity=0 verified-mechanized=137 verified-demonstrated=7 verified-vouched=0 budgets=4 budget-findings=0 components=4 component-findings=0 interfaces=250 interface-findings=0 ...`, no line naming TC-071; `check_trajectory: clean (1142 work item(s), 1022 done (89%), 37 cancelled, graph acyclic).` |
| M1 | `pytest <the 53 modules> -q -n 6 -p no:cacheprovider --basetemp D:/rt1145/pt/mods` (`D:/rt1145/mods-c1.log`) | as R1 | `2471 passed, 1 skipped, 7 warnings in 2112.91s (0:35:12)`, exit 0 |
| B1 | `py -I D:/rt1145/breakage.py <worktree> N1..N6` (`D:/rt1145/breakage-c1.log`) | as R1, one line replaced each time, then restored | section 3's figures; each `restored: True; tree unchanged: True`; `git write-tree` after: `60b30ae66` |
| D1 | the dry run (section 6) | `da44ae645` + commit 1's staged diff in `D:/rt1145/dry` (tree `60b30ae66`) | exit 0, `orphans=0 integrity=0 ... interface-findings=0`, no draft |
| H1 | the commit hook | committing `5b5503a0f` (tree `60b30ae66`) | `RESULT: PASS`; each of its 31 steps `PASS` (`row-text-no-code`, `text-then-act`, `acceptance-immutable`, `held-status` among them; `format`: `470 files already formatted`); its warnings the expected `TC-071: accepted cell(s) Expected amended while Status stays put` and the dupes census's standing one (`4 group(s) ... vs the stamped baseline 2 / 2 / 32`, the same as WI-1143's hook run; no code changed here) |
| R2 | `py project-trajectory/scripts/run_menu.py iterate` (`D:/rt1145/iterate-c2.log`) | the close-out's staged tree, before R2's own figures were written into this record, the Deliverable and the fragment | `iterate: 7 changed path(s) against 5b5503a0f2`; `iterate: no test - the change is records or lint-held state`; `check_resync: OK, no shipped path changed (base da44ae645ee5e56a0b488c7a2aecb0a58f5d3ae7)`; `check_docs: OK - 4002 doc(s), 3964 intra-repo link(s), 0 broken.`; `trace.py --strict` `orphans=0 integrity=0 ...`; `check_trajectory: clean (1142 work item(s), 1023 done (90%), 37 cancelled, graph acyclic).`; `iterate: passed in 18.4s wall.` (staged tree `02625a9f3`) |
| P2 | `pytest tests/test_plan_briefs.py tests/test_component_context.py tests/test_import_layers.py tests/test_module_size_ratchet.py tests/test_complexity_ratchet.py tests/test_dogfood_sync.py tests/test_resync_pack.py -q -n 6 -p no:cacheprovider --basetemp D:/rt1145/pt/close` (`D:/rt1145/close-mods.log`) | the close-out's staged tree `a0e6ffe1b`, R2's with its figures written in, before this row | `146 passed, 1 skipped in 6.83s` |

Every figure the Deliverable and the fragment quote is one of these rows'.
