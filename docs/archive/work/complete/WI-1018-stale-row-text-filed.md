+++
id = "WI-1018"
title = "Row text a lane leaves behind its code is filed as work, and the first set of stale LLRs is brought up to the code"
workstream = "process"
sr_refs = ["SR-186"]
specref = ""
buildtier = "medium"
safety_class = "ordinary"
needs = ["WI-1028"]
priority = 3
planmode = "single"
+++

## Deliverable

Built on `maint/wi-1018` after its scope critique
([round 1](../../../reviews/2026-12-12-scope-critiques/WI-1018.md): one Claude
Opus critic, CHANGES-REQUESTED, six findings, every one adopted pending the
operator's confirmation) and its plan
([`docs/plans/WI-1018/plan.md`](../../../plans/WI-1018/plan.md),
`planmode = "single"`, written by the builder session). It was built on
`a8c6e378c` and rebased onto `956e3f678`, the operator's push of the same
night; no script or registry changed between the two, so the row reads
below hold at both. Commits on the rebased branch: `03fd95bdf` (the
critique record and the spec's dispositions), `9b133ef96` (the plan),
`2f8f1cacd` (the rule, its test, the amendments and the regenerated views),
`95d426b6d` (this close-out), `7c50b7d53` (the views regenerated after the
rebase), then the review fixes recorded below. No script changed and no id was minted. The spec of
record was WI-1017's Deliverable
(`docs/archive/work/complete/WI-1017-llrs-yield-to-design.md`), cleared from
`specref` at this close as a terminal row's is.

**Opus only; a cross-family pass is still owed.** agy (the Gemini models)
and Codex (Sol) are unavailable in the cloud session that ran this row, so
the scope critique and the build review were each run on Claude Opus alone.
The drill's prose route puts a second model family on both (queue-drill
`HANDOFF.md` §6); that pass, Sol or an agy model, is still owed for each.

**Done-when 1: the filing rule.** In the `coordinator-cycle` recipes §3
("Landing"), where the post-gate rule is stated, in its three byte-equal
copies (`project-trajectory/skills/`, `.claude/skills/`, `.agents/skills/`).
A new bullet, "A stale-row finding is filed at the landing, never left",
states each part the Done-when lists:
- the three sources the landing reads over the landed range: (a) a gate or
  review verdict's finding; (b) a decisions-record entry that names a row's
  text as stale and leaves it; (c) a Deliverable's "Found, not fixed" or
  "Left undone" line naming a row's text as behind its code; and "Any other
  stale-row finding the lane recorded is filed too";
- the route, a closed choice made at the landing: into an existing queued
  row, or a claimed row not yet past its gate, whose spec names that
  registry row, as a Done-when item of its spec; else a queued row filed on
  trunk citing where the finding was recorded (§1, "Filing a row by hand");
  "The default is to file";
- both landings: "at a lane's landing and at any other branch's merge to
  trunk";
- the bound: "reaches only findings the lane recorded, not stale text nobody
  wrote down".

The gate-MINOR bullet, which stated the post-gate route, keeps its rule
(never a fix after the gate, wi-935 D-005) and now sends a stale-row MINOR
to the new bullet and any other to status.md's unfiled list, so the rule has
one home. A new test,
`tests/test_prompts.py::test_the_landing_files_every_stale_row_finding_the_lane_recorded`,
pins every clause in all three copies, inside §3, the new bullet before the
gate-MINOR one. No TC row names it: the rule is the coordinator's recipe,
which no spine row states, as the neighbouring recipe pins say of
themselves. Red first, against the old recipe (the lead absent), then green:

```
FAILED tests/test_prompts.py::test_the_landing_files_every_stale_row_finding_the_lane_recorded
1 failed, 110 deselected in 0.39s
1 passed, 110 deselected in 0.14s
```

**Done-when 2: the set.** Each case was read against the code at
`a8c6e378c`. Text only: no status, phase or reference cell moved, no row was
flipped to `Accepted`, and no snapshot was taken.
- **B2, LLR-150** (`detail`). Before: "the tree signal (specs moved out of
  active/<branch>/) plus exit codes". After: "the tree signal (the lane's
  one assigned spec moved out of active/<branch>/) plus exit codes", the
  wording wi-977's review 008 F4 asked for. A lane carries one work item
  (the dispatcher's lane record; the parked-lane clause of the same row).
- **B3, LLR-123** (`rationale`). "deriving WHICH traincars are eligible"
  becomes "deriving WHICH work items are eligible", as the row's title and
  detail already say.
- **B4, LLR-362.** Named and skipped: WI-1025's slice 3 (`8fe905d70`,
  2026-11-29) qualified the fold ("the carrier contributing only its records
  and the marks they justify"), and TC-401's expected cell with it, which
  matches the carrier's contribution in the code (only its records and the
  highest number each space's records reserve).
- **B6, LLR-153** (`detail`). The held-act trigger "(d) a recorded verdict
  ..." is lettered "(f)", as the intake module letters it; its "(d)" is
  drafts-not-mints, which the row states unlettered. The label only: the row
  still opens "Four triggers", the four it states (a, b, c and f).
- **§3.8 finding 1, LLR-038** (`detail`). "the untraced count is printed on
  every run" becomes "the run's summary line gives the untraced count
  whenever a reference is untraced": the checker appends the count to its
  summary line only when there is one.
- **§3.8 finding 19, IF-231** (`notes`; `Drafted`). The reach was "derived
  through its owner's design rows". It is now "derived, never recorded on the
  interface: through the design rows the back-link index names for the file
  stating the interface's body, or, where no source is scanned, through the
  design rows placed in its owner component", the two derivations the code
  makes.
- **§3.8 finding 20, LLR-338** (`detail`). "A first-acceptance APPROVE act"
  and "held APPROVE" become "ACCEPT" in both places: a first-acceptance
  verdict rules a row ACCEPT or RETURN, and the act flips an ACCEPT row.

**Review, round 1 (Claude Opus only, handed the spec and the diff):**
CHANGES-REQUESTED, three MINORs and three NITs, all adopted
(`docs/reviews/2026-12-12-wi-1018-review/001-REVIEW.md`). The route into a
claimed row now holds only before its gate and as a Done-when item, so the
finding cannot lapse in a lane past its gate; "a maintenance branch", this
repository's own term, became "any other branch's merge to trunk", which an
adopter can read; source (c) names a row's text as behind its code, so a
clarity note does not file; the pre-rebase hashes above were replaced; the
docstring quotes below were corrected; and the test now also pins "over the
landed range", "as a Done-when item of its spec" and "citing where the
finding was recorded". The reviewer confirmed each amended row against its
code and B4's earlier fix. A cross-family pass (Sol or an agy model) is
still owed.

**Owed to an adjudication sitting** (amendments of `Accepted` rows, text
only, each read as drift until it is re-accepted): LLR-038 (`detail`),
LLR-123 (`rationale`), LLR-150 (`detail`), LLR-153 (`detail`) and LLR-338
(`detail`). IF-231 is `Drafted`, so its notes owe nothing beyond its first
acceptance.

**Found, not fixed.**
- Three code docstrings carry the same stale words as the rows above: the act
  assembler's module docstring ("a held MEANING or APPROVE row"), the
  dispatcher's lane record ("every spec out of active/") and the
  integrator's finished-branch reader ("moved every spec out of
  active/<branch>/"), each still in the plural of before one-item lanes. They are not row text, so the
  filing rule does not reach them; the nearest home is the hand-off's R4
  hygiene group (§3.8).
- LLR-149 still repeats its keep-nondependent sentence (wi-977 review 008
  F6, WI-1017's B2). It is a clarity edit, not text behind the code, and it
  was never in this row's set.

**Not swept: the operator's.** The rule reads at a landing and reaches only
findings that landing's lane recorded. It does not reach back into
`docs/status.md`'s unfiled follow-ups, which still hold row-text findings
recorded before it existed. Whether to sweep that list into rows is the
operator's call.

**Checks.** The iterate checks, run before the build commit: its lints
clean (`check_resync: OK, no shipped path changed`; `check_docs: OK - 4034
doc(s), 3975 intra-repo link(s), 0 broken.`; `check_trajectory: clean (1154
work item(s), 1029 done (89%), 37 cancelled, graph acyclic).`;
`Traceability: SN=31 SR=144 LLR=409 TC=489 orphans=0 integrity=0 ...`); its
tests `1 failed, 255 passed in 102.07s`. The one red is the canary
`tests/test_check_harness.py::test_minimal_project_passes`. Its scaffold run
fails the `format`, `lint` and `tests+coverage` steps because ruff and
pytest_cov are not installed in this cloud session's venv, which is the
environment, not this change. `tests/test_prompts.py`,
`tests/test_overnight_legs.py`, `tests/test_skills_sync.py` and the
whole-tree three (`test_import_layers`, `test_module_size_ratchet`,
`test_dogfood_sync`): `237 passed, 1 skipped in 14.61s`. pytest-xdist is
not installed, so every run was serial; ruff is not installed, so the
hook's format step was skipped on every commit.

## Context

Filed on trunk at WI-1017's landing (2026-11-21), from the evidence sample
in its Deliverable ("Causes outside the guidance", row 1; cases B1 to B9).

A lane that finds an LLR's text stale after its gate leaves it: the rule
that a MINOR after the gate never moves the gated tip (`coordinator-cycle`
recipes §3, wi-935 D-005), and the cost of re-sitting or re-accepting a row,
send the finding to `docs/status.md`'s unfiled follow-ups or to nowhere.
Of the nine cases sampled, only B5 has been fixed since (by WI-1010).

The first set, from the sample: LLR-273's `module` (B1), LLR-150 (B2),
LLR-123's rationale (B3), LLR-362 (B4), LLR-153's label (B6), LLR-312 (B7),
and LLR-172 with TC-166 (B9). Most are `Accepted`, so their amendments are
text only, and each one's re-acceptance is owed to an adjudication sitting,
not held for the operator: the row closes with those sittings owed, not
taken (queue-drill HANDOFF §3.3 N4).

WI-1015 clears the drift between LLR CodeSymbol cells and the code, and
variant F (the review-churn plan's pointer rules, ruled and unbuilt) retires
the `module` and `code_symbol` cells. Whichever lands first takes the cases
it covers (B1, B7 and B9's symbol) out of this row's set.

**Added at F-3's merge (2026-11-22).** F-3 (WI-1023) removed the cells, so
B1, B7 and B9's symbol leave the set. Its review found one more stale row it did
not amend: SR-221 (`Accepted`) said "for a module a design row names",
though design rows now name no module; the files realizing a row are read
from the code's back-links. It joined the first set and left it the same
day: the third adjudication sitting made SR-221's amendment a blocker for
LLR-263, so WI-1056 amends it, and SR-221 is not in this row's set.

**Narrowed at F-8's close (2026-12-05).** WI-1028 (F-8) rewrote every
requirement and design row to name no code and closed or touched most of
the first set (its Deliverable's Done-when 6,
`docs/archive/work/complete/WI-1028-no-code-in-row-text.md`): B1 and B7
closed by F-3, B5 by WI-1010, B9 by F-8's slice 3 (both LLR-172 and
TC-166), and B8 (LLR-208) scrubbed with its meaning kept. The set left:
- **B2** (LLR-150): its code names are gone, but its stale meaning stands
  ("specs moved out of active/<branch>/", from before one-item lanes).
- **B3** (LLR-123's rationale, "traincars") and **B4** (LLR-362's
  fold-maximum wording): untouched, no code token.
- **B6** (LLR-153): trigger (b) and its outcomes now match the code, but
  the row still letters the held-act trigger "(d)" where the code letters
  it "(f)"; the label only.
The first Done-when item (the filing rule for a stale-row finding a lane
does not fix) is untouched by F-8.

**Refreshed at its critique (2026-12-12).** The queue's consistency check
routed three more findings here (queue-drill HANDOFF §3.8, and §2's row):
finding 1 (LLR-038 says the untraced count "is printed on every run"),
finding 19 (IF-231's notes derive a boundary interface's reach "through its
owner's design rows") and finding 20 (LLR-338 names the first-acceptance
outcome APPROVE). Each case was checked at trunk `a8c6e378c`. B4 no longer
holds: WI-1025's slice 3 (`8fe905d70`, 2026-11-29) qualified LLR-362's fold
("the carrier contributing only its records and the marks they justify"),
and TC-401's expected cell with it, so B4 is a case another row fixed. The
other six still hold.

## Scope answers

- **S1.** Two deliverables, kept in one lane on purpose: the filing rule and
  the first set's amendments. The set is the evidence the rule came from, and
  its amendments are small text edits, so landing both closes the sample
  WI-1017 filed in one review.
- **S2.** No authority moves. The rule files queued rows; an amended
  `Accepted` row goes to the existing adjudication route (trigger (a) at the
  landing).
- **S3.** The rule reads three sources at a landing, names a closed route
  with a default, applies to both kinds of landing and is bounded to what the
  lane recorded (the first Done-when item). The set is a closed list (the
  second).
- **S4.** `planmode = "single"`: the rule promises that no recorded
  stale-row finding lapses, over every source a lane records one in.
- **S5.** No new state, domain value, input or boundary, and no row re-cut:
  existing text is brought up to the existing code.
- **S6.** Needs WI-1028 (complete). No package, tool or service.
- **S7.** No machine check: the rule is the coordinator's recipe.

Critiqued 2026-12-12 by one independent Claude Opus session (agy and Codex
were unavailable in the cloud session, so a cross-family pass is still
owed): CHANGES-REQUESTED, six findings. Every finding was adopted, as the
critic recommended. The findings are tagged `@owner`; the cloud session
applied the dispositions on `maint/wi-1018` at the operator's request to push
this row forward, pending the operator's confirmation:
- the set as an explicit list, with §3.8's findings 1, 19 and 20, each
  checked at the tip;
- the sources the filing rule reads, its default, both kinds of landing and
  its bound;
- the route as a closed choice made at the landing, defaulting to file;
- `planmode = "single"`;
- the two deliverables kept together on purpose (S1);
- Context's re-acceptance sentence matched to the Done-when.

The record is `docs/reviews/2026-12-12-scope-critiques/WI-1018.md`.

## Done-when

- [x] At a landing, a stale-row finding the lane recorded and did not fix
      is filed, so it cannot lapse; the coordinator's recipe says so where
      the post-gate rule is stated. The rule:
      - reads three sources: (a) a gate or review verdict's finding; (b) a
        decisions-record entry in the landed range that names a row's text
        as stale and leaves it; (c) a Deliverable's "Found, not fixed" or
        "Left undone" line naming a row. Any other stale-row finding the
        lane recorded is filed too;
      - routes each finding by a closed choice made at the landing: into an
        existing queued or claimed row whose spec names that registry row,
        else into a queued row filed on trunk; the default is to file;
      - applies to a coordinator lane's landing and to a maintenance
        branch's landing alike;
      - is bounded to findings the lane recorded, not stale text nobody
        wrote down.
- [x] The set (above, "Narrowed at F-8's close" and "Refreshed at its
      critique") is amended to the code. Each `Accepted` row's text only,
      its re-acceptance owed to an adjudication sitting (queue-drill
      HANDOFF §3.3 N4); a case another row has already fixed is named and
      skipped:
      - B2: LLR-150's tree signal;
      - B3: LLR-123's rationale;
      - B4: LLR-362's fold (fixed by WI-1025's slice 3: named and skipped);
      - B6: LLR-153's label for the held-act trigger;
      - §3.8 finding 1: LLR-038's untraced count;
      - §3.8 finding 19: IF-231's notes (`Drafted`, so no re-acceptance);
      - §3.8 finding 20: LLR-338's first-acceptance outcome.
