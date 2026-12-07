+++
id = "WI-1114"
title = "SR-139's acceptance criteria state that the top dial holds the terminal rung, as the code deliberately does"
workstream = "requirements"
sr_refs = ["SR-139"]
needs = ["WI-1104"]
specref = ""
buildtier = "quick"
safety_class = "spine"
priority = 3
planmode = "none"
+++

## Deliverable

Built on `maint/wi-1114` (base `90024b24c`) from this spec alone
(`planmode = "none"`), after its scope critique
([round 1](../../../reviews/2026-12-06-scope-critiques/WI-1114.md), Sol and
Neon low APPROVE, no findings) and WI-1104's build record,
[section 10.5](../../../plans/WI-1104/record.md). Text only: no code or test
changed. Commits: `7104a23c6` (SR-139 and TC-151, with the regenerated
views), then this close-out.

**SN-029 read first (S5).** Its acceptance cell opens: "A cumulative level
names the highest tier an operator still accepts, compared against a
separately derived SPINE STAGE (which tier is in process) via a declared,
auditable mapping. Every failure direction — an unreadable stage, an
out-of-range level, a wrong-typed dial — resolves toward MORE operator
involvement, because the failure that matters is a machine accepting
something an operator meant to hold." Its need cell asks that the
coordinator stop "only when the declared acceptance level reserves that
tier for an operator". Neither requires the strictly-less-than reading:
"the highest tier an operator still accepts" names a tier the operator
accepts, so the level holds its own tier (the inclusive comparison), and the
need's fail-safe direction points the same way. No stop owed.

**Done-when 1: SR-139's `acceptance_criteria`** (status stays `Accepted`).

- Before: "Level N holds exactly the tiers the shipped template documents
  (cumulative, strictly-less-than the stage); the terminal stage rung is held
  by no level, the end-of-run hold being its own dial; an unreadable stage, an
  absent dial, and a wrong-typed dial all read as operator-held; an
  out-of-range level falls back to the conservative end AND is refused
  loudly."
- After: "Level N holds exactly the tiers the shipped template documents
  (cumulative: every stage rung at or below the level), so the top level
  holds the terminal stage rung and the level below every rung holds none;
  the end-of-run hold is its own dial, independent of the level; an
  unreadable stage reads as operator-held at every level but the one holding
  none, and an absent dial and a wrong-typed dial both read as the most-held
  level; an out-of-range level falls back to the conservative end AND is
  refused loudly."

Clause by clause:

- *The comparison.* "strictly-less-than" becomes "at or below the level",
  the comparison the code makes, and "the terminal stage rung is held by no
  level" becomes "the top level holds the terminal stage rung". "The level
  below every rung holds none" is the shipped template's own documented
  `DevStg-Below` setting ("nothing is operator-held"), stated because "at or
  below" says nothing about a level below the ladder.
- *The end-of-run hold.* It exists today: the process template's
  `[authority]` section declares it as its own dial ("the separate 'always
  show me the full breakdown at the end' hold"), defaulting to holding, and
  the run's close reads it. So the clause is kept, not cut, and restated on
  its own, since it no longer explains why the terminal rung is unheld: "the
  end-of-run hold is its own dial, independent of the level".
- *The unreadable stage.* Checking the rewrite against TC-151 (rule 3) found
  the old clause "an unreadable stage ... read[s] as operator-held"
  unqualified, while the code and TC-151 hold the below-every-rung setting
  absolute, unreadable stage or not. The code enforces the clause at every
  other level, so it is kept and qualified ("at every level but the one
  holding none") rather than cut. This is a wording call beyond the spec's
  two clauses, inside the same cell; the coordinator may drop it.
- *The absent and wrong-typed dial* read as "the most-held level" rather than
  "operator-held": the code reads both as the top rung, as TC-151's expected
  already states. *The out-of-range level* clause is unchanged.

No code names. `Hat-Refs` (CONSISTENCY, SECURITY) deliberately unchanged:
the row's subject and its failure direction are the same; the commit check's
advisory about it is answered here.

**Done-when 2: TC-151's `method` and `expected`** (status stays `Accepted`;
the rest of each cell unchanged).

- Method, before: "each legal dial below the top one holds exactly the rungs
  at or below it and reads back as itself with no refusal, and the below dial
  holds none, even against an unreadable stage; each retired level below the
  top holds what it held before the ladder, its four acceptance rungs
  answering as they did, no retired level below the top holds either of the
  top two rungs, and a dial at DevStg-Impl holds that rung and not
  DevStg-Release; an unreadable stage (absent, numeric, unknown or empty) is
  held; and where a stage advance is held, a gate row surfaces at admission."
- Method, after: "each legal dial, the top one included, holds exactly the
  rungs at or below it and reads back as itself with no refusal, so the top
  dial holds the terminal rung, and the below dial holds none, even against
  an unreadable stage; each retired level holds what it held before the
  ladder, its four acceptance rungs answering as they did, the top retired
  level holding both top rungs and no retired level below it either of them,
  and a dial at DevStg-Impl holds that rung and not DevStg-Release; an
  unreadable stage (absent, numeric, unknown or empty) is held; and at the
  shipped default, the top dial, a stage advance is held and a gate row
  surfaces at admission."
- Expected, before: "Satisfies SR-139 through LLR-155 and LLR-186: every
  legal dial below the top one holds exactly the rungs at or below it, and
  DevStg-Below none; ..."
- Expected, after: "Satisfies SR-139 through LLR-155 and LLR-186: every
  legal dial, DevStg-Release included, reads back as itself with no refusal
  and holds exactly the rungs at or below it, so the top dial holds the
  terminal rung and the shipped default holds a stage advance, and
  DevStg-Below none; ..."

WI-1104's narrowing to "below the top one" is lifted: TC-151 states its dial
clause for every legal dial. The five tests are all in TC-151's evidence
(its evidence names the whole module `tests/test_acceptance_level.py`, whose
docstring carries `Implements: TC-151`), and each drives the top dial's
clause: `test_every_legal_dial_reads_back_as_ITSELF` (the top dial reads back
as itself, no refusal), `test_each_dial_rung_holds_exactly_the_rungs_AT_OR_BELOW_it`
(every dial, the top included), `test_each_RETIRED_level_holds_exactly_what_DIAL_HOLDS_held`
(level 4 is the top dial),
`test_the_top_two_rungs_are_held_by_the_TOP_OF_THE_RETIRED_DIAL_ALONE` (the
top retired level holds both top rungs, no lower one either) and
`test_the_shipped_default_holds_a_stage_advance` (the gate row surfaces). The
end-of-run clause is driven by `test_final_review_is_INDEPENDENT_of_the_DIAL`
in the same module. Every clause the amended text states has a driving test;
no test was added.

Rule 3, after the rewording: SR-139 against SN-029, inclusive as above.
TC-151 against SR-139: every dial clause matches the amended criteria (the
top dial holding the terminal rung, the below dial none even against an
unreadable stage, an unreadable stage otherwise held, absent and malformed
dials at the top rung). TC-151 against LLR-155 ("the ordinal acceptance level
and the one comparison every consumer uses"): states that comparison and no
more. TC-151 against LLR-186 (the stage fall-through): the top-dial clause
is about which rungs a dial holds, not which rung the stage reads, and
LLR-186's "DevStg-Release is reached only through the harness's test-evidence
verdict" is untouched. No other live row states the strictly-less-than
reading or "held by no level" (a search of the registries finds only
SR-139's old text).

**Red first** (each a one-line breakage of the code the clause rests on,
restored byte for byte after its run; driver `D:/rt1114/redfirst.py`, run
over the five tests and the end-of-run test):

```
T-terminal-held-by-no-level [project-trajectory/scripts/kitlib/authority.py] RED
    - return ladder.stage_ord(rung) <= ladder.stage_ord(dial)
    + return ladder.stage_ord(rung) <= ladder.stage_ord(dial) and rung != ladder.STAGE_ORDER[-1]
    FAILED ...::test_each_RETIRED_level_holds_exactly_what_DIAL_HOLDS_held[0..4]
    FAILED ...::test_each_dial_rung_holds_exactly_the_rungs_AT_OR_BELOW_it[DevStg-Release]
    FAILED ...::test_the_shipped_default_holds_a_stage_advance
    FAILED ...::test_the_top_two_rungs_are_held_by_the_TOP_OF_THE_RETIRED_DIAL_ALONE[DevStg-Release]
    summary: 8 failed, 18 passed, 73 deselected in 3.08s  (restored: True)
T-strictly-less-than [project-trajectory/scripts/kitlib/authority.py] RED
    - return ladder.stage_ord(rung) <= ladder.stage_ord(dial)
    + return ladder.stage_ord(rung) < ladder.stage_ord(dial)
    summary: 16 failed, 10 passed, 73 deselected in 2.74s  (restored: True)
T-top-dial-not-legal [project-trajectory/scripts/agent_policy.py] RED
    - ACCEPTANCE_DIAL_RUNGS = frozenset(_kitladder.LADDER_RUNGS) | {_kitstage.BELOW}
    + ACCEPTANCE_DIAL_RUNGS = frozenset(_kitladder.STAGE_ORDER[:-1]) | {_kitstage.BELOW}
    FAILED ...::test_every_legal_dial_reads_back_as_ITSELF[DevStg-Release]
    summary: 1 failed, 25 passed, 73 deselected in 2.62s  (restored: True)
E-end-of-run-hold-own-dial [project-trajectory/scripts/agent_policy.py] RED
    - return not isinstance(value, str) or value.strip().lower() != "off"
    + return (not isinstance(value, str) or value.strip().lower() != "off") and acceptance_through(docs) != "DevStg-Below"
    FAILED ...::test_final_review_is_INDEPENDENT_of_the_DIAL
    summary: 1 failed, 98 deselected in 0.41s  (restored: True)
UNBROKEN: 0 failed; summary: 27 passed, 72 deselected in 2.61s
```

The first breakage is SR-139's old terminal-rung clause made true; the
second is its old strictly-less-than reading. Both are red on the
top-dial cases of the four comparison tests; the fifth,
`test_every_legal_dial_reads_back_as_ITSELF`, calls only the dial reader
and its validator, so the comparison breakages cannot reach it: it is
driven by the third breakage, the top dial dropped from the vocabulary.

**Review round 1** (over `90024b24c..a9bae0754`): Neon low APPROVE; Sol one
MINOR, this paragraph's claim that both comparison breakages were red on
all five tests, corrected here (the read-back test is the vocabulary
breakage's).

**Tests run** (`-n 6`, `--basetemp` under `D:/rt1114/pt`), on the amended
tree after `trunk_step.py --regen`:

- `test_acceptance_level`, `test_rule_sync`, `test_dogfood_sync`,
  `test_import_layers`, `test_module_size_ratchet`,
  `test_complexity_ratchet`, `test_no_code_row_text`,
  `test_no_code_row_text_git`, `test_derive_stage`, `test_spine_rules`:
  `309 passed, 1 skipped in 74.36s (0:01:14)`.
- `trace.py --root . --strict`: exit 0, `Traceability: SN=31 SR=141 LLR=386
  TC=466 orphans=0 integrity=0 ...` (`ac-advisories=1
  paraphrase-advisories=1`, the same as on the base).
- `check_trajectory.py --root . --strict`: exit 0, `check_trajectory: clean
  (1113 work item(s), 989 done (89%), 37 cancelled, graph acyclic).`
- After the move and a second `trunk_step.py --regen`: `check_docs.py --root
  .`: `check_docs: OK - 3888 doc(s), 3924 intra-repo link(s), 0 broken.`;
  `check_trajectory.py --root . --strict`: `check_trajectory: clean (1113
  work item(s), 990 done (89%), 37 cancelled, graph acyclic).`;
  `trace.py --root . --strict`: exit 0.
- No `run_menu.py smoke`: registry text only, no test changed.

**Done-when 3: acts owed for automated adjudication** (one sitting after the
merge; both rows sit on rungs the operator-acceptance dial releases, as the
regenerated re-accept brief shows):

- Amendments of `Accepted` rows: SR-139 (`acceptance_criteria`), TC-151
  (`method`, `expected`). One sitting, the two together (TC-151 verifies
  SR-139).

**Left for later, not this row's:** none.

## Context

Filed on trunk on 2026-12-06 by the queue drill's coordinator from WI-1104's
review (round 1, Sol: TC-151's "every dial holds exactly the rungs at or
below it" against its parent SR-139), and the build record's section 10.5 (`docs/plans/WI-1104/record.md`, on trunk once WI-1104 merges).

**The conflict.** SR-139's acceptance criteria say "Level N holds exactly
the tiers the shipped template documents (cumulative, strictly-less-than the
stage); the terminal stage rung is held by no level, the end-of-run hold
being its own dial". The code does otherwise, on purpose: a dial naming the
top rung (`DevStg-Release`) is legal, reads back as itself, and holds the
two top rungs. The shipped template's default is that dial
(`project-trajectory/process.toml.template`, documented as every tier
operator-held, the most conservative setting). The test that pins it
(`tests/test_acceptance_level.py`,
`test_the_top_two_rungs_are_held_by_the_TOP_OF_THE_RETIRED_DIAL_ALONE`)
records why: "the hole the strictly-less-than fix opened ... With the top
rung reading as not-held, the SHIPPED DEFAULT ... let the loop dispatch and
self-accept the final stage." Four further tests assert the same
(`test_every_legal_dial_reads_back_as_ITSELF`,
`test_each_dial_rung_holds_exactly_the_rungs_AT_OR_BELOW_it`,
`test_each_RETIRED_level_holds_exactly_what_DIAL_HOLDS_held` (its level 4 is
the top dial) and `test_the_shipped_default_holds_a_stage_advance`), five in
all, found by WI-1104's builder.

So SR-139's two clauses describe the comparison before that fix; the code
is the later, safer behaviour, and SR-139's own rule ("every unreadable or
out-of-range input resolving toward MORE operator involvement") points the
same way. WI-1104 left TC-151 silent on the top dial rather than state
either side (its record, section 10.5).

## Scope answers

- **S1.** One deliverable: SR-139's acceptance criteria amended to the
  code's comparison (each dial holds the rungs at or below it, the top dial
  holding the terminal rung), and TC-151 then states the top dial's clause,
  driven by the five tests above.
- **S2.** No authority moves: the code does not change. The amendment makes
  the requirement say what the shipped default already enforces.
- **S3.** SR-139's text and TC-151's text only; if the "end-of-run hold
  being its own dial" names a dial the kit no longer has, the clause is cut
  with its reason.
- **S4.** `planmode = "none"`: two cells, their tests already exist.
- **S5.** No architectural change; SR-139 (under SN-029) and TC-151 are
  amended and owed to a sitting. SN-029 is read to confirm the need does
  not require the strictly-less-than reading; if it does, stop and report
  for the operator.
- **S6.** Needs WI-1104 (TC-151's current text lands there).

## Done-when

- [x] SR-139's acceptance criteria state the comparison the code makes, the
      top dial holding the terminal rung, with no code names; SN-029 read
      and quoted as not requiring otherwise.
- [x] TC-151 states the top dial's clause, the five tests named in its
      evidence driving it; `trace.py --strict` and `check_trajectory.py
      --strict` pass.
- [x] Both rows listed as owed to a sitting (amendments).
