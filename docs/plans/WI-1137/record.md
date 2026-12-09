# WI-1137: the build record

An audit critique session that does not complete is refused, an empty answer
included, and the shared guard states it: the answer to the thirty-ninth
sitting's return of LLR-631 (WI-1135, the verdict
`docs/reviews/wi-1135-adjudicate-39th-sitting/001-ADJUDICATE-9e2744b.md`).
Built on `maint/wi-1137` from the spec alone (`planmode = "none"`: its Context
settles the code change, the rows and the cases) at `af7bd4c8a`, with the
commit hooks on. No id was minted, no status moved, no snapshot was taken in
the worktree, and there is no decisions record: every choice is the spec's or
the brief's, or stated in a row.

## 1. The commits

| # | Commit | What changed |
|---|---|---|
| 1 | `f969a66fd` | The code change (`audit_session.critique` refuses an empty or whitespace answer), six new tests and the stand-in's exit code and stall in `tests/test_audit.py`, the rows (LLR-631, LLR-633, TC-751, TC-753, text only), TC-751's and TC-753's evidence regenerated from the tags (`trace.py --root . --regen-evidence`), the regenerated views (`trunk_step.py --root . --regen`) and the RESYNC entry. |
| 2 | the commit after it | This record, the spec's Deliverable, the spec moved to `docs/archive/work/complete/` with its specref cleared, and the log fragment. |

## 2. Red first

The six new tests on the code as it was (the stand-in agent now also exits
with the code a control file holds and stays silent for the seconds another
holds), `-n 6`: `1 failed, 5 passed in 51.51s`. The one failure is the empty
answer, at its first run (the arch part, an empty string):

```text
>       assert _run(root, part, bundle=bundle) == 1, cause
E       AssertionError: the session returned no answer
E       assert 0 == 1
---------------------------- Captured stdout call -----------------------------
audit: arch
audit: arch arch filed nothing
FAILED tests/test_audit.py::test_a_session_that_returns_no_answer_is_refused_and_files_nothing
```

The part exited 0 and printed that it filed nothing, the same as a clean
session that found nothing: the gap the sitting named. The nonzero exit, the
timeout and the reported error already passed (the code refused them; their
breakages are section 4), as did the two copy-order tests (existing
behaviour, section 4).

## 3. The fix

One branch in `audit_session.critique`, after the success test and in the
same refusal (`FAILED`, which the audit's judgement half maps to exit 1,
files nothing and keeps the session's text beside its brief):

```python
    if not (outcome.text or "").strip():
        return Critique(outcome.text, "the session returned no answer", FAILED)
```

Every other path is as it was: the spine refusal still comes first, a failed
session's refusal still names its exit and any timeout, and an answer with
text and no dispositions section still reaches intake, which files nothing.
The docstring of `critique` names the new case; the interface contract IF-334
(its body in the module docstring) is unchanged (section 9). The function
stays under the complexity limit (`ruff check --select C901`, max 10: `All
checks passed!`). With it, the six new tests: `6 passed in 49.67s`.

## 4. The breakage runs

Each by `D:/rt1137/breakage.py` (a byte-exact replace of one line, the one
test run, the bytes restored, `git status --porcelain --untracked-files=all`
compared with the status before). Cases (a) to (h) on the code before the
fix, (i) to (k) after it.

<!-- fig: cmd="python -I D:/rt1137/breakage.py . pre|post" rev="af7bd4c8a + the working tree of the first commit, 2026-12-08" -->

```text
== TC-753 (a) a nonzero exit reads as success (project-trajectory/scripts/session_service.py)
   replace: 'return outcome.code == 0 and not outcome.timed_out and not data.get("is_error")' -> 'return not outcome.timed_out and not data.get("is_error")'
   E       AssertionError: the session failed (exit 3)
   E       assert 0 == 1
   1 failed in 58.16s
   git status unchanged: True
== TC-753 (b) the refusal drops the timeout (project-trajectory/scripts/audit_session.py)
   replace: 'outcome.code, ", timed out" if outcome.timed_out else ""' -> 'outcome.code, ""'
   E       AssertionError: audit: hats judgement refused: the session failed (exit -1)
   1 failed in 40.52s
   git status unchanged: True
== TC-753 (c) a timed-out session reads as a clean exit (project-trajectory/scripts/agent_session.py)
   replace: 'return -1, "".join(lines) + "\\ncoordinator: " + killed, killed_kind' -> 'return 0, "".join(lines), False'
   E       AssertionError: the session failed (exit -1, timed out)
   E       assert 0 == 1
   1 failed in 68.59s (0:01:08)
   git status unchanged: True
== TC-753 (d) a reported error reads as success (project-trajectory/scripts/session_service.py)
   replace: 'return outcome.code == 0 and not outcome.timed_out and not data.get("is_error")' -> 'return outcome.code == 0 and not outcome.timed_out'
   E       AssertionError: the session failed (exit 0)
   E       assert 0 == 1
   1 failed in 64.36s (0:01:04)
   git status unchanged: True
== TC-751 (e) the agent copies are read in reverse order (project-trajectory/scripts/audit_session.py)
   replace: 'AGENT_SKILL_DIRS = (".claude/skills", ".agents/skills", ".gemini/skills")' -> 'AGENT_SKILL_DIRS = (".gemini/skills", ".agents/skills", ".claude/skills")'
   E       AssertionError: assert ['.gemini/skills'] == ['.claude/skills']
   1 failed in 1.07s
   git status unchanged: True
== TC-751 (f) the generic agents' and Gemini folders swap places (project-trajectory/scripts/audit_session.py)
   replace: 'AGENT_SKILL_DIRS = (".claude/skills", ".agents/skills", ".gemini/skills")' -> 'AGENT_SKILL_DIRS = (".claude/skills", ".gemini/skills", ".agents/skills")'
   E       AssertionError: assert ['.gemini/skills'] == ['.agents/skills']
   1 failed in 1.08s
   git status unchanged: True
== TC-751 (g) an absent copy stops the search (project-trajectory/scripts/audit_session.py)
   replace: 'continue' -> 'break'
   E       AssertionError: the audit-critique skill cannot be read at .../absent/SKILL.md, .../repo/.claude/skills/audit-critique/SKILL.md, ...
   1 failed in 4.72s
   git status unchanged: True
== TC-751 (h) an undecodable copy is not passed over (project-trajectory/scripts/audit_session.py)
   replace: 'except (OSError, UnicodeDecodeError):' -> 'except OSError:'
   E   UnicodeDecodeError: 'utf-8' codec can't decode byte 0xff in position 0: invalid start byte
   1 failed in 0.62s
   git status unchanged: True
== TC-753 (i) an empty answer is not refused (project-trajectory/scripts/audit_session.py)
   replace: 'if not (outcome.text or "").strip():' -> 'if False:'
   E       AssertionError: the session returned no answer
   E       assert 0 == 1
   1 failed in 29.75s
   git status unchanged: True
== TC-753 (j) whitespace alone reads as an answer (project-trajectory/scripts/audit_session.py)
   replace: 'if not (outcome.text or "").strip():' -> 'if not outcome.text:'
   E       AssertionError: the session returned no answer
   E       assert 0 == 1
   1 failed in 37.50s
   git status unchanged: True
== TC-753 (k) an answer with no dispositions section is refused (project-trajectory/scripts/audit_session.py)
   replace: 'if not (outcome.text or "").strip():' -> 'if "## Dispositions" not in (outcome.text or ""):'
   E       AssertionError: assert 1 == 0
   1 failed in 43.75s
   git status unchanged: True
```

(a) proves the nonzero exit's test, (b) and (c) the timeout's (the refusal
naming the timeout, and the timeout itself: a killed session read as a clean
exit files the stand-in's two blocks), (d) the reported error's; (e) to (h)
the two copy-order tests (the order, the order past the first folder, an
absent copy passed over, an undecodable one passed over); (i) the fix, (j)
the whitespace form, (k) the answer with text and no section still exiting
0. Case (g)'s and (h)'s long lines are cut here at `...`; the full lines are
in `D:/rt1137/breakage-pre.txt`.

## 5. The rows: the before and after text of each changed cell

Generated from the registries at `af7bd4c8a` (before) and the first commit
(after) by a scratch reader (`D:/rt1137/before_after.py`, WI-1132's). An
`evidence` cell, regenerated from the tests' `Implements:` tags, is given as
the tests it gained and lost. The same reader over SR-253, LLR-627 to LLR-630,
LLR-632, LLR-634, TC-747 to TC-750, TC-752 and TC-754 prints no changed cell.

#### LLR-631

- **detail**
  - before: Unless the run asks for the mechanical halves alone, the arch part's judgement half composes one brief and launches one independent critique session on it. The brief carries the audit-critique skill's text whole, read from the skill file at launch, the kit's copy beside the scripts or else an agent's copy in the repository, and asks the session to follow its shared rules and its architecture procedure, then only the session's evidence: the findings bundle's and the architecture map's paths and the bundle's reading, whole when it is at most 20,000 characters long and otherwise its first 20,000 characters followed by a cut marker, the whole file named either way; it restates no rule of the skill's. With no readable copy of the skill the brief is refused, naming every copy tried, the kit's and each agent's, and the half refuses with exit 2 before any session. The brief and the session's answer are written into the bundle, and a clean session's dispositions are filed as the guard every judgement shares states.
  - after: Unless the run asks for the mechanical halves alone, the arch part's judgement half composes one brief and launches one independent critique session on it. The brief carries the audit-critique skill's text whole, read from the skill file at launch, the kit's copy beside the scripts or else the first readable agent copy in the repository, taking the Claude, the generic agents' and the Gemini skill folders in that order, and asks the session to follow its shared rules and its architecture procedure, then only the session's evidence: the findings bundle's and the architecture map's paths and the bundle's reading, whole when it is at most 20,000 characters long and otherwise its first 20,000 characters followed by a cut marker, the whole file named either way; it restates no rule of the skill's. With no readable copy of the skill the brief is refused, naming every copy tried, the kit's and each agent's, and the half refuses with exit 2 before any session. The brief and the session's answer are written into the bundle, and the guard every judgement shares states what follows a session that does not complete and how a clean session's dispositions are filed.
- **rationale**
  - before: Measuring the architecture and judging it are kept apart: the instruments inform the ranking without becoming a gate, and the judgement is a session that did not write the architecture, held to the written rubric, whose whole answer is refused once it has changed what it judges.
  - after: Measuring the architecture and judging it are kept apart: the instruments inform the ranking without becoming a gate, and the judgement is a session that did not write the architecture, held to the written rubric, whose whole answer is refused once it has changed what it judges; and the skill's copies are read in one fixed order, so a repository holding several always yields the same skill text.

#### LLR-633

- **detail**
  - before: A judgement half takes its session's route only from the enabled route pool over the model registry: the entry the run names when the pool holds it, else the router's selection at the strong tier or above. Before any session it refuses with exit 2, naming the enabled-route file and how to enable a route, when that file is absent, empty or comments alone, with no fallback to the loop's single-model settings; and with exit 2 naming the cause when the file cannot be read, carries a malformed line or names a route the registry lacks, when the named entry is not in the pool, or, when the run names none, when no enabled route is at the strong tier or above. Before and after each session it reads the requirement, architecture, open-items and test-case registries, the authored runtime flows and every other file kept beside those registries, each that version control tracks or would track; a session that added, changed or removed one is refused, naming the files, with exit 1, and nothing it answered is filed. A clean session's dispositions section is filed through intake's one mint: one queued work item per draft block, a block carrying an open-item brief also minting a pending open item its work item waits on, with the identifier watermark raised in the mint's one commit; an answer with no such section files nothing, a title already queued is not filed again, and a malformed block files nothing at all, exiting 1.
  - after: A judgement half takes its session's route only from the enabled route pool over the model registry: the entry the run names when the pool holds it, else the router's selection at the strong tier or above. Before any session it refuses with exit 2, naming the enabled-route file and how to enable a route, when that file is absent, empty or comments alone, with no fallback to the loop's single-model settings; and with exit 2 naming the cause when the file cannot be read, carries a malformed line or names a route the registry lacks, when the named entry is not in the pool, or, when the run names none, when no enabled route is at the strong tier or above. Before and after each session it reads the requirement, architecture, open-items and test-case registries, the authored runtime flows and every other file kept beside those registries, each that version control tracks or would track; a session that added, changed or removed one is refused, naming the files, with exit 1, and nothing it answered is filed. A session of either judgement half that does not complete, because it exits nonzero, times out, reports an error or returns no answer, its text empty or whitespace alone, is refused, naming its exit code and any timeout, or that it returned no answer, with exit 1; nothing it answered is filed, and its output is kept in the bundle beside its brief. A clean session's dispositions section is filed through intake's one mint: one queued work item per draft block, a block carrying an open-item brief also minting a pending open item its work item waits on, with the identifier watermark raised in the mint's one commit; an answer with no such section files nothing, a title already queued is not filed again, and a malformed block files nothing at all, exiting 1.
- **rationale**
  - before: No model runs without the operator's consent, so an empty pool refuses instead of degrading to another setting; the critic may not edit what it judges, or an advisory audit would bypass acceptance; and an identifier is allocated only by the one mint, all or nothing, so a malformed answer leaves no work item, open item or raised watermark behind, which is why the row records the integrity perspective.
  - after: No model runs without the operator's consent, so an empty pool refuses instead of degrading to another setting; the critic may not edit what it judges, or an advisory audit would bypass acceptance; a session that did not complete has judged nothing, so its silence may not read as a clean critique that found nothing, nor its answer stand as a judgement; and an identifier is allocated only by the one mint, all or nothing, so a malformed answer leaves no work item, open item or raised watermark behind, which is why the row records the integrity perspective.

#### TC-751

- **method**
  - before: Run the arch part over a committed repository whose enabled route runs a stand-in agent that records its brief and answers with a dispositions section of two candidate work items, one carrying an open-item brief. With no readable copy of the skill, compose the brief and run the arch part over a committed repository with an enabled route, then compose the brief with an agent's copy of the skill in the repository. Compose the brief over a findings bundle whose reading is exactly 20,000 characters long, then over one of 20,001 characters. Count the skill's rules in the brief and in the module composing it.
  - after: Run the arch part over a committed repository whose enabled route runs a stand-in agent that records its brief and answers with a dispositions section of two candidate work items, one carrying an open-item brief. With no readable copy of the skill, compose the brief and run the arch part over a committed repository with an enabled route, then compose the brief with an agent's copy of the skill in the repository. With the kit's copy absent and a distinct copy in each of the Claude, generic agents' and Gemini skill folders, compose the brief; then, with copies in the generic agents' and Gemini folders only, compose it with the Claude folder's copy absent, with one that is not valid text, and with a folder in its place, and once more with the generic agents' copy removed. Compose the brief over a findings bundle whose reading is exactly 20,000 characters long, then over one of 20,001 characters. Count the skill's rules in the brief and in the module composing it.
- **expected**
  - before: One session is launched, exit 0; its brief carries the skill's text verbatim, and with it the rubric, the anchors cited by id, the components ranked by what a refactor would gain and the spine left unchanged, asks for its architecture procedure, names the findings bundle and the architecture map by their paths and carries the bundle's reading; each of the skill's rules appears in the brief only as often as in the skill, and not at all in the composing module; the brief and the answer are in the bundle; and the two work items are queued, the open-item brief minting a pending open item the second work item waits on. With no readable copy of the skill the brief is refused naming the copies tried, and the arch part exits 2 naming the skill, launching no session and writing no brief; an agent's copy is read when the kit's is absent. The 20,000-character reading is carried whole with no cut marker; the 20,001-character one is carried as its first 20,000 characters followed by the cut marker; and the brief names the whole file either way.
  - after: One session is launched, exit 0; its brief carries the skill's text verbatim, and with it the rubric, the anchors cited by id, the components ranked by what a refactor would gain and the spine left unchanged, asks for its architecture procedure, names the findings bundle and the architecture map by their paths and carries the bundle's reading; each of the skill's rules appears in the brief only as often as in the skill, and not at all in the composing module; the brief and the answer are in the bundle; and the two work items are queued, the open-item brief minting a pending open item the second work item waits on. With no readable copy of the skill the brief is refused naming the copies tried, and the arch part exits 2 naming the skill, launching no session and writing no brief; an agent's copy is read when the kit's is absent; with the kit's copy absent and all three agent copies present the brief carries the Claude folder's copy alone; with that copy absent, not valid text or a folder, it carries the generic agents' alone; and with that one also removed, the Gemini folder's. The 20,000-character reading is carried whole with no cut marker; the 20,001-character one is carried as its first 20,000 characters followed by the cut marker; and the brief names the whole file either way.
- **evidence** (regenerated from the tags): gained `tests/test_audit.py::test_past_an_absent_or_unreadable_agent_copy_the_next_is_carried`, `tests/test_audit.py::test_with_no_kit_copy_the_first_agent_copy_in_the_fixed_order_is_carried`; lost none

#### TC-753

- **method**
  - before: Over repositories whose stack profile declares the loop's single-model settings, select a route and run the arch part with no enabled-route file, an empty one and one holding a comment alone. Run the hats part on one need, and select a route, with an enabled-route file that cannot be read; with one holding a malformed line; with one naming an unknown route; with only a medium-tier route enabled and none named; and with a route the registry lacks named; and run the hats part on one need with one of two registry routes enabled and the other named. Select with the medium-tier route enabled and named, and run the hats part with it named. Launch sessions on a stand-in agent that changes the test-case registry, adds a requirement registry file, removes the open-items registry and adds the runtime flows, and run the hats part on one. Run the arch part twice on a stand-in agent answering with two draft blocks, one carrying an open-item brief, its session changing the component registry, then the interface registry. File an answer with two draft blocks, one carrying an open-item brief, twice, reading the commit; file it with a malformed block beside them, and an answer with no dispositions section; and run the hats part on the malformed answer.
  - after: Over repositories whose stack profile declares the loop's single-model settings, select a route and run the arch part with no enabled-route file, an empty one and one holding a comment alone. Run the hats part on one need, and select a route, with an enabled-route file that cannot be read; with one holding a malformed line; with one naming an unknown route; with only a medium-tier route enabled and none named; and with a route the registry lacks named; and run the hats part on one need with one of two registry routes enabled and the other named. Select with the medium-tier route enabled and named, and run the hats part with it named. Launch sessions on a stand-in agent that changes the test-case registry, adds a requirement registry file, removes the open-items registry and adds the runtime flows, and run the hats part on one. Run the arch part twice on a stand-in agent answering with two draft blocks, one carrying an open-item brief, its session changing the component registry, then the interface registry. File an answer with two draft blocks, one carrying an open-item brief, twice, reading the commit; file it with a malformed block beside them, and an answer with no dispositions section; and run the hats part on the malformed answer. Run the arch part on a stand-in agent that answers two draft blocks and exits nonzero, and on one that answers two draft blocks followed by a result reporting an error; run the hats part on one need on one that answers two draft blocks and then stays silent past the idle timeout, shortened for the run; run the arch part, and the hats part on one need, on one that answers an empty string and on one that answers whitespace alone; and run the arch part on one that answers text with no dispositions section.
- **expected**
  - before: Each absent, empty or comment-only pool refuses with exit 2 naming the enabled-route file and the registry a route is enabled from, launching no session; the unreadable file, the malformed line, the unknown route, the medium-only pool with none named, the registry route the file does not enable named and the route the registry lacks named each refuse, the hats run on each exiting 2 before any session, launching none, its error naming the cause: the file as unreadable, the malformed line, the unknown route as no registry row, no enabled route at the strong tier or above, the named route as not on the enabled-route file, and the named route as no registry row; while the named medium route is selected and its hats run launches; each spine change refuses the session naming the file, and the hats run exits 1 filing nothing; each arch run whose session changed the component or the interface registry exits 1 naming that file, queuing no work item, minting no open item and leaving the head where it was; the two blocks mint two queued work items and a pending open item the second waits on, in one commit that raises the watermark, and the second filing mints nothing; the malformed block mints nothing and leaves the head where it was, the answer with no section mints nothing, and the hats run on the malformed answer exits 1 after one session, queuing nothing.
  - after: Each absent, empty or comment-only pool refuses with exit 2 naming the enabled-route file and the registry a route is enabled from, launching no session; the unreadable file, the malformed line, the unknown route, the medium-only pool with none named, the registry route the file does not enable named and the route the registry lacks named each refuse, the hats run on each exiting 2 before any session, launching none, its error naming the cause: the file as unreadable, the malformed line, the unknown route as no registry row, no enabled route at the strong tier or above, the named route as not on the enabled-route file, and the named route as no registry row; while the named medium route is selected and its hats run launches; each spine change refuses the session naming the file, and the hats run exits 1 filing nothing; each arch run whose session changed the component or the interface registry exits 1 naming that file, queuing no work item, minting no open item and leaving the head where it was; the two blocks mint two queued work items and a pending open item the second waits on, in one commit that raises the watermark, and the second filing mints nothing; the malformed block mints nothing and leaves the head where it was, the answer with no section mints nothing, and the hats run on the malformed answer exits 1 after one session, queuing nothing. Each session that exits nonzero, times out, reports an error, answers an empty string or answers whitespace alone is refused, its part exiting 1 with the refusal on standard error naming its exit code, with the timeout for the session that timed out, or, for the empty and the whitespace answers, that the session returned no answer; the brief and the session's output are in the bundle side by side, no work item is queued, no open item is minted and the head stays where it was; and the answer with text and no section is not refused: the arch run exits 0, the answer written into the bundle, filing nothing.
- **evidence** (regenerated from the tags): gained `tests/test_audit.py::test_a_session_that_exits_nonzero_is_refused_and_files_nothing`, `tests/test_audit.py::test_a_session_that_reports_an_error_is_refused_and_files_nothing`, `tests/test_audit.py::test_a_session_that_returns_no_answer_is_refused_and_files_nothing`, `tests/test_audit.py::test_a_session_that_times_out_is_refused_and_files_nothing`; lost none

## 6. The accepted rows not named

None changes. SR-253's text is the sitting's (its verdict: the session-failure
gap "is design detail below this row's launch clause and needs no change to
this row's text"), and the new LLR-633 clause stays within it: SR-253 files
through intake only "a session it does not refuse", and a session that does
not complete is one it refuses. LLR-632 (the hats half) is covered by
LLR-633's new clause, which names "a session of either judgement half"; its
own text reads the skill "as for the architecture part", so it takes LLR-631's
copy order by reference, and its reading is the one function both halves call
(`skill_text`), so no text of its changes. TC-752 keeps its tests: the two new
copy-order tests are tagged TC-751 only, so TC-752's evidence is unchanged.
LLR-627 to LLR-630, LLR-634, TC-747 to TC-750 and TC-754 state nothing about
a session's outcome or the skill's copy order.

## 7. The three row rules over each amended row

1. **No code names.** No cell names a function, module, file or path: the
   copy order is "the Claude, the generic agents' and the Gemini skill
   folders"; the stand-in's timeout is "the idle timeout, shortened for the
   run". `row_text_gate.py --root . --staged`: `ok row-text-no-code`.
2. **One obligation per row, every clause tested.** LLR-633's new sentence is
   one more refusal of the one guard; its clauses (the four outcomes, exit 1,
   the refusal naming the exit code and any timeout or that no answer came,
   nothing filed, the output kept beside the brief) are each asserted by a
   TC-753 test (`_not_completed` asserts exit 1, the cause on standard error,
   the brief and the output in the bundle, nothing queued, no open item and
   the head unchanged; the three failing outcomes answer two draft blocks, so
   "nothing filed" has something to file). LLR-631's copy order is asserted by
   TC-751's two new tests.
3. **No child exceeds or contradicts its parent.** LLR-633 and LLR-631
   against SR-253 (section 6); TC-753 against LLR-633: every new Expected
   clause is a clause of LLR-633's new sentence, and the answer with text and
   no section "is not refused", which LLR-633 already states ("an answer with
   no such section files nothing"); TC-751 against LLR-631: absent, not valid
   text and a folder in the file's place are three ways a copy is not
   readable. No design row's detail says "shall"; no row narrates a change.
   The outcome of a session that does not complete lives in LLR-633 alone:
   LLR-631 cites it ("the guard every judgement shares states what follows a
   session that does not complete"), with no clause of its own. LLR-631 keeps
   "the brief and the session's answer are written into the bundle" (the arch
   half's own writing, already its clause); LLR-633's "its output is kept in
   the bundle beside its brief" is the refusal's (a refused session's output
   is not discarded), for both halves.

## 8. The dry run

In a throwaway clone under `D:/rt1137/dry` (cloned at `af7bd4c8a`, the first
commit's staged diff applied; `git write-tree` in the clone and the worktree's
index both `305259dccb02c26fd7adcc2657983da9869f8e9c`), WI-1130's scratch
script adapted (`D:/rt1137/dryrun.py`) set `status = "Accepted"` on LLR-631
and TC-751, each read `Drafted` first and the registries re-parsed, LLR-633
and TC-753 read `Accepted`.

- Flips alone: `trace.py --root . --strict` exit 1, two `FINDING (acceptance
  record)` lines (LLR-631 and TC-751 read `Accepted`, their record copies
  `Drafted`) and no other finding.
- Then the act's copy and the amendment act's re-acceptance, by the kit's own
  command in the clone, `intake.py --root . snapshot --reaccepts
  LLR-633,TC-753`: `intake: snapshot: 2 registry file(s) copied to
  docs/archive/last_accepted (RE-ACCEPTED: LLR-633, TC-753 — recorded in the
  snapshot's stamp) (LEFT OWED: LLR-071 — rows this act did not name keep
  their recorded text)`. LLR-071's drift is at the base already (the ratify
  view at `af7bd4c8a` lists it), not this row's.
- After it: `trace.py --root . --strict` exit 0, no `FINDING` line, no line
  naming LLR-631, LLR-633, TC-751 or TC-753 (no vague word, open-ended
  clause, actorless passive or extra `shall`): `Traceability: SN=31 SR=144
  LLR=409 TC=489 orphans=0 integrity=0 verified-mechanized=137
  verified-demonstrated=7 verified-vouched=0 drafts=6 budgets=4
  budget-findings=0 components=4 component-findings=0 interfaces=250
  interface-findings=0 ac-advisories=1 paraphrase-advisories=2
  domain-advisories=5`. `check_trajectory.py --root . --strict` in the clone:
  exit 1 on the one error the base carries (section 10), nothing else.

No form finding, so no row text changed after the dry run.
<!-- fig: cmd="python -I D:/rt1137/dryrun.py <clone> flip; python project-trajectory/scripts/intake.py --root <clone> snapshot --reaccepts LLR-633,TC-753; python project-trajectory/scripts/trace.py --root <clone> --strict" rev="af7bd4c8a + the first commit's staged diff (tree 305259dcc)" -->

## 9. The tests run, with their summary lines

All with the worktree's `.venv/Scripts/python.exe` (Python 3.11.9), `-p
no:cacheprovider`, `--basetemp` under `D:/rt1137/pt/`.

- `tests/test_audit.py` (every test tagged TC-751 and TC-753) at the base,
  before any change, `-n 6`: `31 passed in 164.86s (0:02:44)`.
- The six new tests on the code before the fix: `1 failed, 5 passed in
  51.51s` (section 2); after it: `6 passed in 49.67s`.
- `run_menu.py iterate` (9 changed paths against `af7bd4c8a4`), on the first
  commit's tree before it was committed: `check_resync: OK, 1 shipped path(s)
  changed; entry anchored at af7bd4c8a40296681743d8d3537cbc15f98b6c62`;
  `trace.py --strict` `ok`; `check_docs: OK - 3968 doc(s), 3950 intra-repo
  link(s), 0 broken.`; tests `262 passed in 96.70s (0:01:36)`
  (`tests/test_audit.py`, the six modules naming the RESYNC pack,
  `tests/test_trace_rules.py` for the design-row registry, and the canary
  set's 16 nodes); `check_trajectory.py --strict` `FAIL`, `check_trajectory:
  1 error(s) in docs/work.`, the one error `R-E WI-1136: open WI has no
  SpecRef` (section 10), so `iterate: FAILED in 97.4s wall.` on that step
  alone. A clean clone of `af7bd4c8a`: `check_trajectory.py --root .
  --strict` exit 1 with the same one error and no other.
- `trace.py --root . --strict` at the first commit: exit 0, no `FINDING`,
  `Traceability: SN=31 SR=144 LLR=409 TC=489 orphans=0 integrity=0
  verified-mechanized=137 verified-demonstrated=7 verified-vouched=0 drafts=8
  budgets=4 budget-findings=0 components=4 component-findings=0
  interfaces=250 interface-findings=0 ac-advisories=1 paraphrase-advisories=2
  domain-advisories=5`.
- The iterate run left the test-case registry ("named by 46 test files: too
  broad to focus") and `audit_session.py` ("no test names it") unmapped, so
  the deeper run, 53 modules: the 46 naming `test-cases.toml`, with
  `tests/test_audit.py` and `tests/test_ruled_open_item_cover.py` (the two
  importing the audit), `tests/test_trace_rules.py`, the whole-tree
  `test_import_layers.py`, `test_module_size_ratchet.py`,
  `test_complexity_ratchet.py`, `test_dogfood_sync.py` and
  `test_resync_pack.py`, and `test_no_code_row_text.py`, `-n 6`, on the
  staged tree: `2478 passed, 1 skipped, 7 warnings in 3635.09s (1:00:35)`
  (the warnings are `test_evidence_join.py`'s tier advisories on TC-024,
  TC-025, TC-035, TC-036, TC-055, TC-059 and TC-091, none of this row's).
- `row_text_gate.py --root . --staged` on the staged rows: `ok
  row-text-no-code`.
- The first commit's hook: every step `PASS`, `RESULT: PASS` (`ruff format`
  `470 files already formatted`).
- The close-out commit's checks: `run_menu.py iterate` (7 changed paths against `f969a66fdb`): `no test -
  the change is records or lint-held state`; `check_resync: OK, 1 shipped
  path(s) changed; entry anchored at af7bd4c8a...`; `check_docs: OK - 3970
  doc(s), 3952 intra-repo link(s), 0 broken.`; `trace.py --strict` `ok`;
  `check_trajectory.py --strict` `FAIL` on the same one error (`R-E
  WI-1136`), so `iterate: FAILED` on that step alone. `check_figures.py
  --root . --strict` names none of this row's figures (`41 declared
  figure(s) missing provenance of 983 declared.`, all in other files);
  `gen_open_items.py --root . --check` `open-items view up to date.`
<!-- fig: cmd="python -m pytest <the modules listed> -q -n 6 -p no:cacheprovider; python project-trajectory/scripts/run_menu.py iterate" rev="f969a66fd (its staged tree), 2026-12-08" -->

## 10. Found, not fixed, or worth the coordinator's eye

- **`check_trajectory.py --strict` fails at the base, outside this row.**
  `check_trajectory: ERROR - R-E WI-1136: open WI has no SpecRef (name its
  spec-of-record: docs/specs/WI-###.md or a doc#anchor)`: WI-1136's queued
  spec carries `specref = ""`. A clean clone of `af7bd4c8a` gives the same
  one error and nothing else, and so does this branch; this row adds none.
  WI-1136's spec is another lane's and the coordinator's, so it is not
  touched here, and the Done-when item asking for `check_trajectory.py
  --strict` to pass is left unticked on that ground alone.
- **The reported-error refusal names exit 0.** A session that exits 0 but
  reports an error is refused as "the session failed (exit 0)", which names
  the exit and not the error. The brief kept every other path as it is, so
  the text stands; LLR-633 says "naming its exit code", which is true of it.
  A text-only candidate.
- **IF-334's contract names "a failed session".** The interface contract in
  `audit_session.py` lists the refusals as "a launch refused, a failed
  session or each registry file the session changed"; the new refusal is a
  session that did not complete, read here as a failed session, so the
  contract body (and the interface row generated from it) is unchanged. If
  the coordinator wants "or one that returned no answer" named there, it is a
  contract-text change to IF-334.
- **LLR-632 takes LLR-631's copy order by reference** ("read as for the
  architecture part") and LLR-633's new clause by its "either judgement
  half"; its text and TC-752's are unchanged (section 6).
- **LLR-633's perspective record is left as it was, deliberately.** The
  commit hook warns that LLR-633's text moved while its `hat_refs` stayed
  `INTEGRITY-RECOVERABILITY`. The new clause is that perspective's own case
  (a session that did not complete leaves nothing filed, its output kept for
  reading), and the brief scoped the amendment to text; the empty judgement
  read as clean is the failure TEST-ENGINEER listens for, already recorded
  on SR-253. If the coordinator wants TEST-ENGINEER on LLR-633 as well, that
  is a one-cell change for the same sitting.
- **The idle timeout in the timeout test is shortened in-process** (the
  audit session's module constant, set to 5 seconds for the test, the
  stand-in silent for 120): `audit._judge` launches the critique with no
  wall timeout, so the idle timeout is the only one a part run can reach.

## 11. Review round 1

Review round 1 (over `af7bd4c8a..52338b442`): OpenAI Sol (low, whole diff) one NIT and Gemini Hydrogen (high, prose) one MINOR, the same finding: the record's commit table said "five new tests" where the commit adds six; corrected by the coordinator (records only, so no further round).
