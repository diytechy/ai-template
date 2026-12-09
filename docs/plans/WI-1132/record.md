# WI-1132: the build record

SR-253 and its rows answer the thirty-seventh sitting (WI-1131, the verdict
`docs/reviews/wi-1131-adjudicate-37th-sitting/001-ADJUDICATE-bc34728.md`).
Built on `maint/wi-1132` from the spec alone (`planmode = "none"`; its Context
settles the import domain and the no-skill refusal) at `256aa1d58`, with the
commit hooks on. Every row amended is `Drafted` and stays `Drafted`; no status
moved, no snapshot was taken, no id was minted, and there is no decisions
record: every choice is the spec's or the brief's, or stated in a row and
argued in section 3. No kit script changed.

## 1. The commits

| # | Commit | What changed |
|---|---|---|
| 1 | `88b43ea79` | The rows (SR-253, LLR-628, LLR-631, TC-748 and TC-753 reworded in place), three new tests in `tests/test_arch_checks.py`, one new test and two strengthened ones in `tests/test_audit.py`, each case's evidence regenerated (`trace.py --root . --regen-evidence`) and the regenerated views (`trunk_step.py --root . --regen`). |
| 2 | `009109ba5` | This record, the spec's Deliverable, the spec moved to `docs/archive/work/complete/` with its specref cleared, and the log fragment. |
| 3 | the commit after it | Review round 1's one finding fixed: TC-748's render test asserts each vacuous component's body and its place (section 11); this record, the Deliverable and the log fragment record the round. |

## 2. The rows: the before and after text of each changed cell

Generated from the registries at `256aa1d58` (before) and the first commit
(after) by a scratch reader (`D:/rt1132/before_after.py`, WI-1130's). A list
cell prints in its registry form; an `evidence` cell, regenerated from the
tests' `Implements:` tags, is given as the tests it gained and lost. The same
reader over LLR-627, LLR-629, LLR-630, LLR-632, LLR-633, LLR-634, TC-747,
TC-749, TC-750, TC-751, TC-752 and TC-754 prints no changed cell.

#### SR-253

- **requirement**
  - before: The delivered harness shall report the value-domain defects of the interface forms and design-row dimensions and each software component's dependency matrix, naming every endpoint the matrix cannot place, as advice that changes no check's verdict, and offer an on-demand audit over a closed set of parts, each part running its mechanical instruments into one findings bundle and its architecture and perspectives parts then each running an independent critique session drawn from the enabled route pool, refusing when the pool holds no eligible route, whose candidate work items and open items are filed through intake and which writes nothing to the requirement, architecture, open-items and test-case registries, and the authored runtime flows.
  - after: The delivered harness shall report the value-domain defects of the interface forms and design-row dimensions and each software component's dependency matrix, naming every endpoint the matrix cannot place, as advice that changes no check's verdict, and offer an on-demand audit, over a closed set of parts, that runs each part's mechanical instruments into one findings bundle, then one independent critique session for the architecture part and one per batch of needs for the perspectives part, each drawn from the enabled route pool; that refuses to launch a session when the pool holds no eligible route; that refuses a session that changed any of the requirement, architecture, open-items and test-case registries, or the authored runtime flows, filing nothing that session answered; and that files through intake the candidate work items and open items of a session it does not refuse.
- **rationale**
  - before: Realizes SN-040 (a repeatable account of why the system was divided into its components, argued from its declared inputs and outputs instead of an unrecorded judgement), SN-041 (a part changed without reworking unrelated parts, which an under-decomposed component prevents) and SN-036 (each need examined from every relevant perspective, put again when the perspectives change after the need was decomposed). The mechanical reports are evidence, not verdicts: a value-domain heuristic over prose and a dependency matrix built from an import graph that misses file and process hand-offs are noisy, so they advise and name what they could not see instead of gating. The judgement is an independent session's so the author of the architecture does not judge it; it is drawn only from the routes the operator enabled so no model runs without consent; and it files through intake and writes nothing to the requirement, architecture, open-items and test-case registries, and the authored runtime flows, so an advisory audit cannot bypass acceptance. It records the security perspective because those two guards hold an authority none of its needs asks for: the operator's consent over which model runs, and a critic unable to edit what it judges. Fan-out re-stamp: the audit and its checks are one delivered capability whose eight design rows are its independently observable decisions, the two advisory checks, the closed part set, the architecture part's instruments and its judgement, the perspectives part, the guard every judgement shares and the procedure the sessions follow, and merging any two would put two obligations in one row.
  - after: Realizes SN-040 (a repeatable account of why the system was divided into its components, argued from its declared inputs and outputs instead of an unrecorded judgement), SN-041 (a part changed without reworking unrelated parts, which an under-decomposed component prevents) and SN-036 (each need examined from every relevant perspective, put again when the perspectives change after the need was decomposed). The mechanical reports are evidence, not verdicts: a value-domain heuristic over prose and a dependency matrix built from an import graph that misses file and process hand-offs are noisy, so they advise and name what they could not see instead of gating. The judgement is an independent session's so the author of the architecture does not judge it; it is drawn only from the routes the operator enabled so no model runs without consent; and the audit files its findings through intake but refuses a session that changed any of the requirement, architecture, open-items and test-case registries, or the authored runtime flows, filing nothing that session answered, so an advisory audit cannot bypass acceptance. It records the security perspective because those two guards hold an authority none of its needs asks for: the operator's consent over which model runs, and the refusal of a critic's whole answer once the critic has changed what it judges. Fan-out re-stamp: the audit and its checks are one delivered capability whose eight design rows are its independently observable decisions, the two advisory checks, the closed part set, the architecture part's instruments and its judgement, the perspectives part, the guard every judgement shares and the procedure the sessions follow, and merging any two would put two obligations in one row.
- **acceptance_criteria**
  - before: A label repeated in one enumeration, a catch-all label with no declared behaviour and two or more booleans standing for one domain are each reported over interface forms and design-row dimensions, and a half with no input says so; each software component's matrix is reported with whether it is a decomposition candidate and the endpoints it could not place; neither report changes any check's exit code. The audit takes no part name, running every part in order, or one name from its closed set, refusing any other; each part's mechanical half writes its instruments' output and exit codes to one findings bundle, reporting a declared instrument that is not installed instead of failing; the ruled-cover part has no judgement half; the architecture and perspectives parts' judgement halves each launch an independent session only from an enabled route, refuse a session that changed any of the requirement, architecture, open-items and test-case registries, and the authored runtime flows, and file the session's candidate work items and open items through intake; and a judgement half with a session to launch refuses, launching none, when the pool holds no eligible route: an absent or empty pool and one holding comments alone refuse, as does one holding no route at or above the strong tier when the run names none.
  - after: A label repeated in one enumeration, a catch-all label with no declared behaviour and two or more booleans standing for one domain are each reported over interface forms and design-row dimensions, and a half with no input says so; each software component's matrix is reported with whether it is a decomposition candidate and the endpoints it could not place; neither report changes any check's exit code. The audit takes no part name, running every part in order, or one name from its closed set, refusing any other; each part's mechanical half writes its instruments' output and exit codes to one findings bundle, reporting a declared instrument that is not installed instead of failing; the ruled-cover part has no judgement half; the architecture part's judgement half launches one independent session and the perspectives part's one per batch of needs, each only from an enabled route; a judgement half refuses a session that changed any of the requirement, architecture, open-items and test-case registries, or the authored runtime flows, filing nothing that session answered, and files through intake the candidate work items and open items of a session it does not refuse; and a judgement half with a session to launch refuses, launching none, when the pool holds no eligible route: an absent or empty pool and one holding comments alone refuse, as does one holding no route at or above the strong tier when the run names none.

#### LLR-628

- **detail**
  - before: Places each inventoried source module in the one live component its file's header declares, and names each module with no such component. For each live software component it builds the module matrix from the imports between its own modules, naming with its importer each import that resolves to no one module, and reports its modules, its edges and its propagation cost, the share of the ordered pairs of distinct modules a directed path joins. A component of fewer than two modules is reported as vacuous, with its unplaced endpoints. A module whose degree, its import edges in and out within the component, is at least the hub threshold, three or a fifth of the component's modules rounded up, whichever is larger, is excluded as a hub, and the connected groups of two or more modules left are its clusters. The component is a candidate for decomposition when two or more clusters are left, or when it holds more modules than the top view's bound of ten and its propagation cost is at least one fifth; candidates are listed first, the higher propagation cost times module count first. Component-level edges come from the imports between components and from each live interface row's endpoints on another component, a file row's consumers and requestors as file edges and any other row's requestors as requestor edges, each pointing at the interface's owner, and the cycles among components are read from them. An endpoint is named against its owner's component when it cannot be placed at a module: one naming the owner's own component, one no file has taken with a role tag, and, for one a file has taken, an interface whose contract no source module states. The matrix is a suggestion: no check reads it to pass or fail. The trajectory dashboard's software-architecture view renders it in an advisory suggestion section under a banner saying so: a summary row per component, then each component's module grid, its excluded hubs, its clusters and its unplaced endpoints, then the component-level edges, the cycles and the modules in no component; every component's unplaced endpoints are rendered, a vacuous one's included, and the section is left out only when there is no value-domain finding or notice, no component of two or more modules, no unplaced endpoint and no module in no component.
  - after: Places each inventoried source module in the one live component its file's header declares, and names each module with no such component. It reads only the imports the architecture map reads as in-tree, a relative import or an absolute import whose first name is a scanned module or package: one of those that resolves to no single module, because it names none, names more than one or climbs past the top of the scanned tree, is named with its importer as unresolved, and any other import is neither an edge nor named. For each live software component it builds the module matrix from the imports between its own modules and reports its modules, its edges and its propagation cost, the share of the ordered pairs of distinct modules a directed path joins. A component of fewer than two modules is reported as vacuous, with its unplaced endpoints. A module whose degree, its import edges in and out within the component, is at least the hub threshold, three or a fifth of the component's modules rounded up, whichever is larger, is excluded as a hub, and the connected groups of two or more modules left are its clusters. The component is a candidate for decomposition when two or more clusters are left, or when it holds more modules than the top view's bound of ten and its propagation cost is at least one fifth; candidates are listed first, the higher propagation cost times module count first. Component-level edges come from the imports between components and from each live interface row's endpoints on another component, a file row's consumers and requestors as file edges and any other row's requestors as requestor edges, each pointing at the interface's owner, and the cycles among components are read from them. An endpoint is named against its owner's component when it cannot be placed at a module: one naming the owner's own component, one no file has taken with a role tag, and, for one a file has taken, an interface whose contract no source module states. The matrix is a suggestion: no check reads it to pass or fail. The trajectory dashboard's software-architecture view renders it in an advisory suggestion section under a banner saying so: a summary row per component, then each component's module grid, its excluded hubs, its clusters, its unplaced endpoints and its unresolved imports, then the component-level edges, the cycles and the modules in no component; every component's unplaced endpoints and unresolved imports are rendered, a vacuous one's included, and the section is left out only when there is no value-domain finding or notice, no component of two or more modules, no unplaced endpoint, no unresolved import and no module in no component.

#### LLR-631

- **detail**
  - before: Unless the run asks for the mechanical halves alone, the arch part's judgement half composes one brief and launches one independent critique session on it. The brief carries the audit-critique skill's text whole, read from the skill file at launch, the kit's copy beside the scripts or else an agent's copy in the repository, and asks the session to follow its shared rules and its architecture procedure, then only the session's evidence: the findings bundle's and the architecture map's paths and the bundle's reading, whole when it is at most 20,000 characters long and otherwise its first 20,000 characters followed by a cut marker, the whole file named either way; it restates no rule of the skill's. With no readable copy of the skill the half refuses with exit 2 before any session. The brief and the session's answer are written into the bundle, and the answer's dispositions are filed through intake.
  - after: Unless the run asks for the mechanical halves alone, the arch part's judgement half composes one brief and launches one independent critique session on it. The brief carries the audit-critique skill's text whole, read from the skill file at launch, the kit's copy beside the scripts or else an agent's copy in the repository, and asks the session to follow its shared rules and its architecture procedure, then only the session's evidence: the findings bundle's and the architecture map's paths and the bundle's reading, whole when it is at most 20,000 characters long and otherwise its first 20,000 characters followed by a cut marker, the whole file named either way; it restates no rule of the skill's. With no readable copy of the skill the brief is refused, naming every copy tried, the kit's and each agent's, and the half refuses with exit 2 before any session. The brief and the session's answer are written into the bundle, and a clean session's dispositions are filed as the guard every judgement shares states.
- **rationale**
  - before: Measuring the architecture and judging it are kept apart: the instruments inform the ranking without becoming a gate, and the judgement is a session that did not write the architecture, held to the written rubric and unable to edit what it judges.
  - after: Measuring the architecture and judging it are kept apart: the instruments inform the ranking without becoming a gate, and the judgement is a session that did not write the architecture, held to the written rubric, whose whole answer is refused once it has changed what it judges.

#### TC-748

- **method**
  - before: Build repositories with declared components, component-headed source modules, internal imports and interface rows: a three-module chain; a one-module and a two-module component; two pairs joined through a module of degree three in a five-module component, and the same with degree two; the hub threshold for components of two to fifty-six modules; an eleven-module and a ten-module chain; an eleven-module component whose paths join exactly one fifth of its ordered pairs, and one joining fewer; three components, two candidates of different propagation cost times size and one clean; two components importing each other and a third importing one of them; a file row and a call row whose endpoints on another component are taken by role tags; and an untaken endpoint, an endpoint naming its owner, a row no module states, a module with no component header and an import two modules' names match. Build a one-module component owning a file row whose endpoint on another one-module component no file has taken, and a repository whose only report is a module with no component header. Read the matrices, their report lines and the strict traceability check's exit code. Render the dashboard's suggestion section over the five-module component with its hub beside a one-module component and an untaken endpoint, and over a repository with nothing to suggest, and generate the dashboard over the five-module repository.
  - after: Build repositories with declared components, component-headed source modules, internal imports and interface rows: a three-module chain; a one-module and a two-module component; two pairs joined through a module of degree three in a five-module component, and the same with degree two; the hub threshold for components of two to fifty-six modules; an eleven-module and a ten-module chain; an eleven-module component whose paths join exactly one fifth of its ordered pairs, and one joining fewer; three components, two candidates of different propagation cost times size and one clean; two components importing each other and a third importing one of them; a file row and a call row whose endpoints on another component are taken by role tags; an untaken endpoint, an endpoint naming its owner, a row no module states, a module with no component header and an import two modules' names match; and one component whose modules import one of its modules, a module a scanned package does not hold, a name two modules share, a name by a relative import climbing past the top of the scanned tree, standard-library modules by both import forms and a third-party module. Build a one-module component owning a file row whose endpoint on another one-module component no file has taken, a repository whose only report is a module with no component header, and one whose only report is a one-module component's import naming no module. Read the matrices, their report lines and the strict traceability check's exit code. Render the dashboard's suggestion section over the five-module component with its hub beside a one-module component and an untaken endpoint; over a two-module component importing a one-module component that imports it back, a third one-module component importing the first, and a module with no component header; over the component with each kind of import; over the two repositories with one report; and over a repository with nothing to suggest; and generate the dashboard over the five-module repository.
- **expected**
  - before: The chain's matrix holds its two edges and a propagation cost of one half; the one-module component is vacuous and the two-module one is not; the degree-three module is excluded as a hub, leaving two clusters and a candidate, and at degree two nothing is excluded and the component is one cluster; the threshold is three up to fifteen modules and a fifth rounded up past that; the eleven-module chain is a candidate and the ten-module one is not; exactly one fifth is a candidate and fewer is not; the two candidates come first, the higher product first, then the clean component; the mutual imports are one cycle and import edges between the two; the taken endpoints are one file and one requestor edge with nothing missing; each unplaceable endpoint, the headerless module and the unresolved import are named; the one-module owner is vacuous and still names its untaken endpoint in its report lines and in the suggestion section, and the headerless module alone keeps the section; and the matrices change no exit code; the suggestion section, under its advisory banner, shows the candidate's grid, its excluded hub, its clusters and its unplaced endpoint and the vacuous component; nothing to suggest renders no section; and the generated dashboard carries the section on its software-architecture view.
  - after: The chain's matrix holds its two edges and a propagation cost of one half; the one-module component is vacuous and the two-module one is not; the degree-three module is excluded as a hub, leaving two clusters and a candidate, and at degree two nothing is excluded and the component is one cluster; the threshold is three up to fifteen modules and a fifth rounded up past that; the eleven-module chain is a candidate and the ten-module one is not; exactly one fifth is a candidate and fewer is not; the two candidates come first, the higher product first, then the clean component; the mutual imports are one cycle and import edges between the two; the taken endpoints are one file and one requestor edge with nothing missing; each unplaceable endpoint, the headerless module and the import two modules' names match are named; in the component with each kind of import, the import of one of its modules is its one edge, the imports naming no module, a name two modules share and a climb past the top are each named with their importer as unresolved, and the standard-library and third-party imports are neither named nor an edge; the one-module owner is vacuous and still names its untaken endpoint in its report lines and in the suggestion section; the headerless module alone keeps the section and is shown among the modules in no component, and the one-module component's unresolved import alone keeps it and is shown under that vacuous component; and the matrices change no exit code. The suggestion section, under its advisory banner, shows the candidate's grid, its excluded hub, its clusters and its unplaced endpoint and the vacuous component; over the three components it shows a summary row per component, then each component, then the three component-level import edges, the cycle and the module in no component, in that order; over the component with each kind of import it shows each unresolved import; nothing to suggest renders no section; and the generated dashboard carries the section on its software-architecture view.
- **evidence** (regenerated from the tags): gained `tests/test_arch_checks.py::test_an_unresolved_import_alone_keeps_the_section`, `tests/test_arch_checks.py::test_only_in_tree_imports_are_read_and_the_unresolved_ones_named`, `tests/test_arch_checks.py::test_the_section_renders_a_row_per_component_then_the_edges_and_cycles`; lost none

#### TC-753

- **method**
  - before: Over repositories whose stack profile declares the loop's single-model settings, select a route and run the arch part with no enabled-route file, an empty one and one holding a comment alone. Select with an enabled-route file naming an unknown route, one with a malformed line, one that cannot be read, with only a medium-tier route enabled, that route named, and a route the pool lacks named; and run the hats part with that medium-tier route, unnamed and named. Launch sessions on a stand-in agent that changes the test-case registry, adds a requirement registry file, removes the open-items registry and adds the runtime flows, and run the hats part on one. Run the arch part twice on a stand-in agent answering with two draft blocks, one carrying an open-item brief, its session changing the component registry, then the interface registry. File an answer with two draft blocks, one carrying an open-item brief, twice, reading the commit; file it with a malformed block beside them, and an answer with no dispositions section; and run the hats part on the malformed answer.
  - after: Over repositories whose stack profile declares the loop's single-model settings, select a route and run the arch part with no enabled-route file, an empty one and one holding a comment alone. Run the hats part on one need, and select a route, with an enabled-route file that cannot be read; with one holding a malformed line; with one naming an unknown route; with only a medium-tier route enabled and none named; and with a route the registry lacks named; and run the hats part on one need with one of two registry routes enabled and the other named. Select with the medium-tier route enabled and named, and run the hats part with it named. Launch sessions on a stand-in agent that changes the test-case registry, adds a requirement registry file, removes the open-items registry and adds the runtime flows, and run the hats part on one. Run the arch part twice on a stand-in agent answering with two draft blocks, one carrying an open-item brief, its session changing the component registry, then the interface registry. File an answer with two draft blocks, one carrying an open-item brief, twice, reading the commit; file it with a malformed block beside them, and an answer with no dispositions section; and run the hats part on the malformed answer.
- **expected**
  - before: Each absent, empty or comment-only pool refuses with exit 2 naming the enabled-route file and the registry a route is enabled from, launching no session; the unknown route, the malformed line, the unreadable file, the medium-only pool and the entry the pool lacks each refuse, the medium-only hats run exiting 2 launching nothing, while the named medium route is selected and its hats run launches; each spine change refuses the session naming the file, and the hats run exits 1 filing nothing; each arch run whose session changed the component or the interface registry exits 1 naming that file, queuing no work item, minting no open item and leaving the head where it was; the two blocks mint two queued work items and a pending open item the second waits on, in one commit that raises the watermark, and the second filing mints nothing; the malformed block mints nothing and leaves the head where it was, the answer with no section mints nothing, and the hats run on the malformed answer exits 1 after one session, queuing nothing.
  - after: Each absent, empty or comment-only pool refuses with exit 2 naming the enabled-route file and the registry a route is enabled from, launching no session; the unreadable file, the malformed line, the unknown route, the medium-only pool with none named, the registry route the file does not enable named and the route the registry lacks named each refuse, the hats run on each exiting 2 before any session, launching none, its error naming the cause: the file as unreadable, the malformed line, the unknown route as no registry row, no enabled route at the strong tier or above, the named route as not on the enabled-route file, and the named route as no registry row; while the named medium route is selected and its hats run launches; each spine change refuses the session naming the file, and the hats run exits 1 filing nothing; each arch run whose session changed the component or the interface registry exits 1 naming that file, queuing no work item, minting no open item and leaving the head where it was; the two blocks mint two queued work items and a pending open item the second waits on, in one commit that raises the watermark, and the second filing mints nothing; the malformed block mints nothing and leaves the head where it was, the answer with no section mints nothing, and the hats run on the malformed answer exits 1 after one session, queuing nothing.
- **evidence** (regenerated from the tags): gained `tests/test_audit.py::test_each_pool_refusal_stops_a_part_run_before_any_session`; lost none

## 3. The choices the build made, and why

- **SR-253: the guard as the refusal, one antecedent per clause.** The
  requirement keeps one `shall` ("The delivered harness shall report ... and
  offer an on-demand audit, over a closed set of parts, that runs ...; that
  refuses to launch a session ...; that refuses a session that changed any of
  the requirement, architecture, open-items and test-case registries, or the
  authored runtime flows, filing nothing that session answered; and that files
  through intake the candidate work items and open items of a session it does
  not refuse"). The commas around "over a closed set of parts" make the audit
  the subject of every `that` clause, each verb active (runs, refuses,
  refuses, files). No cell says the session or the audit writes nothing or
  cannot edit: intake's filing writes the work queue and the open-items
  registry by design, and the guard is stated as what it does, the refusal
  after a session that changed the protected set. "A session it does not
  refuse" is the filing's condition, and it also holds for a session that
  failed (the code refuses its output too). The architecture part runs "one
  independent critique session", the perspectives part "one per batch of
  needs". The pool clause, "refuses to launch a session when the pool holds no
  eligible route", is scoped to a session to launch, which keeps the
  criteria's scoping (WI-1130: LLR-632's hats run with no roster or no live
  need, and TC-749's ruled-cover run with no pool, launch nothing and exit 0).
  The criteria state the same guard with the same words, so the requirement
  and the criteria agree (the first disposition's acceptance). The rationale's
  "writes nothing" becomes "the audit files its findings through intake but
  refuses a session that changed ..., filing nothing that session answered",
  and "a critic unable to edit what it judges" becomes "the refusal of a
  critic's whole answer once the critic has changed what it judges". Kept:
  the one protected set, the pool clause scoped to a judgement half with a
  session to launch, `SECURITY` and the fan-out account (eight design rows).
- **LLR-631: the filing deferred, the refusal named.** "The answer's
  dispositions are filed through intake" becomes "a clean session's
  dispositions are filed as the guard every judgement shares states" ("the
  guard every judgement shares" is SR-253's own name for LLR-633's decision,
  and "clean" is LLR-633's word), so LLR-631 decides no filing condition of
  its own. The no-skill refusal: "the brief is refused, naming every copy
  tried, the kit's and each agent's, and the half refuses with exit 2 before
  any session", read from the code: the skill reader tries the kit's copy,
  then the copy in each agent skills folder (three), and its refusal joins
  every path it tried. The rationale's "unable to edit what it judges"
  becomes "whose whole answer is refused once it has changed what it judges".
  The 20,000-character bound is kept.
- **LLR-628: the import domain closed, as the spec settled it.** Read from
  the code before writing: the architecture map's in-tree grammar keeps a
  relative import, and an absolute import whose first dotted name is a
  scanned module's stem or a directory under the scan root; the matrix reads
  only those tokens; the one resolver returns no module for a name no module
  matches, a name more than one matches (two modules sharing a stem) and a
  relative climb past the top, and the matrix names each such import with its
  importer ("unresolved import: <importer> imports <token>"), against the
  importer's component, or with the modules in no component when the
  importer has none; any other import never becomes a token, so it is neither
  an edge nor named. The row states the three cases as "because it names
  none, names more than one or climbs past the top of the scanned tree".
- **LLR-628: the unresolved import's effect on the leave-out condition,
  stated and driven (WI-1130's record section 10).** The renderer keeps the
  section when a component carries any line (an unplaced endpoint or an
  unresolved import), so an unresolved import alone keeps it. With the domain
  now closed, the unresolved import is a named element of its own, and a
  leave-out list that omits it reads as complete when it is not, so the
  condition becomes "no unplaced endpoint, no unresolved import and no module
  in no component", the four clauses WI-1130 wrote kept. The rendering clause
  gains "its unresolved imports" beside each component's unplaced endpoints
  (the renderer lists both under the component), and "every component's
  unplaced endpoints and unresolved imports are rendered, a vacuous one's
  included". TC-748 drives both: an unresolved import alone keeps the section
  and is shown under its vacuous component, and a two-or-more-module
  component's unresolved imports are each shown. The rendering clause is kept
  whole: every element it lists is driven (section 4), so nothing is
  trimmed.
- **TC-748: what the existing tests drove, and what was added.** Already
  driven before this build: the banner, each component's grid, its excluded
  hub, its clusters and its unplaced endpoints (the five-module render), a
  vacuous component's unplaced endpoint, the module in no component rendered
  (the stray repository), nothing to suggest rendering nothing, and the
  generated dashboard. Missing, now added: the summary row per component, the
  component-level edges, the cycles, the order of the parts, the unresolved
  imports rendered and keeping the section, and the import domain (the
  out-of-tree imports, and the none and climb cases beside the existing
  more-than-one case). TC-748's text now states that the module in no
  component is shown, which a test already asserted.
- **TC-753: every pool refusal by a part run.** The existing tests drove the
  absent, empty and comment-only pools by an arch part run (exit 2, no
  session, the error naming the empty pool), but the unreadable file, the
  malformed line, the unknown route, the named entry the pool lacks and the
  medium-only pool by the route selection alone, its answer checked loosely
  ("cannot be read", the file's name, the route's name, `route is None`); the
  medium-only hats run asserted exit 2 and no session but no cause. One new
  test runs the hats part on one need for each: an unreadable file (a
  directory in its place), a malformed line, an unknown route beside an
  eligible one, only a medium-tier route enabled and none named, one of two
  registry routes enabled and the other named, and a route the registry lacks
  named, each asserting exit 2, no session launched and the cause on the
  error stream. The named entry the pool lacks is driven both ways, because
  the selection gives two causes for it (a registry route the file does not
  enable, "is not named on docs/agents-enabled"; a name the registry lacks,
  "is not a row in docs/agents.toml"); the old "a route the pool lacks named"
  case was the second. The absent-pool test now also asserts the part run's
  error names the file. The unknown route sits beside an eligible one so the
  refusal, not an empty pool, is what stops the run.
- **TC-751's test, one assertion stronger; its text unchanged.** LLR-631 now
  states that the refusal names every copy tried; TC-751 already expected
  "the brief is refused naming the copies tried", but its test asserted one
  agent folder's name. It now asserts each path tried (the kit's copy and the
  copy under each agent skills folder) appears in the refusal. TC-751's text
  and evidence did not change, so it is not named for judging again.
- **No code changed.** S3 says no code; every case drives behaviour the code
  already has, and each new test passed on the code first.

## 4. Clause-to-test tables

### TC-748 (LLR-628)

| Clause | Test (`tests/test_arch_checks.py`) |
|---|---|
| The chain's two edges, propagation cost one half | `test_a_component_matrix_holds_its_internal_imports` |
| The one-module component vacuous, the two-module one not | `test_a_one_module_component_is_vacuous` |
| The degree-three hub excluded, two clusters, a candidate | `test_a_hub_at_the_threshold_is_excluded_and_its_clusters_separate` |
| At degree two nothing excluded, one cluster | `test_a_module_one_degree_below_the_threshold_is_kept` |
| The threshold three to fifteen modules, a fifth rounded up past | `test_the_hub_threshold_is_three_or_a_fifth_rounded_up` |
| Eleven-module chain a candidate, ten not | `test_an_oversized_coupled_core_is_a_candidate_and_ten_modules_are_not` |
| Exactly one fifth a candidate, fewer not | `test_a_coupling_of_one_fifth_is_the_boundary` |
| Candidates first by product, then the clean component | `test_candidates_rank_first_by_coupling_times_size` |
| Mutual imports one cycle and import edges | `test_a_cross_component_cycle_is_reported` |
| Taken endpoints one file and one requestor edge, nothing missing | `test_interface_file_and_requestor_edges_join_the_component_matrix` |
| Each unplaceable endpoint, the headerless module and the import two modules' names match named | `test_every_missing_endpoint_is_named` |
| The import of one of its modules the one edge; naming no module, a name two share and a climb past the top each named with the importer as unresolved; standard-library (both forms) and third-party imports neither named nor an edge (new) | `test_only_in_tree_imports_are_read_and_the_unresolved_ones_named` |
| The one-module owner vacuous, its untaken endpoint in its report lines and in the section | `test_a_vacuous_owner_still_names_its_unplaced_endpoints` |
| The headerless module alone keeps the section and is shown among the modules in no component (shown: now stated) | the same (its stray repository) |
| The unresolved import alone keeps the section, shown under its vacuous component (new) | `test_an_unresolved_import_alone_keeps_the_section` |
| The matrices change no exit code | `test_the_matrices_never_change_the_strict_checks` |
| Under the banner: the candidate's grid, its excluded hub, its clusters, its unplaced endpoint and the vacuous component | `test_the_suggestion_section_shows_both_checks_as_advice` |
| A summary row per component, then each component (each vacuous component's body and its place: review round 1, section 11), then the component-level import edges, the cycle and the module in no component, in that order, each once (new) | `test_the_section_renders_a_row_per_component_then_the_edges_and_cycles` |
| Each unresolved import shown over the component with each kind of import (new) | `test_only_in_tree_imports_are_read_and_the_unresolved_ones_named` |
| Nothing to suggest renders no section | `test_nothing_to_suggest_renders_nothing` |
| The generated dashboard carries the section | `test_the_dashboard_carries_the_section_on_its_architecture_tab` |

LLR-628's rendered elements, each against its test: the banner, the grid,
the excluded hubs, the clusters and the unplaced endpoints (a vacuous
component's included) were driven before; the summary row per component, the
component-level edges, the cycles, the order and the unresolved imports are
new; the modules in no component were driven (the stray repository) and are
now also placed in order. The leave-out condition: nothing to suggest
renders nothing; a lone headerless module, a lone vacuous component's
unplaced endpoint and (new) a lone unresolved import each keep the section.

### TC-753 (LLR-633)

| Clause | Test (`tests/test_audit.py`) |
|---|---|
| Absent, empty, comment-only pool: an arch part run exits 2, no session, the error naming the empty pool and the file (file on the error: new), the selection naming the file and the registry | `test_an_absent_or_empty_pool_refuses_with_no_session` |
| The unreadable file, the malformed line, the unknown route, the medium-only pool with none named, the registry route the file does not enable named and the route the registry lacks named: a hats part run on each exits 2, launching none, its error naming the cause (new) | `test_each_pool_refusal_stops_a_part_run_before_any_session` |
| The same refusals at the selection (all but the registry route the file does not enable) | `test_an_unknown_or_ineligible_route_refuses`, `test_a_malformed_or_unreadable_enable_list_refuses` |
| The named medium route selected; its hats run launches | `test_an_unknown_or_ineligible_route_refuses`, `test_a_batch_of_one_and_a_named_route` |
| Each spine change refuses naming the file; the hats run exits 1 filing nothing | `test_a_session_that_changes_the_spine_is_refused_and_files_nothing` |
| The component and the interface registry changed by the arch part's session: exit 1 naming the file, no work item, no open item, the head unmoved | `test_a_session_that_changes_an_architecture_registry_is_refused` |
| Two blocks mint two work items and a pending open item; the second filing mints nothing | `test_valid_findings_mint_work_items_and_an_open_item` |
| One commit raising the watermark | `test_the_mint_raises_the_watermark_in_its_own_commit` |
| The malformed block mints nothing, head unmoved; no section mints nothing; the hats run on it exits 1 after one session | `test_a_malformed_block_files_nothing` |

Every refusal LLR-633 lists, against the three assertions the sitting asked
for:

| Refusal | Part run | Exit 2 | Cause asserted on the error stream | No session |
|---|---|---|---|---|
| No enabled-route file | arch | yes | "enabled route pool is empty", "docs/agents-enabled names no route" | yes |
| An empty file | arch | yes | the same | yes |
| A file of comments alone | arch | yes | the same | yes |
| The file cannot be read | hats | yes | "agents-enabled exists but cannot be read" | yes |
| A malformed line | hats | yes | "docs/agents-enabled: 'TEST-STRONG BUILD=many'" | yes |
| A route the registry lacks | hats | yes | "'NO-SUCH-ROUTE' is not a row in docs/agents.toml" | yes |
| No route at or above the strong tier, none named | hats | yes | "no enabled model available at tier strong or stronger" | yes |
| The named entry not in the pool (a registry route) | hats | yes | "TEST-OTHER is not named on docs/agents-enabled" | yes |
| The named entry not in the pool (no registry row) | hats | yes | "'OTHER-ROUTE' is not a row in docs/agents.toml" | yes |

### TC-751's one strengthened clause (LLR-631)

| Clause | Test (`tests/test_audit.py`) |
|---|---|
| With no readable copy of the skill the brief is refused naming the copies tried (every path tried: new assertion), and the arch part exits 2 naming the skill, launching no session and writing no brief | `test_a_brief_reads_an_agent_copy_and_refuses_with_no_skill` |

LLR-631's other clauses keep the tests WI-1130's record section 4 maps them
to; its new filing clause ("a clean session's dispositions are filed as the
guard every judgement shares states") is the arch run's two queued work items
and its pending open item in
`test_the_arch_judgement_launches_one_session_and_files_its_findings`.

## 5. The breakage runs

Each by `D:/rt1132/breakage.py` (byte-exact replace of one line, run the one
test, restore the bytes, compare `git status --porcelain
--untracked-files=all` with the status before), on the first commit's staged
tree. Every new or strengthened test passed on the code first
(`6 passed in 12.59s`).

<!-- fig: cmd="python -I D:/rt1132/breakage.py ." rev="88b43ea79, 2026-12-08" -->

```text
== TC-748 (a) the in-tree grammar takes every plain import (project-trajectory/scripts/gen_arch_map.py)
   replace: 'if alias.name.split(".")[0] in internal_names:' -> 'if alias.name:'
   E       AssertionError: assert ('unresolved ...imports ..a1') == ('unresolved ...imports ..a1')
   E         
   1 failed in 0.34s
   git status unchanged: True
== TC-748 (b) the in-tree grammar takes every from-import (project-trajectory/scripts/gen_arch_map.py)
   replace: 'node.module and node.module.split(".")[0] in internal_names' -> 'node.module'
   E       AssertionError: assert ('unresolved ... collections') == ('unresolved ...imports ..a1')
   E         
   1 failed in 0.31s
   git status unchanged: True
== TC-748 (c) a name two modules share resolves to one (project-trajectory/scripts/gen_arch_map.py)
   replace: 'return hits.pop() if len(hits) == 1 else None' -> 'return hits.pop()'
   E       AssertionError: assert (('src/a1', '...rc/two/twin')) == (('src/a1', 'src/a2'),)
   E         
   1 failed in 0.32s
   git status unchanged: True
== TC-748 (d) a relative import climbs one level less (project-trajectory/scripts/gen_arch_map.py)
   replace: 'climb = len(token) - len(tail) - 1' -> 'climb = len(token) - len(tail) - 2'
   E       AssertionError: assert (('src/a1', '...3', 'src/a1')) == (('src/a1', 'src/a2'),)
   E         
   1 failed in 0.30s
   git status unchanged: True
== TC-748 (e) a package name resolves to a module under it (project-trajectory/scripts/gen_arch_map.py)
   replace: 'hits = {m for m in modules if m == cand or m.endswith("/" + cand)}' -> 'hits = {m for m in modules if m == cand or m.endswith("/" + cand) or ("/" + cand + "/") in m}'
   E       AssertionError: assert (('src/a1', '...'src/pkg/b1')) == (('src/a1', 'src/a2'),)
   E         
   1 failed in 0.31s
   git status unchanged: True
== TC-748 (f) the summary table shows the first component's row alone (project-trajectory/scripts/rendering/traj_arch_suggest.py)
   replace: 'for m in report.components' -> 'for m in report.components[:1]'
   E       assert (('<table><tr><th>Component</th><th>Modules</th><th>Import edges</th><th>Propagation cost</th><th>Clusters</th><th>Candidate</th><th>Endpoints not placed</th></tr>' + '<tr><td>CMP-001</td><td>2</td><td>1</td><td>0.50</td><td>1</td><td></td><td>0</td></tr><tr><td>CMP-002</td><td>1</td>
   1 failed in 0.33s
   git status unchanged: True
== TC-748 (g) the section drops the component-level edges (project-trajectory/scripts/rendering/traj_arch_suggest.py)
   replace: 'for (a, b), kinds in sorted(report.edges.items())' -> 'for (a, b), kinds in sorted(report.edges.items())[:0]'
   E           AssertionError: edge CMP-001 -&gt; CMP-002: import 1
   E           assert 'edge CMP-001 -&gt; CMP-002: import 1' in '\n<h2>Architecture suggestions (advisory)</h2>\n<p class="cap">Advisory suggestions only: checks A and C are evidence..., vacuous</li></ul><ul><li>cycle: CMP-001 &lt;-&gt; CMP-002</li><li>unclassified module: src/loose</li></ul></details>
   1 failed in 0.31s
   git status unchanged: True
== TC-748 (h) the section drops the cycles (project-trajectory/scripts/rendering/traj_arch_suggest.py)
   replace: 'rest += ["cycle: " + " <-> ".join(c) for c in report.cycles]' -> 'rest += []'
   E           AssertionError: cycle: CMP-001 &lt;-&gt; CMP-002
   E           assert 'cycle: CMP-001 &lt;-&gt; CMP-002' in '\n<h2>Architecture suggestions (advisory)</h2>\n<p class="cap">Advisory suggestions only: checks A and C are evidence...-001: import 1</li><li>edge CMP-003 -&gt; CMP-001: import 1</li><li>unclassified module: src/loose</li></ul></details>'
   1 failed in 0.30s
   git status unchanged: True
== TC-748 (i) the edges, cycles and stray modules come before the components (project-trajectory/scripts/rendering/traj_arch_suggest.py)
   replace: '\'<details class="arch-suggest"><summary>{}</summary>{}<ul>{}</ul>{}</details>\'' -> '\'<details class="arch-suggest"><summary>{0}</summary>{1}{3}<ul>{2}</ul></details>\''
   E       assert [1087, 1779, ...06, 1651, ...] == [1087, 1516, ...51, 1692, ...]
   E         
   1 failed in 0.30s
   git status unchanged: True
== TC-748 (j) a vacuous component's unresolved import no longer keeps the section (project-trajectory/scripts/rendering/traj_arch_suggest.py)
   replace: 'shown = [m for m in report.components if not m.vacuous or m.missing]' -> 'shown = [m for m in report.components if not m.vacuous]'
   E       AssertionError: assert 'CMP-001: 1 module(s), vacuous' in ''
   1 failed in 0.30s
   git status unchanged: True
== TC-751 the no-skill refusal drops the kit's copy (project-trajectory/scripts/audit_session.py)
   replace: 'SKILL, ", ".join(p.as_posix() for p in tried)' -> 'SKILL, ", ".join(p.as_posix() for p in tried[1:])'
   E           AssertionError: WindowsPath('D:/rt1132/pt/brk/test_a_brief_reads_an_agent_co0/absent/SKILL.md')
   E           assert 'D:/rt1132/pt/brk/test_a_brief_reads_an_agent_co0/absent/SKILL.md' in "the audit-critique skill cannot be read at D:/rt1132/pt/brk/test_a_brief_reads_an_agent_co0/repo/.claude/skills/audit...n_agent_co0/repo/.gemini/skills/audit-critique/SKILL.md; a re-sync of the kit's skills (bo
   1 failed in 2.20s
   git status unchanged: True
== TC-753 (r) a judgement refusal keeps only the cause's first clause (project-trajectory/scripts/audit.py)
   replace: 'raise Refused("{} judgement: {}".format(part, why))' -> 'raise Refused("{} judgement: {}".format(part, why.split(":")[0]))'
   E           AssertionError: audit: refused: arch judgement: the enabled route pool is empty
   E             
   1 failed in 2.32s
   git status unchanged: True
== TC-753 (k) an unreadable pool reads as empty (project-trajectory/scripts/audit_session.py)
   replace: 'return None, str(exc)' -> 'entries, problems = [], []'
   E           AssertionError: audit: refused: hats judgement: the enabled route pool is empty: docs/agents-enabled names no route; add a route id from docs/agents.toml to docs/agents-enabled, one entry per line, to enable it; the audit does not fall back to the loop's single-model settings
   E             
   1 failed in 2.31s
   git status unchanged: True
== TC-753 (l) a malformed line is not refused (project-trajectory/scripts/audit_session.py)
   replace: 'if problems:' -> 'if False:'
   E           AssertionError: docs/agents-enabled: 'TEST-STRONG BUILD=many'
   E           assert (0, ['You are...ges nobody.']) == (2, [])
   1 failed in 2.58s
   git status unchanged: True
== TC-753 (m) a route the registry lacks is not refused (project-trajectory/scripts/audit_session.py)
   replace: 'if problems:' -> 'if False:'
   E           AssertionError: 'NO-SUCH-ROUTE' is not a row in docs/agents.toml
   E           assert (0, ['You are...ges nobody.']) == (2, [])
   1 failed in 2.80s
   git status unchanged: True
== TC-753 (n) a named entry the pool lacks is taken (project-trajectory/scripts/audit_session.py)
   replace: 'if found not in enabled:' -> 'if False:'
   E           AssertionError: TEST-OTHER is not named on docs/agents-enabled
   E           assert (0, ['You are...ges nobody.']) == (2, [])
   1 failed in 3.89s
   git status unchanged: True
== TC-753 (q) a named route the registry lacks reads as not enabled (project-trajectory/scripts/audit_session.py)
   replace: 'if why:' -> 'if False:'
   E           AssertionError: audit: refused: hats judgement: OTHER-ROUTE is not named on docs/agents-enabled; add a route id from docs/agents.toml to docs/agents-enabled, one entry per line, to enable it; the audit does not fall back to the loop's single-model settings
   E             
   1 failed in 2.89s
   git status unchanged: True
== TC-753 (o) the router selects from the medium tier (project-trajectory/scripts/audit_session.py)
   replace: 'chosen, why = agent_route.select(enabled, registry, TIER)' -> 'chosen, why = agent_route.select(enabled, registry, "medium")'
   E           AssertionError: no enabled model available at tier strong or stronger
   E           assert (0, ['You are...ges nobody.']) == (2, [])
   1 failed in 2.88s
   git status unchanged: True
== TC-753 (p) a refusal exits 1 (project-trajectory/scripts/audit.py)
   replace: 'return 2' -> 'return 1'
   E           AssertionError: agents-enabled exists but cannot be read
   E           assert (1, []) == (2, [])
   1 failed in 2.25s
   git status unchanged: True
```

The out-of-tree half of the domain test ("neither named nor an edge") is
failed by breakages (a) and (b), which let a standard-library import into the
in-tree grammar, so it is named. No one-line breakage makes an out-of-tree
import an edge without naming it: such an import never becomes a token, and
the resolver matches only module paths, so the edge assertion holds the
component's edges to exactly the in-tree one and is the guard against a later
change that would add one.

## 6. The accepted rows against the new SR-253 and LLR-631 (rule 3)

None of LLR-627, LLR-629, LLR-630, LLR-632, LLR-633, LLR-634, TC-747, TC-749,
TC-750, TC-751, TC-752 or TC-754 was changed (section 2's reader prints no
changed cell). Each was read against the new SR-253, and TC-751 against the
new LLR-631:

- **LLR-627** (the value-domain check) and **TC-747**: SR-253's first clause
  and the criteria's first sentence are unchanged; neither row exceeds or
  contradicts it.
- **LLR-629** (the closed part set; ruled-cover's one step) and **TC-749**:
  agree with "an on-demand audit, over a closed set of parts" and the
  criteria's "the ruled-cover part has no judgement half"; the ruled-cover run
  with no pool launches nothing, which "refuses to launch a session when the
  pool holds no eligible route" does not reach (it has no session to launch).
- **LLR-630** (the arch mechanical half, no tracked file changed) and
  **TC-750**: untouched by the new clauses.
- **LLR-632** (the hats part) and **TC-752**: "each batch is one brief to one
  independent critique session" is SR-253's new "one per batch of needs for
  the perspectives part"; with no roster or no live need it launches nothing
  and exits 0, outside the pool clause (no session to launch); it states no
  filing, so it neither restates nor contradicts the shared guard.
- **LLR-633** (the shared guard) and **TC-753**: "a session that added,
  changed or removed one is refused, naming the files, with exit 1, and
  nothing it answered is filed" and "a clean session's dispositions section
  is filed through intake's one mint" are the guard SR-253 now states in the
  same terms. Its rationale's "the critic may not edit what it judges, or an
  advisory audit would bypass acceptance" states the rule the refusal
  enforces (a permission withheld, backed by the refusal the detail states),
  not an inability, so it does not carry the prevention claim the sitting
  returned; the sitting accepted it with that clause (section 10 notes it).
  LLR-631 now defers to it, so the two siblings no longer state the filing
  twice.
- **LLR-634** (the skill) and **TC-754**: "nothing written to the requirement,
  architecture, open-items and test-case registries, and the authored runtime
  flows ... a change refusing the whole answer" is the skill's rule to the
  critic and the refusal behind it, consistent with SR-253's refusal.
- **TC-751** against the new LLR-631: "the brief is refused naming the copies
  tried" is LLR-631's new "the brief is refused, naming every copy tried";
  "the two work items are queued, the open-item brief minting a pending open
  item" is a clean session's dispositions filed as the shared guard states,
  which LLR-631 now says by reference; every other expectation maps to a
  clause LLR-631 kept. TC-751's Expected asserts nothing LLR-631 does not
  state (the first disposition's acceptance).

No accepted row needs a word changed, so none is named for judging again.

## 7. The three row rules over every row amended

- **Rule 1 (no code names).** No amended cell names a code file, module,
  function, symbol, CLI flag or test name; the staged rows passed the commit
  hook's no-code check (`row_text_gate.py --root . --staged`: `ok
  row-text-no-code  no requirement or architecture row adds a code token or a
  file name its tier may not name`). The architecture map, intake, the
  audit-critique skill, the enabled-route file, the model registry and the
  part names are used as vocabulary, as the sitting read them in the accepted
  rows.
- **Rule 2 (every clause tested).** SR-253's new clauses: one session for the
  architecture part, TC-751; one per batch of needs, TC-752; each from the
  enabled pool and the refusal to launch with no eligible route, TC-753 (its
  absent, empty and comment-only pools and every part run of section 4); the
  refusal of a session that changed the protected set, filing nothing, TC-753's
  spine and architecture-registry cases; the filing of a session not refused,
  TC-751 and TC-753. LLR-628's new clauses: TC-748 section 4 (the domain's
  three unresolved cases and the out-of-tree case each with a fixture; the
  unresolved imports rendered and keeping the section). LLR-631's new clauses:
  TC-751 (every copy named; the clean session's filing). TC-748's and
  TC-753's new expectations each have their test (section 4).
- **Rule 3 (child against parent; no two siblings stating one decision).**
  LLR-628 against SR-253: an unresolved import is an import the matrix
  cannot place, within "naming every endpoint the matrix cannot place"; the
  rendering is the advice SR-253 asks for. LLR-631 against SR-253: one
  independent session for the architecture part, its filing deferred to the
  guard SR-253 now states. LLR-631 no longer states LLR-633's filing. TC-748
  against LLR-628 and TC-753 against LLR-633: each expectation is a clause of
  its row (section 4); neither TC's `verifies` changed.

## 7a. No behaviour change

`.venv/Scripts/python.exe -I D:/rt1132/ast_same.py . 256aa1d58 HEAD
project-trajectory/scripts` at the first commit: `same 0 differs 0`: no file
under `project-trajectory/scripts` differs between the base and the first
commit, so no kit behaviour changed (the expected result: no kit script
changed at all).
<!-- fig: cmd="python -I D:/rt1132/ast_same.py . 256aa1d58 HEAD project-trajectory/scripts" rev=88b43ea79 -->

## 8. The dry run (Done-when 3)

In a throwaway clone of the branch at `88b43ea79` under `D:/rt1132/dry`
(`git clone --branch maint/wi-1132`, deleted after the run), WI-1130's
scratch script (`D:/rt1132/dryrun.py`) set `status = "Accepted"` on SR-253,
LLR-627 to LLR-634 and TC-747 to TC-754, each read `Drafted` first and the
registries re-parsed; then the act's record copy was written by the kit's
own copy step, `baseline_snapshot.copy_live` (the step `intake.py snapshot`
calls), on the clone. The same run before the first commit, on a clone of
the base carrying the new registries and tests, read the same.

- Flips alone: `trace.py --root . --strict` exit 1, seventeen `FINDING
  (acceptance record)` lines (each flipped row absent from the
  `docs/archive/last_accepted` copy) and no other finding.
- With the record copy (`record copy written:
  docs/archive/last_accepted/docs/requirements/low-level-requirements.toml,
  .../system-requirements.toml, .../docs/test/test-cases.toml`; `left owed:
  none`): exit 0, no `FINDING` line, no line naming a flipped row (no vague
  word, open-ended clause, actorless passive or extra `shall`),
  `Traceability: SN=31 SR=143 LLR=403 TC=483 orphans=0 integrity=0
  verified-mechanized=136 verified-demonstrated=7 verified-vouched=0 budgets=4
  budget-findings=0 components=4 component-findings=0 interfaces=249
  interface-findings=0 ac-advisories=1 paraphrase-advisories=2
  domain-advisories=5`; `check_trajectory.py --root . --strict` `clean (1129
  work item(s), 1008 done (89%), 37 cancelled, graph acyclic).`

No form finding, so no row text changed after the dry run.
<!-- fig: cmd="python -I D:/rt1132/dryrun.py <clone> flip|copy; python project-trajectory/scripts/trace.py --root <clone> --strict" rev=88b43ea79 -->

## 9. The tests run, with their summary lines

All with the worktree's `.venv/Scripts/python.exe` (Python 3.11.9), `-p
no:cacheprovider`, `--basetemp` under `D:/rt1132/pt/`.

- The two modules holding TC-748's and TC-753's tests, at the base before
  any change, `-n 6`: `58 passed in 53.48s`.
- The six new or strengthened tests on the code, on the staged tree: `6
  passed in 12.59s`.
- `run_menu.py iterate` (9 changed paths against `256aa1d58b`): the four
  lints `ok` (`check_resync: OK, no shipped path changed`; `trace.py --strict`
  `Traceability: SN=31 SR=143 LLR=403 TC=483 orphans=0 integrity=0 ...`;
  `check_trajectory: clean (1129 work item(s), 1008 done (89%), 37 cancelled,
  graph acyclic).`; `check_docs: OK - 3951 doc(s), 3948 intra-repo link(s), 0
  broken.`), tests `136 passed in 53.68s` (`tests/test_arch_checks.py`,
  `tests/test_audit.py`, `tests/test_trace_rules.py` and the canary set),
  `iterate: passed in 54.4s wall.` It left the system requirement and
  test-case registries unmapped ("named by 58 test files" / "named by 46 test
  files: too broad to focus"), so:
- The deeper run, 74 modules: the 68 test modules naming
  `system-requirements.toml` or `test-cases.toml`, with
  `tests/test_arch_checks.py` and `tests/test_audit.py` (every test tagged
  TC-748, TC-751 and TC-753), `tests/test_trace_rules.py` (iterate's mapping
  of the design-row registry), the whole-tree `test_import_layers.py`,
  `test_module_size_ratchet.py`, `test_complexity_ratchet.py`,
  `test_dogfood_sync.py` and `test_resync_pack.py`, and
  `test_no_code_row_text.py`, `-n 6`, on the staged tree: `3109 passed, 2
  skipped, 7 warnings in 3406.39s (0:56:46)` (the warnings are
  `test_evidence_join.py`'s tier advisories on TC-024, TC-025, TC-035, TC-036,
  TC-055, TC-059 and TC-091, none of this row's, as in WI-1130's run).
- `row_text_gate.py --root . --staged` on the staged rows: `ok
  row-text-no-code`.
- The first commit's hook: every step `PASS`, `RESULT: PASS` (`ruff format`
  `468 files already formatted`).
- The close-out commit's checks: `run_menu.py iterate` (7 changed paths against `88b43ea79b`): `no test - the change is records or lint-held state`; the four lints `ok` (`check_resync: OK, no shipped path changed`; `check_docs: OK - 3953 doc(s), 3950 intra-repo link(s), 0 broken.`; `trace.py --strict` `Traceability: SN=31 SR=143 LLR=403 TC=483 orphans=0 integrity=0 ...`; `check_trajectory: clean (1129 work item(s), 1009 done (89%), 37 cancelled, graph acyclic).`); `iterate: passed in 15.3s wall.` Before it, `check_docs.py --root .` on the moved spec: `OK - 3952 doc(s), 3949 intra-repo link(s), 0 broken.`; `check_figures.py --root . --strict` names none of this row's figures; `gen_open_items.py --root . --check` `open-items view up to date.`
<!-- fig: cmd="python -m pytest <the modules listed> -q -n 6 -p no:cacheprovider; python project-trajectory/scripts/run_menu.py iterate" rev="88b43ea79 (its staged tree), 2026-12-08" -->

## 10. Found, not fixed, or worth the coordinator's eye

- **An import through the scan root's own name is read as out-of-tree.** The
  in-tree grammar takes first names from below the scan root, so with the
  source root `src`, `import src.a2` from `src/a1.py` makes no edge and is
  not named (checked on a scratch repository, `D:/rt1132/exp/srcprefix.py`:
  `edges () missing ()`). LLR-628 states the grammar as the code has it, so
  the row is true; a project that imports its own package through the source
  root's name would see no edges. A candidate for a later row, not this one's
  (S3: no code).
- **One label for two kinds of line.** The renderer lists a component's
  unresolved imports under "Endpoints not placed", and the summary table's
  column of that name counts both. LLR-628 now names them as two elements;
  the label does not distinguish them. A text-only candidate.
- **The refusal text still says "writes nothing".** The critique refusal's
  message ("a critique writes nothing to the requirement and architecture
  registries"), the audit command's module text and the kit README's audit
  row still name the old two-registry set (WI-1130's record section 10), and
  the message uses the "writes nothing" wording the sitting returned in
  SR-253. S3 kept code out of this row; still a candidate for a later
  text-only change.
- **LLR-633's rationale, "the critic may not edit what it judges".** An
  accepted row, read as the rule the refusal enforces (section 6) and left
  alone; noted in case the next sitting reads it as the returned claim.

## 11. Review round 1

Over `256aa1d58..009109ba5`, run by the coordinator (2026-12-08): OpenAI Sol
(low) and Gemini Hydrogen (high). Hydrogen APPROVE. Sol one MINOR, adopted by
the coordinator:

> `tests/test_arch_checks.py:test_the_section_renders_a_row_per_component_then_the_edges_and_cycles`
> -> the assertions check all three summary rows but only CMP-001's component
> body and position; omitting CMP-003's body or placing the vacuous components
> after the edges would pass despite TC-748's "then each component"
> expectation -> assert CMP-002's and CMP-003's vacuous body text and include
> both in the ordering checks; demonstrate failure when either body is omitted
> or misplaced.

**Confirmed first.** Two one-line breakages of the renderer, run against the
test as it stood at `009109ba5`, both passed it (`1 passed in 0.39s`, `1
passed in 0.31s`): the finding was real.

**The fix.** The test's ordered marks now hold, after CMP-001's body, each
vacuous component's body (`<li>CMP-002: 1 module(s), vacuous</li>` and
`<li>CMP-003: 1 module(s), vacuous</li>`), and every mark must appear exactly
once (`block.count(mark) == 1`) before the order is read, so a body moved or
repeated past the edges cannot pass on its first occurrence. No code changed;
`ruff format` left the file unchanged. TC-748's text needs no change: its
Expected already reads "over the three components it shows a summary row per
component, then each component, then the three component-level import edges,
the cycle and the module in no component, in that order", which the test now
holds for every component.

**The breakages,** on the fixed test (the same `D:/rt1132/breakage.py`, byte
replace, one test, restore, `git status` compared), with the test's four
earlier breakages re-run against the new assertions:
<!-- fig: cmd="python -I D:/rt1132/breakage.py . 'review round 1' '(f)' '(g)' '(h)' '(i)'" rev="009109ba5 + the fixed test, 2026-12-08" -->

```text
== TC-748 (f) the summary table shows the first component's row alone (project-trajectory/scripts/rendering/traj_arch_suggest.py)
   replace: 'for m in report.components' -> 'for m in report.components[:1]'
   E       assert (('<table><tr><th>Component</th><th>Modules</th><th>Import edges</th><th>Propagation cost</th><th>Clusters</th><th>Candidate</th><th>Endpoints not placed</th></tr>' + '<tr><td>CMP-001</td><td>2</td><td>1</td><td>0.50</td><td>1</td><td></td><td>0</td></tr><tr><td>CMP-002</td><td>1</td>
   1 failed in 0.47s
   git status unchanged: True
== TC-748 (g) the section drops the component-level edges (project-trajectory/scripts/rendering/traj_arch_suggest.py)
   replace: 'for (a, b), kinds in sorted(report.edges.items())' -> 'for (a, b), kinds in sorted(report.edges.items())[:0]'
   E           AssertionError: edge CMP-001 -&gt; CMP-002: import 1
   E           assert 0 == 1
   1 failed in 0.47s
   git status unchanged: True
== TC-748 (h) the section drops the cycles (project-trajectory/scripts/rendering/traj_arch_suggest.py)
   replace: 'rest += ["cycle: " + " <-> ".join(c) for c in report.cycles]' -> 'rest += []'
   E           AssertionError: cycle: CMP-001 &lt;-&gt; CMP-002
   E           assert 0 == 1
   1 failed in 0.47s
   git status unchanged: True
== TC-748 (i) the edges, cycles and stray modules come before the components (project-trajectory/scripts/rendering/traj_arch_suggest.py)
   replace: '\'<details class="arch-suggest"><summary>{}</summary>{}<ul>{}</ul>{}</details>\'' -> '\'<details class="arch-suggest"><summary>{0}</summary>{1}{3}<ul>{2}</ul></details>\''
   E       assert [1087, 1779, ...16, 1561, ...] == [1087, 1516, ...51, 1692, ...]
   E         
   1 failed in 0.47s
   git status unchanged: True
== TC-748 (s) review round 1: the last vacuous component's body omitted (project-trajectory/scripts/rendering/traj_arch_suggest.py)
   replace: '"".join(_component(m) for m in report.components),' -> '"".join(_component(m) for m in report.components[:-1]),'
   E           AssertionError: <li>CMP-003: 1 module(s), vacuous</li>
   E           assert 0 == 1
   1 failed in 0.47s
   git status unchanged: True
== TC-748 (t) review round 1: the vacuous components' bodies placed after the edges (project-trajectory/scripts/rendering/traj_arch_suggest.py)
   replace: '"".join(_component(m) for m in report.components),' -> '"".join(_component(m) for m in report.components if not m.vacuous) + "</ul>" + tail + (rest.clear() or "") + "<ul>" + "".join(_component(m) for m in report.components if m.vacuous),'
   E       assert [1087, 1555, ...32, 1777, ...] == [1087, 1555, ...22, 1867, ...]
   E         
   1 failed in 0.51s
   git status unchanged: True
```

Breakage (t) is one line that renders the non-vacuous components, closes
their list, renders the edges, cycles and stray modules there (emptying the
list that would have rendered them again in their place), then the vacuous
components: the vacuous bodies after the edges, each once.

**The tests run for the round.** The fixed test on the code: `1 passed in
0.40s`; `tests/test_arch_checks.py` whole, `-n 6`: `31 passed in 2.91s`;
`run_menu.py iterate`: the four lints `ok` (`check_resync: OK, no shipped path changed`; `check_docs: OK - 3953 doc(s), 3950 intra-repo link(s), 0 broken.`; `trace.py --strict` `Traceability: SN=31 SR=143 LLR=403 TC=483 orphans=0 integrity=0 ...`; `check_trajectory: clean (1129 work item(s), 1009 done (89%), 37 cancelled, graph acyclic).`), tests `47 passed in 45.89s` (`tests/test_arch_checks.py` and the canary set), `iterate: passed in 46.9s wall.`
<!-- fig: cmd="python -m pytest tests/test_arch_checks.py -q -n 6 -p no:cacheprovider; python project-trajectory/scripts/run_menu.py iterate" rev="009109ba5 + the fixed test, 2026-12-08" -->
