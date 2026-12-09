# WI-1141: the build record

TC-751 drives the kit copy's precedence over a distinct agent copy and
states the brief's content as a closed condition: the answer to the
forty-first sitting's return of TC-751 (WI-1140, the verdict
`docs/reviews/wi-1140-adjudicate-41st-sitting/001-ADJUDICATE-ed8939a.md`).
Built on `maint/wi-1141` from the spec alone (`planmode = "none"`: its
Context settles each of the four points) at `4f4c45e5c`, with the commit
hooks on. No id was minted, no status moved, no snapshot was taken in the
worktree, no code changed, and there is no decisions record: every choice
is the spec's or the brief's, or stated in the row.

## 1. The commits

| # | Commit | What changed |
|---|---|---|
| 1 | `6b0ab02e5` | The tests (one new, two strengthened, `tests/test_audit.py`), TC-751's `method` and `expected` (text only, `Drafted`), its `evidence` regenerated from the tags (`trace.py --root . --regen-evidence`), and the regenerated views (`trunk_step.py --root . --regen`: `PROJECT_STATE.html`, `docs/open-items.html`, `docs/ratify/CURRENT.md`, `docs/stage`). |
| 2 | `79f5c5058` | This record, the spec's Deliverable, the spec moved to `docs/archive/work/complete/` with its specref cleared, and the log fragment. |
| 3 | the commit after it | Review round 1's fix (section 10): the new test writes its own kit copy, distinct from the three agent copies, and patches the composer to it; this record, the Deliverable and the log fragment updated to match. |

No shipped path changed, so there is no RESYNC entry, and `check_resync`
asks for none (`check_resync: OK, no shipped path changed (base
4f4c45e5c09fb5b16a94dbeb75bdc19e1741c3c2)`).

## 2. The tests: one per point, each passing on the code as it is

The four points, as the spec's Context states them, each driven in
`tests/test_audit.py`; each passed on the code as it is before any
breakage (`3 passed, 35 deselected in 9.37s`, the three tests touched,
section 8; after review round 1's fix to the first, `3 passed, 35
deselected in 10.44s`).

| Point | Test | What it asserts |
|---|---|---|
| 1. The kit copy's precedence | `test_with_the_kit_copy_present_no_agent_copy_is_carried` (new, `Implements: TC-751`) | With the kit's copy present (the test writes it into a temporary kit tree, the skill plus the line `This copy is the kit's.`, and patches the composer's kit copy to it; review round 1) and a distinct copy in each of the Claude, generic agents' and Gemini folders (`_copies(root, AGENT_ORDER)`, each copy the skill plus a line naming its folder), the brief carries no agent copy (`_carried(root, bundle) == []`) and the kit's copy's own line exactly once. |
| 2. The brief's content as a closed condition | `test_the_arch_judgement_launches_one_session_and_files_its_findings` (one assertion added) | The brief carries the skill's text verbatim (existing), and in it the rubric's path (existing), the anchor ids, `A1 to A8` and `B1 to B4` (added, beside the existing `citing its anchors by id`), the ranking instruction and the spine rule (existing). No run outcome is asserted. |
| 3. The shared rules | the same test | `its shared rules and its architecture procedure` in the brief (existing; the row now states it). |
| 4. The refusal's copies | `test_a_brief_reads_an_agent_copy_and_refuses_with_no_skill` (strengthened) | The refusal names the kit's copy and each of the three agent copies, the folders now taken from the test's own fixed order (`AGENT_ORDER`) instead of the module's tuple, so a composer that tries fewer folders fails it. |

`AGENT_ORDER` is defined in the copy-order section below the refusal test;
the test reads it at call time, as a module global.

## 3. The breakage runs

Each by `D:/rt1141/breakage.py` (a byte-exact replace of one line, the one
test run, the bytes restored, `git status --porcelain
--untracked-files=all` compared with the status before), over the base
code with the first commit's test file; case (a) again after review round
1's fix to its test (section 10), the line below that run's.

<!-- fig: cmd="python -I D:/rt1141/breakage.py D:/ai-template-wt-wi1141" rev="4f4c45e5c + the first commit's tests/test_audit.py, 2026-12-09; case (a): python -I D:/rt1141/breakage.py D:/ai-template-wt-wi1141 a, rev 79f5c5058 + round 1's tests/test_audit.py" -->

```text
== (a) point 1: the agent folders are tried before the kit's copy (project-trajectory/scripts/audit_session.py)
   replace: 'for path in tried:' -> 'for path in tried[1:] + tried[:1]:'
   E       AssertionError: assert ['.claude/skills'] == []
   E         
   E         Left contains one more item: '.claude/skills'
   1 failed in 0.54s
   exit 1; git status unchanged: True
== (b) point 2: the carried skill stops before its architecture procedure (project-trajectory/scripts/audit_session.py)
   replace: 'return _body(path.read_text(encoding="utf-8")), None' -> 'return _body(path.read_text(encoding="utf-8")).split("**The architecture procedure")[0], None'
   E       AssertionError: assert 'docs/rubrics/architecture-decomposition.md' in 'You are the independent critic the on-demand audit launched for its architecture part. ...
   1 failed in 5.49s
   exit 1; git status unchanged: True
== (c) point 2: the skill's text no longer gives the rubric's path (project-trajectory/skills/audit-critique/SKILL.md)
   replace: 'against `docs/rubrics/architecture-decomposition.md`, citing' -> 'against the decomposition rubric, citing'
   E       AssertionError: assert 'docs/rubrics/architecture-decomposition.md' in 'You are the independent critic the on-demand audit launched for its architecture part. ...
   1 failed in 5.44s
   exit 1; git status unchanged: True
== (d) point 2: the skill's text no longer gives the anchor ids (project-trajectory/skills/audit-critique/SKILL.md)
   replace: 'citing its anchors by id (A1 to A8 for what good decomposition is, B1 to B4 for its failure patterns);' -> 'citing its anchors by id;'
   E       AssertionError: assert ('A1 to A8' in 'You are the independent critic the on-demand audit launched for its architecture part. Follow the skill below, its sh... ...
   1 failed in 5.30s
   exit 1; git status unchanged: True
== (e) point 2: the skill's text no longer gives the ranking instruction (project-trajectory/skills/audit-critique/SKILL.md)
   replace: '3. Rank the components by what a refactor would gain,' -> '3. Order the components by what a refactor would gain,'
   E       AssertionError: assert 'Rank the components by what a refactor would gain' in 'You are the independent critic the on-demand audit launched for its architecture ...
   1 failed in 5.45s
   exit 1; git status unchanged: True
== (f) point 2: the skill's text no longer gives the spine rule (project-trajectory/skills/audit-critique/SKILL.md)
   replace: '2. **Write nothing to the spine.**' -> '2. **Leave the spine as it is.**'
   E       AssertionError: assert 'Write nothing to the spine' in 'You are the independent critic the on-demand audit launched for its architecture part. Follow the skill ...
   1 failed in 5.39s
   exit 1; git status unchanged: True
== (g) point 3: the brief asks for the architecture procedure alone (project-trajectory/scripts/audit_session.py)
   replace: '"architecture part. Follow the skill below, its shared rules and its "' -> '"architecture part. Follow the skill below and its "'
   E       AssertionError: assert 'its shared rules and its architecture procedure' in 'You are the independent critic the on-demand audit launched for its architecture p ...
   1 failed in 5.43s
   exit 1; git status unchanged: True
== (h) point 4: the Gemini folder's copy is not tried (project-trajectory/scripts/audit_session.py)
   replace: 'AGENT_SKILL_DIRS = (".claude/skills", ".agents/skills", ".gemini/skills")' -> 'AGENT_SKILL_DIRS = (".claude/skills", ".agents/skills")'
   E           AssertionError: WindowsPath('D:/rt1141/pt/brk/test_a_brief_reads_an_agent_co0/repo/.gemini/skills/audit-critique/SKILL.md')
   E           assert 'D:/rt1141/pt/brk/test_a_brief_reads_an_agent_co0/repo/.gemini/skills/audit-critique/SKILL.md' in "the audit-critique skill cannot be read at D:/rt1 ...
   E            +  where 'D:/rt1141/pt/brk/test_a_brief_reads_an_agent_co0/repo/.gemini/skills/audit-critique/SKILL.md' = as_posix()
   1 failed in 2.72s
   exit 1; git status unchanged: True
== (i) point 4: the refusal drops the kit's copy (project-trajectory/scripts/audit_session.py)
   replace: 'SKILL, ", ".join(p.as_posix() for p in tried)' -> 'SKILL, ", ".join(p.as_posix() for p in tried[1:])'
   E           AssertionError: WindowsPath('D:/rt1141/pt/brk/test_a_brief_reads_an_agent_co0/absent/SKILL.md')
   E           assert 'D:/rt1141/pt/brk/test_a_brief_reads_an_agent_co0/absent/SKILL.md' in "the audit-critique skill cannot be read at D:/rt1141/pt/brk/test_a_brief_read ...
   E            +  where 'D:/rt1141/pt/brk/test_a_brief_reads_an_agent_co0/absent/SKILL.md' = as_posix()
   1 failed in 2.33s
   exit 1; git status unchanged: True
```

(a) proves point 1: the reorder the brief names, the agent folders tried
before the kit's copy (`tried[1:] + tried[:1]` keeps the folders' own
order). (b) to (f) prove point 2: (b) is a code breakage, the carried skill
cut before its architecture procedure, which fails at the condition's first
clause (the rubric's path); (c) to (f) break one line of the shipped skill
each, so the brief still carries the skill's text verbatim (the test reads
the same file) but that text no longer gives the rubric's path, the anchor
ids, the ranking instruction or the spine rule, and the matching assertion
fails. A breakage of the composing code alone cannot drop one of those
phrases while the brief stays verbatim, which is why the skill's line is
the one-line breakage for each clause. (g) proves point 3. (h) and (i)
prove point 4: (h) drops the Gemini folder from the copies tried, (i) drops
the kit's copy from the refusal's list.

The old form of point 4's assertion (the folders read from the module's own
tuple) passes under breakage (h): at the base, in the throwaway clone
before the first commit's diff was applied, with (h) applied,
`tests/test_audit.py::test_a_brief_reads_an_agent_copy_and_refuses_with_no_skill`
gave `1 passed in 13.58s`, the file then restored. The strengthened form
fails under it ((h) above).
<!-- fig: cmd="python -m pytest tests/test_audit.py::test_a_brief_reads_an_agent_copy_and_refuses_with_no_skill -q -p no:cacheprovider (in D:/rt1141/dry, breakage (h) applied)" rev="4f4c45e5c, 2026-12-09" -->

## 4. The rows: the before and after text of each changed cell

Generated from the registries at `4f4c45e5c` (before) and the first
commit, `6b0ab02e5` (after), by a scratch reader (`D:/rt1141/before_after.py`).
The `evidence` cell, regenerated from the tests' `Implements:` tags, is
given as the tests it gained and lost.

#### TC-751

- **evidence** (regenerated from the tags): gained `tests/test_audit.py::test_with_the_kit_copy_present_no_agent_copy_is_carried`; lost none
- **expected**
  - before: One session is launched, exit 0; its brief carries the skill's text verbatim, and with it the rubric, the anchors cited by id, the components ranked by what a refactor would gain and the spine left unchanged, asks for its architecture procedure, names the findings bundle and the architecture map by their paths and carries the bundle's reading; each of the skill's rules appears in the brief only as often as in the skill, and not at all in the composing module; the brief and the answer are in the bundle; and the two work items are queued, the open-item brief minting a pending open item the second work item waits on. With no readable copy of the skill the brief is refused naming the copies tried, and the arch part exits 2 naming the skill, launching no session and writing no brief; an agent's copy is read when the kit's is absent; with the kit's copy absent and all three agent copies present the brief carries the Claude folder's copy alone; with that copy absent, not valid text or a folder, it carries the generic agents' alone; and with that one also removed, the Gemini folder's. The 20,000-character reading is carried whole with no cut marker; the 20,001-character one is carried as its first 20,000 characters followed by the cut marker; and the brief names the whole file either way.
  - after: One session is launched, exit 0; its brief carries the skill's text verbatim, and in it the rubric's path and the identifiers of its anchors, the instruction to rank the components by what a refactor would gain and the rule that leaves the spine unchanged; the brief asks the session to follow the skill's shared rules and its architecture procedure, names the findings bundle and the architecture map by their paths and carries the bundle's reading; each of the skill's rules appears in the brief only as often as in the skill, and not at all in the composing module; the brief and the answer are in the bundle; and the two work items are queued, the open-item brief minting a pending open item the second work item waits on. With no readable copy of the skill the brief is refused naming the kit's copy and each of the Claude, generic agents' and Gemini folders' copies, and the arch part exits 2 naming the skill, launching no session and writing no brief; an agent's copy is read when the kit's is absent; with the kit's copy present and a distinct copy in each of the three agent folders the brief carries the kit's copy alone; with the kit's copy absent and all three agent copies present it carries the Claude folder's copy alone; with that copy absent, not valid text or a folder, it carries the generic agents' alone; and with that one also removed, the Gemini folder's. The 20,000-character reading is carried whole with no cut marker; the 20,001-character one is carried as its first 20,000 characters followed by the cut marker; and the brief names the whole file either way.
- **method**
  - before: Run the arch part over a committed repository whose enabled route runs a stand-in agent that records its brief and answers with a dispositions section of two candidate work items, one carrying an open-item brief. With no readable copy of the skill, compose the brief and run the arch part over a committed repository with an enabled route, then compose the brief with an agent's copy of the skill in the repository. With the kit's copy absent and a distinct copy in each of the Claude, generic agents' and Gemini skill folders, compose the brief; then, with copies in the generic agents' and Gemini folders only, compose it with the Claude folder's copy absent, with one that is not valid text, and with a folder in its place, and once more with the generic agents' copy removed. Compose the brief over a findings bundle whose reading is exactly 20,000 characters long, then over one of 20,001 characters. Count the skill's rules in the brief and in the module composing it.
  - after: Run the arch part over a committed repository whose enabled route runs a stand-in agent that records its brief and answers with a dispositions section of two candidate work items, one carrying an open-item brief. With no readable copy of the skill, compose the brief and run the arch part over a committed repository with an enabled route, then compose the brief with an agent's copy of the skill in the repository. With a distinct copy in each of the Claude, generic agents' and Gemini skill folders, compose the brief with the kit's copy present beside the scripts, then with it absent; then, with copies in the generic agents' and Gemini folders only, compose it with the Claude folder's copy absent, with one that is not valid text, and with a folder in its place, and once more with the generic agents' copy removed. Compose the brief over a findings bundle whose reading is exactly 20,000 characters long, then over one of 20,001 characters. Count the skill's rules in the brief and in the module composing it.

## 5. The rows not named

The same reader over SR-253, LLR-627 to LLR-634, TC-747 to TC-750 and
TC-752 to TC-754 prints no changed cell, and none is named for the sitting:
no answer here changes what one says. LLR-631 states the precedence, the
shared rules and every copy tried already; its text needs no change (the
sitting's verdict). TC-752 shares the strengthened refusal test
(`Implements: TC-751, TC-752`), but the assertion strengthened is on the
architecture brief's refusal, TC-751's case; TC-752's evidence is unchanged
(the test's name did not change), and its text states nothing about the
copies a refusal names.

## 6. The three row rules over TC-751

1. **No code names.** The copies are "the kit's copy", "beside the scripts"
   and "the Claude, generic agents' and Gemini folders"; the rubric is "the
   rubric's path and the identifiers of its anchors", not the path or the
   ids themselves. `row_text_gate.py --root . --staged`: `ok
   row-text-no-code`.
2. **One obligation per row, every clause tested.** Each new phrase checked
   against LLR-631's text: "the brief carries the kit's copy alone" is
   LLR-631's "the kit's copy beside the scripts or else the first readable
   agent copy"; "asks the session to follow the skill's shared rules and its
   architecture procedure" is LLR-631's own clause; "naming the kit's copy
   and each of the Claude, generic agents' and Gemini folders' copies" is
   LLR-631's "naming every copy tried, the kit's and each agent's"; and the
   rubric's path, its anchor ids, the ranking instruction and the spine rule
   are what the skill's text, which LLR-631 has the brief carry whole, gives
   (the sitting's own wording of the closed condition), each a condition on
   the brief's text and none a run outcome. Each clause's assertion is in
   section 2, and each is proved by a breakage in section 3.
3. **No child exceeds or contradicts its parent.** TC-751 is a test case,
   not a design row; it says no "shall" and narrates no change. It asserts
   nothing LLR-631 or SR-253 does not state: the precedence and the refusal
   are LLR-631's, and the closed condition is LLR-631's "carries the
   audit-critique skill's text whole" read on the skill's text.

## 7. The dry run

In a throwaway clone under `D:/rt1141/dry` (cloned at `4f4c45e5c`, the
first commit's staged diff applied; `git write-tree` in the clone and the
worktree's index both `e04c531ff513f2a9112e74333189051988c3766b`), WI-1134's
scratch script adapted (`D:/rt1141/dryrun1141.py`, one row where it flipped
six) set `status = "Accepted"` on TC-751, read `Drafted` first and the
registry re-parsed.

- Flip alone: `trace.py --root . --strict` exit 1, one `FINDING
  (acceptance record): TC-751 reads Status=Accepted but its
  docs/archive/last_accepted copy reads Status=Drafted` and no other
  finding.
- Then the act's copy, by the kit's own copy step
  (`baseline_snapshot.copy_live`): `record copy written:
  docs/archive/last_accepted/docs/test/test-cases.toml`, `left owed:
  TC-071` (the act ledger's new entry: `accepted = ["TC-751"]`, `kept =
  ["TC-071"]`). TC-071 is owed at the base already: its `method` and
  `expected` differ from its record copy at `4f4c45e5c`, and the base's
  ratify view lists it; not this row's.
- After it: `trace.py --root . --strict` exit 0, no `FINDING` line, no line
  naming TC-751 or LLR-631 (no vague word, open-ended clause, actorless
  passive or extra `shall`): `Traceability: SN=31 SR=144 LLR=409 TC=489 orphans=0 integrity=0 verified-mechanized=137 verified-demonstrated=7 verified-vouched=0 drafts=2 budgets=4 budget-findings=0 components=4 component-findings=0 interfaces=250 interface-findings=0 ac-advisories=1 paraphrase-advisories=2 domain-advisories=5`.

No form finding, so no row text changed after the dry run. The clone was
then reset to `4f4c45e5c` once, to read the duplicates census at the base
(section 9), and the dry run taken again from the same diff (tree
`e04c531ff` again): the same one finding after the flip, the same copy and
`left owed: TC-071`, and the same exit 0 and Traceability line after it.
The clone is left in that state.
<!-- fig: cmd="python -I D:/rt1141/dryrun1141.py <clone> flip; python project-trajectory/scripts/trace.py --root <clone> --strict; python -I D:/rt1141/dryrun1141.py <clone> copy; python project-trajectory/scripts/trace.py --root <clone> --strict" rev="4f4c45e5c + the first commit's staged diff (tree e04c531ff)" -->

## 8. The tests run, with their summary lines

All with the worktree's `.venv/Scripts/python.exe` (Python 3.11.9), `-p
no:cacheprovider`, `--basetemp` under `D:/rt1141/pt/`.

| Run | Command | Revision | Summary line |
|---|---|---|---|
| 1 | `pytest tests/test_audit.py -q -k <TC-751's six tests>` | `4f4c45e5c` (the base, before any change) | `6 passed, 31 deselected in 13.10s` |
| 2 | `pytest tests/test_audit.py -q -k <the three tests touched>` | `4f4c45e5c` + the first commit's `tests/test_audit.py` (the code as it is) | `3 passed, 35 deselected in 9.37s` |
| 3 | `python -I D:/rt1141/breakage.py D:/ai-template-wt-wi1141` (nine one-line breakages, section 3) | the same | each `1 failed`, exit 1, `git status unchanged: True` |
| 4 | `pytest tests/test_audit.py::test_a_brief_reads_an_agent_copy_and_refuses_with_no_skill -q` in the clone, breakage (h) applied | `4f4c45e5c` (the old form of the test) | `1 passed in 13.58s` |
| 5 | `run_menu.py iterate` (`6 changed path(s) against 4f4c45e5c0`: `tests/test_audit.py` in focus, the canary set's 16 nodes; the test-case registry `UNMAPPED`, "named by 49 test files: too broad to focus") | the first commit's staged tree `e04c531ff` | `check_resync: OK, no shipped path changed (base 4f4c45e5c09fb5b16a94dbeb75bdc19e1741c3c2)`; `trace.py --strict` `ok`; `check_docs: OK - 3984 doc(s), 3956 intra-repo link(s), 0 broken.`; `check_trajectory: clean (1138 work item(s), 1017 done (89%), 37 cancelled, graph acyclic).`; tests `54 passed in 49.95s`; `iterate: passed in 50.7s wall.` |
| 6 | `pytest <54 modules> -q -n 6`: the 49 naming the test-case registry (the iterate run left it unmapped; `tests/test_audit.py`, TC-751's module and an importer of the audit, and `tests/test_dogfood_sync.py` among them), `tests/test_ruled_open_item_cover.py` (the other importer of the audit) and the whole-tree `tests/test_import_layers.py`, `tests/test_module_size_ratchet.py`, `tests/test_complexity_ratchet.py` and `tests/test_resync_pack.py` | the first commit's staged tree `e04c531ff` | `2500 passed, 1 skipped, 7 warnings in 3974.66s (1:06:14)` (the warnings are `tests/test_evidence_join.py`'s tier advisories on TC-024, TC-025, TC-035, TC-036, TC-055, TC-059 and TC-091, none of this row's) |
| 7 | `row_text_gate.py --root . --staged` | the first commit's staged rows | `ok row-text-no-code` |
| 8 | the first commit's hook | `6b0ab02e5` | every step `PASS`, `RESULT: PASS` (`ruff format` `470 files already formatted`) |
| 9 | `trace.py --root . --strict` | `6b0ab02e5` | exit 0, no `FINDING`, `Traceability: SN=31 SR=144 LLR=409 TC=489 orphans=0 integrity=0 verified-mechanized=137 verified-demonstrated=7 verified-vouched=0 drafts=3 budgets=4 budget-findings=0 components=4 component-findings=0 interfaces=250 interface-findings=0 ac-advisories=1 paraphrase-advisories=2 domain-advisories=5` |
| 10 | `check_trajectory.py --root . --strict` | `6b0ab02e5` | exit 0, `check_trajectory: clean (1138 work item(s), 1017 done (89%), 37 cancelled, graph acyclic).` |
| 11 | `run_menu.py iterate` (`7 changed path(s) against 6b0ab02e5e`), `check_figures.py --root . --strict`, `gen_open_items.py --root . --check` | the close-out commit's staged tree | `iterate: no test - the change is records or lint-held state`; `check_resync: OK, no shipped path changed`; `check_docs: OK - 3986 doc(s), 3958 intra-repo link(s), 0 broken.`; `trace.py --strict` `ok`; `check_trajectory: clean (1138 work item(s), 1018 done (89%), 37 cancelled, graph acyclic).`; `iterate: passed in 19.1s wall.`; no figure of this row's among `41 declared figure(s) missing provenance of 997 declared.` (the same 41 at the first commit's tree); `open-items view up to date.` |
| 12 | `pytest tests/test_audit.py -q -k <the three tests touched>` | `79f5c5058` + review round 1's `tests/test_audit.py` (the code as it is) | `3 passed, 35 deselected in 10.44s` |
| 13 | `python -I D:/rt1141/breakage.py D:/ai-template-wt-wi1141 a` (point 1's breakage on round 1's test) | the same | `AssertionError: assert ['.claude/skills'] == []`, `1 failed in 0.54s`, exit 1, `git status unchanged: True` |
| 14 | `pytest tests/test_audit.py -q -k <TC-751's seven evidence tests>` | the same | `7 passed, 31 deselected in 13.04s` |
| 15 | `pytest tests/test_audit.py -q -n 6` (whole) | the same | `38 passed in 40.67s` |
| 16 | `pytest tests/test_import_layers.py tests/test_module_size_ratchet.py tests/test_complexity_ratchet.py tests/test_dogfood_sync.py tests/test_resync_pack.py -q -n 6` (the whole-tree modules) | the same | `68 passed, 1 skipped in 5.81s` |
| 17 | `run_menu.py iterate` (`6 changed path(s) against 79f5c50580`: `tests/test_audit.py` in focus, the canary set's 16 nodes), `trace.py --root . --strict`, `check_trajectory.py --root . --strict` | review round 1's staged tree | `check_resync: OK, no shipped path changed`; `check_docs: OK - 3986 doc(s), 3958 intra-repo link(s), 0 broken.`; tests `54 passed in 41.08s`; `iterate: passed in 41.8s wall.`; `trace.py --strict` exit 0, no `FINDING`, `Traceability: SN=31 SR=144 LLR=409 TC=489 orphans=0 integrity=0 verified-mechanized=137 verified-demonstrated=7 verified-vouched=0 drafts=3 budgets=4 budget-findings=0 components=4 component-findings=0 interfaces=250 interface-findings=0 ac-advisories=1 paraphrase-advisories=2 domain-advisories=5`; `check_trajectory.py --strict` exit 0, `check_trajectory: clean (1138 work item(s), 1018 done (89%), 37 cancelled, graph acyclic).` |
<!-- fig: derived="each row of the table names its own command and revision" -->

## 9. Found, not fixed, or worth the coordinator's eye

- **Point 2's clause proofs break the shipped skill, not the composing
  code.** The brief asks for a one-line breakage of the code; (b) is one,
  for the condition as a whole, but (c) to (f) each break a line of
  `project-trajectory/skills/audit-critique/SKILL.md`, because the clause
  they prove is what the verbatim text gives, and a code breakage that
  drops one phrase also breaks the verbatim carry, which the test asserts
  too (section 3). The same kind of breakage proved TC-754's skill
  assertions in WI-1130's record.
- **The anchor ids are asserted as the skill gives them, as two ranges**
  (`A1 to A8`, `B1 to B4`). The row says "the identifiers of its anchors",
  so if the skill came to list the ids another way, the test's strings
  would follow the skill; the skill's wording is TC-754's to hold.
- **The commit hook's duplicates census warns, at the base alike.**
  `check_dupes_census: WARN - 4 group(s) / 4 redundant copy/copies / 41
  redundant line(s) vs the stamped baseline 2 / 2 / 32 — duplication grew.`
  It is not a gate (D-7), and the census at `4f4c45e5c` (in the clone)
  reads the same 4 / 4 / 41, so it is not this row's; the baseline is not
  re-stamped here.
- **TC-071 is left owed by the act's copy**, as it is at the base (section
  7): its live `method` and `expected` differ from its record copy at
  `4f4c45e5c`. Not this row's; the sitting that takes TC-751 will see the
  copy step name it as kept.

## 10. Review round 1

Sol (whole diff) raised one MINOR, adopted by the coordinator; Hydrogen high
(prose) approved with no findings. The finding: the new test read the
checkout's own kit copy without patching it, which breaks the isolation the
review's check 10 asks for ("the kit copy patched per test"). The fix: the
test writes a kit copy into a temporary kit tree, the skill's text plus the
line `This copy is the kit's.`, distinct from each of the three agent copies
(each the skill plus a line naming its folder), patches the composer's kit
copy to it, and asserts no agent copy's line and the kit copy's line once in
the brief, so the kit's copy and no other is carried. TC-751's text and
evidence are unchanged (the test kept its name). It passes on the code as it
is (run 12) and point 1's breakage, the tried copies reordered so the agent
folders come first, still fails it (run 13, section 3's case (a)). The
54-module run was not repeated for the one-test change, as the coordinator
directed; runs 14 to 16 and the checks in run 17 are the round's.

## 11. Review round 2

A narrow round over `79f5c5058..47b5c527c`: Sol approved with no findings;
Hydrogen high raised one NIT, that the Deliverable's commit list ended with
"the commit after it" and named neither the close-out commit nor the round 1
fix. The coordinator fixed the list in the closed spec (the Deliverable now
names `79f5c5058`, `47b5c527c` and this commit); no test, row or code
changed.
