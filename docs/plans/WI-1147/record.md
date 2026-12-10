# WI-1147 build record: TC-071 plants example rows in its briefs' sources and declares a hat that applies to the work item

- **Branch:** `maint/wi-1147`, cut at `ecddb8e09`; `planmode = "none"` (no
  plan: the spec's Context settles each point).
- **Specref:** the forty-fourth sitting's verdict,
  `docs/reviews/wi-1146-adjudicate-44th-sitting/001-ADJUDICATE-865d64d.md`
  (TC-071's MEANING line, its D1 and D2, and the re-entry clause: the rest of
  the amended text matches LLR-071 and needs no change); the critique
  `docs/reviews/2026-12-10-scope-critiques/WI-1147.md` (Sol and Hydrogen
  high APPROVE, no findings; nothing for the coordinator to dispose).
- **Builder:** one Opus builder sub-agent, 2026-12-10, in the worktree
  `D:/ai-template-wt-wi1147`, scratch under `D:/rt1147/`.
- **Ids:** none minted. No status moved and no snapshot was taken in the
  worktree. No code changed: every new assertion passed on the code as it
  is. No decisions record: every choice is the spec's or the brief's, or
  stated in a row.

## 1. The commits

- `f760788f7`: TC-071's `method` and `expected`, its tests
  (`tests/test_plan_briefs.py`), the regenerated views
  (`PROJECT_STATE.html`, `docs/open-items.html`, `docs/ratify/CURRENT.md`,
  `docs/stage`).
- The commit after it: this record, the spec's Deliverable, its move to
  `docs/archive/work/complete/` and the log fragment.

## 2. The fixture facts

Read from `tests/test_plan_briefs.py`, `plan_briefs.py` and `plan_runner.py`
(`_hat_slots`, `_context_slots`, `run_dual_plan_round`) at `ecddb8e09`. Every
fact the spec states held; none was found false.

- **The assembly fixture's example rows: confirmed.** The assembly
  repository's requirement registry holds SR-000 (title "example
  placeholder", its requirement text "ignored stub") beside the real SR-061,
  and its interface registry IF-000 (its data "example stub") beside the
  real IF-059.
- **Only a surface test tagged to another test case asserted their ids
  absent: confirmed.** `test_build_surface_reads_only_the_two_registries`
  (`Implements: TC-171`) asserts `SR-000` and `IF-000` absent from the
  surface; no TC-071 assertion checked a brief for either marker or id (the
  assembly tests checked only the status-and-log sentinel and the
  interface rationale's).
- **The round's fixture held no example row: confirmed.** Its registries
  held SR-001, LLR-001, TC-001, IF-001, CMP-001 and CMP-002 alone.
- **How the surface drops an example row.** Both surfaces skip a row whose
  id ends `-000` (the shared rule, used once by the requirement surface and
  once by the interface surface); the registry carrier reads such rows and
  keeps them unless told not to, so the surface's own rule is what drops
  them. The round's new rows use that form: SR-000 and IF-000.
- **Which briefs embed the surfaces.** The planner's and the critic's briefs
  embed both surfaces; the arbiter's template declares neither surface slot,
  so the arbiter's brief carries no example row by its template, in the
  assemblies and in the round alike. A breakage of the drop therefore turns
  the planner and critic cases red and leaves the arbiter's green (section 3).
- **The round's applying hat: confirmed.** The round's roster declares one
  hat, `ALWAYS`, whose applies-when is `always`, its question
  `PERSPECTIVE-QUESTION-MARK?`; the work item cites SR-001, which names no
  need, so the work item's own context is the only one and the hat applies
  to it. The round test asserts the question in each planner brief and in
  no critic or arbiter brief (section 4).
- **The round's example interface row is a real row's twin.** IF-000 copies
  IF-001's owner (CMP-001), requestors (CMP-002) and channel, so the only
  difference from a row the surface would list is its id. No design row or
  requirement constrains it, so the work item's component context does not
  reach it (that derivation also leaves example rows out).

## 3. D1: the example rows

**The tests.**

- Two markers named once, `SR_EXAMPLE_MARK = "ignored stub"` and
  `IF_EXAMPLE_MARK = "example stub"`, the assembly fixture's existing values
  (its literal cells now read the names; the files it writes unchanged).
- One helper, `_assert_no_example_row(brief)`, two assertions: the
  requirement row's marker and `SR-000` absent; the interface row's marker
  and `IF-000` absent.
- The round's fixture (`_allowlist_repo`) gains SR-000 (its requirement text
  the requirement marker) and IF-000 (its data the interface marker).
- The helper is called on every brief: the shipped-template assembly for
  each of the three hats (`test_an_assembled_brief_carries_no_sentinel`),
  the override-template assembly for each of the three hats
  (`test_each_brief_strictly_fills_its_own_override_or_the_shipped_template`),
  and every planner, critic and arbiter brief of the round
  (`test_a_round_composes_each_brief_from_the_allowlist_alone`).

**The breakages** (`py -I D:/rt1147/breakage.py <worktree> <case>`, log
`D:/rt1147/breakage-c1.log`, run B2 on commit 1's staged tree; each
printed `restored: True; tree unchanged: True`). Each is one line of
`plan_briefs.py` replaced byte for byte and `tests/test_plan_briefs.py`
run, then again with the round test alone, the file restored after each.

- **E1, the shared rule** (`plan_briefs.py`): `- return not row_id or
  row_id.endswith("-000")` / `+ return not row_id`: `AssertionError:
  assert ('ignored stub' not in 'You are an ... contract.\n'` (the planner's
  shipped-template brief; the override's `'OPERATOR OV...nored stub\n'`,
  the critic's `'You are a p... thorough.\n'`); `FAILED
  ...::test_an_assembled_brief_carries_no_sentinel` and `FAILED
  ...::test_each_brief_strictly_fills_its_own_override_or_the_shipped_template`,
  each for the planner and the critic, `FAILED
  ...::test_a_round_composes_each_brief_from_the_allowlist_alone`, and
  TC-171's `test_build_surface_reads_only_the_two_registries` (`assert
  'SR-000' not in '- SR-061 — ...ignored stub'`); `6 failed, 29 passed`. The
  round test alone: `AssertionError: assert ('ignored stub' not in 'You
  are an ... contract.\n'` (its first planner brief), `1 failed`.
- **E2, the requirement surface alone keeps its example row:** `- if
  _skip(sid):` / `+ if not sid:`: the same failures, the requirement
  row's assertion each time (`assert ('ignored stub' not in ...`); `6
  failed, 29 passed`; the round test alone `assert ('ignored stub' not in
  'You are an ... contract.\n'`, `1 failed`.
- **E3, the interface surface alone keeps its example row:** `- if
  _skip(iid):` / `+ if not iid:`: the requirement row's assertion passes
  and the interface row's fails, `AssertionError: assert ('example stub'
  not in 'You are an ... contract.\n'` (the override's `'OPERATOR
  OV...list only.\n'`, the critic's `'You are a p... thorough.\n'`), in the
  same five TC-071 cases, and TC-171's test (`assert 'IF-000' not in '|
  IF-ID | O...ample stub |'`); `6 failed, 29 passed`; the round test alone
  `assert ('example stub' not in 'You are an ... contract.\n'`, `1 failed`.

So each of the two new assertions fails on a one-line breakage of the drop,
in the shipped-template assembly, the override-template assembly and the
round. The arbiter's cases stay green under all three: its template
declares neither surface slot (section 2), so its brief's absence of both
markers holds by the template, not by the drop. The round's own planner
brief is the first to fail; its critic's briefs embed the same surfaces.

## 4. D2: the hat that applies

**The assertion, named.** In
`test_a_round_composes_each_brief_from_the_allowlist_alone`: `assert
HAT_ASKS in brief` over every planner brief of the round (two), and `assert
HAT_ASKS not in brief` over every critic and arbiter brief (two each).
`HAT_ASKS` is the question of the roster's one hat, which applies to the
work item. The test holds the Expected's D2 sentence as it stood, so no
assertion changed for D2; its docstring now names the hat as applying.

**The breakages** (the same driver and run):

- **H1, the roster's hat made to apply to nothing** (the round's fixture,
  `tests/test_plan_briefs.py`): `- '[hat.ALWAYS]\napplies_when =
  "always"\nasks = "{}"\n'` / `+ '[hat.ALWAYS]\napplies_when = "tags
  contains \\"nothing\\""\nasks = "{}"\n'`: `AssertionError: assert
  'PERSPECTIVE-QUESTION-MARK?' in 'You are an independent planner. ...'`;
  `FAILED ...::test_a_round_composes_each_brief_from_the_allowlist_alone`;
  `1 failed, 34 passed`. With no hat applying, the perspective block holds
  no question and the planner half fails: the block cannot pass empty.
- **H2, the critic's brief given the planner's perspective slots**
  (`plan_runner.py`): `- "PLAN": plan_text[plan],` / `+ "PLAN":
  plan_text[plan] + str(hat_slots),`: `assert 'PERSPECTIVE-QUESTION-MARK?'
  not in 'You are a p... thorough.\n'`; the round test; `1 failed, 34
  passed`.
- **H3, the arbiter's brief given them:** `- "OPERATOR_PROMPT":
  (row.get("Title") or wi).strip(),` / `+ "OPERATOR_PROMPT":
  (row.get("Title") or wi).strip() + str(hat_slots),`: `assert
  'PERSPECTIVE-QUESTION-MARK?' not in 'You are the...one">\n```\n'`; the
  round test; `1 failed, 34 passed`.

H2 and H3 are WI-1145's N5 and N6 (WI-1143's T8 and T9), rerun on this
tree.

## 5. The changed cells, before and after

Only these two cells changed (the registry re-read with `tomllib`; every
other row and cell equal, `D:/rt1147/cellcheck.py`). Each new cell is the
old cell with only the insertions below; deleting them gives the old cell
byte for byte (`D:/rt1147/insertcheck.py`: `True` for both). TC-071's
Level, Tier, Evidence and Status are unchanged; its record copy is
untouched.

### TC-071 `method`

Inserted: " that holds a hat applying to the work item," after "with a hats
roster declared" (D2); and, at the end, " Both repositories also hold an
example row in the requirement registry and one in the interface registry,
each with a marker in a cell the allowlist carries for a real row: the
requirement text and the interface's data." (D1).

Before:

> Assemble the planner, critic and arbiter briefs over a repository whose
> status surface and activity log hold one sentinel and whose interface
> registry holds another, with no hats roster declared: through the shipped
> templates, the planner's perspective and component-context slots filled
> empty; through an operator's override template for each brief that
> declares exactly the slots its shipped template declares, the planner's
> override thus declaring its perspective and component-context slots, again
> filled empty; and through each of those six templates once with a slot
> left unfilled and once with an unknown slot. Then run a whole dual-plan
> round, with no override, through the shipped templates, over a repository
> whose status surface, activity log and a self-assessment hold one sentinel
> and whose five spine registries each hold another, with a hats roster
> declared and the work item's requirement reaching a component, recording
> every planner, critic and arbiter brief. Each registry's sentinel sits in
> a cell that neither the allowlist nor the planner's component context
> carries: an interface's rationale in the assembled briefs; in the round, a
> requirement's and a component's rationale, a design row's detail, a test
> case's expected outcome and an interface's notes.

After:

> Assemble the planner, critic and arbiter briefs over a repository whose
> status surface and activity log hold one sentinel and whose interface
> registry holds another, with no hats roster declared: through the shipped
> templates, the planner's perspective and component-context slots filled
> empty; through an operator's override template for each brief that
> declares exactly the slots its shipped template declares, the planner's
> override thus declaring its perspective and component-context slots, again
> filled empty; and through each of those six templates once with a slot
> left unfilled and once with an unknown slot. Then run a whole dual-plan
> round, with no override, through the shipped templates, over a repository
> whose status surface, activity log and a self-assessment hold one sentinel
> and whose five spine registries each hold another, with a hats roster
> declared that holds a hat applying to the work item, and the work item's
> requirement reaching a component, recording every planner, critic and
> arbiter brief. Each registry's sentinel sits in a cell that neither the
> allowlist nor the planner's component context carries: an interface's
> rationale in the assembled briefs; in the round, a requirement's and a
> component's rationale, a design row's detail, a test case's expected
> outcome and an interface's notes. Both repositories also hold an example
> row in the requirement registry and one in the interface registry, each
> with a marker in a cell the allowlist carries for a real row: the
> requirement text and the interface's data.

### TC-071 `expected`

Inserted: " Neither example row's marker appears in any planner, critic or
arbiter brief." after "so no sentinel appears in any." (D1); and, at the
end, " The question of the hat applying to the work item appears in every
planner brief of the round and in no critic or arbiter brief." (D2).

Before:

> Each of the three briefs, the planner's, the critic's and the arbiter's,
> strictly fills its own template: an operator's override template or,
> without one, the shipped template; an unknown or unfilled slot fails. Each
> brief fills its slots only from the allowlisted cells, the requirement
> surface giving each real row's id, title and requirement text and the
> interface surface its id, owner, requestors, consumers, channel and data,
> example rows dropped, and from the round's own texts; the planner's brief
> alone also fills them from the perspective block and the work item's
> component context. Nothing else reaches a brief, so no sentinel appears in
> any. In the round, the planner's briefs, composed through the shipped
> template with a hats roster declared and the work item's requirement
> reaching a component, carry the perspective block and the work item's
> component context; the critic's and the arbiter's carry neither.

After:

> Each of the three briefs, the planner's, the critic's and the arbiter's,
> strictly fills its own template: an operator's override template or,
> without one, the shipped template; an unknown or unfilled slot fails. Each
> brief fills its slots only from the allowlisted cells, the requirement
> surface giving each real row's id, title and requirement text and the
> interface surface its id, owner, requestors, consumers, channel and data,
> example rows dropped, and from the round's own texts; the planner's brief
> alone also fills them from the perspective block and the work item's
> component context. Nothing else reaches a brief, so no sentinel appears in
> any. Neither example row's marker appears in any planner, critic or
> arbiter brief. In the round, the planner's briefs, composed through the
> shipped template with a hats roster declared and the work item's
> requirement reaching a component, carry the perspective block and the work
> item's component context; the critic's and the arbiter's carry neither.
> The question of the hat applying to the work item appears in every planner
> brief of the round and in no critic or arbiter brief.

**Each new phrase, against the rows TC-071 verifies** (LLR-071's detail;
SR-155 adds nothing either phrase asserts):

| New phrase | Its source |
|---|---|
| Method: "a hats roster declared that holds a hat applying to the work item" | LLR-071: "The planner brief alone is also built from the perspective block LLR-168 states"; LLR-168: "selects the applicable hats for a decomposition context". A fixture statement, which the round's roster meets |
| Method: "an example row in the requirement registry and one in the interface registry, each with a marker in a cell the allowlist carries for a real row: the requirement text and the interface's data" | LLR-071: "The system-requirement surface gives each real row's id, title and requirement text, and the interface surface gives each real row's id, owner, requestors, consumers, channel and data and no other cell; example rows contribute nothing" |
| Expected: "Neither example row's marker appears in any planner, critic or arbiter brief" | LLR-071: "example rows contribute nothing"; "Builds the planner, critic and arbiter briefs" |
| Expected: "The question of the hat applying to the work item appears in every planner brief of the round and in no critic or arbiter brief" | LLR-071: "The planner brief alone is also built from the perspective block LLR-168 states", the block LLR-168 renders from "the applicable hats" for the planner brief. "Question" is the roster's own word for what a hat puts (the roster's header: "The question put to the decomposition ... This is the text that lands in the brief") and the verdict's D2 word |

Under the three row rules: no code names (no function, fixture, file, slot
or roster-key names; no example id); one obligation, each new clause tested
(section 3 and section 4); no phrase exceeds LLR-071, and none narrates a
change. "example rows dropped", already in the Expected, is unchanged.

## 6. The evidence and the resync check

- `trace.py --root . --regen-evidence`: `trace: every evidence cell is
  current`. TC-071's evidence is its module (`tests/test_plan_briefs.py`,
  the module tag); no test was renamed, added or removed.
- `check_resync: OK, no shipped path changed (base
  ecddb8e0934a7192733bec44a44f4d25e6d48b13)`: commit 1 changes the repo's
  own test-case registry, its test module and four generated views, none
  under the shipped kit (`project-trajectory/`).

## 7. The dry run (Done-when 3)

In a throwaway clone `D:/rt1147/dry` (`git clone --no-checkout` of the
worktree's repository, checked out at `ecddb8e09`, with commit 1's staged
diff applied by `git apply --index`; its tree `77d9b5a1a`, the tree `f760788f7`
then committed), each command from the clone's root with the worktree's
venv Python (`D:/rt1147/dry.log`):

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
one row of the test-case record copy, TC-071, and left the record copy
equal, row for row, to the live registry (`D:/rt1147/copycheck.py`: `rows
moved in the copy: ['TC-071']`, `copy rows differing from live: []`). No
finding, so no row changed after it.

## 8. The row owed

| Row | Cells written here | Cells moved against its record copy | Act owed |
|---|---|---|---|
| TC-071 (`Accepted`, its amendment unblessed) | `method`, `expected` | Expected, Level, Method | amendment |

To one amendment sitting whose preface shows SR-155's chain, as accepted
context not under judgement, verbatim from the registries at the filing
commit (computed from the live registries, `D:/rt1147/chain.py`): SR-155;
its eleven design rows LLR-069, LLR-070, LLR-071, LLR-072, LLR-073,
LLR-074, LLR-076, LLR-095, LLR-096, LLR-132 and LLR-168; and the test cases
verifying SR-155 or them, TC-069, TC-070, TC-071, TC-072, TC-073, TC-074,
TC-076, TC-097, TC-098, TC-162 and TC-759 (TC-759 verifies LLR-071 beside
LLR-639 and LLR-313). Composing that preface is the coordinator's.

SR-155, LLR-071, LLR-168, LLR-639, TC-759, TC-171 and every other row are
unchanged, and no answer here changes what one says.

## 9. The runs: commands, revisions and figures

`py` is `.venv/Scripts/python.exe` from the worktree root; `pytest` is
`py -m pytest`. The 53 modules (`D:/rt1147/mods.txt`): the 49 test files
iterate names for the unmapped test-case registry
(`D:/rt1147/naming-tc-registry.txt`, computed with iterate's own matcher by
`D:/rt1147/naming.py`; the same 49 as WI-1145's; they hold
`tests/test_plan_briefs.py`, `tests/test_component_context.py` and
`tests/test_dogfood_sync.py`) and the whole-tree tests
`tests/test_import_layers.py`, `tests/test_module_size_ratchet.py`,
`tests/test_complexity_ratchet.py`, `tests/test_dogfood_sync.py` and
`tests/test_resync_pack.py`. No module imports a changed script (none
changed).

| Run | Command | Tree | Figures |
|---|---|---|---|
| P0 | `pytest tests/test_plan_briefs.py tests/test_component_context.py -q -n 6 -p no:cacheprovider --basetemp D:/rt1147/pt/base` | `ecddb8e09` (the base) | `78 passed in 2.39s` |
| B1 | `py -I D:/rt1147/breakage.py <worktree> <case>`, E1 to H3 (`D:/rt1147/breakage.log`) | the test change alone, before the registry edit and the views' regeneration (the test module and the code as in commit 1) | the same failures and counts as B2's module runs |
| R1 | `py project-trajectory/scripts/run_menu.py iterate` (`D:/rt1147/iterate-c1.log`) | `f760788f7`'s staged tree `77d9b5a1a` | `iterate: 6 changed path(s) against ecddb8e093`; `UNMAPPED docs/test/test-cases.toml (named by 49 test files: too broad to focus)`; `check_resync: OK, no shipped path changed (base ecddb8e0934a7192733bec44a44f4d25e6d48b13)`; `check_docs: OK - 4007 doc(s), 3964 intra-repo link(s), 0 broken.`; `trace.py --strict` `orphans=0 integrity=0 ...`; `check_trajectory: clean (1144 work item(s), 1024 done (90%), 37 cancelled, graph acyclic).`; `tests \| 51 passed in 26.27s`; `iterate: passed in 26.9s wall.` |
| P1 | `pytest tests/test_plan_briefs.py tests/test_component_context.py -q -n 6 -p no:cacheprovider --basetemp D:/rt1147/pt/two` | as R1 | `78 passed in 2.75s` |
| S1 | `py project-trajectory/scripts/trace.py --root . --strict` (`D:/rt1147/trace-c1.log`); `py project-trajectory/scripts/check_trajectory.py --root . --strict` (`D:/rt1147/ct-c1.log`) | as R1 | both exit 0; `Traceability: SN=31 SR=144 LLR=409 TC=489 orphans=0 integrity=0 verified-mechanized=137 verified-demonstrated=7 verified-vouched=0 budgets=4 budget-findings=0 components=4 component-findings=0 interfaces=250 interface-findings=0 ac-advisories=1 paraphrase-advisories=2 domain-advisories=5.`, no line naming TC-071 or LLR-071; `check_trajectory: clean (1144 work item(s), 1024 done (90%), 37 cancelled, graph acyclic).` |
| M1 | `pytest <the 53 modules> -q -n 6 -p no:cacheprovider --basetemp D:/rt1147/pt/mods` (`D:/rt1147/mods-c1.log`, 05:44 to 06:17) | as R1 | `2471 passed, 1 skipped, 7 warnings in 1985.04s (0:33:05)`, exit 0 |
| B2 | `py -I D:/rt1147/breakage.py <worktree> <case>`, E1 to H3 over the module, then E1 to E3 over the round test alone (`D:/rt1147/breakage-c1.log`) | as R1, one line replaced each time, then restored | sections 3 and 4's figures; each `restored: True; tree unchanged: True`; `git write-tree` after: `77d9b5a1a` |
| D1 | the dry run (section 7) | `ecddb8e09` + commit 1's staged diff in `D:/rt1147/dry` (tree `77d9b5a1a`) | exit 0, `orphans=0 integrity=0 ... interface-findings=0`, no draft |
| K1 | the commit hook (`D:/rt1147/commit-c1.log`) | committing `f760788f7` (tree `77d9b5a1a`) | `RESULT: PASS`; each of its 31 steps `PASS` (`row-text-no-code`, `text-then-act`, `acceptance-immutable`, `held-status`, `registry-integrity` among them; `format`: `470 files already formatted`); its warnings the expected `TC-071: accepted cell(s) Expected, Method amended while Status stays put` and the dupes census's standing one (`4 group(s) ... vs the stamped baseline 2 / 2 / 32`, as in WI-1145's hook run; no code changed here) |
| R2 | `py project-trajectory/scripts/run_menu.py iterate` (`D:/rt1147/iterate-c2.log`) | the close-out's staged tree `1d92943c3`, before R2's own figures were written into this record, the Deliverable and the fragment | `iterate: 7 changed path(s) against f760788f71`; `iterate: no test - the change is records or lint-held state`; `check_resync: OK, no shipped path changed (base ecddb8e0934a7192733bec44a44f4d25e6d48b13)`; `check_docs: OK - 4009 doc(s), 3966 intra-repo link(s), 0 broken.`; `trace.py --strict` `orphans=0 integrity=0 ...`; `check_trajectory: clean (1144 work item(s), 1025 done (90%), 37 cancelled, graph acyclic).`; `iterate: passed in 20.7s wall.` |
| P2 | `pytest tests/test_plan_briefs.py tests/test_component_context.py tests/test_import_layers.py tests/test_module_size_ratchet.py tests/test_complexity_ratchet.py tests/test_dogfood_sync.py tests/test_resync_pack.py -q -n 6 -p no:cacheprovider --basetemp D:/rt1147/pt/close` (`D:/rt1147/close-mods.log`) | the close-out's staged tree `c4c07db2c`, R2's with its figures written in, before this row | `146 passed, 1 skipped in 7.41s` |

Every figure the Deliverable and the fragment quote is one of these rows'.
