+++
id = "WI-1028"
title = "Requirement and architecture rows name no code: a commit check on added tokens, and the existing rows rewritten"
workstream = "process"
sr_refs = ["SR-157", "SR-186", "SR-163"]
specref = ""
needs = ["WI-1023", "WI-1025"]
buildtier = "strong"
safety_class = "ordinary"
priority = 2
planmode = "single"
+++

## Deliverable

Built in five slices on the maintenance branch `maint/wi-1028`, each merged to
trunk in turn and judged by an automated adjudication sitting, from the
confirmed [plan](../../../plans/WI-1028/plan.md) (written by the Antigravity
CLI planner, D1 to D12 answered by the coordinator on 2026-12-01). Each
slice's record holds its changes, its tests, its clause accounting, its
breakage runs, the coordinator's rulings on it and its acts:
[slice 1](../../../plans/WI-1028/slice-1.md),
[slice 2](../../../plans/WI-1028/slice-2.md),
[slice 3](../../../plans/WI-1028/slice-3.md),
[slice 4](../../../plans/WI-1028/slice-4.md) and
[slice 5](../../../plans/WI-1028/slice-5.md). The commit hooks were on for
every commit. Ids minted: LLR-601, LLR-602, TC-716, TC-717 and TC-718 (slice
1). No status moved on the branch and no snapshot was taken there; each act
was a sitting's.

- **Slice 1, the mechanism** (`a48a87d90`, `d328c797b`, `1f85514c8`,
  `40ca071f7`, `d946c762c`, `6fbec85e6`; merged `4ca90aadb`): the inventory's
  `boundary` class and its one reader, the commit check and its merge-slot
  rider, the warn-only standing list, layer 3's text and the recipe; S5's
  three rows amended and the five new rows; the first RESYNC entry. Judged by
  the twenty-third sitting (WI-1106).
- **Slice 2, the SR, CMP and IF rows** (`4136664fd`, `0a716bba8`,
  `39b497e3a`, `d043b8d19`, `6971f63aa`, `66cce0941`; merged `6670d43ff`):
  the eight SRs, the four component rows and the thirty-nine interface rows;
  IF-247's contract body; the second RESYNC entry. The twenty-fourth sitting
  (WI-1107).
- **Slice 3, the spine, architecture, inventory and check rows** (merged
  `6e12b291d`): 34 design rows and 31 cases; eight rows held and ruled, seven
  to the code and LLR-187 to WI-1105. The twenty-fifth sitting (WI-1108).
- **Slice 4, the frame, assumption, dashboard and launcher rows** (merged
  `4e8b703ff`): 40 design rows, SR-189 and 32 cases, seven rows held and then
  ruled to the code; the twenty-fifth sitting's five returned rows. The
  twenty-sixth sitting (WI-1109).
- **Slice 5, the autonomy, lane, session and decision rows, and this close**
  (`41fc0c922`, `980d5d879`, `2aedd2a00`, `5bae78b0e`, `56149fda8`, the record
  `571d33e20`, the rulings `680577df9` and their record `682683f65`, and this
  close-out): 46 design rows, 45 cases and SR-144, ten of the rows held and
  then ruled to the code (slice 5's section 13). Owed to the next sitting.

### Done-when, item by item

1. **The `boundary` class** (slice 1, `a48a87d90`): every shipped-file
   inventory entry may carry the class; 78 of the 224 entries do (every
   registry, template, configuration file and launcher; the git hooks and
   shell scripts are code). One reader yields each entry's source,
   destination, reference and class; an entry with no class or an unknown one
   is not a boundary file (the Trust ruling), an unknown class is a finding
   with its entry kept, a malformed entry a finding left out, and the
   mapping-purpose checker gates both as a malformed entry. Tests:
   `tests/test_mapping_purpose.py` (TC-718).
2. **The commit check** (slice 1, `d328c797b`): the pure rule judges the
   tokens a commit adds to an SN, SR, LLR, IF or CMP text cell against its
   parent; the hook's `row-text-no-code` step and the merge slot's rider
   refuse them; the git reads fail closed (D11); each opt-out stands down only
   what it names. Tests: `tests/test_no_code_row_text.py` and
   `tests/test_no_code_row_text_git.py` (TC-716, TC-717).
3. **Every existing row passes the rule; each rewrite keeps every
   obligation** (slices 2 to 5). At the tip the standing list holds 15
   tokens over 4 rows, LLR-050, LLR-157, LLR-159 and LLR-187, the Done-when 4
   rows only; SN, SR, IF and CMP hold none (558 tokens over 169 rows at slice
   1's tip). Each row changed, clause by clause with its driving test, is in
   its slice's record; slices 1 to 4's acts were taken by the twenty-third to
   twenty-sixth sittings (WI-1106 to WI-1109). **Slice 5's acts owed**, each
   an amendment of an `Accepted` row, text only, to automated adjudication
   (`docs/ratify/CURRENT.md`: twenty-six chains, all waiting for it):
   - design rows (46): LLR-037, LLR-045, LLR-060, LLR-061, LLR-138, LLR-144,
     LLR-152, LLR-153, LLR-154, LLR-163, LLR-174, LLR-175, LLR-176, LLR-177,
     LLR-188, LLR-189, LLR-196, LLR-208, LLR-210, LLR-248, LLR-266, LLR-267,
     LLR-268, LLR-278, LLR-284, LLR-295, LLR-303, LLR-304, LLR-308, LLR-309,
     LLR-315, LLR-317, LLR-318, LLR-319, LLR-370 and LLR-385 (`detail`);
     LLR-132, LLR-143, LLR-149, LLR-150, LLR-161, LLR-164, LLR-182, LLR-384
     and LLR-386 (`detail`, `rationale`); LLR-282 (`title`, `detail`,
     `rationale`);
   - test cases (45): TC-040, TC-060, TC-061, TC-098, TC-131, TC-137,
     TC-138, TC-143, TC-144, TC-146, TC-147, TC-148, TC-156, TC-157, TC-168,
     TC-169, TC-171, TC-172, TC-177, TC-183, TC-184, TC-191, TC-192, TC-206,
     TC-208, TC-242, TC-262, TC-263, TC-264, TC-319, TC-320, TC-325, TC-327,
     TC-334, TC-430 and TC-431 (`method`); TC-338 (`expected`); TC-082,
     TC-292, TC-294, TC-308, TC-336, TC-444, TC-445 and TC-446 (`method`,
     `expected`);
   - SR-144 (`acceptance_criteria`).

   The sitting's evidence is about 296K characters with its template, under
   the 400K ceiling. Ten of slice 5's rows are MEANING changes by the
   coordinator's rulings (LLR-132, LLR-143, LLR-144, LLR-149, LLR-153,
   LLR-161 with SR-144's acceptance, LLR-164, LLR-182, LLR-188, LLR-189) and
   LLR-176 one by ruling 10; each says so in slice 5's section 13.

   **An unmet obligation cut by ruling, named.** LLR-164 said the prompt
   catalogue is owned by the trunk lane and "a work branch never commits it".
   That enforcement is not built: the catalogue's freshness step does not
   stand down on a claimed work branch, nothing refuses a lane that commits
   the file, and lanes do (`1f85514c8`, `d40bccd97`). The coordinator's ruling
   7 cut the clause to what the code does, as WI-1025's slice 2 cut LLR-124's
   branch rule (WI-1095); building the enforcement is for a later code row.
4. **Rows that no longer fit, left and filed on trunk**: LLR-050, LLR-157 and
   LLR-159 with their cases (WI-1104, filed at slice 1's merge), and LLR-187
   with SR-162's retired `signal` clause (WI-1105). Each stays exactly as
   accepted and is the standing list's only remainder. LLR-188 is a
   candidate note only, not a re-cut: its census, with the exempt set ruling
   9 states, finds nothing in a conformant repository, which WI-1104 may weigh
   beside LLR-159.
5. **The recipe** (slice 1, `1f85514c8`): an accepted row is still amended by
   addition, except that removing a code name or a file name its tier may not
   name is a rewrite that keeps each obligation, checked sentence by sentence;
   PROCESS.md §5 is cited for a re-cut, not restated.
6. **WI-1018's cases B1 to B9**:
   - B1 (LLR-273's `module`) and B7 (LLR-312's `code_symbol`): closed by F-3
     (WI-1023) before this row; not this row's.
   - B5 (LLR-118): closed by WI-1010; not this row's.
   - B9 (LLR-172 and TC-166): **closed** by slice 3, both halves (neither
     names the moved function).
   - B8 (LLR-208, excluded from WI-1018's first set): its code names scrubbed
     in slice 5, its meaning kept; nothing for WI-1018.
   - B2 (LLR-150): its code names scrubbed in slice 5; its stale meaning
     ("specs moved out of active/<branch>/", from before one-item lanes) is
     kept as written. **Left.**
   - B6 (LLR-153): ruling 5 brought trigger (b) to the code and scrubbed the
     row's code names, but the label is untouched: the row still letters the
     held-act trigger "(d)" where its module letters it "(f)". **Left: the
     label only.**
   - B3 (LLR-123's "traincars") and B4 (LLR-362's fold-maximum wording): no
     code token, untouched. **Left.**

   **For the coordinator to narrow WI-1018 to on trunk:** B2's stale meaning,
   B3, B4 and B6's label, beside its first Done-when item (the filing rule for
   a stale-row finding a lane does not fix), which this row does not touch.
7. **Contract voice, once, with a pointer** (slice 1, `1f85514c8`): the spine
   questions' section 0 states it for every requirement tier and every
   sitting brief composes it; the spine-authoring skill's frame says the same
   and points at the spine questions. Tests: `tests/test_prompts.py`.
8. **RESYNC** (slice 1, `d946c762c`, anchored `597e0dcaf`): adopters get the
   check and the `boundary` class, tag their own inventory entries, and read
   the standing list as the worklist; their existing rows warn until
   rewritten. Slice 2 added a second entry (anchored `f782326cf`) for the
   retained-session store's contract body. Slices 3 to 5 changed no kit
   source and no shipped file, so neither entry is amended;
   `check_resync: OK, no shipped path changed` over slice 5.
9. **Red-before tests; importers green; `trace.py --strict` clean.** Slice
   1, per token class, against stubs exporting the names and returning
   nothing: `26 failed, 5 passed in 19.86s` over the two check modules, the
   class tests among them: (a) a source file that is not a boundary file
   refused in every tier; (b) a defined name refused by each code shape in
   every tier, and the glue rule; (c) a boundary file refused except in a
   design row; the admitted text; the Trust ruling (an entry with no class or
   an invalid one is not a boundary file); and the added-only rule (only a
   token the commit adds is refused). Four of the five that passed against
   the stubs were proved by breakage (the fifth, the off-git case, is held by
   two guards). The class and its reader: `7 failed, 17 passed in
   7.42s` before the reader. The migration's tests, slices 2 to 5, each red by
   a one-line breakage (slice 5: 165 runs, and 55 for its rulings). The
   importers and whole-tree tests ran green in each slice; at this close they
   are below.

### Review

Round 1 over `ba9257961..f72345ee1` (OpenAI Sol in two halves, Gemini Neon
low on the prose): four MINOR findings adopted and fixed in `50b0bc2eb`, one
dismissed ([slice 5's section 14](../../../plans/WI-1028/slice-5.md)).
LLR-384's `detail` and TC-444's `expected` restore the error category the
rewrite had dropped ("raises a value error", the invalid-value category in
contract voice); three tests now prove what their cases state (the census's
complete order, TC-183; the report range's endpoint as the as-is work
commit, TC-138; the station render following the vocabulary's label,
TC-177), each red by a one-line breakage (five runs). Dismissed: LLR-149's
rationale already reads "safety-class". The acts owed are unchanged in
membership (both amended cells were already owed); the sitting's evidence is
281,229 characters, about 296K with its template. `183 passed, 1 skipped in
84.26s (0:01:24)` over the four touched modules and the whole-tree modules. Smoke once
after it: `4398 passed, 3 skipped, 14 warnings in 92.30s (0:01:32)`
(membership 4401, unchanged), its CPU over `cpu-seconds` (warn-only).
Round 2, narrow, over `f72345ee1..67508bafd` (the fix range, with the
touched rows appended): Sol and Neon low each `APPROVE findings=0`.

### Tests and checks at the close

`-n 6`, `--basetemp` outside the repository:
- the modules holding the tests of every case slice 5's rulings touched,
  with the four whole-tree modules: `868 passed, 2 skipped in 915.59s
  (0:15:15)`;
- the plan's section 10.2 union (the inventory, mapping, bootstrap, dogfood,
  kit-path, profile, RESYNC, trace, contract-home, harness, hook,
  text-then-act, prompts, rule-sync, rubric and guardrails modules), the stage
  ladder, both no-code modules, the smoke budget and the whole-tree modules,
  at `680577df9`: `742 passed, 3 skipped in 332.68s (0:05:32)`;
- `trace.py --root . --strict`: exit 0, `(15 in all)`, `Traceability: SN=31
  SR=141 LLR=388 TC=466 orphans=0 integrity=0 ...`;
  `check_trajectory.py --root . --strict`: `check_trajectory: clean (1106 work
  item(s), 982 done (89%), 37 cancelled, graph acyclic).`;
- `check_docs.py --root .`: `check_docs: OK - 3859 doc(s), 3913 intra-repo
  link(s), 0 broken.` (with this spec moved and the log fragment written);
- `run_menu.py smoke`, once, at the close-out tree over `682683f65`: exit 0;
  `... +5 more no-code advisory(ies) in the report (15 in all)`;
  `check_trajectory: clean (1106 work item(s), 983 done (89%), 37 cancelled,
  graph acyclic).`; `check_resync: OK, no shipped path changed (base
  ba9257961829bd4b396378f16850f7d3243786be)`; the tier `4398 passed, 3
  skipped, 14 warnings in 87.58s (0:01:27)` (membership 4401, under
  `max-tests = 4405`, so no re-stamp; four of headroom left) and the
  report-only CPU line (`smoke budget: CPU 642.2 s vs 540 s cpu-seconds; wall
  88.2 s vs 600 s wall-seconds; meter windows-job; 24 logical CPUs -> OVER`).
  <!-- fig: cmd="python -m pytest -q -n 6 <the modules named>; python project-trajectory/scripts/run_menu.py smoke" rev="680577df9 (the modules); the close-out tree over 682683f65 (smoke)" -->

## Context

Variant F's eighth row (F-8), filed on trunk on 2026-11-21 (queue-drill
HANDOFF §3.3). It is item 5's layers 2 and 3 (owner ruling 2026-10-11,
ruling 5 as refined): no implementation carrier (code file, function,
symbol) in any SN, SR, LLR, IF or CMP row; shipped boundary files
(registries, templates, configuration, launchers) may be named at LLR and
TC only; SN and SR rows name no file in any cell, rationale included.

**Layer 2, the commit check.** It grows from `trace_text`'s warn-only
advisories (`sr_artifact_advisories`, `sn_artifact_advisories`). It compares
the commit with its parent and judges only tokens added to a requirement or
architecture text cell, so a lane touching a row for another reason owes no
rewrite. The boundary set comes from an explicit `boundary` class on the
shipped-file inventory's entries (`kitlib/bootstrap_manifest.MAPPING`;
revision 6), matched on the destination path, so the launchers shipped from
`scripts/run.template.*` count; no second list. The defined-name reader is
WI-1025's, reused here.

**Layer 3, the judgement.** The sitting brief and the spine-authoring
skill state contract voice for every requirement tier: an LLR states the
observable obligation and survives a refactor that keeps behaviour.

**The migration, and its amendment rule (HANDOFF §3.3 N5).** A rough
pattern finds code-like tokens in the title, detail or rationale of 222 of
347 LLR rows; component rows' `notes` list member files, which the
`Component:` headers (WI-1021) made a second home. Each row is rewritten in
place to contract voice, keeping every obligation. The coordinator's recipe
"amend an accepted row by addition"
(`project-trajectory/skills/coordinator-cycle/references/recipes.md`)
forbids that today, so this row amends it: removing code names from an
accepted cell is a rewrite that keeps each obligation, checked sentence by
sentence against the accepted text. Where a row no longer fits the design,
PROCESS.md §5's re-cut (retire and mint) applies, in its own row filed on
trunk, not in this lane. WI-1020 was cancelled in favour of this rule.

## Scope answers

- **S1.** Deliverables, in order on one branch: (1) the inventory's
  `boundary` class and the commit check; (2) the rewrite of existing rows
  and the recipe amendment; (3) layer 3's text. Kept together: (1)'s token
  classes define what (2) removes, stated once.
- **S2.** The `boundary` class decides whether a file name is admitted in
  an LLR or TC row, so a `## Trust` section follows.
- **S3.** The token classes are closed in Done-when 2; text outside them is
  admitted by the check and judged by layer 3. Bounded to supported
  workflows and kit routes (PROCESS.md §6): hand-chosen aliases and
  hand-edited kit-written state are outside it.
- **S4.** `single`: a commit check, an inventory schema and a migration.
- **S5.** No new state or boundary. Re-cut LLRs (text only, drifting):
  LLR-133 (the stand-alone rule in `trace_text`), LLR-203 (the shipped-file
  inventory), LLR-276 (the mapping-purpose classes); the lane's plan names
  the rows behind the artifact advisories and completes the list. The
  migration's rewrites keep each obligation, so they are not re-cuts; a
  row that needs one is filed on trunk (Done-when 4).
- **S6.** `needs` WI-1023: the code cells are gone, so only text remains;
  WI-1025: interface rows hold symbol-free forms, so the check can include
  them without failing every `call` row, and its name reader is reused. No
  new package, tool or service.

## Trust

The inventory's `boundary` class gains authority over which file names a
commit may add to LLR and TC rows (PROCESS.md §3, "When a guard is owed").

- **Producer.** A person or model editing `kitlib/bootstrap_manifest.py` in
  a lane (the supported route), and this row's classification. No script
  writes it.
- **Failed write.** An entry with a class value other than `boundary`, or a
  malformed entry: the manifest reader reports it as a finding.
- **Consumers.** The commit check (in `trace_text.py`, run by the hook),
  `gen_arch_map.mapping_purpose_findings` and `bootstrap.py`, all through
  `bootstrap_manifest.mapping_entries`.
- **Ruling, shared by every consumer.** An entry with no class, or an
  invalid one, is not a boundary file: its name is refused where only
  boundary files are admitted.

## Done-when

- [x] Each shipped-file inventory entry may carry the `boundary` class;
      every registry, template, configuration file and launcher entry does.
- [x] **The commit check.** It refuses a token added to an SN, SR, LLR, IF
      or CMP text cell when the token is (a) the repository path or the
      basename with suffix of a file under `[paths] src` that is not a
      boundary file, or (b) a name `ast` finds defined in a `.py` file under
      `[paths] src` (a module-level or class-level `def`, `async def` or
      `class`, or a module-level assigned name) written as code: inside
      backticks, containing `_`, with an internal capital, or followed by
      `(`. It refuses a boundary file's destination path or basename added
      to an SN, SR, IF or CMP row. Any other text is admitted and left to
      layer 3. It reads only the commit against its parent and only added
      tokens.
- [x] Every existing SN, SR, LLR, IF and CMP row passes the same rule as if
      all its text were added; each rewrite keeps every obligation. The
      Deliverable lists each row changed and each act owed; the acts go to
      automated adjudication (HANDOFF §3.3 N4), and the lane holds for none.
- [x] A row that no longer fits the design is left as it is, listed in the
      Deliverable, and filed on trunk at the merge as its own re-cut row.
- [x] The recipe line is amended as above; PROCESS.md §5 is cited, not
      restated.
- [x] The Deliverable says which of WI-1018's cases B1 to B9 this row
      closed; the coordinator narrows WI-1018 on trunk at the merge to
      what is left.
- [x] The sitting brief and the spine-authoring skill state contract voice
      for every requirement tier, once, with a pointer from
      `spine-questions.md`.
- [x] A RESYNC entry (variant F) gives adopters the check and the
      `boundary` class; their existing rows warn until rewritten.
- [x] Red-before tests for each token class, the admitted text, the Trust
      ruling and the added-only rule; every importer of a changed module
      runs green; `trace.py --strict` is clean.
