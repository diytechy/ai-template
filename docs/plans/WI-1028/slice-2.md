# WI-1028 slice 2: the record

The second of the five slices the plan ([plan.md](plan.md), section 4) sets
out: every system-requirement, component and interface row the standing
no-code list names, rewritten in place to contract voice with every
obligation kept, and IF-247's contract body reworded where two field names
collide with defined names, its data cell regenerated (D9). First, the
twenty-third sitting's four returned rows (LLR-601, LLR-602, TC-716 and
TC-717, all `Drafted`), reworded to state the check as the code has it, for
this slice's sitting to take for a first acceptance. Built on
`maint/wi-1028` over trunk merged in at `f782326cf` (slice 1 merged and its
sitting's acts taken). The spec stays in `docs/work/queued/` until slice 5
(D8); this file stands in for the Deliverable until then, as
[slice-1.md](slice-1.md) did. No design row other than LLR-601 and LLR-602,
and no test case other than TC-716 and TC-717, is touched.

## 0. Re-measured at the base, and where the plan did not hold

At `f782326cf`, before any edit, the traceability check's standing list
held 558 tokens over 169 rows, exactly slice 1's tip count (section 6 has
it by tier). Its system-requirement rows are the plan's eight (SR-036,
SR-046, SR-151, SR-154, SR-162, SR-166, SR-181, SR-182), its interface rows
the plan's thirty-nine (IF-247 by its data cell, the rest by notes or
rationale). Of the four component rows only CMP-006 is on the list (twelve
helper-package file names): CMP-007 to CMP-009 name module stems and
families (`check_privacy`, `agent_*`, `gen_*`), which the check admits,
since a module is neither a file name with a suffix nor a name a module
defines, and which row rule 1 refuses; all four are rewritten, as the plan
and the brief say. `trace.py --root . --strict` and `check_trajectory.py
--root . --strict` exit 0 before every commit of this slice (section 6).
<!-- fig: cmd="python D:/rt1028/s1/standing.py project-trajectory/scripts ." rev="f782326cf" -->

Where the plan's reading did not hold, the brief, the code and the
coordinator's slice-1 rulings were followed:

1. **SR-181's mis-trace history is kept, reworded.** The plan's worked
   sample (section 3.3, row 4) drops the rationale's account of the
   function that once declared it realized SR-139. Slice 1's ruling makes
   the recipe's exception an obligation-preserving rewrite only, with a
   removal ruled; the sentences are reworded (the stage-derivation check's
   phase decrease rule, its declaration), not dropped.
2. **The component rows restate their own lists, not the plan's sample.**
   The plan's CMP-006 sample restates the component's responsibility in new
   terms (stage derivation, acceptance-record comparison); each row here
   restates its own list in words, adding only the pointer to the files'
   component headers that plan 3.2 asks for.
3. **IF-247's second field reads "the digest of its governing inputs"**,
   not the plan's "governing-record hash": the field holds what the
   module's governing-input digest computes (the agent guides, the policy
   file, the skills, the named templates), and LLR-270 calls those the
   session's governing inputs.
4. **The component rows' re-anchoring (plan 3.2) has no sitting to judge
   it**: section 9 checks the plan's act against the machinery.

## 1. What changed, against the Done-when

| Done-when | Slice 2 |
|---|---|
| 3. Every existing SN, SR, LLR, IF and CMP row passes the rule; each rewrite keeps every obligation | **SR, IF and CMP met**: the standing list's SR tier 8 rows to 0, IF 39 to 0, CMP 1 to 0 (and CMP-007 to CMP-009's module stems by hand); SN was already 0. LLR: 121 rows stay for slices 3 to 5. Each rewrite's accounting is sections 3 to 5. |
| 4. A row that no longer fits is left and filed on trunk | No new one. SR-162's retired `signal` clause is WI-1105's, filed on trunk; SR-162 here loses only its file name and a flag (section 3). |
| 8. A RESYNC entry | A second entry, anchored at `f782326cf`, for the shipped module whose contract body changed (section 5). |
| 9. Red-before tests; importers green; `trace.py --strict` clean | The returned rows' tests, red by breakage (section 2); IF-247's body red first against the strict trajectory check and the hand-over step (section 5); the runs in section 7. |
| 1, 2, 5, 6, 7 | Not in this slice (1, 2, 5 and 7 met in slice 1; 6 is slice 5's). |

**The commits.** `4136664fd` (the returned rows and their tests),
`0a716bba8` (the SRs), `39b497e3a` and `d043b8d19` (the component rows;
the second leaves CMP-006's helper-package count to the headers too),
`6971f63aa` (the interface rows, IF-247's body and its cell, the RESYNC entry),
`66cce0941` (CMP-006's and CMP-008's member roles restated whole), and the commit
carrying this record.

## 2. The returned rows (`4136664fd`)

The twenty-third sitting
([its verdict](../../reviews/wi-1106-adjudicate-23rd-sitting/001-ADJUDICATE-8fbd5bc.md))
returned LLR-601 for two reasons: its defined-name rule left open when a
list of names joined by slashes is code, in prose and inside backticks, and
where a backticked phrase ends; and "each refusal names the tree, the row,
the cell and the token" could not hold for an inventory entry's refusal.
LLR-602 followed it (its classes by reference) and its lines' "with what it
is" was unspelled; TC-716 and TC-717 followed their rows. Each is now what
the matcher (`trace_text.no_code_tokens` and its helpers) and the shell
(`row_text_gate`) do, read from the code and its tests; the code was not
changed.

**What the matcher does, the behaviour the rows now state.** Paths are
matched first, over the whole cell. A defined name is then judged in two
places. Outside backticks each identifier stands on its own, whatever
punctuation joins it to its neighbours: it is code when it contains an
underscore, has a lowercase letter and a capital after its first letter, or
is followed directly by `(`; so `run_scan/RowLoader` in prose is two code
names, `engine/run_scan` one, and `run_scan-based` or `<RowLoader>` in prose
is code too. Between a pair of backticks on one line, the span with its end
spaces stripped is either an identifier or dotted identifier, every defined
part of which is code whatever its shape, or a phrase, where only a shaped
name whose neighbouring characters are none of `-`, `/`, `<`, `>` is code;
so `` `run_scan/RowLoader` `` is a phrase whose names are not code, while
`` `run_scan / RowLoader` `` (spaced) is two. The glue exclusion is the
backticked phrase's alone, as the coordinator ruled in slice 1 (its section
9, item 2). A token refusal reads `<tree>: <TIER> <ROW> <CELL> adds <what it
is>; ...`, the tree `the index` or `commit <ten hex digits>`, and what it is
`the code file '<token>' (<path>), which is not a boundary file`, `the
boundary file '<token>' (<path>), which only a design row may name` (the
path only where it differs from the token), or `'<name>', a name the
scanned code defines, written as code (<shape>)`. An inventory refusal
reads `<tree>: <inventory module path> <entry's destination, or "entry
<n>">: <reason>`, and only when every change list names the inventory
module.

### LLR-601 (SR-157; TC-716): detail and rationale

| Sentence the sitting judged | Now | Test |
|---|---|---|
| the hook's and the merge slot's bases | kept verbatim | (slice 1's, unchanged) |
| a token is refused when the cell carries it more often than every parent | kept verbatim | (unchanged) |
| the text cells; pointer cells and example rows | kept verbatim | (unchanged) |
| three token classes; a source file | kept verbatim | (unchanged) |
| "A defined name: ... written as code, that is a backticked identifier or dotted identifier, or a name containing an underscore, carrying a lowercase letter and a capital after its first letter, or followed by an opening parenthesis, while inside a backticked phrase only a name in one of those three shapes counts, and not one joined to a hyphen, a slash or an angle bracket" | **closed, in three sentences.** The definition ("when it is written as code"). Outside backticks each name is judged on its own, whatever punctuation joins it, code in one of the three shapes; a slash-joined list in prose is code wherever one of its names takes a shape; a hyphen or an angle bracket beside a name in prose changes nothing. Between a pair of backticks on one line: a backticked identifier (one identifier or a dotted one, its end spaces set aside), each defined part code whatever its shape, or else a backticked phrase, where a name is code only in a shape and only when neither neighbouring character is a hyphen, slash or angle bracket, so a slash-joined list inside backticks is a phrase whose names are not code | `test_a_slash_joined_list_of_names_is_code_and_a_glued_name_in_a_phrase_is_not` (prose list, a bare name in a list, a hyphen and an angle bracket in prose, the backticked list, glued names in a phrase, a spaced phrase); `test_a_defined_name_written_as_code_is_refused_in_every_tier_by_each_shape` (backticked, with end spaces, dotted, each shape, a phrase) |
| a boundary file; any other text admitted | kept verbatim | (unchanged) |
| the universe ... "; each entry that reader refuses is a refusal when the commit changes the inventory" | the universe sentence kept, its last clause its own sentence: **when the commit changes the tree's own inventory module, each entry that reader refuses is a refusal too; an entry it refuses in an inventory the commit leaves unchanged is not** | git `test_an_entry_the_inventory_refuses_is_refused_when_the_commit_changes_it` (new) |
| "Each refusal names the tree, the row, the cell and the token with what it is, and fails the hook's step, which passes a commit with none; at the merge slot it refuses the lane" | **closed, in three sentences.** A token refusal names the judged tree (the index, or the commit by its abbreviated id), the tier, row, cell and the token with what it is: a code file that is not a boundary file, or a boundary file only a design row may name, each with the path the token resolves to where that differs, or a name the scanned code defines with its code shape. An inventory refusal, with no row, cell or token, names the tree, the inventory module's path, the entry by its destination or, unreadable, its position, and why. Every refusal fails the hook's step, which passes a commit with none; at the merge slot it refuses the lane | `test_each_line_names_the_row_cell_token_and_what_it_is` (now every kind, as path and as a shorter token, advisory and refusal); git `test_the_index_is_judged_against_head_and_only_its_additions_refused` (the index), `test_each_lane_commit_is_judged_and_the_rider_refuses_the_lane` (the commit's id), the new inventory test (the inventory line, whole), `test_the_hook_step_fails_the_commit_on_each_line_and_passes_a_clean_one` |
| git reads; nothing judged off git; the opt-outs | kept verbatim | (unchanged) |

The title is unchanged. The rationale gains one sentence: a backticked
phrase is a command line, a path or a grammar, where a name joined to a
hyphen, slash or angle bracket is part of a flag, a path or a placeholder,
while in prose a slash lists names, so there a name is judged as it stands.

### LLR-602 (SR-157; TC-717): detail

"reports each distinct token a cell carries as an advisory naming the tier,
row, cell and token with what it is" now reads "as one advisory line naming
the tier, the row, the cell and the token with what it is" followed by the
same three kinds LLR-601 spells, and "each line says it is warn-only until
the row is rewritten". Every other clause is verbatim; its classes, cells
and opt-outs stay LLR-601's by reference, closed now that LLR-601 is.
Tests: `test_each_line_names_the_row_cell_token_and_what_it_is` (the
advisory half and its warn-only marker),
`test_the_traceability_check_warns_and_never_changes_its_exit` (the line's
"warn-only until the row is rewritten"), and slice 1's standing-view tests.

### TC-716 and TC-717: method and expected

TC-716's method adds the cases the tests now drive: a defined name
backticked alone, with spaces at the backticks' ends and in a dotted
identifier; a slash-joined list in prose, one holding a bare name, and the
same list inside backticks; a name joined to a hyphen or an angle bracket in
prose and in a backticked phrase, and a phrase's name with a space on each
side; a refusal and an advisory for each kind of token, written as its path
and as a shorter token; the merge's token one parent carries, then its
second occurrence; an index changing the inventory to hold an entry of five
elements and one of an unknown class, then a later index changing only a
registry. Its expected now states each of those outcomes, the merge in
progress (the inherited token passes, its second occurrence is refused),
each line's "what it is", the walk's line naming the commit, and the
inventory lines (by position for the five-element entry, by destination for
the unknown class) and none once the inventory is unchanged. TC-717's
method adds the advisory for each kind of token; its expected names what
each token is and that each line is warn-only. The evidence cells were
regenerated from the tags (`trace.py --regen-evidence`): TC-716's gains the
new repository test, and TC-717's was current.

**Row rule 3.** *LLR-601 within SR-157:* each token refusal is a finding
naming the at-fault row and cell, gating at its declared gate (the commit
hook and the merge slot). An inventory refusal names no spine row: it names
the at-fault entry of the shipped-file inventory, which LLR-203 (accepted
under SR-157 at the twenty-third sitting) declares, with its reason; SR-157's
acceptance takes a rule added at a declared site into its scope, and the
entry is the inventory's row. A sitting may read that as outside "row and
cell"; section 8, item 4. *LLR-602 within SR-157:* an advisory class that
never changes the exit code, as SR-157 states. *TC-716 within LLR-601 and
TC-717 within LLR-602:* each added clause of method and expected is one of
the row's sentences above; neither states an outcome its row does not.

**Red by breakage.** The behaviour existed, so each new assertion was
proved by a byte-exact breakage of the kit source, one test node, the source
restored in the same process and its digest checked (the scripts' `git
status` empty after each run). Run first over the tests as written, before
the commit, and again over the committed tests; the second run's lines:

| Breakage | Test | Failing assertion | Result |
|---|---|---|---|
| the glue rule applied outside backticks | `test_a_slash_joined_list...` | `assert [] == [('name', 'ru... 'RowLoader')]` | 1 failed in 0.21s |
| no glue rule inside a backticked phrase | `test_a_slash_joined_list...` | `assert [('name', 'ru... 'RowLoader')] == []` | 1 failed in 0.22s |
| a backticked identifier's end spaces kept | `test_a_defined_name_written_as_code...` | `AssertionError` naming the spaced backticked case and its first tier, `'SN'` | 1 failed in 0.21s |
| a path token's resolved path left out of its line | `test_each_line_names...` | `IF IF-001 Notes names the boundary file 'stack.ini', which only a design row may name; ...` | 1 failed in 0.21s |
| a defined name's code shape left out of its line | `test_each_line_names...` | `LLR LLR-001 Detail names 'run_scan', a name the scanned code defines, written as code; ...` | 1 failed in 0.22s |
| an entry the reader cannot read not refused | git `test_an_entry_the_inventory_refuses...` | `assert ["the index: ...s 'boundary'"] == ['the index: ...s 'boundary'"]` | 1 failed in 1.33s |
| the inventory's refusals judged whatever the commit changes | git `test_an_entry_the_inventory_refuses...` | `assert ['the index: ...s 'boundary'"] == []` | 1 failed in 2.91s |
<!-- fig: cmd="python D:/rt1028/s2/breakage.py (a scratch runner outside the repository): one byte-exact replace per row, one pytest node, restore" rev="66cce0941 (first run: f782326cf with the tests added)" -->

## 3. The system requirements (`0a716bba8`)

Each row is `Accepted`; each change is text only. The tables give every
phrase that changed, the accepted phrase beside the new one; every other
word of each cell is the accepted text, byte for byte, and no other cell of
the row moved. Each phrase is **reworded**: the file, module, function,
test or flag it named becomes what that thing is. No clause is removed. The
plan's carrier choices hold: "the stack profile" for the declared stack
file, "the scaffolder" for the bootstrap script, "the interface registry",
"the derived stage record".

**SR-036**

| Cell | Before | Now |
|---|---|---|
| rationale | bootstrap.py supplies the docs/kit-version stamp and --force (SR-011) | the scaffolder supplies the recorded kit-version stamp and its force-overwrite option (SR-011) |

**SR-046**

| Cell | Before | Now |
|---|---|---|
| rationale | declared once in docs/stack.ini rather than | declared once in the stack profile rather than |

**SR-151**

| Cell | Before | Now |
|---|---|---|
| rationale | the moment-to-tier table is docs/stack.ini [ci-tiers]; the pinning test is tests/test_ci_tier_declaration.py. | the moment-to-tier table is the CI-tiers section of the declared stack profile; the pinning test is a dedicated test of the shipped workflow's trigger tiers against that table. |

**SR-154**

| Cell | Before | Now |
|---|---|---|
| rationale | `docs/agents.toml`'s pair-rows and the `docs/agents-enabled` surface that turns managed selection on when it is present and holds at least one entry | the delivered agent registry's pair-rows and the declared consent surface that turns managed selection on when it is present and holds at least one entry |

**SR-162**

| Cell | Before | Now |
|---|---|---|
| rationale | even though `interfaces.toml` already carries a `signal` cell | even though the interface registry already carries a `signal` cell |
| acceptance criteria | joins the --strict failure set | joins the strict failure set |

**SR-166**

| Cell | Before | Now |
|---|---|---|
| rationale | tests/test_bootstrap.py drives bootstrap.py's MAPPING against the file lists a fresh scaffold must carry, and tests/test_dogfood_sync.py pins this repository's own instance | the scaffolder's own tests drive its shipped-file inventory against the file lists a fresh scaffold must carry, and the self-application sync tests pin this repository's own instance |

**SR-181**

| Cell | Before | Now |
|---|---|---|
| rationale | Ruled in docs/plans/2026-08-21-stage-unification-plan.md §4 and the operator's answer §6.1: | Ruled in the stage-unification plan of 2026-08-21, §4, and the operator's answer to it, §6.1: |
| rationale | and `docs/stage` records the derived phase exactly as `docs/gate` did. | and the derived stage record holds the derived phase exactly as the retired gate record did. |
| rationale | This row corrects a mis-trace: `derive_stage.phase_rule_findings` previously declared `Implements: SR-139`, crediting | This row corrects a mis-trace: the stage-derivation check's phase decrease rule previously declared that it realized SR-139, crediting |
| rationale | with a realization edge from a function that states a different obligation entirely | with a realization edge from a rule that states a different obligation entirely |
| rationale | this row states the obligation the function actually implements, and the function's declaration now points at it. | this row states the obligation the rule actually implements, and the rule's own declaration now points at it. |
| acceptance criteria | reported by `derive_stage.py` and not yet wired into any `--strict` exit. | reported by the stage-derivation check and not yet wired into any strict exit. |

**SR-182**

| Cell | Before | Now |
|---|---|---|
| acceptance criteria | (the current carrier: `docs/stack.ini` `[dupes-census]`) | (the current carrier: the duplicate-census section of the declared stack profile) |
| acceptance criteria | including under `--strict` | including on a strict run |

**Clause by clause, beyond the phrase.** SR-036: the three clauses
(deliberate diff-and-merge; the stamp and force overwrite from the
scaffolder, SR-011; the operator's call, aided by the skill) kept, the
second reworded. SR-046: the single declaration kept, now "in the stack
profile". SR-151: the carrier sentence kept, both carriers named by what
they are (its claim that no design or test row yet decomposes the row is
stale: section 8, item 1). SR-154: the declaration-and-consent half kept,
"turns managed selection on when it is present and holds at least one
entry" word for word, as the brief requires; nothing else in the row moved
(its re-acceptance by the twenty-first sitting stands for the rest). SR-162:
the rationale loses only the file name, the `signal` cell and its retired
clause untouched (WI-1105's); its acceptance criteria's flag is spelled as
the strict failure set (section 8, item 3). SR-166: the verification
sentence kept, its two test modules and the script's constant named as the
scaffolder's own tests, the shipped-file inventory and the self-application
sync tests. SR-181: every clause kept: the plan and the operator's answer
cited by name, date and section rather than path; the stage record and the
retired gate record; the mis-trace history, the rule now named as the
stage-derivation check's phase decrease rule; its acceptance criteria's
reporter and strict exit in words. SR-182: the carrier and the strict run
in words.

**Considered and kept** (not a code or file name under row rule 1, each a
judgement the coordinator may overrule): SR-154's and SR-162's `orphans=0`
(the traceability summary's count, as notation; the twenty-first sitting
re-accepted SR-154 with it); SR-154's `sn_refs` (the requirement's cell
name, vocabulary); SR-162's `signal` and `variable` (a cell and its value);
SR-181's `DevStg-LLReqs -> DevStg-Arch` (ladder labels); SR-046's acceptance
criteria's bare `python`, `python3` and `python.exe` (the runtime's own
command and executable, the obligation's subject, not a kit file).

**Row rule 3.** Every change is a rewording that keeps the obligation, so
no SR now asks more or less of its children or of its needs than it did:
no design row or test case under these eight is touched, and the acceptance
criteria changed in three rows (SR-162, SR-181, SR-182) change only how the
strict run and the carriers are named.

## 4. The component rows (`39b497e3a`, `d043b8d19`, `66cce0941`)

Off-spine and `Accepted`. Each notes cell listed member files or module
names; the files' component headers have held membership since WI-1021, so
each cell now states the component's responsibility in words, keeps its
boundary rules, and says its members are the files whose component headers
name it (plan 3.2, the brief). Each enumeration is restated by role, one for
one; each count in an enumeration (CMP-006's "ten", CMP-007's "8 check_*
lints", CMP-008's "5 plan_*", CMP-009's "7 remaining gen_*" and "6 traj_*")
leaves with the enumeration, since every one was stale against the headers
(eleven helper modules, fifteen lint checks, six planning modules, nine
generators, eight dashboard modules declare those components today) and
membership is what the headers now carry.

**CMP-006.** *Accepted* (the record's copy, before WI-1021): "The spine and
everything that decides whether it holds: spine_carrier, trace, trace_text,
spine_rules, check_trajectory, plan_coverage, migrate_carrier, wi_convert,
gen_arch_map. Ten modules of the shared helper package kitlib are owned
here: config.py, git.py, registry.py and __init__.py via LLR-181, ladder.py
via LLR-184, ... [the design rows that tagged them] ... Eight of the ten are
consumed across components by design and are declared on the shared-kernel
surface (docs/kernel-modules-allow): the package root, config, git,
registry, ladder, stage, evidence and spine. An import into them is not a
seam, ... IF-314 for secret_classes.py (check_privacy, agent_common),
IF-214 for observation.py's records (rejudge) and IF-315 for its atomic
write (coordinator_guard, kitlib/guard_hooks). kitlib/station.py (LLR-182,
CMP-008) and kitlib/verdict.py (...) stay off the kernel surface ...
[multi-membership advisories] ... gen_arch_map also carries a CMP-009 tag
through LLR-080 ...". *Before this slice* (WI-1021's drift, never
adjudicated): membership from the headers rather than the design rows' tags,
the multi-membership sentences gone, the seam rules as below. *Now*: the
cell in the registry. Against the text before this slice:

| Clause | Now |
|---|---|
| the spine and everything that decides whether it holds: nine module names | kept, each module by its role: the spine carrier module, the traceability check and its text rules, the spine rules, the trajectory check, the plan-coverage check, the carrier migration, the work-item conversion, the architecture-map generator |
| (added) | its members are the files whose component headers name it; the cell lists none (plan 3.2) |
| ten helper-package modules declare this component, by file name | reworded: the package's modules declare it in their headers too; the names and the count left to the headers (eleven today) |
| eight are consumed across components by design, declared on the shared-kernel surface (its file), named by stem | kept: "declared on the shared-kernel list", each module by its role |
| a reused file keeps one owner; an import into it is not a seam | kept verbatim |
| the other two have nameable consumers; IF-314 (two importers by name) and IF-315 (two importers by name), its CMP-008 requestor covering a third's import; IF-214 the records' medium | kept: "two others", each module and importer by its role (the credential-class table, the privacy floor, the coordinator's shared primitives; the observation record's atomic write, the coordinator guard, the guard's hook settings writer, the re-judging tool) |
| station and verdict declare CMP-008, stay off the kernel surface | kept: the lane station and the verdict record, two helper modules that declare CMP-008 |
| IF-093 and IF-175; other edges internal; one component per file | kept verbatim |

**CMP-007.** *Accepted:* "Every verdict a hook, CI job or gate run
consumes: check, check_privacy, subagent_gate, the 8 check_* lints, and the
shipped pre-commit/pre-push hooks." *Now:* "Every verdict a hook, CI job or
gate run consumes: the gate harness, the privacy floor, the subagent gate,
the standing lint checks, and the shipped commit and push hooks. Its
members are the files whose component headers name it; this cell lists
none." The responsibility kept verbatim; each member restated by role; the
count left to the headers; the membership pointer added.

**CMP-008.** *Accepted:* "The unattended coordinator end to end: the
agent_* family plus adjudicate_brief, the 5 plan_* round modules, dispatch,
handback, intake, integrate, lane, prompts, schedule, score_reviews,
spec_move, trunk_step." *Now:* the registry's cell: the agent modules (the
loop and its brief, policy, routing, session and shared-primitive
modules), the adjudication brief's composer, the planning round's modules,
the dispatcher, the hand-back, the intake, the integrator, the lane tool,
the prompt renderer, the scheduler, the review scorer, the spec mover and
the trunk step, and the membership pointer. Each kept by role, the count
left to the headers.

**CMP-009.** *Accepted:* "Everything a person or an adopting repo reads or
runs: bootstrap, run_menu, the 7 remaining gen_*, the 6 traj_* dashboard
modules, and the onboard/dev-setup templates." *Now:* "... the scaffolder,
the actions menu, the remaining view generators, the trajectory dashboard's
modules, and the onboarding and developer-setup launcher templates. Its
members are the files whose component headers name it; this cell lists
none."

`trace.py --strict` reports `components=4 component-findings=0` after each
commit; the component conformance pass reads the derivation record, which
did not move.

## 5. The interface rows and IF-247's body (`6971f63aa`)

Thirty-nine rows, all `Drafted` (IF-312, the one accepted interface row,
carries no token), so no act is owed. The notes and rationale cells named
modules, functions, constants, test modules, files, a flag and a git ref;
each phrase is reworded to what it names and every claim is kept (no clause
removed), the same way as the requirements. IF-220's `MERGE_HEAD` and
IF-247's output directory carried no token the check reads and were
reworded under row rule 1 all the same. Data cells are generated from
their contract bodies and were not edited, IF-247's aside (below).

**IF-022**

| Cell | Before | Now |
|---|---|---|
| notes | 9 kit scripts read docs/stack.ini directly (check, agent_common, dispatch, check_doc_refs, check_trajectory, integrate, run_menu, trunk_step, plus this row) | 9 kit scripts read the stack profile directly (the gate harness, the coordinator's shared primitives, the dispatcher, the documentation-reference check, the trajectory check, the integrator, the actions menu, the trunk step, plus this row's own reader) |

**IF-024**

| Cell | Before | Now |
|---|---|---|
| notes | the WI registry is read directly by gen_trajectory's own facade main() (this read stays local, unlike the docs/stage read it delegates to traj_parse, IF-052) | the WI registry is read directly by the trajectory dashboard's own facade entry point (this read stays local, unlike the derived stage read it delegates to the dashboard's parsing module, IF-052) |

**IF-025**

| Cell | Before | Now |
|---|---|---|
| notes | gen_arch_map.scan_inventory is the sole direct AST walker of the tree; check_doc_refs/check_trajectory/traj_parse consume | The architecture map's module-inventory scan is the sole direct syntax-tree walker of the tree; the documentation-reference check, the trajectory check and the dashboard's parsing module consume |

**IF-032**

| Cell | Before | Now |
|---|---|---|
| notes | `git` is not a party of its own | The git tool is not a party of its own |

**IF-035**

| Cell | Before | Now |
|---|---|---|
| notes | bootstrap (select_skills filtering on the SKILL.md frontmatter at scaffold time, then skill_copies materializing and inventorying the whole directory) and gen_skills_index (the INDEX.csv generator, and the fan-out drift check comparing the whole file set) | the scaffolder (its skill selection filtering on the skill entry document's front matter at scaffold time, then its skill copy materializing and inventorying the whole directory) and the skills-index generator (writing the skills index, and the fan-out drift check comparing the whole file set) |

**IF-038**

| Cell | Before | Now |
|---|---|---|
| notes | 9 kit scripts read docs/process.toml directly (agent_common, agent_loop, bootstrap, check_privacy, check_trajectory, dispatch, gen_arch_map, gen_okf, plus this row), and every downstream adopter authors their own dials (gate_policy, push, review_rounds, subagent_gate) | 9 kit scripts read the process settings directly (the coordinator's shared primitives, the agent loop, the scaffolder, the privacy floor, the trajectory check, the dispatcher, the architecture-map generator, the knowledge-bundle exporter, plus this row's own reader), and every downstream adopter authors their own dials (the gate policy, push, review-rounds and subagent-gate dials) |

**IF-045**

| Cell | Before | Now |
|---|---|---|
| notes | agent_route is the sole reader of the pair-row MODEL registry, but dispatch reads docs/agents-enabled DIRECTLY - its own bytes-and-lines parse, deciding whether routing is wired at all, with no call into agent_route - and migrate_carrier names the registry in its carrier table. agent_loop and plan_runner do call agent_route's load_registry/load_enabled/load_tag_rank API (a script-to-script seam, IF-044 and plan_runner's analogue) | the agent router is the sole reader of the pair-row MODEL registry, but the dispatcher reads the enable list DIRECTLY - its own bytes-and-lines parse, deciding whether routing is wired at all, with no call into the router - and the carrier migration names the registry in its carrier table. The agent loop and the planning round's runner do call the router's registry, enable-list and tag-rank readers (a script-to-script seam, IF-044 and the planning runner's analogue) |

**IF-047**

| Cell | Before | Now |
|---|---|---|
| notes | check_trajectory (_latest_critique_verdict), score_reviews (this row, read_scoreboard/record_round), kitlib/verdict (the round-file NAME grammar | the trajectory check (its latest-critique-verdict reader), the review scorer (this row, its scoreboard reader and its round recorder), the verdict record (the round-file NAME grammar |
| notes | gen_verdict_rollup (the same files, rendered for a human) and integrate (through kitlib/verdict, plus | the verdict rollup generator (the same files, rendered for a human) and the integrator (through the verdict record, plus |
| notes | agent_loop calls score_reviews.record_round rather than | The agent loop calls the review scorer's round recorder rather than |
| notes | is load-bearing too, and kitlib/verdict is its one home. | is load-bearing too, and the verdict record is its one home. |

**IF-049**

| Cell | Before | Now |
|---|---|---|
| notes | 9 kit scripts read docs/stack.ini directly | 9 kit scripts read the stack profile directly |

**IF-056**

| Cell | Before | Now |
|---|---|---|
| rationale | read SEPARATELY from schedule.py via IF-071 | read SEPARATELY from the scheduler via IF-071 |
| rationale | as IF-082 (traj_parse) / IF-083 (traj_views) / IF-084 (traj_status) | as IF-082 (the dashboard's parsing module) / IF-083 (its views module) / IF-084 (its status module) |

**IF-057**

| Cell | Before | Now |
|---|---|---|
| notes | the dual-plan round's critique/arbiter sessions and the operator, not a kit module (the agent_loop consumer seam is IF-060's to declare) | the dual-plan round's critique and arbiter sessions and the operator, not a kit module (the agent loop's consumer seam is IF-060's to declare) |
| notes | 11 kit scripts join interfaces.toml directly (baseline_snapshot, check_trajectory, gen_arch_map, gen_okf, gen_release_checklist, intake, migrate_carrier, plan_briefs, trace, traj_status, traj_views, plus this row) | 11 kit scripts join the interface registry directly (the acceptance-record snapshot, the trajectory check, the architecture-map generator, the knowledge-bundle exporter, the release-checklist generator, the intake, the carrier migration, the planning briefs, the traceability check, the dashboard's status and views modules, plus this row's own reader) |

**IF-059**

| Cell | Before | Now |
|---|---|---|
| notes | (agent_loop.run_dual_plan_round drives it in-process) | (the agent loop's dual-plan round drives it in-process) |
| notes | and interfaces.toml (11 readers, | and the interface registry (11 readers, |

**IF-060**

| Cell | Before | Now |
|---|---|---|
| notes | feeds the coordinator's record() call (agent_loop.run_dual_plan_round drives it in-process) | feeds the coordinator's recording call (the agent loop's dual-plan round drives it in-process) |

**IF-068**

| Cell | Before | Now |
|---|---|---|
| notes | this row's own read routes through agent_common.read_agent_loop_config rather than a bespoke parse, but docs/stack.ini remains | this row's own read routes through the coordinator's shared agent-loop settings reader rather than a bespoke parse, but the stack profile remains |

**IF-070**

| Cell | Before | Now |
|---|---|---|
| notes | the pytest-cov JSON is the run artifact the contract also names, and it is transient (check.py clears it before a covered run). check_coverage is the SOLE parser of the JSON content. check.py is deliberately NOT an endpoint here | the coverage plugin's JSON report is the run artifact the contract also names, and it is transient (the gate harness clears it before a covered run). The coverage check is the SOLE parser of the JSON content. The gate harness is deliberately NOT an endpoint here |
| notes | sent a coverage-format change to check.py on the strength | sent a coverage-format change to the gate harness on the strength |

**IF-071**

| Cell | Before | Now |
|---|---|---|
| rationale | distinct from the derivation-loader seam to check_trajectory (IF-056). The guarded `import schedule` has its ONE home in traj_parse.py (IF-085 is that module-level row) and traj_status/traj_panels read it as traj_parse.schedule; this row | distinct from the derivation-loader seam to the trajectory check (IF-056). The guarded import of the scheduler has its ONE home in the dashboard's parsing module (IF-085 is that module-level row), and the dashboard's status and panels modules read the scheduler through it; this row |
| rationale | The ordering is derived once in schedule.py, which IF-053 | The ordering is derived once in the scheduler, which IF-053 |

**IF-072**

| Cell | Before | Now |
|---|---|---|
| rationale | tests/test_dogfood_sync.py loads the file as its SCAFFOLD_OMISSIONS declaration, so | the self-application sync tests load the file as their declaration of scaffold omissions, so |
| notes | Every reader parses the file through kitlib.config.declared_absences, its one reading: check_doc_refs (read_declared_absences, which gen_arch_map also calls), trace (_declared_absences) and tests/test_dogfood_sync.py, which loads the file as its SCAFFOLD_OMISSIONS declaration through check_doc_refs' loader. check_vocab is NOT one: it carries the filename in a byte-scan inclusion set (TEXT_NAMES) and never parses | Every reader parses the file through the shared configuration readers' declared-absences reader, its one reading: the documentation-reference check (its own declared-absences loader, which the architecture-map generator also calls), the traceability check (its own declared-absences read) and the self-application sync tests, which load the file as their declaration of scaffold omissions through the documentation-reference check's loader. The vocabulary check is NOT one: it carries the filename in a byte-scan inclusion set and never parses |
| notes | check_need_form.py compares prose only, not a read. | The need-form check compares prose only, not a read. |

**IF-075**

| Cell | Before | Now |
|---|---|---|
| rationale | Split out of reaccept_lines rather than reimplemented | Split out of the re-acceptance line formatter rather than reimplemented |

**IF-079**

| Cell | Before | Now |
|---|---|---|
| notes | this row's own read_specs/spec_paths IS the format's definition module | this row's own spec-folder reader IS the format's definition module |

**IF-082**

| Cell | Before | Now |
|---|---|---|
| notes | gen_trajectory.py's decomposition moved the import, not the seam. Provides nothing across a component boundary: its only consumer is the gen_trajectory facade in the same CMP-009. | the trajectory dashboard's decomposition moved the import, not the seam. Provides nothing across a component boundary: its only consumer is the dashboard's facade in the same CMP-009. |

**IF-089**

| Cell | Before | Now |
|---|---|---|
| notes | the validator's one orphan/status engine; deferred import inside gap_census so the tick loop never pays it. | the validator's one orphan and status engine; the import is deferred inside the gap census so the tick loop never pays it. |

**IF-098**

| Cell | Before | Now |
|---|---|---|
| notes | declared in docs/stack.ini [generated]. | declared in the stack profile's [generated] section. |

**IF-102**

| Cell | Before | Now |
|---|---|---|
| notes | spine_carrier consumes nothing by design, the trace_text pattern: text in, rows out, with resolve()'s existence check the single deliberate exception | the spine carrier module consumes nothing by design, the pattern the traceability text rules follow: text in, rows out, with its carrier resolution's existence check the single deliberate exception |
| notes | the rejection of a shared _kitcommon: | the rejection of a shared common-helper module: |

**IF-112**

| Cell | Before | Now |
|---|---|---|
| notes | Existence checking is kitlib.spine.sn_all_ids, the one SN-id universe trace.py reads, | Existence checking is the spine vocabulary's need-id universe, the one the traceability check reads, |

**IF-115**

| Cell | Before | Now |
|---|---|---|
| notes | `ROUTED` names all eight shipped briefs with an assembler; `conflict` is retired, | The routed-brief table names all eight shipped briefs with an assembler; the conflict brief is retired, |

**IF-119**

| Cell | Before | Now |
|---|---|---|
| notes | this module is CMP-008 and spine_carrier is CMP-006. | this module is CMP-008 and the spine carrier module is CMP-006. |
| notes | The `# tag-rank:` line load_tag_rank parses | The `# tag-rank:` line the router's tag-rank reader parses |

**IF-124**

| Cell | Before | Now |
|---|---|---|
| notes | and baseline_snapshot is CMP-006 (LLR-173). | and the acceptance-record snapshot module is CMP-006 (LLR-173). |
| notes | the mirror invariant (check_trajectory.staged_snapshot_findings) proves | the mirror invariant (the trajectory check's staged-snapshot rule) proves |

**IF-129**

| Cell | Before | Now |
|---|---|---|
| notes | the cell classification split_changed_cells uses and adds the routed traced cells (record_rows.ROUTED_TRACED_CELLS), | the cell classification the changed-cell split uses and adds the routed traced cells (the row-by-row record's routed traced-cell set), |

**IF-132**

| Cell | Before | Now |
|---|---|---|
| rationale | the retired parse of docs/architecture.md's committed MODULE MAP block | the retired parse of the architecture document's committed MODULE MAP block |
| notes | and gen_arch_map straddles CMP-006/CMP-009 (LLR-080). Same scan_inventory seam as IF-131; | and the architecture-map generator straddles CMP-006/CMP-009 (LLR-080). Same module-inventory scan seam as IF-131; |

**IF-175**

| Cell | Before | Now |
|---|---|---|
| notes | work_tip peels only a refresh sitting on the tip because it feeds a reset --hard where one commit too far destroys work, while governing_rev walks through | the work-tip peel peels only a refresh sitting on the tip because it feeds a hard reset where one commit too far destroys work, while the governing-revision walk goes through |
| notes | are asked through governing_identity at that commit | are asked through the governing identity at that commit |
| notes | and score_reviews for the PHASE SPAN only - it holds a hard `from kitlib.verdict import declared_phases` so latest_phase_verdicts keys | and the review scorer for the PHASE SPAN only - it holds a hard import of the declared review phases so its latest-phase-verdicts reader keys |
| notes | not only through declared_phases: agent_loop's non-build phase set | not only through the declared-phases read: the agent loop's non-build phase set |
| notes | Off git every function answers None and | Off git every function answers none and |
| notes | format_scope records full, narrow or final review scope; gating_span admits | the scope formatter records full, narrow or final review scope; the gating-span rule admits |
| notes | with reviewer retention on and final_reviewer persisted, | with reviewer retention on and the final reviewer persisted, |
| notes | filing_refusal gives both filing and gate reading one invalid-evidence boundary. dispatch is also a requestor, | the filing refusal gives both filing and gate reading one invalid-evidence boundary. The dispatcher is also a requestor, |

**IF-216**

| Cell | Before | Now |
|---|---|---|
| notes | The writer reads the one policy rule, record_policy_problem, so | The writer reads the one policy rule, the record-policy check, so |

**IF-220**

| Cell | Before | Now |
|---|---|---|
| notes | trace.py reports it on the always-on integrity floor, and risk_acceptance_act returns no anchor with the reason. risk_acceptance_act reads the entries | the traceability check reports it on the always-on integrity floor, and the accepted-risk act reader returns no anchor with the reason. The accepted-risk act reader reads the entries |
| notes | identified by seq against its parent and against MERGE_HEAD during a merge, | identified by seq against its parent and, during a merge, against the commit being merged in, |

**IF-224**

| Cell | Before | Now |
|---|---|---|
| notes | trace is CMP-006 and agent_common is CMP-008. The imports are deferred: acceptance-brief rendering reads operator_accepts_spine, while a reservation reads trunk_name and parse_wi_id; trace paths outside | the traceability check is CMP-006 and the coordinator's shared primitives are CMP-008. The imports are deferred: acceptance-brief rendering reads the spine operator-acceptance predicate, while a reservation reads the trunk-name and work-item-id readers; the traceability check's paths outside |

**IF-227**

| Cell | Before | Now |
|---|---|---|
| notes | hands each need's entry to traj_views.need_assumption_block, which renders | hands each need's entry to the dashboard views' need-assumption block, which renders |

**IF-242**

| Cell | Before | Now |
|---|---|---|
| notes | one read of the claim-time copy through kitlib.git. The section itself comes from kitlib.registry.done_when_section, so | one read of the claim-time copy through the shared git helpers. The section itself comes from the work-registry reader's Done-when section reader, so |

**IF-247**

| Cell | Before | Now |
|---|---|---|
| notes | under the ignored out/ directory, | under the ignored output directory, |

**IF-256**

| Cell | Before | Now |
|---|---|---|
| notes | review_queue returns entry dictionaries with id, high_risk, fields, and raw operator value; it orders high-risk entries first then id, skips -000, reads an entry carrying reviewed as unseen | The review queue returns each entry with its id, its high-risk mark, its fields and its raw operator value; it orders high-risk entries first then by id, skips -000 entries, reads an entry carrying a reviewed mark as unseen |
| notes | for unparseable text. newly_overruled fails closed | for unparseable text. The newly-overruled reader fails closed |
| notes | does not parse. migrate_text raises ValueError for unparseable text | does not parse. The record migration raises a value error for unparseable text |
| notes | verdict-only change. record_path maps / to - | verdict-only change. The record-path mapping maps / to - |
| notes | has no record, and record_path raises ValueError naming the run | has no record, and the mapping raises a value error naming the run |

**IF-314**

| Cell | Before | Now |
|---|---|---|
| notes | pure data over re and typing with no sibling import, so the scaffolder may import it too. The requestors keep their public names (KEY_RE, TOKEN_RES, _SECRET_RES) as views built from the table. | pure data over the standard library's regular-expression and typing modules with no sibling import, so the scaffolder may import it too. The requestors keep their public pattern names as views built from the table. |

**IF-315**

| Cell | Before | Now |
|---|---|---|
| notes | The record writer's own call to write_atomic is part of IF-214. | The record writer's own call to the atomic write is part of IF-214. |

**Kept as written, stale** (rewording only; section 8, item 6): IF-132's
"the architecture-map generator straddles CMP-006/CMP-009 (LLR-080)" (the
generator's header declares CMP-006 alone since WI-1021), and the reader
counts in IF-022, IF-038, IF-049, IF-057, IF-059 and IF-068, not
re-counted.

**IF-247's contract body** (plan D9). The body named a full record's
fields by their keys, two of which (the runner's version field and the
governing-input digest field) are also names the session service and the
store module define, so the regenerated data cell carried two defined names
written as code. The body now names those two by what they hold: "the
runner's CLI version, the digest of its governing inputs"; the other keys
and the record are unchanged. Red first, with the body changed and the cell
not yet regenerated:

    check_trajectory: ERROR - 1 interface data cell(s) are not the form the body one file states for each; `trace.py --strict` lists every one in docs/test/report.md, and `trace.py --regen-forms` writes them
    FAIL  contract-handover  the index: IF-247 (stale): data cell is not the form its body in 'project-trajectory/scripts/session_keep.py' states; the cell is generated from the body: run `trace.py --regen-forms` and stage the registry
<!-- fig: cmd="python project-trajectory/scripts/check_trajectory.py --root . --strict; python project-trajectory/scripts/check.py --contract-handover (the body staged alone)" rev="d043b8d19 with the body changed" -->

(exit 1 each). `trace.py --root . --regen-forms` then printed `trace:
forms regenerated for IF-247`, and both pass. The standing list's two IF-247
lines (`cli_version` and `governing_hash`, each "containing an underscore")
are gone. The interface reference view regenerated with it. The shipped
module changed, so `RESYNC_PACK.md` carries a second entry, anchored at
`f782326cf`: a docstring-only change, nothing to do beyond the overwrite.

## 6. The standing list by tier, before and after

The traceability check's standing list (`row_text_gate.standing_findings`
over the working tree, counted by tier, class and cell):

| Tier | At the base `f782326cf`: rows / tokens | Classes (source / name / boundary) | Cells | Now: rows / tokens |
|---|---:|---|---|---:|
| SN | 0 / 0 | — | — | 0 / 0 |
| SR | 8 / 10 | 3 / 1 / 6 | rationale 8, acceptance criteria 2 | **0 / 0** |
| LLR | 121 / 464 | 58 / 406 / (admitted) | detail 444, rationale 18, title 2 | 121 / 464 |
| IF | 39 / 72 | 8 / 56 / 8 | notes 66, rationale 4, data 2 | **0 / 0** |
| CMP | 1 / 12 | 12 / 0 / 0 | notes 12 | **0 / 0** |
| All | 169 / 558 | | | 121 / 464 |
<!-- fig: cmd="python D:/rt1028/s1/standing.py project-trajectory/scripts ." rev="f782326cf (before); 66cce0941 (now)" -->

What stays is the design tier, slices 3 to 5's, with LLR-050, LLR-157 and
LLR-159 left for their re-cut on trunk (D6). `trace.py --root . --strict`
at `66cce0941`: exit 0, the console's no-code line `WARNING (advisory): ... +454 more no-code advisory(ies) in the report (464 in all)` (558 at the base) and `Traceability: SN=31 SR=141 LLR=388 TC=466 orphans=0 integrity=0 verified-mechanized=134 verified-demonstrated=7 verified-vouched=0 drafts=4 budgets=4 budget-findings=0 components=4 component-findings=0 interfaces=241 interface-findings=0 ac-advisories=1 paraphrase-advisories=1`; `check_trajectory.py --root . --strict`: exit 0, `check_trajectory: clean (1103 work item(s), 979 done (89%), 37 cancelled, graph acyclic).` Both exited 0 before every commit of the slice, and the hook's `row-text-no-code` step read `ok` on each. The derived stage reads `drafts=4` while the four returned rows wait for their sitting.

## 7. The tests run

`-n 6`, `--basetemp` under `D:/rt1028/s2/`. Each commit ran the modules its
change reaches, with the whole-tree modules (import layers, the size and
complexity ratchets, dogfood sync) where it could reach them; the final
union ran them all over the last tree:

- `4136664fd` (the returned rows): the two no-code modules (TC-716 and
  TC-717), dogfood sync, the import-layer, size and complexity ratchets, the
  trace rules, the design-row trace cells and the stage ladder: `191
  passed, 1 skipped in 98.72s (0:01:38)`; the in-process module alone after
  the formatter re-wrapped it, `20 passed in 1.18s`. The hook's first
  attempt failed its format step on the new test's long tuples
  (`ruff format`); reformatted, it passed.
- `0a716bba8` (the SRs): the modules that read the live registries' text
  (dogfood sync, trace rules, rule sync, hats, the external frame, the frame
  system, the CSV header, the stage ladder, the design-row trace cells, seam
  resolution, the trace briefs) and the three ratchets: `379 passed, 1
  skipped in 92.99s (0:01:32)`.
- `39b497e3a` (the component rows): component headers, the component view,
  the trajectory architecture pass, the owner-component and acceptance
  record modules, the trajectory staged rules, role home, the dashboard
  views, dogfood sync and the three ratchets: `420 passed, 1 skipped in
  108.08s (0:01:48)`. `d043b8d19` changed one sentence of the same cell;
  its hook ran `trace.py` and the trajectory check over it.
- `6971f63aa` (the interface rows and IF-247's body): every test module
  importing or naming the retained-session store (the store, the session
  service, accounts, the adjudicator token, the baseline snapshot, the
  blackout window, bootstrap, the coordinator's act, adjudication and
  guard, disputes, the Done-when blessing, the hooks-on routes, usage
  ingest, the verdict record), the contract home, the interface trace, the
  owner component, seam resolution, dogfood sync, the RESYNC pack and its
  check, the kit-path invariant and the three ratchets: `1489 passed, 1 skipped in 1170.21s (0:19:30)`.
- `66cce0941` (the component rows' roles): the component headers, the component view, the trajectory architecture pass and dogfood sync, `244 passed, 1 skipped in 19.44s`.
- The final union at `66cce0941`: the modules every commit above reached and section 10.2 of the plan names, run together over the final tree (the two no-code modules, dogfood sync, the three ratchets, the trace rules, the design-row trace cells, the stage ladder, rule sync, hats, the external frame, the frame system, the CSV header, seam resolution, the trace briefs, component headers, the component view, the trajectory architecture pass, the owner component, the acceptance record, the trajectory staged rules, role home, the dashboard views, the contract home, the interface trace, the RESYNC pack and its check, the kit-path invariant, the mapping-purpose modules, profile, trace, the check harness, the pre-commit hook, text then act, prompts, the decomposition rubric, the guardrails payload and the retained-session store; 40 modules): `1443 passed, 3 skipped in 428.77s (0:07:08)`.
- `scripts/check_resync.py --root .`: `check_resync: OK, 1 shipped path(s) changed; entry anchored at f782326cfdd8ac1f80e46f9b2cfecb7de08e311f`
- `check_docs.py --root .`: `check_docs: OK - 3844 doc(s), 3900 intra-repo link(s), 0 broken.` (with this record in the tree)
- `run_menu.py smoke`, once, at `66cce0941`: exit 0; the console's no-code line `... +454 more no-code advisory(ies) in the report (464 in all)`; `Traceability: SN=31 SR=141 LLR=388 TC=466 orphans=0 integrity=0 ... drafts=4 ... components=4 component-findings=0 interfaces=241 interface-findings=0 ac-advisories=1 paraphrase-advisories=1`; `check_trajectory: clean (1103 work item(s), 979 done (89%), 37 cancelled, graph acyclic).`; `check_docs: OK - 3844 doc(s), 3900 intra-repo link(s), 0 broken.`; `check_resync: OK, 1 shipped path(s) changed; entry anchored at f782326cfdd8ac1f80e46f9b2cfecb7de08e311f`; the tier `4285 passed, 3 skipped, 15 warnings in 111.86s (0:01:51)` (membership 4288, unchanged from slice 1 and under `max-tests = 4405`: this slice's one new test is in the slow repository module, so no re-stamp) and the report-only CPU line (`smoke budget: CPU 685.0 s vs 540 s cpu-seconds; wall 112.4 s vs 600 s wall-seconds`), which the checks do not fail on. The record's commit adds only this file.
<!-- fig: cmd="python -m pytest -q -n 6 <the modules named>" rev="each commit's tree, as named" -->
<!-- fig: cmd="python project-trajectory/scripts/run_menu.py smoke" rev="66cce0941" -->

## 8. Found, not fixed, and for the coordinator

1. **SR-151's rationale is stale.** Its carrier sentence says it is
   recorded "while the row is undecomposed (no design or test row yet
   exists to hold the binding)"; LLR-190, and TC-185 verifying SR-151 and
   LLR-190, now do. Reworded, not removed (a removal is a ruling's): the
   sitting may return the row for it. Owed, if the coordinator rules it: the
   clause dropped, or SR-151 filed with WI-1018's stale-meaning cases.
2. **The check admits a module's stem written as code.** Class (a) needs a
   file's path or basename with its suffix and class (b) a name a module
   defines, so `check_privacy` or `score_reviews` (a module, no `.py`)
   passes the mechanical check. CMP-007 to CMP-009 carried such stems, and
   so do design rows; slices 3 to 5 scrub them by hand under row rule 1.
   Whether the check should read a source file's stem as a name, refused
   when written as code like any defined name (so `check_privacy` would be,
   and the bare words `trace` or `lane` would not), is a design call for a
   later row.
3. **SR-162's acceptance criteria lose a flag**, beyond the brief's "remove
   only the file name from its rationale": "the --strict failure set" now
   reads "the strict failure set", under row rule 1 (a re-acceptance is per
   row, and the sitting would read the flag). Revert it if the brief's
   letter governs.
4. **LLR-601's inventory refusal against SR-157's "row and cell".** Section
   2's rule-3 argument: the entry is the inventory's row and the refusal
   names it with its reason. If the sitting reads SR-157 as spine rows only,
   the refusal's parent is SR-163 (inventory integrity), which LLR-276's
   gating malformed-entry class already serves at the mapping-purpose report.
   *Ruled (section 10, item 4): LLR-601 cites SR-163 beside SR-157.*
5. **LLR-601 does not state one refusal the shell makes**: a judged tree
   whose own inventory module holds no literal list reads `<tree>: <module>
   does not read as the shipped-file inventory's literal list` and fails.
   No test drives it. Left as it is: the sitting's questions did not reach
   it, and stating it owes a test (a later slice, or a trunk row). *Noted
   by the coordinator (section 10, item 5), with item 2; no change now.*
6. **Stale claims kept in reworded interface rows**: IF-132's straddle
   (above), and the reader counts the plan did not re-count. Drafted rows,
   owing no act; for the interface rows' own next pass.
7. **IF-247's contract no longer names two keys.** The data cell now says
   what the two fields hold, not their keys; a reader of the format learns
   the keys from the module (and when each is written from LLR-270). No
   other consumer reads the format (its notes: per-clone runtime state).
8. **Membership counts were stale in all four component rows** (section 4).
   Leaving membership to the headers retires the counts with the lists;
   CMP-006's "ten" went in `d043b8d19` for the same reason.

## 9. Rows amended and acts owed

- **First acceptance, `Drafted`, phase 6** (`4136664fd`): LLR-601,
  LLR-602, TC-716 and TC-717, the twenty-third sitting's returns, with
  their parent chain (SR-157, `Accepted`, unchanged; and SR-163, also
  `Accepted` and unchanged, for LLR-601 and TC-716 since the rulings'
  commit, section 10). Owed: their first acceptance at this slice's
  sitting.
- **Amended, `Accepted`, now drifting** (`0a716bba8`): SR-036
  (`rationale`), SR-046 (`rationale`), SR-151 (`rationale`), SR-154
  (`rationale`), SR-162 (`rationale`, `acceptance_criteria`), SR-166
  (`rationale`), SR-181 (`rationale`, `acceptance_criteria`), SR-182
  (`acceptance_criteria`). Owed: each one's re-acceptance (the amendment
  act). `docs/ratify/CURRENT.md` lists ten chains, all "waiting for
  automated adjudication": SR-036, SR-046, SR-151, SR-154, SR-157 (the four
  returned rows), SR-162, SR-163 (LLR-601 and TC-716, since the rulings'
  commit), SR-166, SR-181 and SR-182.
- **Off-spine, `Accepted`, drifting**: CMP-006, CMP-007, CMP-008 and
  CMP-009 (`notes`); CMP-006's drift since WI-1021 rides the same rows.
  The plan (3.2) re-anchors them after this slice's review and merge with
  `intake.py snapshot --reaccepts CMP-006,CMP-007,CMP-008,CMP-009`.
  **Checked against the machinery:** the snapshot act compares the
  component tier (`components.toml`, the `CMP-ID` column) and resolves a
  `CMP-` id to that registry, so the re-acceptance copies the four rows
  alone, leaving every other drifted row (IF-312) owed; the components'
  rung is `DevStg-Arch`, which the operator-acceptance dial
  (`DevStg-Boundary`) releases, so the merge slot's held-rung rule does
  not refuse the act. **But no sitting can judge the four:** the
  adjudication brief shows no off-spine row, so a sitting asked for them
  alone composes nothing (the queue-drill hand-off's note on IF-312 and
  CMP-006). The act would re-anchor text no adjudicator read. **Ruled
  (section 10, item 1): the act is NOT taken.** The four rows stay
  drifted and owed, beside IF-312's and CMP-006's earlier drift; the
  coordinator records the growing off-spine drift in the hand-off.
- **Interface rows**: thirty-nine `Drafted` rows reworded, IF-247's data
  regenerated; none owes an act.
- **Not amended**: every design row but LLR-601 and LLR-602, every test
  case but TC-716 and TC-717.

No id was minted; the watermark did not move. No status moved, no snapshot
taken, no decision record written.

## 10. The coordinator's rulings (2026-12-02)

Given on sections 8 and 9 over `834bf70d8`; applied in the commit carrying
this section.

1. **The component rows' re-anchoring act: not taken.** No sitting can be
   shown an off-spine row, so the act would re-anchor text no adjudicator
   read, which the act's guidance calls laundering. CMP-006 to CMP-009 stay
   drifted and owed beside IF-312's and CMP-006's earlier drift; the
   coordinator records the growing off-spine drift in the hand-off
   (section 9 says so).
2. **SR-151's rationale reworded, not removed** (section 8, item 1):
   accepted; the sitting judges it.
3. **SR-162's flag spelled in words** (section 8, item 3): accepted; row
   rule 1 governs the whole row once a sitting re-judges it. Its `signal`
   clause stays WI-1105's.
4. **`orphans=0` and the runtime's command names left** (section 3):
   accepted.
5. **LLR-601 cites SR-163 beside SR-157.** Its inventory-entry refusal
   enforces SR-163's inventory integrity at commit time, as LLR-203 cites
   both. LLR-601's `sr_refs` now read SR-157 and SR-163. TC-716, which
   verifies LLR-601, follows as TC-718 did in slice 1 (its section 9, item
   4: TC-718 cited SR-157 once LLR-203 did): its `verifies` now read SR-157,
   SR-163 and LLR-601. No text cell moved. The rule-3 checks, both ways:
   - *LLR-601 within SR-157:* unchanged from section 2: each token refusal
     is a row-and-cell-attributed finding gating at its declared gate. The
     inventory-entry refusal no longer leans on SR-157's "row and cell"; it
     is SR-163's.
   - *LLR-601 within SR-163:* SR-163 reports, under the declared
     warning-to-gating policy, stale inventory entries among its classes;
     an entry the inventory's reader refuses (malformed, or of an unknown
     class) is an inventory declaration that maps nothing, the gating
     malformed-entry class LLR-276 puts under SR-163. LLR-601 refuses such an
     entry only at a commit that changes the inventory, which is that gate
     class applied where the entry is written: it refuses no warn-class
     finding (an unmapped file, an unresolved reference) and changes nothing
     the mapping-purpose report decides, so it neither exceeds nor
     contradicts SR-163. Its token classes do not lean on SR-163, which they
     never served.
   - *SR-157 within its children:* the no-code rule stays decomposed into
     its input (LLR-203's class), its commit refusal (LLR-601) and its
     standing list (LLR-602). *SR-163 within its children:* LLR-203 (the
     inventory and its arms), LLR-275 (the independent package walk) and
     LLR-276 (the finding classes and the policy) as before, and now
     LLR-601's commit-time refusal of an entry the reader refuses; none of
     them asks SR-163 for more than its stated classes.
   - *TC-716 within LLR-601 and its SRs:* its inventory cases (the tree's
     own inventory deciding the class, the unknown-class and five-element
     entries refused when the inventory changes, none when it does not) are
     LLR-601's SR-163 clauses; its token, git-read, opt-out and wiring cases
     are its SR-157 clauses. It states nothing beyond LLR-601.
   - The views regenerated: the acceptance brief now shows LLR-601 and
     TC-716 in SR-163's chain too (ten chains waiting for automated
     adjudication).
6. **The module-stem gap and the unstated non-literal-inventory refusal**
   (section 8, items 2 and 5): noted, no change now; both stay in section 8.
7. **Membership left to the headers; the interface notes reworded only**
   (section 8, items 6 to 8): accepted as built, their stale claims kept in
   section 8.

**The runs** (no code changed, so no smoke run). `check_docs: OK - 3844
doc(s), 3900 intra-repo link(s), 0 broken.`; `trace.py --root . --strict`
exit 0 (`Traceability: SN=31 SR=141 LLR=388 TC=466 orphans=0 integrity=0
... drafts=4 ... interfaces=241 interface-findings=0`, the standing list
unchanged at 464 in all); `check_trajectory: clean (1103 work item(s), 979
done (89%), 37 cancelled, graph acyclic).`; the modules holding TC-716's
tests, `41 passed in 26.83s`.
<!-- fig: cmd="check_docs.py --root .; trace.py --root . --strict; check_trajectory.py --root . --strict; python -m pytest -q -n 6 tests/test_no_code_row_text.py tests/test_no_code_row_text_git.py" rev="834bf70d8 with the rulings applied" -->

## 11. Review

One round over `f782326cf..82f1042bd`: OpenAI Sol (low) in two halves (the code; the registries, documents and this record) and Gemini Neon (low) on the prose and requirement text with SR-157, SR-163 and the twenty-third sitting's verdict appended. All three `APPROVE findings=0`. The plan was written by the Antigravity CLI planner (Gemini Neon at high effort) and answered by the coordinator; the build was a Claude builder's.
