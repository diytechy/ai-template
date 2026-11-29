# WI-1025 (F-5): the plan

A contract has one home at a time: the interface row's `data` cell until code
states a `Contract IF-###:` body, then the body, with the hand-over checked at
the commit. Branch `maint/wi-1025`, cut from `refactor_again` at `a82ca9c7a`.
Spec: `docs/work/queued/WI-1025-contract-one-home.md` (it moves at close);
its specref is the review-churn plan's
[pointer rules](../2026-10-11-review-churn/pointer-rules.md), "Where the
contract lives"; its scope critique is
[WI-1025.md](../../reviews/2026-11-21-scope-critiques/WI-1025.md). This file
is phase 1 of `planmode = "single"`: nothing below is built until the
coordinator confirms it, and section 13 lists the calls to confirm.

Every figure here was measured on this branch at `a82ca9c7a`, with scratch
drivers kept outside the repository that read the tree only through the kit's
own readers: the definition gate's surface (`arch_interfaces._header_files`),
the one harvest (`gen_arch_map.scan_contracts`, the body grammar
`gen_arch_map._contract_bodies`), and `tomllib` over the registries. The
predecessor's plan, [WI-1024's](../WI-1024/plan.md), and its slice records are
the model for the cut; its [slice 4 record](../WI-1024/slice-4.md), section 7,
is the warning about over-claims and observables no test asserted.

## 0. The measure at the base

**Bodies.** 238 distinct `Contract IF-###:` bodies in 108 files. No header
is refused by the grammar, no source is unreadable, and no interface is stated
by two files.

| Where the body sits | Files | Bodies |
|---|---:|---:|
| Python modules under `[paths] src` (`project-trajectory/scripts`, `kitlib/` included) | 86 | 202 |
| non-Python files under it (`scripts/README.md` 2, `dev-setup.template.sh` 2) | 2 | 4 |
| the two shipped hooks (`hooks/pre-commit`, `hooks/pre-push`) | 2 | 2 |
| configuration and registry headers (`docs/process.toml` 2, `docs/stack.ini` 3, `docs/agents.toml`, `docs/agents-enabled`, `docs/coverage-floors`, `docs/declared-absences`, `interfaces.toml`, `open-items.toml`, `performance-budgets.csv`, 1 each) | 9 | 12 |
| directory READMEs (`docs/requirements/` 5, `docs/work/` 5, `docs/log.d/` 2, `docs/`, `docs/test/`, `registries/`, `skills/` 1 each) | 7 | 16 |
| `docs/runtime-flows.md`, `docs/status.md` | 2 | 2 |
| **total** | **108** | **238** |
<!-- fig: cmd="measure.py over the worktree: gen_arch_map.scan_contracts over [paths] src and arch_interfaces._header_files(root), bodies counted per file" rev="a82ca9c7a" -->

The spec's "230 in scripts and 9 in headers" dates from 2026-11-21; the
brief's "about 224" is this census less the 14 bodies in the configuration,
registry, flows and status headers. This plan uses the table. Each body's
file is in Appendix A's "Body in" column.

**Interfaces.** 239 live rows: 238 with a body (each in exactly one file) and
one without, IF-179 (a crossing `call` row, CMP-008 to CMP-009, constrained by
LLR-339). 238 rows are `Drafted` and one, IF-312, is `Accepted`, so a `data`
cell rewritten on any row but IF-312 owes no act.

**The `data` cells.** 33 exceed 160 characters (IF-018, IF-045, IF-046, IF-075,
IF-112, IF-154, IF-162, IF-175, IF-189, IF-194, IF-196, IF-215, IF-217,
IF-220, IF-224, IF-228, IF-229, IF-230, IF-231, IF-245, IF-246, IF-247,
IF-255, IF-256, IF-269, IF-282, IF-283, IF-284, IF-285, IF-296, IF-298,
IF-308, IF-312; `trace.py --strict` prints the 33 advisory lines). Five rows
carry no `data` cell (IF-024, IF-025, IF-026, IF-033, IF-034; all have a
body). No cell carries a line break. **No bodied row's cell equals its body**
under the spec's normalization (0 of 238), so every cell changes when it is
generated. 23 cells name a path or a file name.

**The bodies' size.** Joined to one paragraph as the grammar reads them: 144
characters at the shortest, 612 at the median, 6261 at the longest (IF-282),
204,932 in all, 237 of 238 over 160. Split into sentences (a full stop,
question or exclamation mark outside backticks, followed by whitespace and a
capital, a backtick or a quote): 1019 sentences, 1 to 19 a body, median 4.
228 bodies carry a code-shaped token (backticked, containing `_`, an internal
capital, or followed by `(`); 80 name a path or a file name (26 of the 53
`file`-channel bodies); 12 name a requirement, design or test id; 15 a
work-item or open-item id or a date; 12 another interface id.

| Channel | Bodies | Sentences | Characters |
|---|---:|---:|---:|
| call | 102 | 468 | 102,124 |
| file | 53 | 235 | 44,162 |
| exit-code | 39 | 145 | 25,171 |
| cli | 23 | 89 | 19,107 |
| stdout | 13 | 49 | 8,477 |
| bytes | 4 | 17 | 3,275 |
| env | 2 | 7 | 810 |
| git | 2 | 9 | 1,806 |

| Owner | Bodies | Sentences | Characters | Crossing `call` | Constraining design rows | Their `detail` characters |
|---|---:|---:|---:|---:|---:|---:|
| CMP-006 | 97 | 399 | 75,398 | 54 | 61 | 106,779 |
| CMP-008 | 76 | 375 | 87,217 | 19 | 45 | 84,166 |
| CMP-007 | 38 | 141 | 22,965 | 1 | 26 | 27,788 |
| CMP-009 | 23 | 90 | 16,969 | 1 | 18 | 14,119 |
| `external:` | 4 | 14 | 2,383 | 0 | 5 | 2,558 |
<!-- fig: cmd="sentences.py over measure.py's harvest: the sentence rule above, grouped by each row's channel and owner; constraining rows by tomllib over low-level-requirements.toml" rev="a82ca9c7a" -->

17 design rows constrain bodies of more than one owner (LLR-012, LLR-013,
LLR-014, LLR-016, LLR-022, LLR-031, LLR-033, LLR-038, LLR-039, LLR-040,
LLR-047, LLR-058, LLR-199, LLR-247, LLR-257, LLR-288, LLR-367).

**The `call` rows.** 103: 76 crossing (the far side names a component other
than the owner, or an external party; 75 with a body, plus IF-179) and 27
internal (IF-115, IF-131, IF-180, IF-186, IF-188, IF-208, IF-216, IF-217,
IF-226, IF-227, IF-239, IF-245, IF-246, IF-248, IF-252, IF-266, IF-271,
IF-272, IF-273, IF-282, IF-286, IF-291, IF-294, IF-296, IF-297, IF-303,
IF-309; all with a body). No crossing form reads `request: ...; answer: ...`;
all 75 crossing bodies and 67 of the 76 crossing cells carry a code-shaped
token.

**The `external:`-owned rows.** Four, each stated in a file of a component on
its far side, so the definition gate reports none of them:

| Row | Channel | Owner | Body in (component) | Constrained by |
|---|---|---|---|---|
| IF-032 | git | `external:git` | `check_privacy.py` (CMP-007) | LLR-017 |
| IF-036 | bytes | `external:upstream docs` | `check_vendored.py` (CMP-007) | LLR-022 |
| IF-041 | cli | `external:agent CLI` | `agent_session.py` (CMP-008) | LLR-026 |
| IF-277 | env | `external:agent CLI` | `coordinator_guard.py` (CMP-008) | LLR-423, LLR-424 |

74 component-owned rows name an `external:` party on their far side; their
bodies are ordinary owner bodies.

**WI-1024's population, per bodied interface.** 233 of the 238 are
constrained by at least one design row: 217 by one, 12 by two, 3 by three.
Six are constrained by none and reached through a naming test case alone:
IF-075, IF-271, IF-272, IF-273, IF-274, IF-275 (WI-1088's and WI-1090's rows,
section 10). 138 distinct design rows constrain a bodied interface, all
`Accepted`; no SR carries `constrains`. Their `detail` cells run from 114
characters (LLR-024) to 8,172 (LLR-369), median 1,177, 211,574 in all, 30
over 2,000; LLR-166 alone constrains 20 interfaces. The per-body destination
list is Appendix A.

    interface coverage: 239 interface(s): 233 through a constraining design row, 0 through a constraining requirement, 6 through a naming test case, 0 by observation alone, 0 unreached
    Traceability: SN=31 SR=141 LLR=376 TC=453 orphans=0 integrity=0 verified-mechanized=134 verified-demonstrated=7 verified-vouched=0 drafts=1 budgets=4 budget-findings=0 components=4 component-findings=0 interfaces=239 interface-findings=0 ac-advisories=1 paraphrase-advisories=1. Report -> docs\test\report.md
<!-- fig: cmd="python project-trajectory/scripts/trace.py --root . --strict" rev="a82ca9c7a" -->

`trace.py --root . --strict` exits 0. `check_trajectory.py --root . --strict`:
`check_trajectory: clean (1087 work item(s), 960 done (88%), 37 cancelled,
graph acyclic).`

**The smoke tier.** `docs/stack.ini` `[smoke-budget] max-tests = 4235`; the
tier collects 4078 (`4078/8806 tests collected (4728 deselected) in
103.86s`), 157 under the stamp.
<!-- fig: cmd="python -m pytest -q -m smoke --collect-only" rev="a82ca9c7a" -->

**Sizes that bound the design** (`check_complexity.module_sloc`, the size
ratchet's measure; threshold 1000): `gen_arch_map.py` 1654, `trace.py` 3869
and `check.py` 1339, each equal to its baseline; `arch_interfaces.py` 254,
`kitlib/spine.py` 835, `spine_carrier.py` 498, `landing_rules.py` 340.

## 1. The effective-contract reader (Done-when 1)

**Its home.** A new module, `project-trajectory/scripts/contract_home.py`
(CMP-006), holds the reader, the cell writer, the hand-over judgement and the
`call`-form rule: one module for "where an interface's contract lives",
estimated at 300 to 400 lines, under the threshold. Two small pieces sit lower:

- `kitlib/spine.py` (the kernel every component may import): `normal_form(text)`,
  the one normalization, and `effective_forms(rows, bodies)`, the pure home
  selection both the reader and the interface reference call.
- `gen_arch_map.py` (the grammar's home): the body grammar keeps each body's
  line breaks; `text_contracts(text, suffix)`, the path-free core of
  `file_contracts`, so a blob read from git parses through the same grammar;
  and `defined_names(src_roots)`, the name reader (section 5).

Why this split: the grammar and the interface reference live in
`gen_arch_map`, which `arch_interfaces` and the new module import, so
`gen_arch_map` cannot import the reader (the import-cycle ratchet counts
imports inside function bodies). The home selection is therefore a pure kernel
function that the reference calls over the rows and bodies it already holds,
and the reader calls over the declared surface: one rule, one normalization,
one scan. `arch_interfaces` stays the definition gate's module rather than
growing into a grab-bag; `trace.py`, `check.py` and `gen_arch_map.py` sit at
their size baselines, so they only wire (D1).

**Its interface.**

- `effective_contracts(root) -> {IF id: Contract(form, home)}` for every live
  interface row of the working tree. `form` is the form text, LF line breaks,
  each line's surrounding whitespace dropped; `home` is the repository path of
  the one file stating the body, or `None` for the row. The surface is the
  definition gate's (`arch_interfaces._declaration_sites`, which keeps each
  body's text instead of the set of ids it keeps today).
- `tree_contracts(root, rev)`: the same over a git tree or the index (section
  2), reading each tree's own scan profile.
- **No body:** `Contract(form=<the data cell, line breaks kept>, home=None)`,
  and `form=None` when the row carries no `data` cell.
- **An `external:` far-side body:** read exactly as a local body,
  `Contract(form=<the body>, home=<the far-side file>)`. Whether that file is
  an authorized home (its header names a component on the row's far side) is
  the definition gate's finding (LLR-398), and the discharge clause asks it
  (section 7); the reader does not filter on it, so check A (WI-1030) reads
  the form of every interface.
- **A body two files state:** `Contract(form=None, home=None)`: no single
  home, so no consumer takes either copy as the contract; the definition
  gate's uniqueness finding names both files.
- **No scan surface** (`[arch-map] mode = files`, an absent source root):
  every interface's home is its row.

**The one normalization.** `kitlib.spine.normal_form(text)`: line endings to
LF, each line stripped, empty lines dropped, the rest joined with single
spaces. Two texts are the same form when their normal forms are equal. The
hand-over, the stale report and check A use it; nothing compares raw text.

**The body grammar keeps its line breaks.** `_contract_bodies` joins a
body's lines into one paragraph today. It will return the lines joined by LF,
each stripped, the opener's remainder the first line; a body still runs from
its opener to the next opener, a blank line, a marker line or the end of the
header. The interface reference renders `normal_form(body)`, so every stated
contract renders byte-for-byte as now, and the refusals (empty body, HTML
comment, the order and declaration rules) are unchanged.

**The generated cell.** One command writes it:
`trace.py --regen-forms`, beside `--regen-evidence`, the generated-column
precedent (LLR-406). For each live row whose body exists and whose `data`
cell is not the body's form text (compared after LF conversion, so a cell is
rewritten when its line breaks differ from the body's), it writes
`data = """..."""` (a basic string when the form is one line), keeping the
body's line breaks and every other byte of the registry; it prints the ids
written, or that every cell is current. It refuses, writing nothing, a
registry in the CSV carrier ("convert first", as the evidence writer does)
and a rewrite that does not read back as exactly those cells changed. The
TOML line-span rewrite that `arch_tags.write_evidence` carries today moves
into one carrier-level cell writer, `spine_carrier.write_cells(path, id_col,
key, values)`, which both the evidence column and the forms call (D2).

**How a commit keeps it fresh.** Two readings of the stale state (a body
exists and the cell is not the same form): the hand-over judges each
interface a commit changes and names `trace.py --regen-forms` in its remedy
(section 2), and a standing stale report over the working tree joins the
definition gate's findings in `check_trajectory`, so a stale cell however it
arrived is named by the strict lints. Both are warn-first until the last slice.
The approval snapshot copies the cell, so after the build a change to a body's
form changes the generated cell and shows as drift on an approved row (the
pointer rules' "Approval" row; only IF-312 is approved today).

**Rendering and the interface reference.**

- The interface reference (`gen_arch_map --contracts-doc`) renders each
  file's bodies as today and gains one section, "Forms on the row": each live
  interface whose home is its row, with its cell, through
  `kitlib.spine.effective_forms` over the rows `gen_arch_map.load_interfaces`
  already reads. IF-179 is the one entry at the base.
- The adjudication brief's listing of a linked interface
  (`amendment_brief._stated_contracts`, today a private copy of the home
  selection) calls the reader. LLR-167 already states this selection ("its
  stated contract, or ... its data cell where no single file states a
  contract"), so its text does not change.
- The knowledge bundle's interface page (`gen_okf`), the build brief's seam
  lines (`intake`) and the review brief's interface columns (`plan_briefs`)
  keep reading the `data` cell: once generated, the cell is the reader's
  output written into the row, and the hand-over holds it there. Calling the
  reader from those three would add three crossing calls and three source
  scans for the same text (D3).
- The dashboard's How-SW view (LLR-080) draws each seam as an edge labelled
  with its id and shows no form, today or after this row (D4).

## 2. The hand-over check (Done-when 2)

**Where it runs.** `contract_home.handover_lines(root, bases, head)` is the
one judgement over two trees. Two entry points, the parent-first rule's
shape (IF-308):

- `staged_handover_lines(root)`: the index against HEAD, and against
  MERGE_HEAD during a merge. A new `check.py --contract-handover` mode and a
  `contract-handover` step in the pre-commit hook's batched floor
  (`check.py --run-steps ...,contract-handover`), at every stage
  (`STAGE_NEEDS`), group `process`, classified in the commit-floor census.
- `commit_handover_lines(root, rev)`: one commit against every parent of its
  commit object. It joins `text_then_act.LANE_COMMIT_RIDERS`, so the merge
  slot judges every lane commit and a commit made with the hook off lands
  nothing. A squash's staged tree is judged like any other, as parent-first's
  is.

No HEAD yet, or a root commit, is not judged.

**How it reads the parent.** One changed-path list per tree pair
(`kitlib.git.git_paths`). A pair whose list touches neither tree's scan
surface nor the interface registry is not read further, which is almost
every commit. Otherwise each side's surface is read from that side's own
`docs/stack.ini` (`[paths] src`, `[arch-map] headers`): the changed surface
files at both trees, and the registry at both trees, through one batch blob
read (`git cat-file --batch`, a new `kitlib.git` reader, so a full read is one
process); a file the list does not name has the same bodies in both trees.
A listed blob that cannot be read, or a commit-side registry that does not
parse, is a refusal line naming it, never a skip; a parent-side registry
that does not parse makes every interface judged as introduced or changed.

**The states, per interface**, judged for each interface whose body presence,
body form, cell form or row differs between the two trees (an unchanged
interface is the standing stale report's, section 1). A body exists in a tree
when exactly one file on that tree's surface states it (WI-1022's uniqueness
scan); an interface two or more files state on either side is left to the
one-body rule.

| Parent | Commit | Rule | Finding |
|---|---|---|---|
| no body | no body | the cell is authored and is not judged | none |
| body | body | the commit's cell is the same form as the commit's body (a move between files included) | stale |
| no body | body | the body is the same form as the parent's cell, or, for a row the commit adds, as the commit's cell; and the cell's form does not change in the same commit | introduced-unlike-cell; introduced-with-cell-change |
| body | no body | the row is retired in the same commit (absent from the commit's registry) | removed-unmoved |

A removal with the body stated in another file of the commit is the second
row's state (a body in both), so a move needs no rule of its own.

**What each finding says.** Each names its tree (`the index:` or `commit
<sha10>:`), the interface and its state, and carries its remedy:

- stale: "IF-### data cell is not the form its body in `<file>` states; the
  cell is generated from the body: run `trace.py --regen-forms` and stage the
  registry".
- introduced-unlike-cell: "IF-### body introduced in `<file>` is not the form
  the row's data cell states at the parent; introduce the body as the cell
  states it, or change the cell in an earlier commit".
- introduced-with-cell-change: "IF-### body is introduced in `<file>` while its
  data cell changes; change the form at the row in one commit, then introduce
  the body in the next".
- removed-unmoved: "IF-### body was removed from `<file>` and no file states it
  while the row stays; move the body to another file of the owner in this
  commit, or retire the row".

**Warn-first, then strict.** Until the last slice the step prints each line
as `WARN` and exits 0, and the lane-commit rider returns no refusal. The last
slice flips one module constant, red first: the step fails the floor and the
rider refuses the lane. No adopter dial: an adopter's first
`trace.py --regen-forms` makes every cell its body's form, after which no
commit is stale (D5).

**Red-before tests**, one per state, each written against the warn-first
build so that it fails before the code exists: the four states with their
pass and refusal cases, the move, the row added with its body, the merge
parent, a lane commit through the walk, the root commit, the two-body skip,
and the fast exit. In-process over two in-memory trees (the judgement takes
its two readers as arguments) in `tests/test_contract_home.py`; over real
repositories in a slow twin (section 9).

## 3. The migration (Done-when 3)

### 3.1 What moves

238 bodies, 1019 sentences, 204,932 characters (section 0), into the form that
stays in the body and the behaviour that leaves it. 233 bodies have a
constraining row to receive their behaviour; six wait for WI-1088's and
WI-1090's rows (3.5). 76 crossing `call` forms are rewritten to the typed
grammar (section 5); 33 cells over 160 characters and the five rows with none
take their generated cell.

### 3.2 The method

Each body is split into clauses and each clause takes one class:

| Class | What it is | Where it goes |
|---|---|---|
| **F** form | what both sides must agree on to connect at all (the per-channel guide below) | stays in the body; the cell is generated from it |
| **S** symbol | a function, constant or parameter name, a call signature | stays in the module's docstring, outside the body (after a blank line), so the code still names its binding |
| **C** commentary | why the seam is drawn here, history, a requirement or work-item citation, who calls it, a fact about another party's tool | leaves the body; kept as ordinary docstring prose where it helps a reader, else dropped; it claims nothing |
| **B** behaviour | what must be true of what crosses: which value when, conditions, refusals, side effects | one disposition below |

Each **B** clause takes one disposition, judged against the constraining
row's `title` and `detail` and the tests its TC names:

- **M, matched:** the constraining row already states it. Deleted from the
  body; the slice record quotes the row's clause beside it.
- **E, elsewhere:** another row states it, or owns it: the requestor's row
  (a body describing how its caller uses it), another interface's form, or
  the row of a different obligation. Deleted from the body when that row
  states it; where it does not, added to that row (an amendment, as A).
  A `constrains` link is added to that row only where its stated behaviour is
  across this interface, a routed traced change the sitting judges.
- **A, added:** no row states it, so it is written into the constraining row,
  text only (the row keeps `Accepted` and drifts), in contract voice and with
  no code name. **T:** a test the row's TC names already drives it (a test in
  a module-tagged evidence file counts; an untagged test gains the TC's tag,
  a traced change that owes no act). **N:** no test drives it, so the build
  writes one, red first against a deliberate breakage, and tags it.

A **B** clause no consumer relies on and no test drives (an implementation
detail: a timeout, how many names an error prints, "writes nothing" where
nothing could be written) may instead be kept as docstring prose outside the
body with no row claiming it, only where the coordinator rules it per clause
(D7); the default is A with a new test.

**What a form is, per channel** (decision 2; the pointer rules' table):

| Channel | Form (stays) | Behaviour (moves) |
|---|---|---|
| exit-code | the code alphabet, each code with its one-phrase meaning (`0 clean · 1 a gated finding · 2 usage`) | which code is returned when |
| cli | the argument grammar: flags, their values and types, arity, exclusions | what each flag does |
| stdout | the line grammar of each kind of line | which lines are printed when |
| file | the artifact by its class ("the traceability report, Markdown"), its format, schema, sections, keys, encoding and line ends; member names inside the artifact's own layout | when it is written, by whom, what a value means |
| call | `request: <what is passed>; answer: <what returns>`, refusals as part of the answer's alphabet | purity, conditions, when it refuses |
| env | the variable's name and its value's type | what reading it changes |
| git | which repository state is read | what is done with it |
| bytes | the content's class and its identity rule | what a mismatch means |

A form names no file: a `file`-channel form names the artifact by its class
(ruling 5; WI-1022 took file names out of the endpoint cells), and no form
names a requirement, design-row, work-item or open-item id or a date. An
`external:` row's form is "our reading of" the far surface and may name that
surface's own tokens (an environment variable, a git invocation, a template
slot), which are not names our scripts define.

### 3.3 The sample: twenty bodies worked in full

Chosen across all four components and the external party, every channel but
`stdout`, Python modules, a registry header, two READMEs, a hook,
a non-Python launcher script, crossing and internal `call` rows and one body
with two constraining rows: 20 bodies, 71 sentences, 12,314 characters. Each
entry gives the form as rewritten, then every clause that is not form.

1. **IF-145** (`trace.py`, exit-code, CMP-006; LLR-001, LLR-002). Form: "0
   clean · 1 a finding the run's checking flag gates". `--strict` exits 1 on
   any strict finding: M, LLR-001 ("Under the strict flag the run exits 1 when
   it holds any finding a declared rule fails the strict check on"). The
   integrity floor exits 1 on an integrity finding alone: M, LLR-002. The
   acceptance brief's check exits 1 only when a brief exists, a row owes an
   act and its text differs: E, no constraining row states it; it is the
   acceptance model's (IF-075, WI-1088's LLR-565, section 10). Without a
   strict flag a run exits 0 having printed every finding: A, LLR-001, T
   (`tests/test_trace.py`, module-tagged by TC-001). The writer arms and the
   test listing exit on their own refusal: E (their own surfaces, IF-101 and
   IF-233, and their rows). "So a harness reading the code alone must pass
   one": C.
2. **IF-089** (`trace.py`, crossing call, CMP-006 to CMP-007 and CMP-008;
   LLR-001). Form: "request: a documentation root, then the loaded registries
   with the analysis flags; answer: the registries' rows, then the findings,
   the orphans and the status findings among them". The two call names and
   the flags type: S. Loading analyses nothing: M ("loading returns the
   registries' rows"). Absent optional registries load empty and yield no
   findings: M. Judging reads no file: A, LLR-001, N (or D7).
3. **IF-146** (`trace.py`, file, to `external:downstream adopter`; LLR-001).
   Form: "the traceability report, Markdown: the metric counts, the
   requirement-to-design-to-test matrix, the orphan, integrity, status and
   advisory sections, the flag-gated sections, the verification split, and
   the joined forest as an outline and a graph coloured by orphan and draft
   state; a reading surface that promises a parser no grammar". The path
   becomes the class. Rewritten whole on every checking run: M ("Every run
   that judges the registries rewrites the report file whole"). "The reviewed
   truth stays the registries it joins": C.
4. **IF-104** (`spine_carrier.py`, crossing call, CMP-006 to CMP-007;
   LLR-166). Form: "request: a registry path under either carrier suffix;
   answer: the live carrier's path, or none when neither exists, then that
   registry's rows under its column names, or a refusal naming a file that
   will not parse". The two call names: S. The caller named: C (the row's
   requestors cell says it). An absent tier is skipped rather than reported
   dangling: E, the requestor's behaviour, its own row (LLR-038). Rows under
   today's column names whichever carrier is live: M. A registry that exists
   and will not parse is refused: M.
5. **IF-057** (`interfaces.toml` header, file; LLR-069). Form: "the interface
   registry: one table per interface keyed by its id, the cells the header
   defines". A citation matching no table is a finding: M ("Resolves ...
   interface references"; bad references are findings). An absent registry
   leaves citations unvalidated with a note: M ("an absent registry notes
   without failing"). "Rather than manufacturing findings": C.
6. **IF-021** (`docs/requirements/README.md`, file; LLR-166). Form: "the
   requirement spine: one TOML file per tier, one table per row keyed by its
   id, a reference cell an array, an unset cell an absent key". A duplicate id
   is a decode error: M ("an id written twice does not parse"). Rows come back
   under the registries' column names: M. An example row is inert: M (left
   out unless the caller asks). The tiers join into the traceability graph:
   E, LLR-001 states the join.
7. **IF-054** (`docs/work/README.md`, file; LLR-058, LLR-288). Form: "the work
   registry read for readiness: each row's status; its needs edges, each a
   work-item or open-item id, a tilde marking a soft edge; the optional
   priority (an integer, absent 0), exclusive (absent empty), estimated
   tokens and safety class (absent unclassified); a placeholder row holding a
   title, a safety class, its open-item edge and a spec reference". A soft
   edge never blocks: M, LLR-058. An absent safety class is never scheduled:
   M, LLR-058. A hard edge is satisfied only by a done predecessor: M, LLR-058.
   An open-item edge holds the row blocked, naming the item, until the item
   leaves pending: M, LLR-288. Ruling an item updates every citing row in the
   same commit, and a commit that does not is refused at the hook and the
   merge slot: E twice, LLR-298 (the ruling sync) states both. "Chosen to fail
   closed": C.
8. **IF-013** (`check.py`, exit-code; LLR-006). Form: "0 pass · 1 fail · 2
   usage" (the cell as it stands). "SR-006's obligation delivered as a CLI
   here": C (a form names no requirement). Exits nonzero on any required
   failure: M. Degrades only to a reported SKIP, never a silent pass: M
   ("reports SKIP(missing) with a nonzero exit").
9. **IF-267** (`check.py`, cli, internal; LLR-291). Form: "the path-triggered
   flag, taking no value". Runs only the path-declaring steps but smoke, by
   the rung-or-path rule: M. Unknown changes run them: M ("Failed or empty
   change reads run all path-declaring steps"). Smoke stays in the manual
   checks and gate plans: M. "The hook reads the normal results and exit
   status": C (that answer is IF-040's form).
10. **IF-032** (`check_privacy.py`, git, `external:git`; LLR-017). Form: "our
    reading of git: the staged diff, read with no context lines and no
    colour; the commit message file the hook passes; an outgoing range's
    patches and messages as one text". "Stated here because git's header is
    not ours" and "the tracked-file sweep needs no git": C. A git read that
    fails, outside a repository or on a range it cannot resolve, exits 2 and
    performs no scan: A, LLR-017, N (`tests/test_check_privacy.py` asserts no
    exit 2).
11. **IF-036** (`check_vendored.py`, bytes, `external:upstream docs`;
    LLR-022). Form: "our reading of the upstream: each declared document's
    bytes, fetched over HTTPS from the manifest's raw base and upstream path,
    the manifest one raw base and one local-path and upstream-path pair per
    copy". The manifest's path: becomes the class. Compared by content,
    text line endings made canonical so a line-ending difference is not
    drift: A, LLR-022, T (`test_the_same_content_matches_across_line_endings`,
    module-tagged by TC-022). Fetched with a timeout: A, N (or D7). A fetch
    that fails is named as unverified, never drift: M ("skips that copy rather
    than failing") with its naming A, T (`test_offline_degrades_to_skip`). An
    absent manifest, or one declaring no file, exits 0: M.
12. **IF-134** (`hooks/pre-commit`, exit-code, to `external:git`; LLR-019).
    Form: "invoked by git at commit with no argument: 0 admits the commit ·
    nonzero refuses it". The failing check is named on the error stream: A,
    LLR-019, T (`tests/test_pre_commit_hook.py` asserts the stale step's name
    in the output). "`--no-verify` skips the invocation": C (git's behaviour).
13. **IF-277** (`coordinator_guard.py`, env, `external:agent CLI`; LLR-423,
    LLR-424). Form: "our reading of the agent tool's environment: the session
    identity variable its tool child processes see and the project-root
    variable its hook processes see, each a string, named as the tool names
    them". The caller's session comes from the first: M, LLR-423. A session the
    command is given overrides it: A, LLR-423, T to confirm (the one test
    passing an explicit session drives the hand-back under TC-317 and TC-318,
    WI-1088's cases; a claim-side test may be owed instead). The default root
    is the second, else the working directory: M, LLR-424. An absent session
    identity is an unnamed caller, which a guarded claim refuses: A, LLR-423,
    T to confirm at the build.
14. **IF-041** (`agent_session.py`, cli, `external:agent CLI`; LLR-026).
    Form: "our reading of the agent command line: the route's command template
    with its model slot replaced by the routed model and its prompt slot,
    where it has one, by the prompt; the prompt on standard input otherwise;
    answered by one headless child's exit code, captured output and timed-out
    flag, and the typed result the tool writes as JSON (a stream result line
    or a last-message file)". The model substituted, the prompt on standard
    input with no prompt slot: M. A Windows command-script shim carrying a
    prompt in its arguments is refused before launch: A, LLR-026, T to confirm
    (`tests/test_session_stdin.py` or the launcher tests). A child writing no
    typed result is reported as having no typed outcome: E, the result
    reader's row. "Because the shell may reparse it": C.
15. **IF-308** (`landing_rules.py`, crossing call, CMP-008 to CMP-007; LLR-358).
    Form: "request: a repository's index, or one commit; answer: refusal
    lines, each naming its tree, an accepted child left under an unaccepted
    parent and the remedy, none when the tree passes". The three call names
    and the remedy helper: S. The index against HEAD and the merge parent, a
    commit against every parent: M. The two prefixes: M. Only a moved status
    counts, an absent row a value: M. A tree touching no spine carrier is not
    read further: M. The refusal, the counted-as-moved and the absent cases:
    M. No HEAD or a root commit is not judged: M. Each line carries its
    remedy: A, LLR-358, T to confirm (`tests/test_parent_first.py`). Reads two
    trees and writes nothing: A, N (or D7).
16. **IF-160** (`score_reviews.py`, file, internal; LLR-046). Form: "the
    review scoreboard, plain text with LF line ends: a four-line comment
    banner naming its writer; one `provider <name> substance=<decimal>
    rounds=<integer>` line per provider, sorted; one `round <n> verdict=
    tier= margin= primary= tripwire= contradiction=` line per recorded round,
    in order". The path: becomes the class. Recording reads the standing
    tallies, decays them by the declared factor, appends the round and
    rewrites the file: M. The same inputs give the same bytes: M ("round trips
    are deterministic"). Advisory, selecting no routing: M ("advisory"). "Written
    by this scorer and by nothing else" (the owner cell) and "no gate takes it
    as evidence": C.
17. **IF-012** (`gen_okf.py`, exit-code; LLR-039). Form: "0 current, vacuous or
    opted out · 1 a differing, missing or extra bundle file, under the
    freshness check". A differing, missing or extra file exits 1: M. Opted
    out, by the setting or the legacy file, or with no real row and no bundle,
    exits 0: M. The check writes nothing: A, N. It names the first twenty
    files on the error stream: A, N (or D7). The write mode exits 0: A, T.
18. **IF-149** (`gen_okf.py`, file; LLR-039). Form: "the knowledge bundle, a
    directory of Markdown files: one per concept under its tier's directory,
    each opening with a generated banner (a reference copy, its source
    registry, its regeneration command) and JSON-scalar YAML front matter, its
    spine links as Markdown links; a table index per tier, a root index and a
    pin of the targeted format version". Sorted, with no clock, reproducing
    its bytes: M. The write mode prunes what the registries no longer produce:
    M. It removes a directory the pruning empties: A, T
    (`test_prune_removes_emptied_tier_directory`). "The sole writer" and "so no
    file can be mistaken for the reviewed truth": C.
19. **IF-292** (`dev-setup.template.sh`, cli, to `external:run.* launcher
    templates`; LLR-320). Form: "the for-run flag, then the interpreter flag
    and an interpreter path when the launcher resolved one; the PowerShell
    twin spells them -ForRun and -Python". A bare run invokes it once from the
    repository root before its menu: E, the launcher's behaviour and its row.
    The twin's file name: dropped.
20. **IF-131** (`gen_arch_map.py`, internal call; LLR-365). Form (internal, so
    not held to the grammar, written in its shape): "request: source roots,
    or a repository root, a tests root and the live test cases; answer: per
    module its summary, imports, declarations and contract bodies, the scan
    surface, the module an import reaches, and the test declarations with
    their refusals, each naming file, line, shape and detail". Eleven names:
    S. The test declarations' refusals and their four shapes: M. Each entry
    point is optional at the call site, an older copy degrading the rules to
    silence: E, the callers' rows. The test-tag reader's caller keeps no guard,
    so a stale module fails loudly: E. One module, or none for a token naming
    none or several or climbing past the top: E (the cross-component rule's
    row, LLR-067).

**The sample's tally.** 67 behavioural clauses: 40 M (60%), 11 E (16%), 16 A
(24%); of the 16 A, 10 are driven, or likely driven, by an existing test (T,
six of them to confirm at the build) and 6 owe a new one (N), four of the six
being D7 candidates. 10 of the 20 bodies need at least one A; 8 of the 19 distinct
constraining rows in the sample gain text (LLR-001, LLR-017, LLR-019, LLR-022,
LLR-026, LLR-039, LLR-358, LLR-423). Every form above names no file and, for
the three crossing `call` rows, no symbol.
<!-- fig: derived="hand count over the twenty bodies above; sentence and character totals from sentences.py at a82ca9c7a" -->

### 3.4 Counts at the base, and what touching a row costs

Extrapolated from the sample (estimates; each slice record carries the
actuals). The sample is light in long bodies (576 characters a body against
861 overall), so the range spans the per-body rate (3.4 clauses a body) and the
per-character rate (5.4 per thousand):

| What | Estimate |
|---|---|
| behavioural clauses leaving the bodies | about 950 (800 to 1,150) |
| of those, matched and deleted (M) | about 570 |
| landing in another row (E) | about 150, perhaps half needing text |
| added to the constraining row (A) | about 230 (190 to 270) |
| new tests owed (N; less under D7) | about 85 (70 to 100); about 30 fewer under D7 |
| constraining design rows amended (of 138) | about 60 (50 to 80) |
| other rows amended for E clauses | about 30 (20 to 50) |
| accepted test cases amended (a new test their text must state) | about 40 (30 to 50) |
| `data` cells generated (Drafted rows, no act; IF-312 owed) | 238, plus IF-179's after its body lands |

**What touching a row costs.** A sitting reads a touched row whole, so its
every clause falls under the three row rules, not just the added ones. Every
one of the 138 constraining rows took its `constrains` link, and was judged
whole, at one of WI-1024's sittings A to D2, after a clause-to-test accounting
and a code-name scrub, so for those
the expected cost is the added clauses and their tests, plus any clause the
sitting now finds no test drives. The E rows were not all touched by WI-1024
and carry the full exposure: WI-1088 measured one such row, LLR-300, at 81
clauses and 36 new tests. The guard is WI-1024's: before each commit a
clause-to-test table for every touched row, and a clause with no driving test
is tested or, by the coordinator's ruling, cut; never left. The biggest rows
(30 over 2,000 characters; LLR-369 at 8,172, LLR-166 constraining 20
interfaces) are named in each slice record so the sitting is warned.

### 3.5 Unresolved destinations

Seven interfaces have no constraining row to receive behaviour at the base.

| Interface | Waits for | Until then |
|---|---|---|
| IF-075 | WI-1088 (LLR-565, the acceptance model) | its body unshrunk; slice 3 takes it once WI-1088 has merged |
| IF-271, IF-274, IF-275 | WI-1088 (LLR-300 re-cut) | slice 4 takes them after WI-1088 |
| IF-272, IF-273 | WI-1090 (LLR-270 rewritten) | slice 4 takes them if WI-1090 has merged; otherwise they stay unshrunk, recorded, for WI-1090 to carry (D11) |
| IF-179 | no body to migrate; LLR-339 constrains it | slice 4 rewrites its cell to the call grammar, then introduces its body equal to that cell in the next commit (the hand-over's introduction state, live) |

Each slice record keeps the per-body table (Appendix A's rows for its
interfaces, with the dispositions filled in); an interface whose destination
is unresolved is listed there with what it waits for, its body untouched. A
behavioural clause whose E destination cannot be found is recorded "no row
states it" and written into the constraining row as A. The Deliverable keeps
the final body-to-row map.

### 3.6 How the reviewer and the sitting check each move

- **The slice record** holds, per body: the old body (verbatim), the new form,
  and one line per clause with its class, its disposition and, for M and E,
  the quoted clause of the row that states it; for A, the new text and the
  test that drives it (node id, and the breakage it caught for N).
- **Mechanical checks before each commit** (scratch drivers, figures quoted in
  the record): every form names no file and no id (a path and id scan), every
  crossing `call` form passes the grammar and the name rule, every cell is the
  generated form (`trace.py --regen-forms` reports every cell current), every
  touched row's text passes the code-name scan, and every touched row's
  clause-to-test table is complete.
- **The reviewer** (code and prose, as WI-1024's slices were reviewed) reads
  the body diff beside the record and asks of each deleted clause whether the
  quoted row really states it.
- **The sitting** gets, once per interface its rows constrain, the old body
  and the new form beside each amended row, and the pointer rules' question
  for each moved clause: does the row now state, and a test drive, what the
  body used to promise? It judges every amended accepted row whole.

## 4. Slicing

Five slices, each merged to trunk and adjudicated on its own with its own
record (`docs/plans/WI-1025/slice-N.md`), its own review and its sitting's
acts; the spec stays in `queued/` until the last closes it (D8). Each brief
estimate takes WI-1024's measure of about 7K characters a row plus about 2K a
migrated interface (its old body and its new form).

| Slice | What | Rows to a sitting | Brief estimate | Sittings |
|---|---|---|---|---|
| 1 | **the mechanism, warn-first** (spec deliverable 1): the normalization and home selection, the body grammar's line breaks, the reader and its readers, the cell writer and command, the hand-over (step, rider), the standing stale report, the name reader and the `call`-form rule, all warn-first; the 160-character length rule retired (D9); the new rows LLR-581 to LLR-584 and TC-691 to TC-694 `Drafted`, held out of sittings until slice 5 (WI-1024's D11); the first RESYNC entry; the documents | none owed (no accepted row amended; LLR-167's text already states the reader's selection) | none | 0 |
| 2 | **CMP-007, CMP-009 and the four `external:` rows**, with the bodies their shared rows constrain: 75 bodies (48,463 characters, 279 sentences, 6 crossing `call` forms, 45 constraining rows). The most varied channels (exit codes, CLIs, files, hooks, the launcher script) and the fewest bodies, so the method meets a sitting before the big slices | about 35 | about 400K | 1, or 2 if it runs over |
| 3 | **CMP-006**, with the CMP-008 bodies its shared rows constrain: 96 bodies (75,603 characters, 400 sentences, 54 crossing `call` forms, 54 constraining rows), IF-075 after WI-1088, IF-312's cell | about 48 | about 530K | 2 |
| 4 | **CMP-008**: 67 bodies (80,866 characters, 340 sentences, the largest bodies, 15 crossing `call` forms, 39 constraining rows), IF-271 to IF-275 after WI-1088 and WI-1090, IF-179's cell and body | about 40 | about 450K | 2 |
| 5 | **the strictness** (spec deliverable 3): the hand-over, the stale report and the `call`-form rule fail; the discharge clause with LLR-408 and SR-248; the new rows' strict wording and their first acceptance; LLR-080 if D4 (b); the second RESYNC entry; the Deliverable and the close-out | about 12 | about 100K | 1 |

Six sittings, about 140 rows (120 to 210). Each migration slice touches
registries, bodies and tests only, and lands after the previous slice's act,
so a sitting's returns correct the next slice before it repeats a mistake.
Trunk stays green throughout: every new finding is a warning until slice 5,
which lands after slice 4's last act, so no strictness rests on a row a
sitting returned. A design row constraining bodies of several owners (the 17
in section 0) takes all its clauses in the first slice that reaches it, so no
row is amended twice: slice 2's ten rows shared with CMP-006 or CMP-008
(LLR-014, LLR-016, LLR-031, LLR-033, LLR-038, LLR-039, LLR-040, LLR-199,
LLR-247, LLR-257) bring IF-026, IF-028, IF-031, IF-033, IF-034, IF-037,
IF-038, IF-142, IF-194 and IF-199 forward into it, and slice 3's three rows
shared with CMP-008 (LLR-058, LLR-288, LLR-367) bring IF-071, IF-085, IF-171,
IF-172, IF-264 and IF-309 into it.
<!-- fig: cmd="sentences.py's grouping, each body assigned to the earliest slice any of its constraining rows reaches (slice 2: CMP-007, CMP-009, external; 3: CMP-006; 4: CMP-008)" rev="a82ca9c7a" -->

## 5. The `call` form and the name reader (Done-when 4)

**The grammar.** The form of a crossing `call` row (the far side names a
component other than its owner, or an external party), read under the
normalization, is `request: <what is passed>; answer: <what returns>`: it
opens with `request: `, the first `; answer: ` divides it, and both parts are
non-empty. Internal `call` rows (27) are not held to it; the migration writes
them in the same shape anyway (D10).

**No symbol.** No token of the form is a name the shipped scripts define,
written as code. A token is written as code when it is backticked, contains
`_`, carries a capital after its first letter, or is followed by `(`; it is
a defined name when the name reader returns it. Each breach is a finding
naming the interface, the token and the shape. With no scan surface the name
rule is not judged and the grammar still is.

**The name reader.** `gen_arch_map.defined_names(src_roots) -> frozenset`,
built once by `ast` over the `.py` files under `[paths] src`: each name a
module defines at module level or class level by `def`, `async def` or
`class`, and each name a module-level assignment binds (annotated, augmented
and unpacked targets included). That is WI-1028's definition word for word,
so its commit check imports this one reader from the module that holds every
other AST walk; `trace.py` already imports `gen_arch_map`.

**Where it runs.** `contract_home.call_form_findings(rows, contracts,
names)`, called from `trace.py`'s interface rules over the reader's forms;
warn-first (advisory lines and a count) until slice 5, then in the interface
failure set of `--strict`.

**The rewrites.** 76 crossing rows: 6 in slice 2, 54 in slice 3, 16 in
slice 4 (IF-179 among them). A sample beside the three in 3.3 (IF-089,
IF-104, IF-308; IF-131 is internal):

| Row | Today's cell | The form |
|---|---|---|
| IF-176 | `open_item_states(root) -> {OI-###: lowercased status}, or None where the repo carries no open-items registry` | request: a repository root; answer: each open item's id with its status, or none where the repository carries no open-items registry |
| IF-141 | `effective_hats: one design row's sorted hat names` | request: one design row, the requirements by id and, optionally, the requirement tree's upward map; answer: the row's effective perspective names, sorted |
| IF-028 | `scan_inventory(src_roots, strict=False) -> (rel, summary, imports, contracts, rows) per module` | request: the declared source roots and whether an unparseable module fails the walk; answer: one record per module, its path, summary, imports, contract declarations and public function rows, a module that cannot be parsed recorded as a parse error |
| IF-179 | `git(root, *argv) -> (code, out); trunk_name(root) -> the declared trunk's name, or raises TrunkUndeclared naming the key` | request: a repository root and a git argument list, or a repository root alone; answer: git's exit code and output, or the declared trunk's name, refused naming the declaration when none is declared |

The behaviour each old cell or body carried ("lowercased", "the example row
left out", "derived on every read") goes through 3.2's dispositions like any
other clause; for IF-176 every one is M in LLR-058.

## 6. The `external:` far-side check and the advisory's retirement (Done-when 5, 6)

**Done-when 5 is met by the definition gate at the base.** LLR-398's rule
(WI-1022) already holds an `external:`-owned row's body to a file whose header
names a component on the row's far side, a finding plain and an error under
`--strict`; the four rows pass it (section 0). This row adds no check: the
reader returns their far-side bodies like any other, the hand-over judges
them like any other, the discharge clause asks the gate's question for them
(section 7), and slice 2 shrinks their bodies to "our reading of" forms. A
test pins that the reader returns an `external:` row's far-side body and that
a far-side body moved into a file of a component off the far side is still
the gate's finding (D12).

**The 160-character rule retires.** Every `data` cell is a form cell once
this row lands, so the length rule (`trace.py`'s `IF_DATA_MAX` and its arm of
`if_data_advisories`) is deleted with its test
(`test_data_over_the_length_ceiling_warns` flips to assert a long cell draws
no length line), and the clean-row test drops the "ceiling 160" noise
string. The other four data-cell rules (work-item id, decision citation,
rationale connective, named symbol or path) stay, now reading the generated
cell. No design row states the length rule (its tests sit in
`tests/test_trace_interfaces.py`, module-tagged by TC-244, whose text does not
mention it), so no row changes. The text that states it changes: the live and
template interface registry headers ("Ceiling 160 characters"), `PROCESS.md`
section 8 ("≤160 characters"), `docs/registry-machinery-reference.md` and the
coordinator-cycle recipes (both copies). Retiring it in slice 1 rather than
slice 5 keeps slices 2 to 4 from printing a warning for every regenerated
form (D9).

**A form names no file.** Enforced by the migration (the path scan in 3.6,
every slice) and reviewed; WI-1028's commit check refuses a boundary file's
name in an interface row. This row adds no file-name rule of its own (D12).

## 7. The rows (Done-when 7 and S5)

### 7.1 What the spec's list comes to at the base

- **LLR-042** no longer holds the contract gate's slices: WI-1024 slice 5 left
  it "Architecture-connectivity coverage warns", and its sentence "where a
  contract body sits, and whether one exists, is the definition gate's rule"
  stays true. No change.
- **LLR-041** ("IF-tier integrity") states no `data`-cell rule, so the
  length rule's retirement changes none of its clauses; the `call`-form rule
  is its own obligation (LLR-584). No change (D13).
- **LLR-080** draws seams labelled by id and shows no form; no change under
  D4 (a). Under D4 (b) it gains one clause: "Each seam's edge carries, as its
  hover text, its interface's form as the effective-contract reader returns
  it," with a test in `tests/test_traj_views.py` (TC-081).
- **WI-1023's successor discharge row is LLR-408.** WI-1023 retired LLR-180
  with LLR-403 named its successor; WI-1056 later split SR-248 into discharge
  (SR-248, LLR-408), placement (SR-249, LLR-403) and the back-link reading
  (SR-250, LLR-405). The discharge rule lives in LLR-408, so the clause goes
  there, and SR-248 with it, since the clause would otherwise exceed its
  parent (rule 3; D14).
- **LLR-398** (the definition gate) and **LLR-167** (the brief's linked
  interface) already state what this row keeps, the cell as home until code
  states a body and the brief's selection between the two; neither changes.

### 7.2 The new rows

`Drafted`, phase 6 (the variant-F precedent). LLR-581 sits under SR-159 with
LLR-398, the row that already states "the row's data cell being the
contract's home until code states it": the reader is the positive statement
of where that home is, and SR-159's acceptance includes "declared seams render
without changing the verdict". LLR-582 to LLR-584 are rules with findings at a
declared severity, which SR-157 holds by its own acceptance ("A rule added at
one of those sites is in this row's scope by default"). SR-185 (a change to
one side of a requirement/interface relationship carries its counterpart) is
served by the drift a generated cell shows on an approved row, judged by the
sitting; no row decomposes it here. Each TC verifies its SR and LLR and names
no interface. Slice 1 writes the warn-first sentence in brackets; slice 5
replaces it with the strict one.

**LLR-581** (SR-159) "An interface's form is read from one home: its body once
one file states it, its row's data cell before".
- `detail`: "An interface's form is read from one of two homes. While no file
  on the declared scan surface states the interface's contract body, its form
  is the row's data cell, and it has none when the row carries no data cell.
  Once exactly one file states the body, its form is the whole body, from the
  text after its opener to the next opener, a blank line or the end of the
  header, each line's surrounding whitespace dropped and its line breaks
  kept; an interface an external party owns is read the same way from the
  file stating its body. An interface whose body two or more files state has
  no form. With no scan surface, every interface's form is its data cell. Two
  forms are the same when they are equal after their line endings become line
  feeds, each line is stripped, the empty lines are dropped and the rest are
  joined with single spaces. The interface reference lists every stated body
  under its file and every interface whose form is its data cell in a
  section of its own, and the adjudication brief shows a linked interface's
  form as read."
- Clause accounting (all new, each driven by TC-691's tests): the cell home
  and the no-cell case; the body home with its extent and line breaks; the
  external owner read alike; two bodies, no form; no surface; the
  normalization; the reference's two sections; the brief's form.

**TC-691** (verifies SR-159, LLR-581). `method`: "Read the forms of a
project's interfaces: one with a data cell and no body, one with neither, one
whose body a file of its owner states over three wrapped and indented lines,
one owned by an external party whose body a far-side component's file states,
and one whose body two files state; then the same project in the scan
profile's files mode. Compare texts differing only in line endings,
indentation, empty lines and wrapping, and two differing in one word. Render
the interface reference, and the adjudication brief for a row linking the
interface with a body and the one without." `expected`: "The first reads its
cell, the second has no form, the third reads its body's three lines with
their breaks and without the indentation, the external one reads its far-side
body and the twice-stated one has no form; in files mode each reads its cell.
The texts differing only in layout are the same form and the two differing in
a word are not. The reference lists the bodies under their files and the
cell-homed interfaces in their own section; the brief shows each linked
interface's form as read."

**LLR-582** (SR-157) "An interface's data cell is generated from its body, and
a stale cell is reported".
- `detail`: "Where exactly one file states an interface's contract body, the
  form regeneration writes the row's data cell as the body's form with its
  line breaks, writing no other cell, row or byte of the registry and leaving
  a cell already equal to it unwritten, and prints the interfaces it wrote or
  that every cell is current. It refuses, writing nothing, a registry kept in
  a carrier other than the keyed-table form, and a rewrite that does not read
  back as exactly those cells changed. An interface whose body exists and
  whose data cell is not the same form as that body is stale, and the
  trajectory check reports each stale interface, naming it and the file
  stating its body, [slice 1: as a warning that changes no exit code] [slice
  5: as a finding that fails its strict run]."
- Clause accounting (new; TC-692): the write and its line breaks; nothing else
  written; the unchanged cell; the report line; the carrier refusal; the
  read-back refusal; the stale report and its severity.

**TC-692** (verifies SR-157, LLR-582). `method`: "Regenerate the forms of a
project whose registry holds a row with a stale cell over a two-line body, a
row whose cell is already its body's form, a row with no body, a comment and a
byte-order mark; regenerate again; then over the legacy carrier, and over a
rewrite forced not to read back. Run the trajectory check, plain and strict,
over the stale project." `expected`: "The first run writes the stale row's
cell as the body's two lines and changes no other byte, and names that row;
the second says every cell is current. The legacy carrier and the forced
rewrite are refused with nothing written. The check names the stale interface
and its file, and its exit status is as the row's severity clause states."

**LLR-583** (SR-157) "A commit hands an interface's contract between its two
homes only as the transition states allow".
- `detail`: "For each interface whose body, body presence, data cell or row
  differs between a commit and a parent, the hand-over judgement compares the
  two trees, a body existing in a tree when exactly one file on that tree's
  declared scan surface states it. With no body in either tree the data cell
  is authored and not judged. With a body in both, the commit's data cell must
  be the same form as the commit's body, or the cell is stale. A body the
  commit introduces must be the same form as the parent's data cell, or, for a
  row the commit adds, as the commit's data cell; and a commit that changes
  the data cell's form while it introduces the body is refused. A body the
  commit removes must be stated by another file in the same commit, or its row
  retired in it, or the removal is refused. Each refusal names the tree, the
  interface and its state, with its remedy. The commit hook judges the index
  against its parent, and against the merge parent during a merge; the merge
  slot judges every lane commit against each of its parents. A tree with no
  parent is not judged, nor is an interface two or more files state on either
  side. A changed path list git cannot produce, or a commit-side file it lists
  that cannot be read, is a refusal naming it. [slice 1: Each refusal is
  printed as a warning and admits the commit.] [slice 5: Each refusal fails
  the commit step and refuses the lane at the merge slot.]"
- Clause accounting (new; TC-693): the four states; the move; the added row;
  the cell-change refusal; the removal and the retirement; the line's parts;
  the index, the merge parent and the lane commits; the root commit and the
  two-body skip; the unreadable list or file; the severity.

**TC-693** (verifies SR-157, LLR-583). `method`: "Over git repositories, commit
and stage in turn: a cell change with no body; a body edit leaving the cell
stale; the same edit with the cell regenerated; a body moved to another file
of the owner; a body introduced equal to the parent's cell, unequal to it, and
equal to it while the cell changes; a row added with its body and its
generated cell; a body removed while the row stays, and removed with the row
retired. Judge the index, a merge in progress, and a lane's commits through
the merge slot's walk; judge a root commit and an interface two files state;
and judge with the changed-path list made to fail." `expected`: "The authored
cell change, the regenerated edit, the move, the matching introduction, the
added row and the retirement pass; the stale cell, the unmatched
introduction, the introduction with a cell change and the unmoved removal are
each one line naming its tree, interface and state with its remedy; the merge
parent and each lane commit are judged; the root commit and the twice-stated
interface are not; the failed list is a refusal naming it; and the exit status
is as the row's severity clause states."

**LLR-584** (SR-157) "A crossing call interface's form is a typed request and
answer that names no code".
- `detail`: "The form of each live interface whose channel is call and whose far
  side names a component other than its owner, or an external party, reads,
  once its lines are joined, as request: then what is passed, then a semicolon
  and answer: then what returns, both parts non-empty and in that order. No
  token of the form is a name the shipped scripts define written as code: a
  name a source module defines at module or class level by a function or class
  definition, or binds at module level by assignment, counts when it is
  backticked, contains an underscore, carries a capital after its first
  letter, or is followed by an opening parenthesis. Each form breaking either
  rule is reported, naming the interface and the rule, and the token for the
  second, [slice 1: as a warning that changes no exit code] [slice 5: as a
  finding that fails the strict check]. An internal call interface is not
  judged; with no scan surface the name rule is not judged."
- Clause accounting (new; TC-694): the scope; the grammar, its order and its
  two non-empty parts; each of the four code shapes against a defined name; a
  code-shaped token no script defines admitted; module, class and assigned
  names counted and a nested function's not; the internal row; no surface; the
  severity.

**TC-694** (verifies SR-157, LLR-584). `method`: "Over a project whose scripts
define a function, a class with a method, a module constant and a nested
function, check crossing call forms: one in the grammar naming none; one with
the parts reversed, one lacking its answer, one with an empty request; one
naming the function backticked, one naming the constant, one naming the class
with its capital, one naming the method followed by a parenthesis, one naming
the nested function and one naming a code-shaped word no script defines; an
internal call row breaking both rules; then the same project in files mode."
`expected`: "The grammatical form passes; the three malformed ones are each
reported for the grammar; the four defined names are each reported naming the
token and its shape; the nested function's name and the undefined word are
not; the internal row is not judged; in files mode only the grammar is judged;
and the exit status is as the row's severity clause states."

### 7.3 The amended rows (slice 5)

**LLR-408** (SR-248; TC-485). Text only; keeps `Accepted`, drifts.
- `detail`: "A design row is discharged when a live test case's verifies cell
  names it, whatever that case's verification kind, and, where it constrains
  an interface, while that interface's contract is realized: its body stated
  by exactly one file on the declared scan surface, whose component
  declaration names the interface's owner or, for an interface an external
  party owns, a component the row lists on its far side. This is what the
  design tier requires in the cross-row orphan pass LLR-201 places ('an LLR its
  SR parent and TC'): the pass reports a design row past Drafted that no live
  case verifies, naming the row, and each constrained interface of such a row
  that is not realized, naming the row and the interface, and the strict check
  fails on either; a Drafted design row is not reported for either while it
  stays Drafted, and with no scan surface the realization is not judged."
- `rationale`: the existing text kept, one sentence added after its first:
  "Where the row states the behaviour across an interface, the evidence of its
  delivery also includes the contract that behaviour is stated against,
  realized in the component that answers for it."
- Clause accounting. Kept (3): discharged when verified, any kind; the pass
  reports an unverified row past Drafted, naming it, and strict fails; a
  Drafted row is not reported. Added (4): a constrained interface must be
  realized; what realized means, owner or far side; the report naming row and
  interface, strict failing; files mode not judged. TC-485 gains a test in
  `tests/test_llr_trace_cells.py` driving the four.

**TC-485** (verifies SR-248, LLR-408). `method` gains: "Then run the orphan
rules over an Accepted design row verified by a case and constraining an
interface whose body a file of its owner states, one constraining an interface
with no body, one constraining an external party's interface whose body a
far-side component's file states, and a Drafted row constraining an
interface with no body, and over the same project in files mode."
`expected` gains: "The row whose interface is realized and the external one
are not reported; the row constraining the bodiless interface is reported
naming it and the interface, and the strict check fails; the Drafted row is
not reported; in files mode none is reported for realization."

**SR-248** (rule 3). Text only; keeps `Accepted`, drifts.
- `title` unchanged.
- `requirement`: "The delivered harness shall report as undischarged each
  design-tier row past its Drafted status that no live test case verifies, or
  that constrains an interface whose contract the component answering for it
  does not state."
- `acceptance_criteria` gains: "A design row past Drafted that constrains an
  interface is reported, naming the row and the interface, unless exactly one
  file of the interface's owner component, or for an interface an external
  party owns a component on its far side, states its contract; the strict check
  exits nonzero for it; a Drafted row is not reported for it, and a project
  whose scan profile reads no source is not judged for it."
- `rationale` gains, after its fourth sentence: "A row constraining an
  interface states behaviour against that interface's contract, and the
  process mints a seam's contract in its owner's header before its code, so
  the contract's realization in the component that answers for it is part of
  the row's delivered claim."
- Clause accounting: every existing clause kept; the added clauses each
  driven by TC-485's new test (TC-485 verifies SR-248 directly).

**IF-312** (`Accepted`): its `data` cell is generated from its body in the
slice that migrates CMP-006 (slice 3), an amended cell owed to that sitting.

**The rows the migration amends** are listed per slice with their clause
accounting (3.6); this plan lists none of them in full because their text
follows from each body's dispositions.

## 8. The RESYNC entries

Two, since the strictness lands in its own slice, after WI-1024's two variant-F
entries and anchored at the commit before each slice's first change:

- **Slice 1:** "An interface's contract has one home at a time: its row's
  `data` cell until code states a body, then the body, with the cell generated
  and the hand-over checked warn-first [since `<slice 1's base>`]". What
  changed: the reader (`contract_home.py`), the normalization, the body
  grammar's line breaks, `trace.py --regen-forms`, the `contract-handover`
  commit step and the merge slot's rider (warn-first), the standing stale
  report, the name reader and the `call`-form report (warn-first), the
  interface reference's row-home section, the 160-character rule's
  retirement. What to do: (1) run `python scripts/trace.py --regen-forms`
  once and commit the registry; every cell becomes its body's form, line
  breaks kept, and nothing is stale; (2) shrink each body to its form, moving
  each behavioural sentence into the design row (or, at the system boundary,
  the requirement) whose `constrains` names the interface, or deleting it
  where that row already states it; rerun `--regen-forms` in the same commit;
  (3) rewrite each crossing `call` body as `request: ...; answer: ...` naming
  no symbol, the names kept in the docstring outside the body; (4) give a
  `file`-channel form the artifact's class, not its path; (5) never change a
  row's cell and introduce its body in one commit, and never delete a body
  without moving it or retiring the row. Kit-owned files: every script,
  `hooks/pre-commit`, `registries/interfaces.template.toml`, `PROCESS.md`,
  the skills. Project-owned: the project's interface registry (its cells, and
  its header if it keeps the template's), its bodies, its design rows.
- **Slice 5:** "The hand-over, the stale cell and the crossing `call` form fail
  `--strict` and the commit floor, and a design row constraining an interface
  is discharged only once the interface's contract is realized [since
  `<slice 5's base>`]". What to do: clear the slice-1 warnings first (step 1
  above clears every stale cell); give every interface an accepted design row
  constrains a body in its owner's file (a seam's header is minted before its
  code, `PROCESS.md` section 8); the discharge rule is not judged in files
  mode.

## 9. The tests, by module, red first

| Module | Tests | Done-when |
|---|---|---|
| `tests/test_contract_home.py` (new, in-process, smoke) | the reader: the cell home, no cell, the body home with its line breaks, the external far-side body, two bodies, no surface (red first: no reader) | 1 |
| same | the normalization's equal and unequal pairs | 1 |
| same | the writer: writes only the stale cell with its line breaks, keeps every other byte and the byte-order mark, leaves a current cell, prints its line, refuses the CSV carrier and a rewrite that will not read back | 1 |
| same | the stale report, warn-first (red first) and, slice 5, strict | 1, 2 |
| same | the hand-over over two in-memory trees: each state's pass and refusal, the move, the added row, the two-body skip, the fast exit (red first per state) | 2 |
| same | the `call`-form rule: the grammar's three breaches, each code shape against a defined name, an undefined name admitted, the internal row, no surface (red first) | 4 |
| `tests/test_contract_handover_git.py` (new, real repositories, `SLOW_MODULES`) | each state over staged commits; the merge parent; the lane-commit walk through the merge slot's rider; the root commit; the failed path list; the hook runs the step | 2 |
| `tests/test_gen_arch_map.py` | the body grammar keeps line breaks and the reference renders each body as before; the reference's row-home section; `defined_names` takes module- and class-level definitions and module-level bindings and not a nested function | 1, 4 |
| `tests/test_trace_interfaces.py` | the length rule's test flips (a long cell draws no length line), the clean-row noise list drops it; the `call`-form lines through `trace.py --strict` (exit 0, then 1 in slice 5) | 4, 6 |
| `tests/test_amendment_brief_links.py` | a linked interface shows the reader's form (re-pinned over the reader) | 1 |
| `tests/test_llr_trace_cells.py` | slice 5: the discharge clause (TC-485) | 7 |
| `tests/test_commit_floor_census.py`, `tests/test_pre_commit_hook.py` | the new step is classified in the floor and runs in the hook | 2 |
| `tests/test_text_then_act.py` and the merge slot's walk tests | the rider is registered and refuses a lane in slice 5 | 2 |
| the tests LLR-406's case names (the evidence column) | the evidence writer over the extracted carrier cell writer, behaviour unchanged | 1 |
| `tests/test_if_owner_component.py` | the far-side body read by the reader; a body moved off the far side stays the gate's finding (D12) | 5 |
| migration slices | one new test per N clause, in the module holding its row's TC's tests, each red against a deliberate breakage | 3 |
| `tests/test_import_layers.py`, `tests/test_module_size_ratchet.py`, `tests/test_complexity_ratchet.py`, `tests/test_dogfood_sync.py`, `tests/test_trace_golden.py`, `tests/test_bootstrap.py` | the new module under the threshold; reviewed bumps for `trace.py`, `check.py`, `gen_arch_map.py`; the live and template registry headers in step; the golden report without the length lines; a fresh scaffold clean | all |

**The smoke tier.** 4078 collected against `max-tests = 4235`. Slice 1 adds
about 30 in-process cases (the git-repository module is slow); the migration
adds about 85 new tests (fewer under D7), mostly in existing smoke modules, so
slice 3 or 4 is likely to cross the stamp. The slice that crosses it
re-stamps on the branch with its reason and about 4% headroom over the
measured count (the drill's rule 16), and the coordinator reconciles it with
the siblings' stamps at the merge.

**Each slice's run** (builder rule 5): every test module importing a changed
module (`contract_home` new; `gen_arch_map`, `trace`, `check`,
`arch_interfaces`, `arch_tags`, `spine_carrier`, `amendment_brief`,
`text_then_act`, `kitlib/spine`, `kitlib/git` changed in slice 1; the touched
TCs' modules in each migration slice), the four ratchet and sync modules,
`trace.py --root . --strict`, `check_trajectory.py --root . --strict`, then
`run_menu.py smoke` once.

## 10. Where WI-1083, WI-1088 and WI-1090 move what was measured

| Branch | What it changes here | How the build re-measures |
|---|---|---|
| WI-1083 (about to merge) | `trace.py`'s gating printer: conflicts with this row's `trace.py` wiring (the length rule's deletion, `--regen-forms`, the `call`-form lines, slice 5's discharge wiring) and the `trace.py` size stamp both re-stamp | after trunk comes in: `check_complexity.module_sloc` on `trace.py`, the size-ratchet entry, and a `trace.py --strict` run compared with section 0's summary line |
| WI-1088 | IF-075, IF-271, IF-274, IF-275 gain constraining rows (LLR-300 re-cut, LLR-564, LLR-565; TC-317, TC-339, TC-664): four destinations resolve, LLR-300 and LLR-565 become destination rows (LLR-300 at 81 clauses: its exposure is WI-1088's), and the coverage line's "6 through a naming test case" falls; IF-145's acceptance-brief clause (3.3, entry 1) may find its E row in LLR-565; any body WI-1088 edits changes Appendix A's figures for it | rerun the scratch census and destination table at the merged base; diff Appendix A's rows for IF-075 and IF-271 to IF-275 and the six bodies' text; read LLR-300, LLR-564 and LLR-565 whole before slice 3 (IF-075) and slice 4 (the rest); the coverage line from `trace.py --strict` |
| WI-1090 (queued, needs WI-1088) | LLR-270 rewritten to constrain IF-272 and IF-273: two destinations resolve; the coverage line falls to none through a naming case alone | the same, before slice 4; if WI-1090 has not merged by then, the two bodies stay unshrunk and are recorded (D11) |

The two siblings that read this row: WI-1030's check A reads `effective_contracts`
(section 1 says what it returns with no body and for a far-side body), and
WI-1028's commit check reads `gen_arch_map.defined_names` (section 5, its
definition word for word).

## 11. Documents

`PROCESS.md` section 8 (the `Data` sentence: the cell is the form, generated
from the body once one exists; the hand-over's two refusals; the length rule
gone; a watched-file delta, re-stamped in the byte-budget skill), the live
and template interface registry headers (the `data` field and "THE
DEFINITION LIVES BESIDE THE CODE": one home at a time, the generated cell,
the regeneration command), `docs/registry-machinery-reference.md` and
`docs/enforcement-audit.md` (the reader, the step, the stale report, the
`call`-form rule, the length rule's retirement), the spine-authoring skill
(what a form is, the per-channel guide, once, pointing at `PROCESS.md`; its
copies), the coordinator-cycle recipes (both copies) where they state the
160-character rule, and the interface reference regenerated. Each states the
rule once and points at `PROCESS.md`.

## 12. Risks

- The migration is the largest rewrite of accepted text since WI-1024: about
  140 rows over six sittings, the critical path four merges long, with
  WI-1088 and WI-1090 on it for seven interfaces.
- A sitting reading a touched row whole can find a clause no test drives in
  text it accepted a week ago; the clause-to-test table before each commit is
  the guard, as in WI-1024.
- The extrapolation rests on twenty mostly short bodies; slice 2's actuals
  re-estimate slices 3 and 4 before they are cut.
- The discharge clause makes every adopter's accepted constraining row owe a
  realized contract at slice 5; the RESYNC entry and the files-mode exemption
  bound it, and header-first minting (`PROCESS.md` section 8) is the process
  that already asks for it.

## 13. Decisions for the coordinator to confirm

1. **D1.** The reader, the cell writer, the hand-over and the `call`-form rule
   live in a new `contract_home.py` (CMP-006); the normalization and the pure
   home selection in `kitlib/spine.py`; the grammar's line breaks,
   `text_contracts` and the name reader in `gen_arch_map.py`. The reader and
   the hand-over are offered as calls with no interface row of their own, as
   `arch_interfaces.contract_homes` is today, the cross-component cover being
   component-level; the alternative is two new interface ids for them, which
   the brief does not give.
2. **D2.** The cell is written by `trace.py --regen-forms`; the TOML
   line-span writer moves from `arch_tags.write_evidence` into one
   `spine_carrier.write_cells` that both columns call.
3. **D3.** The interface reference and the adjudication brief call the
   reader; the knowledge bundle, the build brief and the review brief keep
   reading the generated cell, which the hand-over holds equal to the form.
   The alternative calls the reader from all five.
4. **D4.** LLR-080 is left unchanged, the dashboard drawing no form: (a). Or
   (b): each How-SW seam edge carries its form as hover text, LLR-080 gaining
   one clause and TC-081 one test, in slice 5.
5. **D5.** The hand-over and the stale report are warn-first by a module
   constant flipped in slice 5, with no adopter dial; the hand-over judges
   only interfaces a commit changes, and the standing stale report covers the
   rest.
6. **D6.** "Changes the cell" in the introduction rule means changes its
   form under the normalization, so a pure reflow is not a change.
7. **D7.** A behavioural clause no consumer relies on and no test drives may
   be kept as docstring prose outside the body, claimed by no row, only by
   the coordinator's per-clause ruling in the slice record; the default is
   to add it with a new test (four of the sample's six new tests are such
   clauses).
8. **D8.** Five slices (the mechanism; CMP-007, CMP-009 and the external rows;
   CMP-006; CMP-008; the strictness), each merged and adjudicated in turn, the
   spec closing at the last; the new rows held out of sittings until slice 5.
9. **D9.** The 160-character rule retires in slice 1, not with the strictness
   in slice 5 as S1 orders it, so slices 2 to 4 do not warn on every
   generated form.
10. **D10.** The grammar is checked on crossing `call` rows only, as the spec
    says; the migration writes the 27 internal ones in the same shape
    unchecked.
11. **D11.** IF-272 and IF-273 wait for WI-1090: slice 4 takes them if it has
    merged, otherwise they stay unshrunk and recorded and WI-1090 carries
    their behaviour into LLR-270 (its brief to say so). IF-075 and IF-271,
    IF-274, IF-275 wait for WI-1088, which merges before the build starts.
12. **D12.** Done-when 5 is met by the existing definition gate (LLR-398):
    this row adds tests, not a check; and no file-name rule is added for
    forms, WI-1028's commit check enforcing it.
13. **D13.** LLR-042 and LLR-041 are left unchanged (their texts state
    nothing this row changes); the `call`-form rule is its own row, LLR-584,
    rather than a clause of LLR-041.
14. **D14.** The discharge clause goes to LLR-408 (the discharge row since
    WI-1056's split), with SR-248 amended so the row stays within it; it lands
    with the strictness in slice 5, strict at once, after slice 4 gives IF-179
    its body. "A valid realization" is read as the one body in a file of the
    owner component, or of a far-side component for an `external:` row, not
    judged in files mode.
15. **D15.** LLR-581 sits under SR-159, beside LLR-398; LLR-582 to LLR-584
    under SR-157; none under SR-185.
16. **D16.** Ids: LLR-581 to LLR-584 and TC-691 to TC-694 for the mechanism;
    the migration mints from LLR-585 and TC-695 only where a body's behaviour
    has no row to land in and the coordinator agrees, and stops and asks past
    the brief's ranges.
17. **D17.** IF-179's form reaches its body by the hand-over's own route in
    slice 4: its cell rewritten to the call grammar in one commit, its body
    introduced equal to that cell in the next.

## Revision 2: the coordinator's rulings

Given on 2026-11-29 over `b66bdcb76`, before slice 1 builds.

- **D1 confirmed, with a condition.** If the strict connectivity check reports
  an undeclared crossing for the reader's or the hand-over's callers, the
  check is not bent: interface rows are minted from IF-327 to IF-330 (granted
  for that case only), each owned and constrained like any other, and the
  slice record says so.
- **D2 confirmed.** `trace.py --regen-forms` follows `--regen-evidence`'s
  precedent, one `spine_carrier.write_cells` serving both; `trace.py`'s size
  stamp is re-stamped with its reason if it must move.
- **D3 confirmed.**
- **D4: option (a).** LLR-080 stays unchanged: nothing today renders a form,
  and the operator wants care against over-design. S5's LLR-080 is recorded
  as answered "no change needed".
- **D5 and D6 confirmed.**
- **D7 confirmed.** The default is to add the clause with a new test; any
  docstring exception goes to the coordinator per clause, batched in a slice
  record, never decided by the builder.
- **D8 confirmed.** One slice at a time, each merged and adjudicated before the
  next builds; LLR-581 to LLR-584 and TC-691 to TC-694 stay `Drafted` and out
  of sittings until slice 5.
- **D9 confirmed.** The 160-character advisory retires for form cells in
  slice 1.
- **D10 to D13 confirmed.**
- **D14 confirmed.** The discharge clause goes in LLR-408, with SR-248 amended
  as text only and owed to a sitting, landing strict in slice 5.
- **D15 to D17 confirmed.** Ids past LLR-584 and TC-694 only with the
  coordinator's agreement.

Trunk is brought in before slice 1 (WI-1083 and WI-1089, merged at
`6ca20f7ed`, merge base `a07e7ffac`); WI-1088 merges later, and slice 1
touches none of its rows or its interfaces (IF-075, IF-271 to IF-275).

## Appendix A: each interface's body and destination at the base

"Body in" is a path under `project-trajectory/scripts/` when it shows a bare
file name, else a repository path. "Sent." is the sentence count by section
0's rule. "Destination" is the design rows whose `constrains` names the
interface (WI-1024's population), the rows the body's behaviour is judged
against first.
<!-- fig: cmd="measure.py and sentences.py over the worktree: the harvest above joined with each live LLR's constrains cell (tomllib)" rev="a82ca9c7a" -->

| IF | Channel | Owner | Body in | Chars | Sent. | Crossing call | Destination |
|---|---|---|---|---:|---:|:-:|---|
| IF-001 | stdout | CMP-006 | `trace.py` | 387 | 3 |  | LLR-001 |
| IF-002 | exit-code | CMP-007 | `check_docs.py` | 410 | 3 |  | LLR-012 |
| IF-003 | exit-code | CMP-007 | `check_flows.py` | 647 | 3 |  | LLR-013 |
| IF-004 | stdout | CMP-007 | `check_perf.py` | 721 | 4 |  | LLR-014 |
| IF-005 | stdout | CMP-007 | `check_privacy.py` | 604 | 3 |  | LLR-493 |
| IF-006 | exit-code | CMP-007 | `check_stubs.py` | 535 | 4 |  | LLR-016 |
| IF-008 | stdout | CMP-007 | `check_doc_refs.py` | 496 | 4 |  | LLR-038 |
| IF-009 | exit-code | CMP-006 | `check_trajectory.py` | 671 | 5 |  | LLR-034 |
| IF-010 | cli | CMP-006 | `gen_arch_map.py` | 654 | 3 |  | LLR-023 |
| IF-011 | exit-code | CMP-009 | `gen_trajectory.py` | 790 | 6 |  | LLR-130 |
| IF-012 | exit-code | CMP-009 | `gen_okf.py` | 612 | 3 |  | LLR-039 |
| IF-013 | exit-code | CMP-007 | `check.py` | 192 | 2 |  | LLR-006 |
| IF-014 | bytes | CMP-009 | `bootstrap.py` | 772 | 4 |  | LLR-010 |
| IF-015 | git | CMP-008 | `agent_loop.py` | 1287 | 6 |  | LLR-028 |
| IF-016 | stdout | CMP-007 | `check_vendored.py` | 794 | 5 |  | LLR-022 |
| IF-017 | stdout | CMP-009 | `gen_cases.py` | 661 | 4 |  | LLR-024 |
| IF-018 | file | CMP-009 | `gen_release_checklist.py` | 1406 | 8 |  | LLR-033 |
| IF-019 | file | CMP-009 | `gen_skills_index.py` | 561 | 3 |  | LLR-025 |
| IF-020 | exit-code | CMP-007 | `subagent_gate.py` | 329 | 4 |  | LLR-040 |
| IF-021 | file | CMP-006 | `docs/requirements/README.md` | 535 | 4 |  | LLR-166 |
| IF-022 | file | CMP-007 | `docs/stack.ini` | 1619 | 4 |  | LLR-007 |
| IF-023 | file | CMP-006 | `docs/work/README.md` | 681 | 4 |  | LLR-388 |
| IF-024 | file | CMP-006 | `docs/work/README.md` | 241 | 1 |  | LLR-035 |
| IF-025 | file | CMP-006 | `README.md` | 563 | 3 |  | LLR-023 |
| IF-026 | file | CMP-006 | `README.md` | 354 | 3 |  | LLR-016 |
| IF-028 | call | CMP-006 | `gen_arch_map.py` | 402 | 3 | x | LLR-038 |
| IF-029 | file | CMP-009 | `docs/runtime-flows.md` | 610 | 4 |  | LLR-013 |
| IF-030 | file | CMP-009 | `docs/README.md` | 772 | 4 |  | LLR-012 |
| IF-031 | file | CMP-006 | `docs/requirements/performance-budgets.csv` | 699 | 4 |  | LLR-014 |
| IF-032 | git | ext: git | `check_privacy.py` | 519 | 3 |  | LLR-017 |
| IF-033 | file | CMP-006 | `docs/requirements/README.md` | 290 | 2 |  | LLR-039 |
| IF-034 | file | CMP-006 | `docs/requirements/README.md` | 379 | 2 |  | LLR-033 |
| IF-035 | file | CMP-009 | `project-trajectory/skills/README.md` | 777 | 4 |  | LLR-279 |
| IF-036 | bytes | ext: upstream docs | `check_vendored.py` | 591 | 3 |  | LLR-022 |
| IF-037 | file | CMP-008 | `docs/process.toml` | 888 | 5 |  | LLR-031 |
| IF-038 | file | CMP-008 | `docs/process.toml` | 558 | 4 |  | LLR-040 |
| IF-039 | bytes | CMP-009 | `project-trajectory/registries/README.md` | 625 | 4 |  | LLR-171 |
| IF-040 | exit-code | CMP-007 | `check.py` | 546 | 4 |  | LLR-006 |
| IF-041 | cli | ext: agent CLI | `agent_session.py` | 799 | 4 |  | LLR-026 |
| IF-042 | exit-code | CMP-006 | `trace.py` | 411 | 3 |  | LLR-002 |
| IF-043 | exit-code | CMP-007 | `check_privacy.py` | 566 | 3 |  | LLR-493 |
| IF-045 | file | CMP-008 | `docs/agents.toml` | 1235 | 7 |  | LLR-044 |
| IF-046 | call | CMP-008 | `score_reviews.py` | 1058 | 5 | x | LLR-046 |
| IF-047 | file | CMP-008 | `score_reviews.py` | 457 | 3 |  | LLR-046 |
| IF-048 | stdout | CMP-009 | `run_menu.py` | 631 | 4 |  | LLR-047 |
| IF-049 | file | CMP-007 | `docs/stack.ini` | 406 | 2 |  | LLR-047 |
| IF-050 | file | CMP-006 | `derive_stage.py` | 979 | 5 |  | LLR-186 |
| IF-051 | file | CMP-006 | `docs/requirements/README.md` | 374 | 3 |  | LLR-393 |
| IF-054 | file | CMP-006 | `docs/work/README.md` | 1366 | 8 |  | LLR-058, LLR-288 |
| IF-056 | call | CMP-006 | `check_trajectory.py` | 462 | 3 | x | LLR-035 |
| IF-057 | file | CMP-006 | `docs/requirements/interfaces.toml` | 384 | 2 |  | LLR-069 |
| IF-059 | file | CMP-006 | `docs/requirements/README.md` | 448 | 4 |  | LLR-071 |
| IF-060 | exit-code | CMP-006 | `plan_coverage.py` | 714 | 2 |  | LLR-069 |
| IF-068 | file | CMP-007 | `docs/stack.ini` | 531 | 3 |  | LLR-495 |
| IF-069 | exit-code | CMP-007 | `check_coverage.py` | 736 | 3 |  | LLR-098 |
| IF-070 | file | CMP-007 | `docs/coverage-floors` | 573 | 5 |  | LLR-098 |
| IF-071 | call | CMP-008 | `schedule.py` | 411 | 3 | x | LLR-058 |
| IF-072 | file | CMP-007 | `docs/declared-absences` | 610 | 4 |  | LLR-038 |
| IF-073 | file | CMP-006 | `docs/requirements/open-items.toml` | 2201 | 15 |  | LLR-288, LLR-299 |
| IF-074 | file | CMP-009 | `gen_open_items.py` | 2300 | 5 |  | LLR-118 |
| IF-075 | call | CMP-006 | `trace.py` | 1301 | 5 | x | unresolved: WI-1088 (LLR-565) |
| IF-077 | call | CMP-007 | `check_docs.py` | 533 | 3 | x | LLR-077 |
| IF-078 | call | CMP-006 | `wi_convert.py` | 679 | 3 | x | LLR-136 |
| IF-079 | file | CMP-006 | `docs/work/README.md` | 428 | 3 |  | LLR-136 |
| IF-080 | exit-code | CMP-008 | `integrate.py` | 2240 | 10 |  | LLR-140 |
| IF-081 | exit-code | CMP-008 | `trunk_step.py` | 728 | 3 |  | LLR-137 |
| IF-082 | call | CMP-006 | `check_trajectory.py` | 288 | 2 | x | LLR-035 |
| IF-083 | call | CMP-006 | `check_trajectory.py` | 347 | 2 | x | LLR-035 |
| IF-084 | call | CMP-006 | `check_trajectory.py` | 203 | 2 | x | LLR-035 |
| IF-085 | call | CMP-008 | `schedule.py` | 364 | 2 | x | LLR-058 |
| IF-086 | exit-code | CMP-007 | `check_figures.py` | 755 | 5 |  | LLR-146 |
| IF-088 | call | CMP-009 | `pending.py` | 707 | 4 | x | LLR-198 |
| IF-089 | call | CMP-006 | `trace.py` | 421 | 3 | x | LLR-001 |
| IF-091 | call | CMP-006 | `acceptance_record.py` | 3559 | 15 | x | LLR-158 |
| IF-092 | call | CMP-006 | `wi_convert.py` | 487 | 2 | x | LLR-136 |
| IF-093 | call | CMP-008 | `kitlib/station.py` | 832 | 5 | x | LLR-056 |
| IF-094 | call | CMP-008 | `schedule.py` | 443 | 3 | x | LLR-056 |
| IF-098 | call | CMP-008 | `prompts.py` | 743 | 4 | x | LLR-162 |
| IF-101 | call | CMP-006 | `trace.py` | 2344 | 11 | x | LLR-362, LLR-363, LLR-526 |
| IF-102 | call | CMP-006 | `spine_carrier.py` | 1490 | 3 | x | LLR-166 |
| IF-103 | bytes | CMP-006 | `migrate_carrier.py` | 1287 | 6 |  | LLR-165, LLR-407, LLR-531 |
| IF-104 | call | CMP-006 | `spine_carrier.py` | 408 | 1 | x | LLR-166 |
| IF-105 | call | CMP-006 | `spine_carrier.py` | 370 | 1 | x | LLR-166 |
| IF-106 | call | CMP-006 | `spine_carrier.py` | 413 | 1 | x | LLR-166 |
| IF-107 | call | CMP-006 | `spine_carrier.py` | 325 | 2 | x | LLR-166 |
| IF-108 | call | CMP-006 | `spine_carrier.py` | 357 | 2 | x | LLR-166 |
| IF-109 | call | CMP-006 | `spine_carrier.py` | 394 | 2 | x | LLR-166 |
| IF-110 | call | CMP-006 | `spine_carrier.py` | 437 | 2 | x | LLR-166 |
| IF-111 | call | CMP-006 | `spine_carrier.py` | 306 | 2 | x | LLR-166 |
| IF-112 | call | CMP-006 | `spine_carrier.py` | 707 | 3 | x | LLR-166 |
| IF-114 | call | CMP-006 | `spine_carrier.py` | 364 | 3 | x | LLR-166 |
| IF-115 | call | CMP-008 | `adjudicate_brief.py` | 2144 | 7 |  | LLR-310 |
| IF-118 | call | CMP-006 | `spine_carrier.py` | 371 | 1 | x | LLR-166 |
| IF-119 | call | CMP-006 | `spine_carrier.py` | 439 | 3 | x | LLR-166 |
| IF-120 | call | CMP-006 | `spine_carrier.py` | 325 | 2 | x | LLR-166 |
| IF-121 | exit-code | CMP-007 | `check_need_form.py` | 889 | 5 |  | LLR-494 |
| IF-122 | call | CMP-006 | `spine_carrier.py` | 381 | 2 | x | LLR-166 |
| IF-123 | call | CMP-006 | `baseline_snapshot.py` | 2621 | 12 | x | LLR-173, LLR-245, LLR-271 |
| IF-124 | call | CMP-006 | `baseline_snapshot.py` | 871 | 4 | x | LLR-173 |
| IF-125 | call | CMP-006 | `baseline_snapshot.py` | 538 | 3 | x | LLR-173 |
| IF-126 | call | CMP-006 | `baseline_snapshot.py` | 803 | 3 | x | LLR-271, LLR-273 |
| IF-129 | call | CMP-006 | `acceptance_record.py` | 1686 | 10 | x | LLR-158, LLR-359 |
| IF-131 | call | CMP-006 | `gen_arch_map.py` | 1288 | 6 |  | LLR-365 |
| IF-132 | call | CMP-006 | `gen_arch_map.py` | 296 | 2 | x | LLR-078 |
| IF-133 | call | CMP-006 | `spine_carrier.py` | 436 | 3 | x | LLR-166 |
| IF-134 | exit-code | CMP-007 | `project-trajectory/hooks/pre-commit` | 320 | 2 |  | LLR-019 |
| IF-135 | exit-code | CMP-007 | `project-trajectory/hooks/pre-push` | 323 | 2 |  | LLR-020 |
| IF-139 | exit-code | CMP-009 | `gen_components.py` | 543 | 5 |  | LLR-199 |
| IF-140 | file | CMP-009 | `gen_components.py` | 675 | 3 |  | LLR-199 |
| IF-141 | call | CMP-006 | `trace.py` | 510 | 2 | x | LLR-183 |
| IF-142 | call | CMP-006 | `spine_carrier.py` | 421 | 2 | x | LLR-199 |
| IF-144 | exit-code | CMP-007 | `check.py` | 592 | 3 |  | LLR-516 |
| IF-145 | exit-code | CMP-006 | `trace.py` | 761 | 4 |  | LLR-001, LLR-002 |
| IF-146 | file | CMP-006 | `trace.py` | 612 | 3 |  | LLR-001 |
| IF-147 | exit-code | CMP-007 | `check_perf.py` | 571 | 2 |  | LLR-014 |
| IF-148 | exit-code | CMP-007 | `check_privacy.py` | 506 | 3 |  | LLR-493 |
| IF-149 | file | CMP-009 | `gen_okf.py` | 670 | 3 |  | LLR-039 |
| IF-150 | exit-code | CMP-006 | `gen_arch_map.py` | 619 | 2 |  | LLR-023 |
| IF-151 | cli | CMP-007 | `subagent_gate.py` | 428 | 3 |  | LLR-040 |
| IF-152 | cli | CMP-006 | `plan_coverage.py` | 511 | 3 |  | LLR-069 |
| IF-153 | file | CMP-006 | `plan_coverage.py` | 494 | 3 |  | LLR-069 |
| IF-154 | cli | CMP-008 | `integrate.py` | 743 | 3 |  | LLR-140 |
| IF-155 | cli | CMP-008 | `trunk_step.py` | 456 | 4 |  | LLR-137 |
| IF-156 | file | CMP-008 | `docs/log.d/README.md` | 800 | 5 |  | LLR-137 |
| IF-157 | cli | CMP-009 | `run_menu.py` | 506 | 3 |  | LLR-047 |
| IF-158 | exit-code | CMP-009 | `run_menu.py` | 479 | 4 |  | LLR-047 |
| IF-159 | file | CMP-006 | `docs/work/README.md` | 683 | 4 |  | LLR-136 |
| IF-160 | file | CMP-008 | `score_reviews.py` | 655 | 4 |  | LLR-046 |
| IF-161 | file | CMP-006 | `docs/test/README.md` | 774 | 5 |  | LLR-166 |
| IF-162 | file | CMP-008 | `docs/agents-enabled` | 1020 | 4 |  | LLR-044 |
| IF-163 | file | CMP-008 | `docs/status.md` | 720 | 3 |  | LLR-075 |
| IF-164 | file | CMP-009 | `traj_status.py` | 1005 | 4 |  | LLR-124 |
| IF-165 | exit-code | CMP-006 | `derive_stage.py` | 460 | 3 |  | LLR-186 |
| IF-166 | file | CMP-006 | `trace.py` | 471 | 3 |  | LLR-001 |
| IF-167 | file | CMP-007 | `check_perf.py` | 527 | 4 |  | LLR-014 |
| IF-168 | file | CMP-008 | `docs/log.d/README.md` | 722 | 4 |  | LLR-137 |
| IF-169 | stdout | CMP-007 | `subagent_gate.py` | 588 | 4 |  | LLR-040 |
| IF-170 | file | CMP-007 | `subagent_gate.py` | 724 | 5 |  | LLR-040 |
| IF-171 | cli | CMP-008 | `schedule.py` | 641 | 4 |  | LLR-058 |
| IF-172 | stdout | CMP-008 | `schedule.py` | 729 | 4 |  | LLR-058 |
| IF-175 | call | CMP-008 | `kitlib/verdict.py` | 3690 | 5 | x | LLR-207 |
| IF-176 | call | CMP-006 | `trace.py` | 526 | 4 | x | LLR-058 |
| IF-177 | call | CMP-006 | `check_trajectory.py` | 597 | 4 | x | LLR-160 |
| IF-178 | call | CMP-006 | `spine_carrier.py` | 415 | 2 | x | LLR-166 |
| IF-179 | call | CMP-008 | (no body) | 0 | 0 | x | LLR-339 |
| IF-180 | call | CMP-006 | `frame_rules.py` | 1116 | 8 |  | LLR-213 |
| IF-186 | call | CMP-008 | `bookkeeping.py` | 2026 | 9 |  | LLR-151 |
| IF-187 | exit-code | CMP-007 | `check_readability.py` | 850 | 5 |  | LLR-256 |
| IF-188 | call | CMP-007 | `check_complexity.py` | 645 | 5 |  | LLR-256 |
| IF-189 | call | CMP-008 | `agent_common.py` | 409 | 1 | x | LLR-339 |
| IF-190 | call | CMP-006 | `assumption_rules.py` | 1823 | 10 | x | LLR-219, LLR-223 |
| IF-194 | call | CMP-008 | `kitlib/provenance.py` | 1658 | 5 | x | LLR-247 |
| IF-195 | call | CMP-006 | `kitlib/authority.py` | 1004 | 4 | x | LLR-249 |
| IF-196 | call | CMP-006 | `held_status.py` | 3048 | 14 | x | LLR-249 |
| IF-197 | exit-code | CMP-007 | `check.py` | 471 | 3 |  | LLR-247 |
| IF-198 | exit-code | CMP-007 | `check_test_first.py` | 992 | 6 |  | LLR-257 |
| IF-199 | call | CMP-006 | `gen_arch_map.py` | 497 | 4 | x | LLR-257 |
| IF-200 | call | CMP-006 | `assumption_rules.py` | 1030 | 8 | x | LLR-233 |
| IF-201 | call | CMP-006 | `assumption_rules.py` | 348 | 2 | x | LLR-223 |
| IF-208 | call | CMP-006 | `assumption_rules.py` | 870 | 6 |  | LLR-250, LLR-252 |
| IF-214 | file | CMP-006 | `kitlib/observation.py` | 1096 | 5 |  | LLR-234 |
| IF-215 | cli | CMP-006 | `record_observation.py` | 1511 | 5 |  | LLR-235 |
| IF-216 | call | CMP-006 | `assumption_rules.py` | 1140 | 5 |  | LLR-238, LLR-243 |
| IF-217 | call | CMP-006 | `baseline_snapshot.py` | 1249 | 5 |  | LLR-239 |
| IF-220 | file | CMP-006 | `baseline_snapshot.py` | 3080 | 10 |  | LLR-361, LLR-534 |
| IF-224 | call | CMP-008 | `agent_common.py` | 471 | 3 | x | LLR-259 |
| IF-226 | call | CMP-006 | `assumption_rules.py` | 730 | 4 |  | LLR-240 |
| IF-227 | call | CMP-009 | `traj_parse.py` | 852 | 4 |  | LLR-258 |
| IF-228 | call | CMP-008 | `rejudge.py` | 1541 | 9 | x | LLR-254 |
| IF-229 | cli | CMP-008 | `intake.py` | 737 | 5 |  | LLR-255 |
| IF-230 | exit-code | CMP-007 | `check_assumption_gate.py` | 868 | 4 |  | LLR-242 |
| IF-231 | call | CMP-006 | `assumption_rules.py` | 1162 | 5 | x | LLR-243, LLR-244 |
| IF-233 | cli | CMP-006 | `trace.py` | 762 | 4 |  | LLR-263 |
| IF-239 | call | CMP-007 | `flag_axis.py` | 583 | 5 |  | LLR-261 |
| IF-240 | cli | CMP-007 | `flag_axis.py` | 619 | 5 |  | LLR-261 |
| IF-242 | call | CMP-008 | `kitlib/done_when.py` | 496 | 3 | x | LLR-262 |
| IF-243 | cli | CMP-008 | `intake.py` | 503 | 3 |  | LLR-264 |
| IF-244 | cli | CMP-008 | `intake.py` | 897 | 4 |  | LLR-265 |
| IF-245 | call | CMP-008 | `session_adapters.py` | 3175 | 9 |  | LLR-347 |
| IF-246 | call | CMP-008 | `session_service.py` | 4158 | 15 |  | LLR-269 |
| IF-247 | file | CMP-008 | `session_keep.py` | 2335 | 8 |  | LLR-290 |
| IF-248 | call | CMP-008 | `session_keep.py` | 3610 | 13 |  | LLR-290 |
| IF-252 | call | CMP-006 | `absolute_terms.py` | 881 | 7 |  | LLR-274 |
| IF-253 | file | CMP-008 | `agent_loop.py` | 705 | 6 |  | LLR-280 |
| IF-254 | exit-code | CMP-009 | `gen_skills_index.py` | 604 | 4 |  | LLR-281 |
| IF-255 | file | CMP-008 | `kitlib/decisions.py` | 1194 | 8 |  | LLR-283 |
| IF-256 | call | CMP-008 | `kitlib/decisions.py` | 1962 | 3 | x | LLR-283 |
| IF-257 | file | CMP-006 | `retire.py` | 913 | 4 |  | LLR-286 |
| IF-258 | cli | CMP-006 | `retire.py` | 584 | 3 |  | LLR-286 |
| IF-264 | call | CMP-008 | `schedule.py` | 569 | 5 | x | LLR-288 |
| IF-265 | call | CMP-006 | `spine_carrier.py` | 261 | 3 | x | LLR-288 |
| IF-266 | call | CMP-008 | `session_adapters.py` | 350 | 3 |  | LLR-290 |
| IF-267 | cli | CMP-007 | `check.py` | 280 | 4 |  | LLR-291 |
| IF-269 | call | CMP-008 | `observation_cadence.py` | 561 | 3 | x | LLR-293, LLR-294 |
| IF-270 | call | CMP-006 | `spine_carrier.py` | 218 | 2 | x | LLR-166 |
| IF-271 | call | CMP-008 | `coordinator_guard.py` | 598 | 5 |  | unresolved: WI-1088 (LLR-300) |
| IF-272 | call | CMP-008 | `session_keep.py` | 207 | 1 |  | unresolved: WI-1090 (LLR-270) |
| IF-273 | call | CMP-008 | `session_keep.py` | 912 | 7 |  | unresolved: WI-1090 (LLR-270) |
| IF-274 | cli | CMP-008 | `coordinator_guard.py` | 335 | 2 |  | unresolved: WI-1088 (LLR-300) |
| IF-275 | stdout | CMP-008 | `coordinator_guard.py` | 633 | 4 |  | unresolved: WI-1088 (LLR-300) |
| IF-277 | env | ext: agent CLI | `coordinator_guard.py` | 474 | 4 |  | LLR-423, LLR-424 |
| IF-278 | env | CMP-008 | `coordinator_guard.py` | 336 | 3 |  | LLR-301 |
| IF-279 | cli | CMP-008 | `coordinator_guard.py` | 543 | 3 |  | LLR-301 |
| IF-280 | cli | CMP-008 | `coordinator_guard.py` | 638 | 1 |  | LLR-301 |
| IF-281 | exit-code | CMP-008 | `coordinator_guard.py` | 441 | 2 |  | LLR-301 |
| IF-282 | call | CMP-008 | `session_service.py` | 6261 | 19 |  | LLR-305 |
| IF-283 | cli | CMP-008 | `coordinator_adjudicate.py` | 2481 | 8 |  | LLR-306 |
| IF-284 | exit-code | CMP-008 | `coordinator_adjudicate.py` | 1251 | 4 |  | LLR-306 |
| IF-285 | stdout | CMP-008 | `coordinator_adjudicate.py` | 1119 | 4 |  | LLR-306 |
| IF-286 | call | CMP-008 | `kitlib/done_when.py` | 2083 | 9 |  | LLR-307 |
| IF-287 | call | CMP-008 | `kitlib/sitting.py` | 2948 | 6 | x | LLR-310 |
| IF-288 | cli | CMP-008 | `review_brief.py` | 3869 | 11 |  | LLR-313 |
| IF-289 | exit-code | CMP-008 | `review_brief.py` | 843 | 2 |  | LLR-313 |
| IF-290 | call | CMP-008 | `kitlib/dispute.py` | 996 | 6 | x | LLR-314 |
| IF-291 | call | CMP-008 | `agent_policy.py` | 258 | 2 |  | LLR-316 |
| IF-292 | cli | CMP-009 | `dev-setup.template.sh` | 267 | 1 |  | LLR-320 |
| IF-293 | exit-code | CMP-009 | `dev-setup.template.sh` | 144 | 2 |  | LLR-320 |
| IF-294 | call | CMP-008 | `kitlib/adoption.py` | 684 | 3 |  | LLR-335 |
| IF-295 | exit-code | CMP-008 | `plan_gate.py` | 1046 | 8 |  | LLR-337 |
| IF-296 | call | CMP-008 | `adjudicate_act.py` | 2142 | 3 |  | LLR-338 |
| IF-297 | call | CMP-008 | `kitlib/commit_hooks.py` | 464 | 3 |  | LLR-340 |
| IF-298 | stdout | CMP-007 | `check_privacy.py` | 586 | 3 |  | LLR-031 |
| IF-303 | call | CMP-008 | `adoption_record.py` | 608 | 3 |  | LLR-345 |
| IF-304 | exit-code | CMP-008 | `adoption_record.py` | 489 | 5 |  | LLR-345 |
| IF-305 | cli | CMP-008 | `usage_ingest.py` | 343 | 3 |  | LLR-355 |
| IF-306 | stdout | CMP-008 | `usage_ingest.py` | 528 | 3 |  | LLR-355 |
| IF-307 | exit-code | CMP-008 | `usage_ingest.py` | 227 | 2 |  | LLR-355 |
| IF-308 | call | CMP-008 | `landing_rules.py` | 1160 | 7 | x | LLR-358 |
| IF-309 | call | CMP-008 | `review_set.py` | 533 | 3 |  | LLR-367 |
| IF-310 | call | CMP-006 | `gen_arch_map.py` | 264 | 2 | x | LLR-367 |
| IF-311 | call | CMP-006 | `spine_carrier.py` | 350 | 2 | x | LLR-367 |
| IF-312 | call | CMP-006 | `migrate_vocabulary.py` | 460 | 4 | x | LLR-369 |
| IF-314 | call | CMP-006 | `kitlib/secret_classes.py` | 712 | 6 | x | LLR-205 |
| IF-315 | call | CMP-006 | `kitlib/observation.py` | 587 | 5 | x | LLR-234 |
| IF-316 | call | CMP-006 | `arch_inputs.py` | 991 | 4 | x | LLR-397 |
| IF-321 | file | CMP-008 | `coordinator_adjudicate.py` | 528 | 5 |  | LLR-306 |
| IF-322 | file | CMP-008 | `kitlib/dispute.py` | 534 | 4 |  | LLR-314 |
| IF-325 | call | CMP-006 | `spine_rules.py` | 692 | 5 | x | LLR-393 |
| IF-326 | call | CMP-008 | `kitlib/done_when.py` | 258 | 2 | x | LLR-307 |
