+++
id = "WI-1025"
title = "A contract has one home at a time: the row's form until code states it, then the body, with the hand-over checked"
workstream = "process"
sr_refs = ["SR-157", "SR-185", "SR-159"]
specref = ""
needs = ["WI-1024"]
buildtier = "strong"
safety_class = "ordinary"
priority = 2
planmode = "single"
+++

## Deliverable

Built in five slices on the maintenance branch `maint/wi-1025`, each merged to
trunk in turn and judged by an automated adjudication sitting, from the
confirmed [plan](../../../plans/WI-1025/plan.md) (D1 to D17, ruled in its
"Revision 2"). Each slice's record holds its changes, its tests, its clause
accounting and its acts: [slice 1](../../../plans/WI-1025/slice-1.md),
[slice 2](../../../plans/WI-1025/slice-2.md),
[slice 3](../../../plans/WI-1025/slice-3.md),
[slice 4](../../../plans/WI-1025/slice-4.md) and
[slice 5](../../../plans/WI-1025/slice-5.md).

- **Slice 1, the mechanism, warn-first** (`4bf383e55`, `05e3bf2a1`,
  `f7f6df8ce`; merged `daab741e2`). The effective-contract reader
  (`contract_home.effective_contracts`) and the one normalization
  (`kitlib.spine.normal_form`); the body grammar keeping its line breaks; the
  generated cell (`trace.py --regen-forms`, through the one cell writer the
  evidence column shares); the hand-over over two trees (the pre-commit
  `contract-handover` step and the merge slot's lane-commit rider); the
  standing stale report; the name reader (`gen_arch_map.defined_names`) and the
  crossing `call`-form rule; all warn-first. The 160-character `data` ceiling
  retired (D9). LLR-581 to LLR-584 and TC-691 to TC-694 minted `Drafted`. The
  first RESYNC entry (anchored `a07e7ffac`). No act owed.
- **Slice 2, CMP-007, CMP-009 and the four `external:` rows** (merged
  `9a2f2ded7`). 75 bodies shrunk to their forms, each behavioural sentence
  deleted as stated or added, with a test, to the constraining row; 36 design
  rows, SR-006 and 35 cases amended; re-accepted by the seventeenth sitting
  (WI-1095, all 72). Its RESYNC entry (anchored `f8b91907a`).
- **Slice 3, CMP-006** (merged `56264177d`). 96 bodies, IF-312's cell; 22
  design rows and 22 cases amended; the eighteenth sitting (WI-1096) re-accepted
  40 and the nineteenth (WI-1098) the other six with SR-201 and SR-202. Its
  RESYNC entry (anchored `57a7cbd72`).
- **Slice 4, CMP-008** (merged `55cbc473b`). 67 bodies, IF-179's body
  introduced equal to its cell (D17), IF-196 given a constraining row; 25
  design rows, three SRs and 28 cases amended; the twentieth sitting (WI-1099)
  re-accepted 53, leaving SR-154, LLR-044 and TC-046 on the operator's SN-026
  choice (WI-1100). Its RESYNC entry (anchored `af48c5cdd`).
- **Slice 5, the strictness** (`8c89f9ce1`, `2aa45bf5d`, `5af9bca93`,
  `f998ae8a0`, the smoke re-stamp `bfb12e109`, and this close-out). The hand-over refuses the commit and the
  lane, and the stale cell and the crossing `call` form fail `trace.py
  --strict` (the stale count also `check_trajectory.py --strict`); the warn-first
  branches are deleted, not switched (D5). LLR-408 gains the discharge clause
  with SR-248 amended and TC-485 extended (D14). LLR-581 to LLR-584 and
  TC-691 to TC-694 take their strict wording. The second RESYNC entry
  (anchored `5e31dceb7`).

**S5's rows.** LLR-042 and LLR-041 unchanged (D13); LLR-080 unchanged, "no
change needed" (D4, option (a)); WI-1023's successor discharge row is LLR-408,
amended here. The final body-to-row map, each of the 239 interfaces with the
file stating its body and the rows constraining it, is [slice 5's
record](../../../plans/WI-1025/slice-5.md), appendix A.

### Done-when, item by item

1. **One reader, one normalization** (slice 1, `4bf383e55`): the reader returns
   the cell while no body exists and the whole body once one file states it;
   the normalization is LF, lines stripped, empty lines dropped, joined with
   single spaces; the generated cell keeps the body's line breaks; the
   interface reference and the adjudication brief read the reader. Tests:
   `tests/test_contract_home.py` (TC-691; the regeneration, TC-692).
2. **Transitions, commit against parent, warn-first then strict** (slice 1
   warn-first; slice 5's `8c89f9ce1` strict): no body in either, authored; a
   body in both, stale unless equal; a body introduced equal to the parent's
   cell (or the new cell for an added row), and never beside a cell change; a
   body removed only with a move or the row's retirement. Tests:
   `tests/test_contract_home.py` and `tests/test_contract_handover_git.py`
   (TC-693), each state's refusal failing the hook's step and its passing twin
   passing, red first.
3. **Every body is its form** (slices 2 to 4, judged by the seventeenth to
   twentieth sittings): at the tip all 239 interfaces have one body, every cell
   is its body's form (no stale cell), and each moved sentence is in its
   constraining row, recorded per body in the slices' group tables.
4. **The `call` form** (slice 1 built; slices 2 to 4 rewrote the 76 crossing
   forms; slice 5 strict): `request: ...; answer: ...`, naming no name the
   shipped scripts define written as code; the name reader built once in
   `gen_arch_map`. Tests: `tests/test_contract_home.py` and
   `tests/test_trace_interfaces.py` (TC-694), each breach failing the strict
   check and a typed form passing, red first.
5. **`external:` far-side bodies** (WI-1022's definition gate, LLR-398, D12;
   slice 1's reader; slice 2's four bodies): a far-side body is checked
   against a component on the row's far side.
   `tests/test_if_owner_component.py::test_one_body_per_interface_in_a_file_of_the_right_component`
   (TC-463) and the reader test (TC-691).
6. **The 160-character advisory retires; a form names no file** (slice 1,
   D9; slices 2 to 4 wrote `file` forms by artifact class; slice 5 brought
   `INTERFACES.template.md`'s `Data` row up to date): at the tip no data cell
   names a path or a file name (the kit's path reader and a file-name pattern
   over the 239 cells). `tests/test_trace_interfaces.py::test_a_long_form_cell_draws_no_length_line`
   (TC-694).
7. **The discharge clause** (slice 5, `2aa45bf5d`): LLR-408 states that a
   design row past Drafted constraining a live interface is discharged only
   while exactly one file of the interface's owner (for an `external:` owner, a
   component on its far side) states its body; the orphan pass reports the row
   and the interface, `--strict` fails, a Drafted row is not reported, and
   files mode, an absent source root and the interfaces-check opt-out are not
   judged. `tests/test_llr_trace_cells.py` (TC-485), red first. Trunk: all
   239 interfaces stated in their component, no row reported.
8. **RESYNC** (slices 1 and 5; slices 2 to 4 each added one for their
   docstrings): the one-home rule and the migration steps (`a07e7ffac`), and
   what becomes strict, what to do first and how to find what fails
   (`5e31dceb7`). `scripts/check_resync.py --root .`: OK.
9. **Checks clean, red-before tests, importers green** (slice 5): below.

### Red first (slice 5)

    8 failed, 18 passed in 16.04s     (the strict switch's tests, at 5e31dceb7)
    3 failed, 1 passed, 24 deselected in 1.01s     (TC-485's, at 8c89f9ce1)

### Tests and checks (slice 5)

- The interface-fixture, hand-over and ratchet modules (68), commit 1
  before its fixture fixes: `8 failed, 2535 passed, 2 skipped in 2681.89s
  (0:44:41)`, the eight its fixtures, golden report, evidence cells and size
  ratchet; after them, `329 passed, 1 skipped in 119.44s (0:01:59)`.
- The discharge clause's 29 modules: `1 failed, 1262 passed, 2 skipped in
  515.39s (0:08:35)` (the composer's pin, fixed); then `320 passed, 1 skipped
  in 112.87s (0:01:52)`.
- The new rows' cases' modules: `307 passed, 1 skipped in 135.71s (0:02:15)`.
- **The unfiltered suite** at `f998ae8a0`: `1 failed, 9109 passed, 31
  skipped, 15 warnings in 7175.10s (1:59:35)`, the one the smoke membership
  ratchet (4238 over 4235), re-stamped to 4405 in `bfb12e109`; commits
  `2aa45bf5d` to `f998ae8a0` carried that one ratchet red.
- `trace.py --root . --strict` and `check_trajectory.py --root . --strict`
  exit 0 after every commit; `scripts/check_resync.py --root .` OK;
  `run_menu.py smoke`, once, on the close-out tree: exit 0: the strict traceability and trajectory checks clean, `check_docs: OK - 3820 doc(s), 3893 intra-repo link(s), 0 broken.`, `check_resync: OK, 11 shipped path(s) changed; entry anchored at 5e31dceb7...`, the tier `4235 passed, 3 skipped, 15 warnings in 133.93s (0:02:13)` (membership 4238, under `max-tests = 4405`) and the report-only CPU line (`CPU 856.4 s vs 540 s`, the box loaded by other sessions), which the checks do not fail on.
<!-- fig: derived="each total is one slice 5's record (../../../plans/WI-1025/slice-5.md, sections 1.3, 2.3, 3.2, 5 and 8) declares with its command and revision" -->

### Slice 5's review

Reviewed by the coordinator's reviewers on the branch at `beff8c63f` (the
close-out with the coordinator's rulings, slice 5's record section 11): OpenAI
Sol at low effort in two halves (the code; the registries and documents, with
the record) and Gemini Neon at low effort on the prose and requirement text.
Round 1: Neon low `APPROVE findings=0`; Sol three MINORs, all adopted and fixed
in `5bc1135ab`: the definition gate built its own stating map beside the
shared one (both halves; it now reads the one map, unchanged in result); the
second RESYNC entry's step 2 and the template's `Data` row asked for an owner
file where an `external:` owner takes a far-side component; `PROCESS.md`
section 8's discharge sentence left out the absent scan root and the far-side
rule (`PROCESS.md` 103,857 bytes, the byte-budget row re-stamped). Tests on
the fix: `35 passed` (the definition gate's and the discharge clause's
modules), `413 passed, 1 skipped` (the architecture, contract, interface,
RESYNC, skill-sync and whole-tree modules); the strict checks,
`check_resync.py` and `check_docs.py` clean. Round 2 over `beff8c63f..5bc1135ab`:
Sol and Neon low each `APPROVE findings=0`.

### Acts owed to automated adjudication

- **Amended, `Accepted`, text only, drifting:** LLR-408 (`title`, `detail`,
  `rationale`); SR-248 (`title`, `sn_refs`, `requirement`,
  `acceptance_criteria`, `rationale`; SN-012 added by the coordinator's
  ruling, slice 5's record section 11); TC-485 (`method`, `expected`; its `evidence` regenerated from
  the tags).
- **First acceptance, `Drafted`:** LLR-581, LLR-582, LLR-583, LLR-584,
  TC-691, TC-692, TC-693, TC-694, with their parents' chain (SR-159 for
  LLR-581, SR-157 for the others, both `Accepted` and unchanged).
- **Still owed from slice 4:** SR-154, LLR-044 and TC-046 (the twentieth
  sitting's MEANING, on the operator's SN-026 choice, WI-1100).

## Context

Variant F's fifth row (F-5), filed on trunk on 2026-11-21 (queue-drill
HANDOFF §3.3). Ruled in the review-churn plan: F-call 9 (revision 17: the
code body is the contract's home once built, and the contract exists once),
decision 2 (revision 18: an interface's contract is its form only), the
lifted one-line limit (revision 20: the `data` cell holds the whole form),
and the `call` form "typed, no symbol names" (revision 20).

Today a contract is stated twice: the row's `data` cell (capped at 160
characters by `trace.py`'s advisory; 32 cells exceed it) and the code's
`Contract IF-NNN:` body (230 distinct bodies in scripts, 9 in configuration
and registry headers). The bodies mix form with behaviour: revision 12's
sample found eleven of fifteen carrying obligations. WI-1015's items 3 and
4 (requestors import their owner; `name(args)` signatures match the code)
retire here: the form names no symbols, and the hand-over compares the
row's form with the body exactly (HANDOFF §3.1 Q1's table).

**The model (pointer rules, "Where the contract lives").** Before a body
exists, the row's `data` cell is the contract's home, judged at the sitting
of the row it serves. Once a file states `Contract IF-NNN:`, the whole body
is the form and the cell is generated from it. A body keeps today's grammar
(`gen_arch_map._contract_bodies`): it runs from the opener to the next
opener, a blank line or the end of the header, so a form is one paragraph,
wrapped over as many lines as it needs. Symbol names stay in the code
outside the body. One effective-contract reader returns the form from
whichever home holds it; check A (WI-1030), rendering and the interface
reference use it.

**The migration.** Each body shrinks to its form. Each behavioural sentence
either already exists in the LLR or SR that constrains the interface
(WI-1024 populated those links) and is deleted, or becomes that row's text.
Each crossing `call` row's form becomes a typed request and answer with no
symbol names. `external:`-owned rows keep their far-side body (WI-1022's
rule), its form our reading of the external surface.

## Scope answers

- **S1.** Deliverables, in order on one branch: (1) the reader and the
  transition check, warn-first; (2) the migration of bodies, cells and
  `call` forms; (3) the check made strict and the 160-character advisory
  retired for form cells. Kept together: (3) cannot land before (2), and
  the reader's comparison is what (2) is checked against.
- **S2.** No new authority: the check is a commit finding over files and
  registries; nothing releases a hold or authorizes an act.
- **S3.** Closed in Done-when 1 to 4: one normalization, one set of
  transition states over (parent, commit), one `call` form grammar.
  Bounded to what supported workflows and the kit's routes produce
  (PROCESS.md §6); a hand edit of a generated cell is what the stale rule
  catches.
- **S4.** `single`: reader, commit check, every script family with a body,
  and a migration.
- **S5.** Moves behaviour from interface to requirement rows. Re-cut LLRs
  (text only, drifting): LLR-042 (the contract gate's slices), LLR-041
  (the `data` cell advisory in `trace.py`), LLR-080 (the declared-interface
  rendering) and WI-1023's successor discharge LLR. The destination of each
  body's prose is the LLR or SR WI-1024 linked to its interface; the lane's
  plan lists them per body, with any unresolved destination recorded, and
  the Deliverable gives the final body-to-row map.
- **S6.** `needs` WI-1024: each moved sentence goes to the constraining row
  it populated. WI-1023 is an ancestor through it. No new package, tool or
  service.

## Done-when

- [x] **One reader, one normalization.** The effective-contract reader
      returns each interface's form: the row's `data` cell while no body
      exists, the whole body once one does. Two texts are the same form
      when equal after converting line endings to LF, stripping each line,
      dropping empty lines and joining the rest with single spaces. The
      generated cell keeps the body's line breaks. Rendering and the
      interface reference read the reader.
- [x] **Transitions, per interface, commit against parent** (a body exists
      when WI-1022's uniqueness scan finds one): no body in either, the
      cell is authored and unchecked; a body in both, the commit's cell
      must equal the commit's body, else stale; a body introduced, it must
      equal the parent's cell (or the new cell, for a row added in the
      same commit), and a commit changing the cell and introducing the body
      together is a finding; a body removed, the same commit must state it
      in another file (a move) or retire the row, else a finding.
      Warn-first, then strict.
- [x] Every body is its whole form and carries no behavioural claim; every
      moved sentence is deleted as already stated or added to the
      constraining LLR or SR (accepted rows: text only, drifting, listed
      for adjudication).
- [x] **The `call` form.** Every crossing `call` row's form reads
      `request: <what is passed>; answer: <what returns>`, in that order,
      and names no symbol: no token in it is a name the shipped scripts
      define (by `ast`) written as code (backticked, containing `_`, with
      an internal capital, or followed by `(`). That name reader is built
      once here; WI-1028 reuses it.
- [x] Each `external:`-owned row's far-side body is checked against an
      authorized local endpoint (WI-1022's rule).
- [x] The 160-character advisory retires for form cells. A form names no
      file: a `file`-channel form uses artifact-class wording (ruling 5;
      WI-1022 took file names out of the endpoint cells).
- [x] WI-1023's successor discharge LLR gains its clause: where an LLR
      constrains an interface, the reader returns a valid realization.
- [x] A RESYNC entry (variant F, after WI-1024's) gives adopters the
      one-home rule and the migration steps.
- [x] `trace.py --strict` and `check_trajectory --strict` are clean;
      red-before tests for each transition state and the `call` form;
      every importer of a changed module runs green.
