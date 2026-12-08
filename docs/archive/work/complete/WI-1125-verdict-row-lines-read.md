+++
id = "WI-1125"
title = "A sitting's verdict whose row lines the act cannot read is refused, not recorded as a verdict that authorizes nothing"
workstream = "process"
sr_refs = ["SR-232"]
needs = []
specref = ""
buildtier = "medium"
safety_class = "gate"
priority = 6
planmode = "none"
+++

## Deliverable

Built on the maintenance branch `maint/wi-1125` from trunk `439e31199`, with
no plan (`planmode = "none"`) and the commit hooks on. No id was minted, no
status moved, no snapshot was taken, and there is no decisions record. The
[build record](../../../plans/WI-1125/record.md) holds the counters per kind
as read in the code, why the rule sits at the check and not in the parser,
the red-first lines, every breakage proof, the rows' before and after text
with the three row rules applied, the fixtures corrected, and the checks.

- `fb0313099`: the check, its tests and fixture, the corrected fixtures,
  IF-287's contract body and regenerated data cell, TC-327's evidence, the
  RESYNC entry.
- `8fc8c9465`: LLR-310 and TC-327 amended, text only.
- `dbbd548ef`: the build record.
- The commit after it: this close-out (the Deliverable, the move, the log
  fragment).

**The counters, read first.** The amendment kind's `VERDICT: ... rows=N`
and the first-acceptance kind's `OUTCOME: ... rows=N` each count the rows
judged, one row line each in the tags the act's row reader reads
(`- [MEANING]`, `- [CLARITY]`, `- [MEANING+BLESS]`; `- [ACCEPT]`,
`- [RETURN]`). The Done-when kind's line counts changes (`changes=N`) and
carries no `rows=` counter, and the combined sitting's `SITTING:` line names
kinds; neither is a row counter, so the rule, which names `rows=N`, does
not reach them, and nothing stopped the build.

**Done-when 1: the refusal.** `kitlib/sitting.py` gains `rows_refusal`: in
each part whose machine line carries a `rows=` counter (the whole file of a
single-kind verdict, each `## <kind>` section of a combined one), the number
of distinct row ids the row reader reads must equal the counter, or it
refuses naming the first such part, both counts and, when it read none, the
brief's row tag form. `adjudicate_brief.verdict_refusal` calls it after the
one parser, so the outcome recorder records such a verdict failed. On the
thirty-third sitting's first verdict: ``.../001-ADJUDICATE-ce0e718.md
(first-acceptance): its `OUTCOME:` line counts rows=2, but the act's row
reader reads 0 distinct rows in its row lines; no row line is in the
brief's tag form (`- [ACCEPT] <row-id>`, `- [RETURN] <row-id>`)``; the
second session's verdict passes. A verdict whose counts agree passes as before; a
counter that is no number (`rows=SR-1`) equals no count and is refused. The
recorded-verdict reader is unchanged, so a verdict already recorded is not
re-read: one in this repository (`docs/reviews/wi-911/010-ADJUDICATE-cdcd10e.md`,
counting 10 rows and ruling 11) would otherwise stop reading as recorded.

**Done-when 2: one reader.** The check counts with
`kitlib.verdict.row_rulings`, the reader the act reaches through the
recorded-verdict reader, over parts cut by `_parts`, the one helper both now
share. No second parser and no free-text detection of a malformed line: a
line in another form is simply not read, and the count refuses.

**Done-when 3: the tests, each proved.** `tests/test_verdict_row_count.py`,
the thirty-third sitting's verdict copied byte for byte under
`tests/fixtures/verdict_rows/`. Red first against `439e31199`: `5 failed, 3
passed in 0.32s`, the bracketless verdict failing `AssertionError: a verdict
whose rows the act cannot read was accepted`, a counter one too high, one
too low, a counter that is no number, and the combined verdict with one
mismatched part each `AssertionError: None`; the three that passed are the
states that pass as today. Green: `8 passed in 0.23s`. Each test proved by
a one-line breakage at `8fc8c9465`, `git status` clean before and after:

| Test | Breakage | Result |
|---|---|---|
| the bracketless verdict refused | `return why or ksitting.rows_refusal(text, brief, parsed, verdict_path)` -> `return why` | `1 failed in 0.28s` |
| (its tag form named) | `if not read:` -> `if read:` | `1 failed in 0.28s` |
| a matching verdict of each kind passes | `... or int(counted) != read:` -> `... != read + 1:` | `2 failed in 0.29s` |
| a counter one above refused | `... != read:` -> `... < read:` | `1 failed in 0.28s` |
| a counter one below refused | `... != read:` -> `... > read:` | `1 failed in 0.30s` |
| a counter that is no number refused | `if not _DIGITS.fullmatch(counted) or ...` -> `if _DIGITS.fullmatch(counted) and ...` | `1 failed in 0.31s` |
| a row on two lines counted once | `read = len(row_rulings(...))` -> a count of `- [` lines | `1 failed in 0.31s` |
| a combined verdict with one mismatched part refused naming it | the parts loop -> `list(...)[:1]` | `1 failed in 0.31s` |

Every existing verdict test still passes. Fixtures that meant "a valid
verdict" but wrote a counter over no row line in the tag form were made
valid, no assertion weakened (`test_adjudicate_brief.py` three,
`test_done_when_blessing.py` two, `test_coordinator_adjudicate.py` one shared
verdict and the two assertions on its text, `test_adjudicator_token.py`
one).

**Done-when 4: the rows, the RESYNC entry, the strict checks.** LLR-310
(`detail`: the count rule after the validation rules, and the
recorded-verdict reader "returns only an accepted, bound verdict that parses
against its binding", which is what it checks; `rationale`: why the count is
read with the act's reader) and TC-327 (`method`, `expected`: the cases
above; `evidence`: the seven new nodes) amended, text only. The clause is
LLR-310's: it states the one parser's validation of amendment,
first-acceptance and combined verdicts and the one reader of a part's row
rulings. LLR-167 states the completion gate of all nine briefs, whose
clauses stay true, and is untouched. IF-287's contract body states the new
answer and its data cell is regenerated. One RESYNC entry, anchored
`[since 439e31199]`. `trace.py --strict` (`... interface-findings=0 ...`)
and `check_trajectory.py --strict` (`check_trajectory: clean (1122 work
item(s), 999 done (89%), 37 cancelled, graph acyclic).`) pass.

**Tests run.** Before `fb0313099`: `run_menu.py iterate`, `1179 passed in
1150.04s (0:19:10)` with its four lints ok; the 25 further modules that
import the two changed modules, link to them on the spine or check the
whole tree, `1472 passed, 17 skipped in 554.71s (0:09:14)`. Before
`8fc8c9465`: iterate `82 passed in 39.81s`; TC-327's modules and the
whole-tree tests, `460 passed, 1 skipped in 215.76s (0:03:35)`. Before
`dbbd548ef`: iterate, records alone, the four lints ok.
<!-- fig: derived="the build record (docs/plans/WI-1125/record.md) sections 4, 5 and 8 carry each figure's command and revision" -->

**Acts owed.**

- **To a sitting (an amendment sitting, both rows `Accepted`):** LLR-310,
  its `detail` and `rationale`; TC-327, its `method` and `expected` (its
  `evidence` is a trace cell and owes no act). The acceptance brief lists
  both under SR-232's chain. IF-287 (`Drafted`) changed its `data` cell
  only, generated from its contract body.
- **For a later row (out of scope here, as the spec says):** a row the
  sitting did not adjudicate, and an adjudicated row ruled nowhere. Both
  need the sitting's adjudicated row ids as a new input to the check (the
  binding's identity cell holds them for an amendment sitting; a
  first-acceptance sitting binds none); the count cannot see either when
  the counter agrees with the rows read.
- **The coordinator:** the review and the landing.

## Context

Filed on trunk on 2026-12-07 by the queue drill's coordinator, from the
thirty-third sitting (WI-1123; its Deliverable is the specref). The first
session's verdict accepted both rows it was shown and ended with
`OUTCOME: ACCEPT rows=2`, but wrote its row lines as `- ACCEPT SR-252`, not
the brief's `- [ACCEPT] SR-252`. The verdict check (`verdict_refusal`,
through the sitting parser) passed it: it checks the file, the machine
line and its counters. The act's row reader reads only the bracketed tags,
so the derived act said the verdict "authorizes none". Nothing was wrongly
accepted (the gap fails toward no act), but the sitting was spent and
nothing said why until the act came back empty; a second session was
needed.

**The gap.** The verdict check and the act read a verdict two ways: the
check trusts the machine line's row count, the act reads the row lines. A
verdict whose machine line counts N rows while the row reader reads fewer
is accepted as evidence of a judgement the act cannot see.

The scope critique (2026-12-07,
`docs/reviews/2026-12-07-scope-critiques/WI-1125.md`) asked that every
input state be settled before the build. They are, below, by one closed
rule: the count, read the act's way.

## Trust

PROCESS.md §3, "When a guard is owed". The verdict check decides whether a
sitting's output is evidence; the act is authority over the registries.

- **Bound** (PROCESS.md §6): verdicts an adjudicator session writes for a
  composed brief and the coordinator writes verbatim at the reserved path,
  for the amendment, first-acceptance and combined briefs. The dispute
  brief is out of scope: it has its own parser and no row lines of this
  kind. A hand-edited verdict is outside the bound.
- **The rule (one, closed).** In each kind's part of a verdict (the whole
  file for a single-kind brief, each `## <kind>` part for a combined one),
  the number of distinct row ids the act's own row reader reads must equal
  the `rows=N` counter on that part's machine line. Otherwise the verdict
  is refused, naming the part, both counts and, when the reader read none,
  that no row line is in the brief's tag form.
- **Every input state.**
  - Row lines in the brief's form, one per row, matching the counter:
    passes, as today.
  - Row lines in another form (a missing bracket, a lower-case tag): the
    reader reads fewer rows than the counter, so the verdict is refused.
    No free-text detection of "malformed" lines: the count is the check.
  - A row ruled on two lines: counted once (distinct ids), and its ruling
    resolved as today by the kind's fail-toward rule.
  - A counter that disagrees with the rows read, either way: refused.
  - A row the sitting did not adjudicate, or an adjudicated row ruled
    nowhere: out of scope here (it needs the sitting's adjudicated row ids
    as a new input); named in the Deliverable for a later row.
- **Consumers.** The verdict check (`adjudicate_brief.verdict_refusal`)
  through the sitting parser (`kitlib/sitting.py`), which calls the row
  reader (`kitlib/verdict.py` `row_rulings`): all three in CMP-008, so no
  new seam crosses a component.

## Scope answers

- **S1.** One deliverable: the counter check above.
- **S2.** The check's refusal widens; nothing it refused passes.
- **S3.** The amendment, first-acceptance and combined briefs, by the one
  rule; the dispute brief excluded (its own parser).
- **S4.** `planmode = "none"`: one closed rule over existing readers.
- **S5.** No new component, interface or cross-component seam. LLR-310
  (the combined sitting's composition and validation, which the sitting
  parser implements) and the test case that verifies it are amended, text
  only, owed to a sitting; if the builder finds the clause belongs to
  another row, it says which and why. A RESYNC entry for the shipped
  check's wider refusal.
- **S6.** No dependency.

## Done-when

- [x] A verdict part whose row reader reads a different number of distinct
      rows than its machine line's counter is refused by the verdict
      check, naming the part and both counts (and, when none was read, the
      tag form); every verdict whose counts agree passes as before.
- [x] The check reads rows with the act's reader, not a second parser.
- [x] Tests: the bracketless verdict of the thirty-third sitting's first
      session refused; a matching verdict passed; a counter too high and
      one too low refused; a row on two lines counted once; a combined
      verdict with one mismatched part refused naming that part. Each fails
      on a one-line breakage, quoted.
- [x] LLR-310 and its case amended, owed to a sitting; a RESYNC entry;
      `trace.py --strict` and `check_trajectory.py --strict` pass.
