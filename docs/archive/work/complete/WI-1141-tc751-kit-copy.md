+++
id = "WI-1141"
title = "TC-751 drives the kit copy's precedence over an agent copy and states the brief's content as a closed condition"
workstream = "requirements"
sr_refs = ["SR-253"]
needs = ["WI-1140"]
specref = ""
buildtier = "medium"
safety_class = "spine"
priority = 6
planmode = "none"
+++

## Deliverable

Built on the maintenance branch `maint/wi-1141`, cut at `4f4c45e5c`, from
this spec alone (`planmode = "none"`), with the commit hooks on. No id was
minted, no status moved, no snapshot was taken, no code changed, and there
is no decisions record. The [build record](../../../plans/WI-1141/record.md)
holds the tests per point, every breakage run, the changed cells' before and
after text, the check of the rows not named, the dry run and the tests run.

- `6b0ab02e5`: the tests (one new, two strengthened), TC-751's `method` and
  `expected` (text only, `Drafted`), its `evidence` regenerated from the
  tags, and the regenerated views.
- `79f5c5058`: the build record and this close-out.
- `47b5c527c`: review round 1's fix (the kit-copy precedence test
  patches its own kit copy).
- The commit after it: review round 2's one NIT (this list).

**Done-when 1: the four points, the tests, the evidence.** TC-751's Method
composes the brief "with a distinct copy in each of the Claude, generic
agents' and Gemini skill folders ... with the kit's copy present beside the
scripts, then with it absent". Its Expected states: (1) "with the kit's copy
present and a distinct copy in each of the three agent folders the brief
carries the kit's copy alone"; (2) "its brief carries the skill's text
verbatim, and in it the rubric's path and the identifiers of its anchors,
the instruction to rank the components by what a refactor would gain and
the rule that leaves the spine unchanged", no run outcome; (3) "the brief
asks the session to follow the skill's shared rules and its architecture
procedure"; (4) "the brief is refused naming the kit's copy and each of the
Claude, generic agents' and Gemini folders' copies". In `tests/test_audit.py`:
a new test, `test_with_the_kit_copy_present_no_agent_copy_is_carried`
(point 1); the arch-run test asserts the anchor ids (`A1 to A8`, `B1 to B4`)
beside its existing assertions on the rubric's path, the ranking
instruction, the spine rule and the shared rules (points 2 and 3); and the
refusal test names the three agent folders from the test's own fixed order
rather than the module's tuple (point 4). The new test writes its own kit
copy, distinct from the three agent copies, and patches the composer to it
(review round 1). Each passed on the code as it is (`3 passed, 35
deselected in 10.44s`, after the round's fix), and each clause is proved by a
one-line breakage, each red, the file restored and `git status` unchanged
(record section 3):

<!-- fig: cmd="python -I D:/rt1141/breakage.py D:/ai-template-wt-wi1141" rev="4f4c45e5c + the first commit's tests/test_audit.py, 2026-12-09; case (a): python -I D:/rt1141/breakage.py D:/ai-template-wt-wi1141 a, rev 79f5c5058 + round 1's tests/test_audit.py" -->
- (a) point 1, the agent folders tried before the kit's copy (re-run on review round 1's test): `for path in tried:` -> `for path in tried[1:] + tried[:1]:`, `AssertionError: assert ['.claude/skills'] == []`, `1 failed in 0.54s`;
- (b) point 2, the carried skill cut before its architecture procedure (the composing code): `return _body(path.read_text(encoding="utf-8")), None` -> `return _body(path.read_text(encoding="utf-8")).split("**The architecture procedure")[0], None`, failing at the rubric's path, `1 failed in 5.49s`;
- (c) to (f) point 2, one line of the shipped skill each, the brief still verbatim: the rubric's path dropped (`1 failed in 5.44s`), the anchor ids dropped (`assert ('A1 to A8' in ...`, `1 failed in 5.30s`), "Rank" reworded to "Order" (`1 failed in 5.45s`), the spine rule's heading reworded (`1 failed in 5.39s`);
- (g) point 3, the brief asks for the architecture procedure alone: `"architecture part. Follow the skill below, its shared rules and its "` -> `"architecture part. Follow the skill below and its "`, `1 failed in 5.43s`;
- (h) point 4, the Gemini folder's copy not tried: `AGENT_SKILL_DIRS = (".claude/skills", ".agents/skills", ".gemini/skills")` -> `AGENT_SKILL_DIRS = (".claude/skills", ".agents/skills")`, `1 failed in 2.72s`;
- (i) point 4, the refusal drops the kit's copy: `SKILL, ", ".join(p.as_posix() for p in tried)` -> `SKILL, ", ".join(p.as_posix() for p in tried[1:])`, `1 failed in 2.33s`.

Under (h) the old form of the refusal assertion passed (`1 passed in
13.58s`, at the base in the throwaway clone), so the strengthening is what
catches it. TC-751's `evidence` was regenerated from the tags
(`trace.py --root . --regen-evidence`: `trace: evidence regenerated for
TC-751`), gaining the new test. The three row rules hold (record section 6;
`row_text_gate.py --root . --staged` `ok row-text-no-code`). No code
changed and no shipped path changed, so there is no RESYNC entry:
`check_resync: OK, no shipped path changed`. The rows not named (SR-253,
LLR-627 to LLR-634, TC-747 to TC-750, TC-752 to TC-754) are unchanged, and
none is named for the sitting (record section 5).

**Done-when 2: the dry run.** In a throwaway clone under `D:/rt1141/dry`
carrying the first commit's tree (`e04c531ff`), TC-751 flipped to
`Accepted`: the flip alone, `trace.py --root . --strict` exit 1 with one
`FINDING (acceptance record)` line (TC-751's record copy `Drafted`) and no
other finding; then the act's copy by the kit's own copy step (`record copy
written: docs/archive/last_accepted/docs/test/test-cases.toml`, `left owed:
TC-071`, owed at the base already), and `trace.py --root . --strict` exit 0,
no `FINDING` line and no line naming TC-751: `Traceability: SN=31 SR=144 LLR=409 TC=489 orphans=0 integrity=0 ... drafts=2 ... interface-findings=0 ac-advisories=1 paraphrase-advisories=2 domain-advisories=5`. No form finding,
so no row text changed after it (record section 7).
<!-- fig: cmd="python -I D:/rt1141/dryrun1141.py <clone> flip; python project-trajectory/scripts/trace.py --root <clone> --strict; python -I D:/rt1141/dryrun1141.py <clone> copy; python project-trajectory/scripts/trace.py --root <clone> --strict" rev="4f4c45e5c + the first commit's staged diff (tree e04c531ff)" -->

**Done-when 3: the row owed to a sitting, and the checks.** The next sitting
owes one row:

| Row | Status | Cells written | Act |
|---|---|---|---|
| TC-751 | `Drafted`, returned at a first acceptance | `method`, `expected`, `evidence` | first acceptance |

It is the last `Drafted` row of SR-253's chain; once it is accepted, the
chain has none left. `trace.py --root . --strict` exits 0 at `6b0ab02e5` (no `FINDING`, `Traceability: SN=31 SR=144 LLR=409 TC=489 orphans=0 integrity=0 ... drafts=3 ... interface-findings=0`), and `check_trajectory.py --root . --strict` exits 0 there (`check_trajectory: clean (1138 work item(s), 1017 done (89%), 37 cancelled, graph acyclic).`). The tests: `run_menu.py iterate` on the first commit's staged tree, `54 passed in 49.95s` (`iterate: passed in 50.7s wall.`); the 54 modules (the 49 naming the test-case registry, which the iterate run left unmapped, with the audit's other importer and the whole-tree modules), `-n 6`, `2500 passed, 1 skipped, 7 warnings in 3974.66s (1:06:14)`, the warnings tier advisories on other rows (record section 8).
<!-- fig: derived="the build record's section 8 (docs/plans/WI-1141/record.md) carries each figure's command and revision" -->

**Review.** Round 1: Hydrogen high (prose) approved with no findings; Sol
(whole diff) raised one MINOR, adopted by the coordinator: the new test read
the checkout's own kit copy unpatched. Fixed: the test writes a kit copy
distinct from the three agent copies into a temporary kit tree and patches
the composer to it; point 1's breakage still fails it (`1 failed in
0.54s`). After the fix: TC-751's seven tests `7 passed, 31 deselected in
13.04s`; `tests/test_audit.py` whole `38 passed in 40.67s`; the whole-tree
modules `68 passed, 1 skipped in 5.81s`; `run_menu.py iterate` `54 passed in 41.08s` (`iterate: passed in 41.8s wall.`); `trace.py --root . --strict` exit 0, no `FINDING`; `check_trajectory.py --root . --strict` exit 0, `clean (1138 work item(s), 1018 done (89%), 37 cancelled, graph acyclic)` (record sections 8 and 10).
<!-- fig: derived="the build record's section 8, runs 12 to 17 (docs/plans/WI-1141/record.md), carries each figure's command and revision" -->

## Context

Filed on trunk on 2026-12-09 by the queue drill's coordinator at the close
of the forty-first sitting (WI-1140, an independent Claude Opus session),
which accepted LLR-631 and returned TC-751 alone, the last `Drafted` row of
SR-253's chain. LLR-631's text needs no change. The return's four points
(the specref; its Dispositions draft lists them):

1. **The kit copy's precedence:** a case with the kit's copy present beside
   the scripts and a distinct copy in each of the Claude, generic agents'
   and Gemini skill folders, the brief carrying the kit's copy alone. Every
   distinct-copy case today has the kit's copy absent, so an
   implementation reading the agent folders first passes. (A test drives
   behaviour the code has: the kit's copy is tried first; prove it by the
   one-line breakage that reorders the tried copies.)
2. **The brief's content as a closed condition:** the Expected phrase
   "carries the skill's text verbatim, and with it the rubric, the anchors
   cited by id, the components ranked by what a refactor would gain and the
   spine left unchanged" becomes a condition on the brief's text: the
   skill's text, carried verbatim, gives the rubric's path and anchor ids
   (not the rubric's statements, which the skill does not restate), the
   instruction to rank the components by what a refactor would gain, and
   the rule that leaves the spine unchanged; no run outcome is asserted.
3. **The shared rules:** the Expected checks the brief asks the session to
   follow the skill's shared rules as well as its architecture procedure.
4. **The refusal's copies:** with no readable skill, the refusal names the
   kit's copy and each of the three agent copies (LLR-631: every copy
   tried, the kit's and each agent's).

Each new test or assertion drives behaviour the code already has; each is
proved by a one-line breakage. TC-751's evidence gains the new test.

## Scope answers

- **S1.** One deliverable: TC-751 answered so the next sitting can accept
  it, closing SR-253's chain.
- **S2.** No authority moves.
- **S3.** TC-751's text and its tests; no code. Bounded to supported
  workflows and kit routes (PROCESS.md §6).
- **S4.** `planmode = "none"`: each point names its change; no code path is
  added.
- **S5.** No new component, interface or row; no row but TC-751 changes.
- **S6.** Needs WI-1140 (the verdict).

## Done-when

- [x] TC-751's Method and Expected carry the four points, under the three
      row rules; each new test or assertion fails on a one-line breakage,
      quoted; its evidence regenerated.
- [x] A dry run before the close-out (HANDOFF §9): TC-751 flipped with the
      act's copy in a throwaway clone, `trace.py --strict` clean, quoted.
- [x] The Deliverable lists the row owed to a sitting (TC-751 as a first
      acceptance); `trace.py --strict` and `check_trajectory.py --strict`
      pass.
