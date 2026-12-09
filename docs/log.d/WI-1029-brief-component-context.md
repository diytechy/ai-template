## 2026-12-08 — WI-1029: each build and plan brief carries its work item's component context, and the attended launcher writes it on request

Variant F's ninth row, built on `maint/wi-1029` from its single plan
(`docs/plans/WI-1029/plan.md`, the coordinator's answers D1 to D13), with the
commit hooks on; the spec is closed to `docs/archive/work/complete/`, its
Deliverable names every change, and `docs/plans/WI-1029/record.md` holds each
commit's checks, red-first lines, breakage proofs, the cases' clause-to-test
tables and the dry run.

**Deliverables.**
- The derivation, its gatherer and its renderers in one new CMP-008 script
  (`scripts/component_context.py`, D2): a work item's cited requirements and
  the design rows below them reach the interfaces they constrain or are
  observed at, their owning components with ancestry, each interface's form
  through the effective-contract reader and every row on it, and each
  component's files by header; unplaced requirements and unknown ids named;
  with no `sr_refs`, the `IF-NNN` tokens of the spec's Context and Done-when.
- The block: 12,000 characters at most, components most-held first, later
  ones one line each past the bound, the lists ten ids a line, one line when
  an input cannot be read.
- The worker assignment, single-plan and dual-plan planner briefs carry it
  (the planner's only when its template declares the slot); the critic,
  arbiter, critique and reviewer briefs carry none.
- `review_brief.py context --wi <work item> --out <file>`, and this
  repository's `.claude/agents/kit-builder.md` tells its builder to read it.
- `kitlib/registry.py`: `context_section` (the one `## Context` reader, the
  adjudication brief delegating) and `spec_interface_tokens`.
- Rows, all `Drafted`: SR-254; LLR-635 to LLR-640; TC-755 to TC-760; IF-337.
  LLR-071 and LLR-313 (accepted) amended, one phrase each; LLR-581 (accepted)
  gains `constrains = ["IF-337"]`; IF-316 and IF-288 changed.

**Deviations from the plan** (each in the Deliverable and the record): the
RESYNC entry from the first commit; TC-759 verifies LLR-639, LLR-313 and
LLR-071 but not SR-254 (the triangle rule); the worker brief's advisory joins
catch the carrier's refusal; `plan_runner.py`'s deferred `import plan_briefs`
statements removed; an added commit giving TC-755 and TC-758 two clauses no
planned test drove.

**Byte deltas on budgeted files:** none (`PROCESS.md` and
`AGENTS.template.md` untouched).

**Tests** (each commit's iterate checks and the importers of each changed
module with the whole-tree tests, `-n 6`; the lists are in the record):
iterate `806 passed`, `437 passed`, `1014 passed`, `460 passed`, `41 passed`;
importers `1690 passed, 1 skipped`, `352 passed, 1 skipped`, `2351 passed, 2
skipped`, `564 passed, 1 skipped`, `218 passed, 1 skipped`; review round 1,
iterate `201 passed`, importers `1029 passed, 1 skipped`.
<!-- fig: cmd="python project-trajectory/scripts/run_menu.py iterate; python -m pytest <the importer modules the record lists> -q -n 6 -p no:cacheprovider" rev="db796864e..de825b8ef, each at its own commit" -->

**Acts owed, to one combined sitting:** first acceptances of SR-254, LLR-635
to LLR-640 and TC-755 to TC-760; the text amendments of LLR-071 and LLR-313;
the amendment of LLR-581's routed `constrains` pointer. IF-337, IF-316 and
IF-288 are off-spine and not judged. A dry run with those flips and the act's
record copy passed `trace.py --strict` at `de825b8ef`, no warning naming a
new row.

**The coordinator's rulings** (`bec903e77`): SR-254 crosses B-10 alone with
`form = "interface"`; LLR-639's render-on-failure clause names the worker
and single-plan briefs, the dual-plan planner's round unchanged; SR-254's
criteria end "that alone stops no brief from rendering".

**Review round 1** (`ac1eed74a..bec903e77`): Sol (low, in two halves, code
and docs) and Gemini Hydrogen (high, the prose); five findings, fixed in
`de825b8ef` as the coordinator ruled: the RESYNC entry's "the brief still
renders" now names the worker and single-plan briefs; the adopter line says
what a project with no component rows sees; a requirement or design row
reaching only an owner with no component row is now unplaced, as LLR-636
reads (TC-756 gains the case); TC-759 gains a failing contract reader and a
failing header census; the Deliverable's SR-254 paragraph and dry run follow
the rulings. Round 2, narrow: both APPROVE.

Deferred open items: none — every call this item met is a coordinator answer
(D1 to D13) recorded in its plan, or an item listed for the coordinator in
the record's "Found, not this row's".
