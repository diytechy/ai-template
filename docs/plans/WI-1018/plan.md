# Plan: WI-1018 — Row text a lane leaves behind its code is filed as work, and the first set of stale LLRs is brought up to the code

- **Work item:** `WI-1018` (`docs/work/queued/WI-1018-stale-row-text-filed.md`;
  scope critique adopted in `docs/reviews/2026-12-12-scope-critiques/WI-1018.md`)
- **Branch / base:** `maint/wi-1018`, cut from `refactor_again` at `a8c6e378c`
- **Plan mode:** `single` (the spec's Scope answers S1 to S7)
- **Planner:** the builder session itself (a Claude Opus sub-agent of the cloud
  session); no separate planner ran, since agy is unavailable here.
- **Deliverables kept together (S1):**
  1. The filing rule in the `coordinator-cycle` recipes, where the post-gate
     rule is stated, in all three byte-equal copies.
  2. The set amended to the code: LLR-150, LLR-123, LLR-153, LLR-038,
     LLR-338 (all `Accepted`, text only) and IF-231 (`Drafted`); B4
     (LLR-362) named and skipped.

---

## 0. Delta

`DELTA: none to the architecture`. No component, module, interface, state or
id changes. No id is minted (the ranges SR 258, LLR 671 to 680, TC 791 to
800, IF 350 to 352 and WI 1163 to 1165 go unused). No script changes, so no
importer test is owed beyond the whole-tree three and the tests that read
the recipe text (`tests/test_prompts.py`, `tests/test_overnight_legs.py`).
The `coordinator-cycle` skill is `scope: this-repo`, so no shipped path
changes and no RESYNC entry is owed (`check_resync` confirms).

## 1. The filing rule (Done-when 1)

**Home.** `project-trajectory/skills/coordinator-cycle/references/recipes.md`
§3 "Landing", the bullet "A gate MINOR ... is a follow-up in status.md's
unfiled list, never a fix after the gate (wi-935 D-005)" (line 973). That is
where the post-gate rule is stated, and the spec asks for the rule there.
Copies: `.claude/skills/coordinator-cycle/references/recipes.md` and
`.agents/skills/coordinator-cycle/references/recipes.md`, kept byte-equal
(`test_dogfood_sync`, `test_skills_sync`).

**Text.** One new bullet before the gate-MINOR bullet, and the gate-MINOR
bullet narrowed to point at it:

> - **A stale-row finding is filed at the landing, never left** (WI-1018).
>   Row text a lane recorded as behind its code, and did not fix, cannot
>   lapse. The landing reads three sources over the landed range: (a) a gate
>   or review verdict's finding; (b) a decisions-record entry that names a
>   row's text as stale and leaves it; (c) a Deliverable's "Found, not
>   fixed" or "Left undone" line naming a row. Any other stale-row finding
>   the lane recorded is filed too. Each is routed by a closed choice made
>   at the landing: into an existing queued or claimed row whose spec names
>   that registry row, its spec gaining the finding, else into a queued row
>   filed on trunk citing where the finding was recorded (§1, "Filing a row
>   by hand"). The default is to file. This holds at a lane's landing and at
>   a maintenance branch's merge alike, and reaches only findings the lane
>   recorded, not stale text nobody wrote down.
> - **A gate MINOR** whose fix would move the tip off the gated one, or
>   whose wording lives in homes outside the lane, is a follow-up, never a
>   fix after the gate (wi-935 D-005): a stale-row one is filed as above,
>   and any other goes to status.md's unfiled list.

**Why these words.** Each Done-when sub-item maps to one clause: the three
sources and "any other ... filed too" (sources and default), the closed
route with "The default is to file" (route), "a lane's landing and ... a
maintenance branch's merge" (both landings), "reaches only findings the lane
recorded" (bound). The rule stays one home: no other file restates it; the
gate-MINOR bullet points at it rather than repeating it.

**Test first.** A new test in `tests/test_prompts.py`, beside the other
recipe pins, over `CYCLE_COPIES`: each copy's recipes, whitespace-flattened,
holds the rule's lead, the three sources, the default, both landings and the
bound, and the stale-row bullet comes before the gate-MINOR bullet inside §3.
Red first against today's recipe (the lead is absent), then green with the
text. No TC row names it (the rule is recipe prose, no spine row states the
coordinator's recipe), as the neighbouring pins say of themselves.

## 2. The set (Done-when 2)

Each case was checked at `a8c6e378c` against the code named.

| Case | Row (status) | Stale text | Code read | Amendment (text only) |
|---|---|---|---|---|
| B2 | LLR-150 (`Accepted`) | "the tree signal (specs moved out of active/<branch>/)" | `lane.py` module docstring; `dispatch.py` `_Lane` ("a lane carries exactly one work item"); `integrate.finished_branches` | "the tree signal (the lane's one assigned spec moved out of active/<branch>/)", the wording wi-977's review 008 F4 asked for |
| B3 | LLR-123 (`Accepted`) | rationale "WHICH traincars are eligible" | the row's own title and detail say work items | "WHICH work items are eligible" |
| B4 | LLR-362 (`Accepted`) | fold "keeps every space's maximum" | `id_carrier.fold` and `carried` | none: fixed by WI-1025's slice 3 (`8fe905d70`), TC-401 with it; named and skipped |
| B6 | LLR-153 (`Accepted`) | "(d) a recorded verdict ... MEANING" | `intake.py` docstring and section headers letter it "(f)"; "(d)" is drafts-not-mints | "(f) a recorded verdict ..." (the label only) |
| §3.8-1 | LLR-038 (`Accepted`) | "the untraced count is printed on every run" | `check_doc_refs.main`: the summary line carries the count only when one is untraced | "the run's summary line gives the untraced count whenever a reference is untraced" |
| §3.8-19 | IF-231 (`Drafted`) | notes: reach "derived through its owner's design rows" | `assumption_rules.if_reached_srs`: through the design rows the back-link index names for the file stating the interface's body; through the design rows placed in the owner component only where no source is scanned | the two derivations stated, the "never recorded on the interface" clause kept |
| §3.8-20 | LLR-338 (`Accepted`) | "A first-acceptance APPROVE act"; "held APPROVE" | `kitlib.sitting.GRAMMAR["first-acceptance"]` is `ACCEPT`/`RETURN`; `adjudicate_act` flips an `ACCEPT` row | `APPROVE` to `ACCEPT`, both places |

Rules held: `Accepted` rows change text only (no status, phase or
reference cell moves), no status flips to `Accepted`, `intake.py snapshot` is
never run. The amended `Accepted` rows show as drift against their recorded
copies, which is the intended state: each re-acceptance is owed to an
adjudication sitting (trigger (a) at the landing), listed in the
Deliverable. Row text names no code (F-8's rule): the amendments use the
code's meaning, not its names. `trace.py --strict` must stay clean (the form
findings arm on `Accepted` rows).

## 3. Commits

1. The critique record and the spec's dispositions (done, `e3367fc60`).
2. This plan.
3. The build: the failing test, then the recipe text in three copies, then
   the registry amendments; one commit (the test is red only between the
   two, inside the working tree).
4. The close-out: the Deliverable (before Context), `spec_move.py` to
   `docs/archive/work/complete/`, the log fragment under `docs/log.d/`.

Before each: `run_menu.py iterate`, the whole-tree three, and
`tests/test_prompts.py` and `tests/test_overnight_legs.py` once the recipe
changes; `trunk_step.py --root . --regen` before a commit that changes what
a generated view reads (the registries and the spec move).

## 4. What the Deliverable owes

- Every amended `Accepted` row listed as owed to an adjudication sitting.
- B4 named and skipped, with the commit that fixed it.
- The scope critique and the build review were Opus-only; a cross-family
  pass (agy, Codex) is still owed.
- Found, not fixed (filed at the landing under the new rule): any stale row
  text the build meets outside the set.

## 5. Decisions

None expected: every call here is stated by the spec, its critique or the
code. A call that is not is stopped and reported, not guessed.
