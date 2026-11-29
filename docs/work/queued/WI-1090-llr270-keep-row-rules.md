+++
id = "WI-1090"
title = "LLR-270, the keep operation's design row, is rewritten under the row rules and constrains IF-272 and IF-273"
workstream = "requirements"
specref = "docs/archive/work/complete/WI-1024-constrains-coverage.md"
sr_refs = ["SR-157", "SR-227", "SR-238", "SR-239"]
needs = ["WI-1088"]
buildtier = "strong"
safety_class = "ordinary"
priority = 3
planmode = "single"
+++

## Context

Filed on trunk on 2026-11-29 by the queue drill's coordinator, split out of
WI-1088 by the coordinator's ruling on that item's plan (its first
decision, the alternative taken).

WI-1088 gives a constraining design row to each of the six interfaces F-4
left reached through a naming test case alone (the specref: WI-1024's
Deliverable, "The six interfaces reached through a naming test case
alone"). Its first cluster was LLR-270 for IF-272 (the retained-session
store's location) and IF-273 (its lock). WI-1088's plan, revision 1,
measured that cluster and found it far larger than slice 3 estimated:
touching LLR-270 puts the whole row under the three row rules, and

- about 80 code-shaped tokens must be scrubbed from an 11,429-character
  `detail`;
- the row states 81 enforced clauses (C1 to C81) plus five the interfaces
  carry that it does not (I1 to I5), every one of which must be kept;
- 44 of the 81 are driven by a test one of its test cases names today, 36
  have a gap a new test or assertion closes, one is driven only by tests
  another test case names (re-tags), and seven are worded beyond what the
  code does and must be narrowed.

So the cluster is its own item: a full rewrite with about 36 new tests or
assertions and six re-tags. WI-1088 builds its other two clusters (LLR-300
with a new LLR-564; IF-075's new LLR-565) and leaves IF-272 and IF-273 on
their naming cases until this item lands.

**Starting material.** WI-1088's plan, section 1
(`docs/plans/WI-1088/plan.md`; on branch `maint/wi-1088` at `54a0bc559`
until WI-1088 merges, then on trunk): the two interfaces' contracts, the
shapes considered, LLR-270 amended in full, and the clause accounting
table. Its decisions on LLR-270 were left unruled by the split and come to
this item's plan to settle again against the code at its base:

- LLR-270 stays one row (the keep operation, as its rationale argues:
  "retention is one more thing a call does, not a second launch path"), or
  is split. A split re-cuts its eight test cases; the risk of keeping it
  whole is a sitting returning it on "one obligation".
- The seven narrowings, each a MEANING change for the sitting.
- The gains (the adjudication's no-scope condition; IF-272's fallback to
  the root; IF-273's directory creation and lock-file deletion, the busy
  refusal naming the lock file and the lease among its users; the act
  brief's template among the governing inputs; a range check named beside
  the type check).
- The vocabulary kept under the first row rule (runner executables, family
  values, the Predecessors and Supersedes cells) and what is paraphrased
  (the agent guides, the process configuration, the skill directories).

**Also from WI-1088's plan** ("Found, not fixed", item 5): IF-247 and
IF-248 stay on LLR-290's partial statement although LLR-270 states both.
The plan says whether this rewrite links them, or records why not.

The three row rules, as the drill's briefs state them: no code names in
row text, inherited ones included; one obligation per row, every clause
driven by a test its test case names or cut; a child neither exceeds nor
contradicts its parent, and a rewrite keeps every clause the code still
enforces.

Critiqued 2026-11-29 (Sol and Hydrogen, both APPROVE with no finding;
`docs/reviews/2026-11-29-scope-critiques/WI-1090.md`): `planmode` is
`single`.

## Done-when

- [ ] IF-272 and IF-273 are each named by the constrains cell of a design
      row whose text states the behaviour its contract carries, each
      clause driven by a test that row's test case names.
- [ ] LLR-270 (or the rows it is split into, as the plan argues) obeys the
      three row rules: no code name; every clause the code enforces kept,
      each narrowing listed as a MEANING change and each gain listed; every
      clause driven by a test one of its test cases names, red first
      against a one-line breakage where the behaviour is new to a test.
- [ ] The coverage line reads 239 interfaces reached through a constraining
      design row or requirement and none through a naming case alone; a
      naming case left on IF-272 or IF-273 that then repeats every row it
      verifies is dropped (the repeat check is strict).
- [ ] Every act owed is listed for automated adjudication;
      `trace.py --strict` and `check_trajectory --strict` are clean.
