+++
id = "WI-1137"
title = "An audit critique session that does not complete is refused, an empty answer included, and the shared guard states it"
workstream = "requirements"
sr_refs = ["SR-253"]
needs = ["WI-1135"]
specref = ""
buildtier = "medium"
safety_class = "spine"
priority = 7
planmode = "none"
+++

## Deliverable

Built on the maintenance branch `maint/wi-1137`, cut at `af7bd4c8a`, from
this spec alone (`planmode = "none"`), with the commit hooks on. No id was
minted, no status moved, no snapshot was taken, and there is no decisions
record. The [build record](../../../plans/WI-1137/record.md) holds the red
first, the fix, every breakage run, every changed cell's before and after
text, the check of the accepted rows not named, the dry run and the tests
run.

- `f969a66fd`: the code change, the new tests, the rows, TC-751's and TC-753's
  evidence regenerated, the regenerated views and the RESYNC entry.
- The commit after it: the build record and this close-out.

**Done-when 1: the four outcomes.** `audit_session.critique` refuses an
answer that is empty or whitespace alone in the critique's existing refusal,
"the session returned no answer" (`FAILED`), so the part exits 1, files
nothing and still writes the session's text beside its brief; every other
path is unchanged. Red first: on the code before the fix the empty-answer
test failed at its first run, `AssertionError: the session returned no
answer` / `assert 0 == 1`, the part printing `audit: arch arch filed
nothing` (`1 failed, 5 passed in 51.51s`). A test per outcome drives a
stand-in session at a judgement half, each asserting exit 1, the refusal on
standard error, the brief and the output in the bundle, no work item queued,
no open item minted and the head unchanged: a nonzero exit (the arch part,
`the session failed (exit 3)`), a timeout (the hats part, the idle timeout
shortened, `the session failed (exit -1, timed out)`), a reported error (the
arch part, `the session failed (exit 0)`), and no answer, an empty string
and whitespace alone at each half (`the session returned no answer`); the
three failing sessions answer two draft blocks, so nothing filed is
observed. An answer with text and no section still exits 0, written into the
bundle, filing nothing. The first three passed on the code already and each
is proved by a one-line breakage, as are the fix, the whitespace form and
the text-without-section case (record section 4):

<!-- fig: cmd="python -I D:/rt1137/breakage.py . pre|post" rev="af7bd4c8a + the working tree of the first commit, 2026-12-08" -->
- (a) a nonzero exit reads as success: `return outcome.code == 0 and not outcome.timed_out and not data.get("is_error")` -> `return not outcome.timed_out and not data.get("is_error")`, `1 failed in 58.16s`;
- (b) the refusal drops the timeout: `outcome.code, ", timed out" if outcome.timed_out else ""` -> `outcome.code, ""`, `1 failed in 40.52s`;
- (c) a timed-out session reads as a clean exit: `return -1, "".join(lines) + "\ncoordinator: " + killed, killed_kind` -> `return 0, "".join(lines), False`, `1 failed in 68.59s (0:01:08)`;
- (d) a reported error reads as success: the same line -> `return outcome.code == 0 and not outcome.timed_out`, `1 failed in 64.36s (0:01:04)`;
- (i) an empty answer is not refused: `if not (outcome.text or "").strip():` -> `if False:`, `1 failed in 29.75s`;
- (j) whitespace alone reads as an answer: the same line -> `if not outcome.text:`, `1 failed in 37.50s`;
- (k) an answer with no section is refused: the same line -> `if "## Dispositions" not in (outcome.text or ""):`, `1 failed in 43.75s`.

**Done-when 2: the rows.** LLR-633 (accepted, text only) gains the clause
once, for both halves: "A session of either judgement half that does not
complete, because it exits nonzero, times out, reports an error or returns
no answer, its text empty or whitespace alone, is refused, naming its exit
code and any timeout, or that it returned no answer, with exit 1; nothing it
answered is filed, and its output is kept in the bundle beside its brief."
Its rationale gains why. LLR-631 (`Drafted`) cites the guard with no clause
of its own ("the guard every judgement shares states what follows a session
that does not complete and how a clean session's dispositions are filed")
and states the copy order: "the kit's copy beside the scripts or else the
first readable agent copy in the repository, taking the Claude, the generic
agents' and the Gemini skill folders in that order"; its rationale gains why
the order is fixed. TC-753 (accepted, text only) gains the four outcomes,
the empty answer as an empty string and as whitespace alone, and the answer
with text and no section. TC-751 (`Drafted`) gains the copy order with all
three agent copies present and the fallback past a Claude folder copy that
is absent, not valid text or a folder, then past the generic agents' copy
removed, each driven by a new test and proved by a one-line breakage:

- (e) reverse order: `AGENT_SKILL_DIRS = (".claude/skills", ".agents/skills", ".gemini/skills")` -> `(".gemini/skills", ".agents/skills", ".claude/skills")`, `1 failed in 1.07s`;
- (f) the second and third folders swapped -> `(".claude/skills", ".gemini/skills", ".agents/skills")`, `1 failed in 1.08s`;
- (g) an absent copy stops the search: `continue` -> `break`, `1 failed in 4.72s`;
- (h) an undecodable copy is not passed over: `except (OSError, UnicodeDecodeError):` -> `except OSError:`, `1 failed in 0.62s`.

Each TC's `evidence` was regenerated from the tags (TC-753 gained four tests,
TC-751 two). Every amended row was checked under the three row rules (record
section 7; `row_text_gate.py --root . --staged` `ok row-text-no-code`). The
accepted rows not named (SR-253, LLR-627 to LLR-630, LLR-632, LLR-634,
TC-747 to TC-750, TC-752, TC-754) are unchanged, and none is named for the
sitting: LLR-632, the hats half, is covered by LLR-633's new clause ("a
session of either judgement half") and reads the skill "as for the
architecture part" (record section 6).

**Done-when 3: the RESYNC entry.** "An audit critique session that returns
no answer is refused like a failed session [since af7bd4c8a]", kit-owned
file `scripts/audit_session.py`, no forced migration. `check_resync: OK, 1
shipped path(s) changed; entry anchored at
af7bd4c8a40296681743d8d3537cbc15f98b6c62`.

**Done-when 4: the dry run.** In a throwaway clone under `D:/rt1137/dry`
carrying the first commit's tree (`305259dcc`), LLR-631 and TC-751 flipped
to `Accepted`: flips alone, `trace.py --root . --strict` exit 1 with two
`FINDING (acceptance record)` lines and no other finding; then `intake.py
--root . snapshot --reaccepts LLR-633,TC-753` (the act's copy and the
re-acceptance, `RE-ACCEPTED: LLR-633, TC-753`; `LEFT OWED: LLR-071`, owed at
the base already), and `trace.py --root . --strict` exit 0, no `FINDING`
line and no line naming the four rows, `Traceability: SN=31 SR=144 LLR=409
TC=489 orphans=0 integrity=0 ... interface-findings=0 ac-advisories=1
paraphrase-advisories=2 domain-advisories=5`. No form finding, so no row
text changed after it (record section 8).
<!-- fig: cmd="python -I D:/rt1137/dryrun.py <clone> flip; python project-trajectory/scripts/intake.py --root <clone> snapshot --reaccepts LLR-633,TC-753; python project-trajectory/scripts/trace.py --root <clone> --strict" rev="af7bd4c8a + the first commit's staged diff (tree 305259dcc)" -->

**Done-when 5: the rows for one sitting, and the checks.** One combined
sitting owes:

| Row | Status | Cells written | Act |
|---|---|---|---|
| LLR-633 | `Accepted` | `detail`, `rationale` | amendment (re-acceptance) |
| TC-753 | `Accepted` | `method`, `expected`, `evidence` | amendment (re-acceptance) |
| LLR-631 | `Drafted`, returned | `detail`, `rationale` | first acceptance |
| TC-751 | `Drafted`, waiting on LLR-631 | `method`, `expected`, `evidence` | first acceptance |

`trace.py --root . --strict` exits 0 (at `f969a66fd`: `Traceability: SN=31 SR=144 LLR=409 TC=489 orphans=0 integrity=0 ... interface-findings=0`). `check_trajectory.py
--root . --strict` exits 1 on one error that is not this row's and that the
base `af7bd4c8a` carries alike: `R-E WI-1136: open WI has no SpecRef`
(WI-1136's queued spec has `specref = ""`); this branch adds no error, and
WI-1136's spec is not touched here, so this box stays unticked (record
section 10).

**Review.** Review round 1 (over `af7bd4c8a..52338b442`): OpenAI Sol (low, whole diff) one NIT and Gemini Hydrogen (high, prose) one MINOR, the same finding: the record's commit table said "five new tests" where the commit adds six; corrected by the coordinator (records only, so no further round).

## Context

Filed on trunk on 2026-12-08 by the queue drill's coordinator at the close
of the thirty-ninth sitting (WI-1135, an independent Claude Opus session),
which accepted SR-253, LLR-628, TC-748 and TC-753 and returned LLR-631: it
launches one critique session, but neither it nor the guard it cites
(LLR-633) states what happens when that session does not complete, so an
empty judgement reads as a clean one; and with the kit's copy of the skill
absent and several agents' copies present, it does not say which is read.
TC-751 (accepted by WI-1131) waits on LLR-631. The rest of SR-253's chain
is accepted.

**Read from the code at filing** (`audit_session.critique`, `audit._judge`,
`session_service.call_succeeded`, `audit_session.skill_text`):
- A session that exits nonzero, times out, or reports an error result is
  already refused: the critique returns a refusal naming the exit (and
  "timed out"), the audit writes the session's text into the bundle beside
  its brief, files nothing, and the part exits 1. No row states it.
- A session that exits 0 with an empty answer (no text but whitespace) is
  not refused: nothing is filed, the audit prints that the part filed
  nothing, and the part exits 0, the same as a clean session that found
  nothing. That is the gap the sitting named.
- An answer with text and no dispositions section is a clean judgement
  that found nothing (the shipped skill: "With no finding, write no
  section"); it stays so.
- The skill copies are read in a fixed order: the kit's copy beside the
  scripts, then the agent copies under the Claude, the generic agents and
  the Gemini skill folders, in that order; the first readable copy is
  carried.

**The answer, settled at filing:**
1. **Code (red first):** an empty answer is refused as a session that did
   not complete, in the same refusal as a failed session ("the session
   returned no answer"), so the part exits 1 and files nothing; the
   session's (empty) text is still written beside its brief. A test per
   outcome (nonzero exit, timeout, reported error, empty answer) asserting
   exit 1, the refusal on standard error, nothing filed and the critique
   file written; an answer with text and no section still exits 0 and
   files nothing (unchanged).
2. **LLR-633** (accepted; the shared guard every judgement half passes
   through): gains the clause, once, for both halves: a session that does
   not complete (it exits nonzero, times out, reports an error or returns
   no answer) is refused with exit 1 and nothing it answered is filed, its
   output kept in the bundle. An amendment (MEANING) for the next sitting.
3. **LLR-631**: cites the shared guard for a session that does not
   complete (no clause of its own), and states the copy order: the kit's
   copy, else the first readable agent copy in the fixed order of the
   Claude, generic agents and Gemini skill folders (in contract terms; no
   paths in the row).
4. **TC-753** (accepted, LLR-633's case): gains the four outcomes, the
   empty answer driven both as an empty string and as whitespace alone,
   each exiting 1, the refusal naming that the session returned no answer
   on standard error, the output written beside the brief, nothing filed.
   An amendment for the next sitting. **TC-751** (accepted, waiting):
   gains, unconditionally (the critique), the copy order with the kit's
   copy absent and several agent copies present (the first in the fixed
   order is carried) and the fallback when an earlier agent copy is
   absent or unreadable; its text changes, so it is named for the sitting
   again as a first acceptance.
5. LLR-632 (accepted, the hats half) is covered by the shared guard and
   not touched.

## Scope answers

- **S1.** One deliverable: a critique session that does not complete is
  refused in both halves, stated once, so the next sitting can accept
  LLR-631 and TC-751 and re-accept LLR-633 and TC-753.
- **S2.** No authority moves: the guard gains one refusal case.
- **S3.** The four outcomes of a session that does not complete, at the
  audit's judgement halves; the edit surface: the critique's success test
  (or the audit's), LLR-631, LLR-633, TC-753 (and TC-751 if it must), their
  tests, and a RESYNC entry for the shipped script. Bounded to supported
  workflows and kit routes (PROCESS.md §6).
- **S4.** `planmode = "none"`: the code facts and the one code change are
  settled above; one cheap test per outcome specifies it.
- **S5.** No new component, interface or row; the critique's outcome gains
  one refusal (an empty answer).
- **S6.** Needs WI-1135 (the verdict).

## Done-when

- [x] A session that exits nonzero, times out, reports an error or returns
      no answer exits the part 1, files nothing and keeps its output in the
      bundle; the empty answer red first, each case proved by a one-line
      breakage, quoted; an answer with text and no section unchanged.
- [x] LLR-633 states the refusal once; LLR-631 cites it and states the copy
      order; TC-753 drives the four outcomes and TC-751 the copy order and
      its fallback; under the three row rules, accepted rows text only.
- [x] The RESYNC entry for the shipped script's change (an empty answer is
      refused) is written and `check_resync` passes.
- [x] A dry run before the close-out (HANDOFF §9): LLR-631 and TC-751
      flipped with the act's copy, LLR-633 and TC-753 re-accepted, in a
      throwaway clone; `trace.py --strict` clean, quoted.
- [ ] The Deliverable lists the rows owed to one combined sitting (LLR-633
      and TC-753 as amendments; LLR-631 and TC-751 as first acceptances);
      `trace.py --strict` and `check_trajectory.py --strict` pass.
