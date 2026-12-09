+++
id = "WI-1132"
title = "SR-253 and its rows answer the thirty-seventh sitting: the guard stated as a refusal, the import domain closed"
workstream = "requirements"
sr_refs = ["SR-253"]
needs = ["WI-1131"]
specref = ""
buildtier = "medium"
safety_class = "spine"
priority = 8
planmode = "none"
+++

## Deliverable

Built on the maintenance branch `maint/wi-1132`, cut at `256aa1d58`, from
this spec alone (`planmode = "none"`: its Context settles the import domain
and the no-skill refusal), with the commit hooks on. No id was minted, no
status moved, no snapshot was taken, and there is no decisions record. The
[build record](../../../plans/WI-1132/record.md) holds every changed cell's
before and after text, the choices the build made, the clause-to-test tables
of each case touched, the breakage runs, the check of the twelve accepted
rows, the dry run and the tests run.

- `88b43ea79`: the rows, the new and strengthened tests, each case's evidence
  regenerated and the regenerated views.
- `009109ba5`: the build record and this close-out.
- The commit after it: review round 1's one finding fixed (TC-748's render
  test) and the round recorded.

**Done-when 1: SR-253, LLR-628 and LLR-631.** SR-253's `requirement` keeps
one `shall`, active voice, and states the guard as the refusal it delivers:
"... and offer an on-demand audit, over a closed set of parts, that runs each
part's mechanical instruments into one findings bundle, then one independent
critique session for the architecture part and one per batch of needs for
the perspectives part, each drawn from the enabled route pool; that refuses
to launch a session when the pool holds no eligible route; that refuses a
session that changed any of the requirement, architecture, open-items and
test-case registries, or the authored runtime flows, filing nothing that
session answered; and that files through intake the candidate work items and
open items of a session it does not refuse." Its `acceptance_criteria` state
the same guard in the same words ("a judgement half refuses a session that
changed any of ..., filing nothing that session answered, and files through
intake the candidate work items and open items of a session it does not
refuse"; "the architecture part's judgement half launches one independent
session and the perspectives part's one per batch of needs"). Its
`rationale`: "the audit files its findings through intake but refuses a
session that changed any of ..., filing nothing that session answered", and
the security perspective's second guard is "the refusal of a critic's whole
answer once the critic has changed what it judges". No cell says the session
or the audit writes nothing or cannot edit. Kept: the one protected set, the
pool clause scoped to a judgement half with a session to launch, `SECURITY`
and the fan-out account. LLR-631: "With no readable copy of the skill the
brief is refused, naming every copy tried, the kit's and each agent's, and
the half refuses with exit 2 before any session. The brief and the session's
answer are written into the bundle, and a clean session's dispositions are
filed as the guard every judgement shares states"; its rationale's "unable to
edit what it judges" became "whose whole answer is refused once it has
changed what it judges"; the 20,000-character bound kept. LLR-628 closes the
import domain as settled: "It reads only the imports the architecture map
reads as in-tree, a relative import or an absolute import whose first name
is a scanned module or package: one of those that resolves to no single
module, because it names none, names more than one or climbs past the top of
the scanned tree, is named with its importer as unresolved, and any other
import is neither an edge nor named." The unresolved import's effect on the
section (WI-1130's record section 10) is now stated and driven: the
rendering lists each component's unresolved imports beside its unplaced
endpoints, and the leave-out condition reads "no unplaced endpoint, no
unresolved import and no module in no component", WI-1130's four clauses
kept. The rendering clause is kept whole: every element it lists is driven.
Every amended row was checked under the three row rules (record section 7).

**Done-when 2: TC-748 and TC-753.** TC-748 gains the import domain (an import
of one of the component's modules its one edge; an import naming no module,
one a name two modules share, and a relative climb past the top each named
with the importer as unresolved; standard-library imports by both forms and a
third-party import neither named nor an edge), an unresolved import alone
keeping the section and shown under its vacuous component, and a render over
three components and a headerless module: a summary row per component, then
each component, then the component-level import edges, the cycle and the
module in no component, in that order. The grid, hubs, clusters, unplaced
endpoints and the module in no component were already driven (record
sections 3 and 4 list which test drives each element). TC-753's Method runs the hats part
on one need for every route refusal LLR-633 lists beyond the empty pools (an
unreadable file, a malformed line, an unknown route, only a medium-tier route
with none named, a registry route the file does not enable named, a route the
registry lacks named), and its Expected states for each exit 2, no session
launched and the cause the error names; the absent, empty and comment-only
pools already ran the arch part, and their part run's error now also must
name the file. TC-751's test (text unchanged) now asserts the refusal names
every path tried. Each TC's `verifies` is unchanged and each `evidence` was
regenerated from the tags. Every new or strengthened test passed on the code
first, then failed under a one-line breakage, the file restored and `git
status` unchanged after each (record section 5):

<!-- fig: cmd="python -I D:/rt1132/breakage.py ." rev="88b43ea79, 2026-12-08" -->
- TC-748 (a) the in-tree grammar takes every plain import: `if alias.name.split(".")[0] in internal_names:` -> `if alias.name:`, `1 failed in 0.34s`;
- TC-748 (b) the in-tree grammar takes every from-import: `node.module and node.module.split(".")[0] in internal_names` -> `node.module`, `1 failed in 0.31s`;
- TC-748 (c) a name two modules share resolves to one: `return hits.pop() if len(hits) == 1 else None` -> `return hits.pop()`, `1 failed in 0.32s`;
- TC-748 (d) a relative import climbs one level less: `climb = len(token) - len(tail) - 1` -> `climb = len(token) - len(tail) - 2`, `1 failed in 0.30s`;
- TC-748 (e) a package name resolves to a module under it: `hits = {m for m in modules if m == cand or m.endswith("/" + cand)}` -> `hits = {m for m in modules if m == cand or m.endswith("/" + cand) or ("/" + cand + "/") in m}`, `1 failed in 0.31s`;
- TC-748 (f) the summary table shows the first component's row alone: `for m in report.components` -> `for m in report.components[:1]`, `1 failed in 0.33s`;
- TC-748 (g) the section drops the component-level edges: `for (a, b), kinds in sorted(report.edges.items())` -> `for (a, b), kinds in sorted(report.edges.items())[:0]`, `1 failed in 0.31s`;
- TC-748 (h) the section drops the cycles: `rest += ["cycle: " + " <-> ".join(c) for c in report.cycles]` -> `rest += []`, `1 failed in 0.30s`;
- TC-748 (i) the edges, cycles and stray modules come before the components: `'<details class="arch-suggest"><summary>{}</summary>{}<ul>{}</ul>{}</details>'` -> `'<details class="arch-suggest"><summary>{0}</summary>{1}{3}<ul>{2}</ul></details>'`, `1 failed in 0.30s`;
- TC-748 (j) a vacuous component's unresolved import no longer keeps the section: `shown = [m for m in report.components if not m.vacuous or m.missing]` -> `shown = [m for m in report.components if not m.vacuous]`, `1 failed in 0.30s`;
- TC-751 the no-skill refusal drops the kit's copy: `SKILL, ", ".join(p.as_posix() for p in tried)` -> `SKILL, ", ".join(p.as_posix() for p in tried[1:])`, `1 failed in 2.20s`;
- TC-753 (r) a judgement refusal keeps only the cause's first clause: `raise Refused("{} judgement: {}".format(part, why))` -> `raise Refused("{} judgement: {}".format(part, why.split(":")[0]))`, `1 failed in 2.32s`;
- TC-753 (k) an unreadable pool reads as empty: `return None, str(exc)` -> `entries, problems = [], []`, `1 failed in 2.31s`;
- TC-753 (l) a malformed line is not refused: the first `if problems:` (after the file is read) -> `if False:`, `1 failed in 2.58s`;
- TC-753 (m) a route the registry lacks is not refused: the second `if problems:` (after the routes resolve) -> `if False:`, `1 failed in 2.80s`;
- TC-753 (n) a named entry the pool lacks is taken: `if found not in enabled:` -> `if False:`, `1 failed in 3.89s`;
- TC-753 (q) a named route the registry lacks reads as not enabled: the named entry's `if why:` -> `if False:`, `1 failed in 2.89s`;
- TC-753 (o) the router selects from the medium tier: `chosen, why = agent_route.select(enabled, registry, TIER)` -> `chosen, why = agent_route.select(enabled, registry, "medium")`, `1 failed in 2.88s`;
- TC-753 (p) a refusal exits 1: `return 2` -> `return 1`, `1 failed in 2.25s`.

**Done-when 3: the dry run.** In a throwaway clone of the branch at `88b43ea79` under `D:/rt1132/`,
SR-253, LLR-627 to LLR-634 and TC-747 to TC-754 flipped to `Accepted`:
flips alone, `trace.py --root . --strict` exit 1 with seventeen `FINDING
(acceptance record)` lines and no other finding; with the act's record copy
(`baseline_snapshot.copy_live`, `left owed: none`), exit 0, no `FINDING`
line and no line naming a flipped row, `Traceability: SN=31 SR=143 LLR=403
TC=483 orphans=0 integrity=0 ... interface-findings=0 ac-advisories=1
paraphrase-advisories=2 domain-advisories=5`; `check_trajectory.py --root .
--strict` `clean (1129 work item(s), 1008 done (89%), 37 cancelled, graph
acyclic).` No form finding, so no row text changed after it (record section
8).
<!-- fig: cmd="python -I D:/rt1132/dryrun.py <clone> flip|copy; python project-trajectory/scripts/trace.py --root <clone> --strict" rev=88b43ea79 -->

**Done-when 4: the rows for one sitting, and the checks.** `trace.py --root . --strict` and `check_trajectory.py --root . --strict`
exit 0 (at `88b43ea79`: `Traceability: SN=31 SR=143 LLR=403 TC=483 orphans=0
integrity=0 ...`; `check_trajectory: clean (1129 work item(s), 1008 done
(89%), 37 cancelled, graph acyclic).`; at the close-out, `check_trajectory: clean (1129 work item(s), 1009 done (89%), 37 cancelled, graph acyclic).`).

| Row | Cells written | Act |
|---|---|---|
| SR-253 (`Drafted`, returned) | `requirement`, `rationale`, `acceptance_criteria` | first acceptance |
| LLR-628 (`Drafted`, returned) | `detail` | first acceptance |
| LLR-631 (`Drafted`, returned) | `detail`, `rationale` | first acceptance |
| TC-748 (`Drafted`, accepted by WI-1129, amended) | `method`, `expected`, `evidence` | first acceptance |
| TC-753 (`Drafted`, returned) | `method`, `expected`, `evidence` | first acceptance |

The twelve accepted rows wait on SR-253 (parent-first): LLR-627, LLR-629,
LLR-630, LLR-632, TC-747, TC-750 and TC-752 (accepted by WI-1129), and
LLR-633, LLR-634, TC-749, TC-751 and TC-754 (accepted by WI-1131). Each was
read against the new SR-253, and TC-751 against the new LLR-631 (record
section 6); none exceeds or contradicts its parent, and none was changed, so
none is named for judging again. All of the above go to one sitting, SR-253
first. No `Accepted` row was amended, so no re-acceptance is owed.

**No behaviour changed.** No kit script changed: `.venv/Scripts/python.exe -I
D:/rt1132/ast_same.py . 256aa1d58 HEAD project-trajectory/scripts` printed
`same 0 differs 0`.
<!-- fig: cmd="python -I D:/rt1132/ast_same.py . 256aa1d58 HEAD project-trajectory/scripts" rev=88b43ea79 -->

**The tests run.** The six new or strengthened tests on the code: `6 passed in
12.59s`. `run_menu.py iterate`: the four lints `ok`, `136 passed in 53.68s`,
`iterate: passed in 54.4s wall.`; it left the system requirement and
test-case registries unmapped, so the deeper run took every test module
naming either with the commit set and the whole-tree modules, 74 modules,
`-n 6`: `3109 passed, 2 skipped, 7 warnings in 3406.39s (0:56:46)`. The
first commit's hook `RESULT: PASS`. The close-out: records only, `run_menu.py iterate`: the four lints `ok`, `iterate: passed in 15.3s wall.`
<!-- fig: derived="each figure's command and revision are in the build record's section 9 (docs/plans/WI-1132/record.md)" -->

**Deviations from the spec:** none. Within it: LLR-628's leave-out condition
gains "no unresolved import" (the brief's "state it and drive it"), and the
named entry the pool lacks is driven both ways the selection refuses it
(record section 3).

**Found, not fixed** (record section 10): an import through the source
root's own name is read as out-of-tree; the renderer files unresolved imports
under "Endpoints not placed"; the refusal text still says "writes nothing"
over the old two-registry set (WI-1130's finding, still open); and LLR-633's
accepted rationale says "the critic may not edit what it judges", read as the
rule the refusal enforces and left alone.

**Review round 1** (the coordinator, 2026-12-08; record section 11), over
`256aa1d58..009109ba5`: OpenAI Sol (low) and Gemini Hydrogen (high).
Hydrogen APPROVE. Sol one MINOR, adopted: TC-748's render test checked all
three summary rows but only CMP-001's component body and its place, so
omitting CMP-003's body, or rendering the vacuous components after the edges,
would pass despite TC-748's "then each component". Confirmed first: two
one-line breakages doing exactly that both passed the test as it stood (`1
passed in 0.39s`, `1 passed in 0.31s`). Fixed: the test's ordered marks now
hold each vacuous component's body (`<li>CMP-002: 1 module(s),
vacuous</li>`, `<li>CMP-003: 1 module(s), vacuous</li>`) after CMP-001's,
each mark rendered exactly once before the order is read. No code changed,
and TC-748's text needs no change (its Expected already reads "then each
component"). The fixed test passed on the code (`1 passed in 0.40s`), then
failed under each breakage, the file restored and `git status` unchanged:

<!-- fig: cmd="python -I D:/rt1132/breakage.py . 'review round 1'" rev="009109ba5 + the fixed test, 2026-12-08" -->
- TC-748 (s) the last vacuous component's body omitted: `"".join(_component(m) for m in report.components),` -> `"".join(_component(m) for m in report.components[:-1]),`, `AssertionError: <li>CMP-003: 1 module(s), vacuous</li>`, `1 failed in 0.47s`;
- TC-748 (t) the vacuous components' bodies placed after the edges: the same line -> `"".join(_component(m) for m in report.components if not m.vacuous) + "</ul>" + tail + (rest.clear() or "") + "<ul>" + "".join(_component(m) for m in report.components if m.vacuous),`, the order assertion failing, `1 failed in 0.51s`.

The test's four earlier breakages ((f) to (i)) still fail it. Tests for the
round: `tests/test_arch_checks.py` whole, `-n 6`, `31 passed in 2.91s`;
`run_menu.py iterate`: the four lints `ok` (`check_resync: OK, no shipped path changed`; `check_docs: OK - 3953 doc(s), 3950 intra-repo link(s), 0 broken.`; `trace.py --strict` `Traceability: SN=31 SR=143 LLR=403 TC=483 orphans=0 integrity=0 ...`; `check_trajectory: clean (1129 work item(s), 1009 done (89%), 37 cancelled, graph acyclic).`), tests `47 passed in 45.89s` (`tests/test_arch_checks.py` and the canary set), `iterate: passed in 46.9s wall.`
<!-- fig: derived="record section 11 (docs/plans/WI-1132/record.md) carries each figure's command and revision" -->

**Review round 2**, narrow, over `009109ba5..35da6d573` (the round's
finding and the coordinator's ruling prepended): Sol APPROVE (a test change
alone, so no prose reviewer).

## Context

Filed on trunk on 2026-12-08 by the queue drill's coordinator at the close
of the thirty-seventh sitting (WI-1131, an independent Claude Opus session),
which judged the nine rows WI-1130 answered. It accepted LLR-633, LLR-634,
TC-749, TC-751 and TC-754, which wait on SR-253 with the eight rows WI-1129
accepted (LLR-627, LLR-629, LLR-630, LLR-632, TC-747, TC-748, TC-750,
TC-752). It returned four; this row carries every return line (the specref
is the verdict; its Dispositions drafts list the same points).

- **SR-253:** (1) state the guard as the refusal it delivers, not as a
  session that "writes nothing": a critique session that changed any of the
  requirement, architecture, open-items and test-case registries, or the
  authored runtime flows, is refused and nothing it answered is filed. The
  antecedent must be unambiguous: intake's filing of the audit's findings
  writes the work queue and the open-items registry by design, so no clause
  may say the audit writes nothing there. (2) The architecture part runs
  one independent session, the perspectives part one per batch of needs.
  (3) The rationale's "writes nothing" and "a critic unable to edit what it
  judges" become the refusal (the MAINTAINER hat's finding).
- **LLR-631:** (1) the filing clause defers to the shared guard: a clean
  session's dispositions are filed as the shared guard states, with no
  unconditional filing of its own; (2) its rationale's "unable to edit what
  it judges" becomes the refusal; (3) state that the refusal with no readable
  skill copy names every copy tried (the code does: the refusal lists the
  kit's copy and each agent copy it tried; TC-751 already expects it).
- **LLR-628:** (1) close the import domain, settled from the code at
  filing: the matrix reads only the imports the architecture map reads as
  in-tree, a relative import or an absolute import whose first name is a
  scanned module or package; one of those that resolves to no single module
  (none, more than one, or a relative climb past the top) is named with its
  importer as unresolved; any other import (the standard library's, a third
  party's) is neither an edge nor named. (2) The rendering: a TC-748
  expectation checks each rendered element LLR-628 lists: the summary row
  per component, each component's grid, hubs, clusters and unplaced
  endpoints, the component-level edges, the cycles and the modules in no
  component (check which the existing tests already drive and add what is
  missing); keep the row's rendering clause, trimming only a clause no test
  can drive, and say so.
- **TC-748** (accepted by WI-1129, waiting): gains the out-of-tree import
  case (an import naming no scanned module is not named) and the rendering
  expectations above. Its text changes, so it goes to the next sitting again
  as a first acceptance, named there.
- **TC-753:** for every refusal LLR-633 lists (the absent, empty or
  comment-only file, the unreadable file, the malformed line, the unknown
  route, the named entry the pool lacks, and a pool holding no route at or
  above the strong tier when the run names none), its Method drives a part
  run and its Expected states exit 2, the cause named and no session
  launched; the tests assert all three for each (add what is missing; the
  critique added the medium-only pool and the part runs).

Noted by the sitting and not returned (not this row's unless an answer
reaches them): the module grid's size at the largest components
(UX-ENGINEER); the skill read lexically by TC-754 (TEST-ENGINEER).

## Scope answers

- **S1.** One deliverable: every returned row answered so the next sitting
  can accept SR-253 and all its children, parent first. The twelve accepted
  rows other than TC-748 are not touched unless an answer here changes what
  they say; one that needs a word changed is named for the sitting.
- **S2.** No authority moves: the guard, the route and the filing are as
  they are; the rows describe them.
- **S3.** The rows above and the tests TC-748 and TC-753 name; no code.
- **S4.** `planmode = "none"`: the row adds no code path; its two open values
  are settled here from the code (the import domain, the refusal naming the
  copies), so its diff is row text and tests that drive existing behaviour,
  each specified by its return line (WI-1130's route at critique).
- **S5.** No new component, interface or row.
- **S6.** Needs WI-1131 (the verdict).

## Done-when

- [x] SR-253, LLR-628 and LLR-631 rewritten to their return lines under the
      three row rules (SR-253 keeps one `shall`, active voice; no cell says a
      session cannot write or writes nothing).
- [x] TC-748 and TC-753 state and drive the missing cases, each new test or
      assertion failing on a one-line breakage, quoted.
- [x] A dry run before the close-out (HANDOFF §9): every `Drafted` row of
      SR-253's chain flipped with the act's copy in a throwaway clone,
      `trace.py --strict` clean, quoted.
- [x] The Deliverable lists the rows owed to one sitting (SR-253, LLR-628,
      LLR-631, TC-748 and TC-753 as first acceptances; the twelve accepted rows
      waiting, any whose text changed named); `trace.py --strict` and
      `check_trajectory.py --strict` pass.
