# WI-1125: the build record

A sitting's verdict whose row lines the act cannot read is refused by the
verdict check. Built on `maint/wi-1125` from trunk `439e31199`, with no plan
(`planmode = "none"`: the spec's `## Trust` section states the one closed
rule and every input state), with the commit hooks on. "Before" is a row's
text at `439e31199`; "after" is its text at this branch's tip. A breakage id
(`B1` to `B8`) names a one-line breakage run (section 5).

## 1. The commits

| Commit | What changed |
|---|---|
| `fb0313099` | The check (`kitlib/sitting.py` `rows_refusal`, called from `adjudicate_brief.verdict_refusal`), its tests (`tests/test_verdict_row_count.py`, the fixture under `tests/fixtures/verdict_rows/`), the existing fixtures that wrote an invalid verdict as a valid one, IF-287's contract body and its regenerated data cell, TC-327's evidence, the RESYNC entry, the regenerated views. |
| `8fc8c9465` | LLR-310 and TC-327 amended, text only (section 6); the no-number test also asserts the rows read. |
| this commit | This record. |

## 2. The counters per kind, as read in the code

| Kind | Machine line (`kitlib/sitting.py` `GRAMMAR`) | Its brief's row line (`project-trajectory/prompts/`) | Row tags the act's reader reads (`kitlib/verdict.py` `ROW_RULINGS`) | What the counter counts |
|---|---|---|---|---|
| amendment | `VERDICT: MEANING\|CLARITY rows=N` | "One line per amended row": `- [MEANING\|MEANING+BLESS\|CLARITY] <row-id> <cell> -> ...` (`adjudicate-amendment.template.md`) | `- [MEANING]`, `- [CLARITY]`, `- [MEANING+BLESS]` (reads MEANING); a row tagged two ways reads MEANING | the rows judged, one row line each; a row the brief lists only as context gets no line ("write no verdict line for a listed row") |
| first-acceptance | `OUTCOME: ACCEPT\|RETURN rows=N` | "One line per row": `- [ACCEPT\|RETURN] <row-id> -> ...` (`adjudicate-first-acceptance.template.md`) | `- [ACCEPT]`, `- [RETURN]`; a row tagged two ways reads RETURN | the rows judged, accepted and returned alike ("the verdict label answers for the BATCH") |
| done-when | `DONE-WHEN: CLARITY\|BLESSED\|SUCCESSOR changes=N digest=...` | "One line per change": `- [CLARITY\|MOVED] <the item> -> ...` (`adjudicate-done-when.template.md`) | none: the kind has no entry, so the reader returns `{}` | the changes to a work item's Done-when, not rows; the line has no `rows=` counter, so the rule, which names `rows=N`, does not reach it |
| combined | `SITTING: JUDGED kinds=<k1;k2;...>` | one `## <kind>` section per kind, each holding its kind's own lines (`adjudicate-combined.template.md`) | per section, its kind's tags | no counter: the line names the kinds; each section's own line carries its kind's counter |

Both `rows=` counters count rows judged, so no kind's row counter counts
something else and the build did not stop. Nothing read the `rows=` value
before this change: the parser only required the field to be present. The
other briefs' lines (`disposition` `successors=`, `consolidate`
`needs=`/`absorbs=`, `evidence-gap` `cases=`/`drafts=`, `rejudge` `result=`)
do not go through the sitting grammar, and the dispute verdict has its own
parser; the spec's bound leaves all of them out.

## 3. Where the rule lives, and why not in the parser itself

The verdict check now runs the one parser and then `rows_refusal` over the
parsed lines; `rows_refusal` reads each part through `_parts` (the helper the
recorded-verdict reader now shares) and counts it with `row_rulings`, the
reader the act reaches through `recorded`. So one reading of row lines
serves the check and the act, and the check has no parser of its own.

The rule is not inside `parse`. `parse` also serves the recorded-verdict
reader, which the act, the merge's backing checks, the held-status
exception (which greps every binding under `docs/reviews/`), the intake's
held-row trigger and the Done-when holds consume. A count there would
re-read verdicts already recorded. Over this repository's 112 bound
verdicts that parse (111 recorded, 1 other; a scratch scan running the
parser and the row reader over each binding under `docs/reviews/`, at
`8fc8c9465`), two disagree with the count:
the thirty-third sitting's `001-ADJUDICATE-ce0e718.md` (counts 2, reads 0)
and `docs/reviews/wi-911/010-ADJUDICATE-cdcd10e.md`, a combined amendment
part that counts 10 and rules 11 rows. In the parser the second would stop
reading as recorded; at the check it is untouched, as the spec's consumer
list (the verdict check alone) and its S2 (the check's refusal widens) ask.
Since the outcome recorder writes `recorded` only after the check passes,
every verdict recorded from now on has passed the count. LLR-310's "valid"
for the recorded-verdict reader became "that parses against its binding",
which is what it checks (section 6).

The refusal, on the thirty-third sitting's verdict at its record:

```
docs/reviews/wi-1123-adjudicate-33rd-sitting/001-ADJUDICATE-ce0e718.md (first-acceptance): its `OUTCOME:` line counts rows=2, but the act's row reader reads 0 distinct rows in its row lines; no row line is in the brief's tag form (`- [ACCEPT] <row-id>`, `- [RETURN] <row-id>`)
```

The second session's verdict, `002-ADJUDICATE-ff09023.md`, passes (`None`).
A combined part is named `(## <kind>)`. A counter that is no number
(`rows=SR-1`) equals no count and is refused.

## 4. Red first

The new tests against the code at `439e31199` (the two scripts stashed, the
tests and fixture present), `pytest -q tests/test_verdict_row_count.py`:

```
FAILED tests/test_verdict_row_count.py::test_the_thirty_third_sittings_bracketless_verdict_is_refused
FAILED tests/test_verdict_row_count.py::test_a_counter_one_above_the_rows_read_is_refused
FAILED tests/test_verdict_row_count.py::test_a_counter_one_below_the_rows_read_is_refused
FAILED tests/test_verdict_row_count.py::test_a_counter_that_is_no_number_is_refused
FAILED tests/test_verdict_row_count.py::test_a_combined_verdict_with_one_mismatched_part_is_refused_naming_it
5 failed, 3 passed in 0.32s
```

The bracketless verdict failed with `AssertionError: a verdict whose rows
the act cannot read was accepted` (the check returned `None`); the four
other new-behaviour tests with `AssertionError: None`. The three that passed
are the states the spec says pass as today (a matching verdict of each kind,
a row ruled on two lines); each is proved by a breakage instead. With the
change: `8 passed in 0.23s`.

## 5. Breakage proofs

Each a byte-exact one-line replace (the old line occurring once), the one
test run, the file restored byte for byte, `git status` clean before and
after (run at `8fc8c9465` by a scratch script outside the repository).

| Id | File | Line -> breakage | Test run | Result |
|---|---|---|---|---|
| B1 | `adjudicate_brief.py` | `return why or ksitting.rows_refusal(text, brief, parsed, verdict_path)` -> `return why` | `test_the_thirty_third_sittings_bracketless_verdict_is_refused` | `1 failed in 0.28s`, `AssertionError: a verdict whose rows the act cannot read was accepted` |
| B2 | `kitlib/sitting.py` | `if not read:` -> `if read:` | `test_the_thirty_third_sittings_bracketless_verdict_is_refused` | `1 failed in 0.28s`, the refusal without its tag-form clause |
| B3 | `kitlib/sitting.py` | `if not _DIGITS.fullmatch(counted) or int(counted) != read:` -> `... != read + 1:` | `test_a_verdict_whose_rows_match_its_counter_passes` | `2 failed in 0.29s`, `... counts rows=2, but the act's row reader reads 2 distinct rows ... is None` |
| B4 | `kitlib/sitting.py` | the same line -> `... or int(counted) < read:` | `test_a_counter_one_above_the_rows_read_is_refused` | `1 failed in 0.28s`, `AssertionError: None` |
| B5 | `kitlib/sitting.py` | the same line -> `... or int(counted) > read:` | `test_a_counter_one_below_the_rows_read_is_refused` | `1 failed in 0.30s`, `AssertionError: None` |
| B6 | `kitlib/sitting.py` | the same line -> `if _DIGITS.fullmatch(counted) and int(counted) != read:` | `test_a_counter_that_is_no_number_is_refused` | `1 failed in 0.31s`, `AssertionError: None` |
| B7 | `kitlib/sitting.py` | `read = len(row_rulings(bodies.get(kind, ""), kind))` -> `read = sum(1 for x in bodies.get(kind, "").splitlines() if x.startswith("- ["))` (a second reader counting lines) | `test_a_row_ruled_on_two_lines_is_counted_once` | `1 failed in 0.31s`, `... counts rows=2, but the act's row reader reads 3 distinct rows ... is None` |
| B8 | `kitlib/sitting.py` | `for kind, (_label, fields) in (parsed or {}).items():` -> `... in list((parsed or {}).items())[:1]:` (only the first part counted) | `test_a_combined_verdict_with_one_mismatched_part_is_refused_naming_it` | `1 failed in 0.31s`, `AssertionError: None` |

## 6. The rows, before and after

Both rows stay `Accepted`; their text is amended, owed to a sitting. No id
minted, no status moved, no snapshot taken.

**Which row owns the clause.** LLR-310: it states the one parser's
validation of amendment, first-acceptance and combined verdicts (a
single-kind verdict's included) and the one reader of a part's row
rulings, and its functions carry `Implements: SR-232, LLR-310`. LLR-167
states the completion gate common to all nine briefs ("no verdict, a missing
machine line, a label outside the brief's closed set or a missing counter
leaves it incomplete"): its clauses stay true, the row-count rule reaches
only two kinds through the sitting parser, so it is not LLR-167's and
LLR-167 is untouched.

**LLR-310 `detail`.** One sentence added after "...a single-kind verdict
has no kind-form section and exactly one complete line for its kind.":

> In each amendment or first-acceptance part, the whole file of a
> single-kind verdict or its section of a combined one, the number of
> distinct row ids the one reader of a part's row rulings reads, a row ruled
> on two lines counting once, must equal the rows counter on that part's
> machine line; otherwise validation refuses the verdict, naming the part
> and both counts and, when it reads no row, the brief's row tag form.

And one phrase: before, "later consumers use the recorded-verdict reader,
which returns only an accepted, bound, valid verdict and each part's row
rulings."; after, "... which returns only an accepted, bound verdict that
parses against its binding, and each part's row rulings." (the reader does
not recount; section 3). The rest of the cell is unchanged.

**LLR-310 `rationale`.** Before: "One parser prevents composition,
validation and later acts from interpreting the same sitting differently."
After: "One parser prevents composition, validation and later acts from
interpreting the same sitting differently, and validation counts a part's
rows with the reader its act reads them with, because a counter trusted
beside row lines that reader cannot read records a judgement that
authorizes nothing."

**TC-327 `method`.** Before: "... Assert a single-kind verdict carries no
kind section and the one review-line reader takes only the exact form; a
call reporting an error is recorded failed on both routes, ...". After:
"... Assert a single-kind verdict carries no kind section and the one
review-line reader takes only the exact form. Assert validation counts each
amendment and first-acceptance part's rows as the act reads them: a past
sitting's verdict whose row lines carry their tags without brackets is
refused naming its part, both counts and the brief's row tag form; a
verdict of each kind whose row lines match its counter passes; a counter
one above and one below the rows read, and a counter that is no number, are
refused naming both counts; a row ruled on two lines counts once; and a
combined verdict whose amendment part matches and whose first-acceptance
part counts one row too many is refused naming the first-acceptance part,
its done-when part not counted, while the same verdict matching in both
parts passes. Assert a call reporting an error is recorded failed on both
routes, ...". The rest of the cell is unchanged.

**TC-327 `expected`.** One sentence added after "... which accepts only
those bound kind-scoped sections and their valid grammars.": "An amendment
or first-acceptance part whose rows counter is above or below the number of
distinct rows read from its row lines, a row ruled on two lines counting
once, or is no number, is refused naming the part and both counts, and the
brief's row tag form when none is read; a part whose rows match passes."

**TC-327 `evidence`.** The seven new test nodes appended
(`tests/test_verdict_row_count.py::...`), as the tag join requires.

**IF-287** (Drafted, its data cell generated from the contract body in
`kitlib/sitting.py`): the request list gains "a verdict's text, its brief
class and its parsed machine lines", and the answer list gains "the refusal
of the first part whose rows counter is not the number of distinct rows its
row lines rule on, read as the act reads them, naming the part, both counts
and, when none is read, the brief's row tag form, or none". Regenerated by
`trace.py --regen-forms`.

### The three row rules, applied

1. **No code names.** The added text names the reader by what it reads ("the
   one reader of a part's row rulings"), the counter as "the rows counter",
   the tag form as "the brief's row tag form". The rest of LLR-310 and TC-327
   was read for inherited names: none (the `VERDICT:` line form, the
   `- [MEANING+BLESS]` tag and the `Adjudicates` cell are verdict grammar and
   registry vocabulary, not code). Test names stay in `evidence`.
2. **Every clause tested.** Each added clause and its test: the part (the
   whole single-kind file: the bracketless and counter tests; a combined
   section, the done-when part not counted: the combined test, B8); distinct
   ids, a row on two lines once (B7); must equal, either way (B3, B4, B5, B6);
   naming the part and both counts (asserted in every refusal test); the tag
   form when none is read (B2, and its absence asserted when rows are read).
   The rephrased "parses against its binding" is what the recorded-reader
   tests already drive (TC-368's
   `test_each_unrecorded_or_unreadable_verdict_is_refused_naming_why`). The
   other clauses of both rows are unchanged and keep their accepted evidence.
3. **A child within its parent.** SR-232 asks the delivered content to
   validate a sitting that preserves each kind's own decision grammar, and
   its criteria refuse an invalid section; a part whose counter disagrees
   with its own row lines does not pass its own grammar, so LLR-310 refines
   SR-232 without exceeding it (its single-kind arm is the accepted row's
   existing scope). TC-327's new assertions are each LLR-310's new clause;
   it adds nothing LLR-310 does not state.

## 7. Existing fixtures that wrote an invalid verdict

Each meant "a valid verdict" and wrote a counter over no row line in the
tag form; each now writes one, and no assertion was weakened:
`test_adjudicate_brief.py` (the first-acceptance grammar test's `rows=2`, the
well-formed-line case's `rows=3`, the live amendment mint's `rows=1`),
`test_done_when_blessing.py` (the combined `SITTING` fixture's
first-acceptance part, the dropped-kind case's amendment part),
`test_coordinator_adjudicate.py` (`rows=SR-1` written eight times, now one
`VALID_VERDICT`; the two assertions on that text), `test_adjudicator_token.py`
(one). One further failure in that first run,
`test_an_unfillable_declared_brief_HOLDS_rather_than_dispatching_a_builder`,
was the loop's own restart on code edited while the run was going
(`agent_loop: RESTART - coordinator Python changed`); it passed on the rerun.

## 8. The checks

Before `fb0313099`:

- `run_menu.py iterate`: `iterate: ok   1152.5s  tests  | 1179 passed in
  1150.04s (0:19:10)`; `check_resync: OK, 2 shipped path(s) changed; entry
  anchored at 439e311995934bf8059de3674f0206cb47ce3ed0`; `check_docs: OK -
  3924 doc(s), 3944 intra-repo link(s), 0 broken.`; `trace.py --strict` and
  `check_trajectory.py --strict` ok (`check_trajectory: clean (1122 work
  item(s), 999 done (89%), 37 cancelled, graph acyclic).`). Its focus: 26
  modules, among them every module holding a TC-327 test.
- The required modules iterate did not run (importers of the two changed
  modules, the spine-linked tests of both, and the whole-tree tests):
  `tests/test_acceptance_level.py`, `test_acceptance_record.py`,
  `test_accounts.py`, `test_amendment_brief_links.py`,
  `test_assumption_observation_briefs.py`, `test_blackout_window.py`,
  `test_bootstrap.py`, `test_brief_egress_conventions.py`,
  `test_complexity_ratchet.py`, `test_consolidate.py`,
  `test_consolidate_close.py`, `test_decision_record.py`,
  `test_dogfood_sync.py`, `test_hats.py`, `test_import_layers.py`,
  `test_intake.py`, `test_module_size_ratchet.py`, `test_plan_briefs.py`,
  `test_policy_one_home.py`, `test_requirement_tree.py`,
  `test_run_devsetup.py`, `test_session_keep.py`, `test_skills_index.py`,
  `test_wi_convert.py`, `test_wi_loader_sync.py`: `1472 passed, 17 skipped
  in 554.71s (0:09:14)` (`-n 6`).
- `ruff format --check` and `ruff check` over the changed files; the
  complexity census: `rows_refusal` 10, `_rows_reason` 2, `_parts` 2,
  `verdict_refusal` 11 (the cap is 15). Module sizes stay under the
  ratchet's 1000-SLOC threshold.

Before `8fc8c9465`: `run_menu.py iterate`: `iterate: ok     40.4s  tests  |
82 passed in 39.81s`, the four lints ok; the TC-327 modules and the
whole-tree tests (`test_done_when_blessing.py`, `test_adjudicate_brief.py`,
`test_coordinator_adjudicate.py`, `test_verdict_row_count.py`,
`test_requirement_tree.py`, `test_dogfood_sync.py`, `test_resync_pack.py`,
`test_import_layers.py`, `test_module_size_ratchet.py`,
`test_complexity_ratchet.py`): `460 passed, 1 skipped in 215.76s (0:03:35)`.

Every pytest run used a `--basetemp` outside `C:/Projects`.
