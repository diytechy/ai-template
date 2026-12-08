# WI-1130: the build record

SR-253 and its returned rows answer the thirty-sixth sitting (WI-1129, the
verdict `docs/reviews/wi-1129-adjudicate-36th-sitting/001-ADJUDICATE-e26609b.md`).
Built on `maint/wi-1130` from the spec alone (`planmode = "none"`; its Context
settles the two values the returns left open) at `3ffdf3f22`, with the commit
hooks on. Every row amended is `Drafted` and stays `Drafted`; no status moved,
no snapshot was taken, no id was minted, and there is no decisions record:
every choice is the spec's or the brief's, or stated in a row and argued in
section 3. No kit script changed.

## 1. The commits

| # | Commit | What changed |
|---|---|---|
| 1 | `2b2dc5bf4` | The rows (SR-253, LLR-628, LLR-631, LLR-633, LLR-634, TC-749, TC-751, TC-753 and TC-754 reworded in place), the shipped skill's spine rule and its two agent copies, the new and strengthened tests in `tests/test_audit.py`, each case's evidence regenerated (`trace.py --root . --regen-evidence`), the RESYNC entry and the regenerated views (`trunk_step.py --root . --regen`). |
| 2 | the commit after it | This record, the spec's Deliverable, the spec moved to `docs/archive/work/complete/` with its specref cleared, and the log fragment. |

## 2. The rows: the before and after text of each changed cell

Generated from the registries at `3ffdf3f22` (before) and the first commit
(after) by a scratch reader (`D:/rt1130/before_after.py`). A list cell prints
in its registry form; an `evidence` cell, regenerated from the tests'
`Implements:` tags, is given as the tests it gained and lost. The same reader
over LLR-627, LLR-629, LLR-630, LLR-632, TC-747, TC-748, TC-750 and TC-752
prints no changed cell.

#### SR-253

- **hat_refs**
  - before: ['MAINTAINER', 'TEST-ENGINEER']
  - after: ['MAINTAINER', 'TEST-ENGINEER', 'SECURITY']
- **requirement**
  - before: The delivered harness shall report the value-domain defects of the interface forms and design-row dimensions and each software component's dependency matrix, naming every endpoint the matrix cannot place, as advice that changes no check's verdict, and offer an on-demand audit over a closed set of parts, each part running its mechanical instruments into one findings bundle and its architecture and perspectives parts then each running an independent critique session drawn from the enabled route pool, refusing when the pool holds no eligible route, whose candidate work items and open items are filed through intake and which writes nothing to the requirement and architecture registries.
  - after: The delivered harness shall report the value-domain defects of the interface forms and design-row dimensions and each software component's dependency matrix, naming every endpoint the matrix cannot place, as advice that changes no check's verdict, and offer an on-demand audit over a closed set of parts, each part running its mechanical instruments into one findings bundle and its architecture and perspectives parts then each running an independent critique session drawn from the enabled route pool, refusing when the pool holds no eligible route, whose candidate work items and open items are filed through intake and which writes nothing to the requirement, architecture, open-items and test-case registries, and the authored runtime flows.
- **rationale**
  - before: Realizes SN-040 (a repeatable account of why the system was divided into its components, argued from its declared inputs and outputs instead of an unrecorded judgement), SN-041 (a part changed without reworking unrelated parts, which an under-decomposed component prevents) and SN-036 (each need examined from every relevant perspective, put again when the perspectives change after the need was decomposed). The mechanical reports are evidence, not verdicts: a value-domain heuristic over prose and a dependency matrix built from an import graph that misses file and process hand-offs are noisy, so they advise and name what they could not see instead of gating. The judgement is an independent session's so the author of the architecture does not judge it; it is drawn only from the routes the operator enabled so no model runs without consent; and it files through intake and edits no registry so an advisory audit cannot bypass acceptance. Fan-out re-stamp: the audit and its checks are one delivered capability whose eight design rows are its independently observable decisions, the two advisory checks, the closed part set, the architecture part's instruments and its judgement, the perspectives part, the guard every judgement shares and the procedure the sessions follow, and merging any two would put two obligations in one row.
  - after: Realizes SN-040 (a repeatable account of why the system was divided into its components, argued from its declared inputs and outputs instead of an unrecorded judgement), SN-041 (a part changed without reworking unrelated parts, which an under-decomposed component prevents) and SN-036 (each need examined from every relevant perspective, put again when the perspectives change after the need was decomposed). The mechanical reports are evidence, not verdicts: a value-domain heuristic over prose and a dependency matrix built from an import graph that misses file and process hand-offs are noisy, so they advise and name what they could not see instead of gating. The judgement is an independent session's so the author of the architecture does not judge it; it is drawn only from the routes the operator enabled so no model runs without consent; and it files through intake and writes nothing to the requirement, architecture, open-items and test-case registries, and the authored runtime flows, so an advisory audit cannot bypass acceptance. It records the security perspective because those two guards hold an authority none of its needs asks for: the operator's consent over which model runs, and a critic unable to edit what it judges. Fan-out re-stamp: the audit and its checks are one delivered capability whose eight design rows are its independently observable decisions, the two advisory checks, the closed part set, the architecture part's instruments and its judgement, the perspectives part, the guard every judgement shares and the procedure the sessions follow, and merging any two would put two obligations in one row.
- **acceptance_criteria**
  - before: A label repeated in one enumeration, a catch-all label with no declared behaviour and two or more booleans standing for one domain are each reported over interface forms and design-row dimensions, and a half with no input says so; each software component's matrix is reported with whether it is a decomposition candidate and the endpoints it could not place; neither report changes any check's exit code. The audit takes no part name, running every part in order, or one name from its closed set, refusing any other; each part's mechanical half writes its instruments' output and exit codes to one findings bundle, reporting a declared instrument that is not installed instead of failing; the ruled-cover part has no judgement half, and the architecture and perspectives parts' judgement halves each launch an independent session only from an enabled route, refusing with no launch when the pool is empty, refuse a session that changed a requirement or architecture registry, and file the session's candidate work items and open items through intake.
  - after: A label repeated in one enumeration, a catch-all label with no declared behaviour and two or more booleans standing for one domain are each reported over interface forms and design-row dimensions, and a half with no input says so; each software component's matrix is reported with whether it is a decomposition candidate and the endpoints it could not place; neither report changes any check's exit code. The audit takes no part name, running every part in order, or one name from its closed set, refusing any other; each part's mechanical half writes its instruments' output and exit codes to one findings bundle, reporting a declared instrument that is not installed instead of failing; the ruled-cover part has no judgement half; the architecture and perspectives parts' judgement halves each launch an independent session only from an enabled route, refuse a session that changed any of the requirement, architecture, open-items and test-case registries, and the authored runtime flows, and file the session's candidate work items and open items through intake; and a judgement half with a session to launch refuses, launching none, when the pool holds no eligible route: an absent or empty pool and one holding comments alone refuse, as does one holding no route at or above the strong tier when the run names none.

#### LLR-628

- **detail**
  - before: Places each inventoried source module in the one live component its file's header declares, and names each module with no such component. For each live software component it builds the module matrix from the imports between its own modules, naming with its importer each import that resolves to no one module, and reports its modules, its edges and its propagation cost, the share of the ordered pairs of distinct modules a directed path joins. A component of fewer than two modules is reported as vacuous, with its unplaced endpoints. A module whose degree, its import edges in and out within the component, is at least the hub threshold, three or a fifth of the component's modules rounded up, whichever is larger, is excluded as a hub, and the connected groups of two or more modules left are its clusters. The component is a candidate for decomposition when two or more clusters are left, or when it holds more modules than the top view's bound of ten and its propagation cost is at least one fifth; candidates are listed first, the higher propagation cost times module count first. Component-level edges come from the imports between components and from each live interface row's endpoints on another component, a file row's consumers and requestors as file edges and any other row's requestors as requestor edges, each pointing at the interface's owner, and the cycles among components are read from them. An endpoint is named against its owner's component when it cannot be placed at a module: one naming the owner's own component, one no file has taken with a role tag, and, for one a file has taken, an interface whose contract no source module states. The matrix is a suggestion: no check reads it to pass or fail. The trajectory dashboard's software-architecture view renders it in an advisory suggestion section under a banner saying so: a summary row per component, then each component's module grid, its excluded hubs, its clusters and its unplaced endpoints, then the component-level edges, the cycles and the modules in no component; every component's unplaced endpoints are rendered, a vacuous one's included, and the section is left out only when there is no value-domain finding or notice, no component of two or more modules and no unplaced endpoint.
  - after: Places each inventoried source module in the one live component its file's header declares, and names each module with no such component. For each live software component it builds the module matrix from the imports between its own modules, naming with its importer each import that resolves to no one module, and reports its modules, its edges and its propagation cost, the share of the ordered pairs of distinct modules a directed path joins. A component of fewer than two modules is reported as vacuous, with its unplaced endpoints. A module whose degree, its import edges in and out within the component, is at least the hub threshold, three or a fifth of the component's modules rounded up, whichever is larger, is excluded as a hub, and the connected groups of two or more modules left are its clusters. The component is a candidate for decomposition when two or more clusters are left, or when it holds more modules than the top view's bound of ten and its propagation cost is at least one fifth; candidates are listed first, the higher propagation cost times module count first. Component-level edges come from the imports between components and from each live interface row's endpoints on another component, a file row's consumers and requestors as file edges and any other row's requestors as requestor edges, each pointing at the interface's owner, and the cycles among components are read from them. An endpoint is named against its owner's component when it cannot be placed at a module: one naming the owner's own component, one no file has taken with a role tag, and, for one a file has taken, an interface whose contract no source module states. The matrix is a suggestion: no check reads it to pass or fail. The trajectory dashboard's software-architecture view renders it in an advisory suggestion section under a banner saying so: a summary row per component, then each component's module grid, its excluded hubs, its clusters and its unplaced endpoints, then the component-level edges, the cycles and the modules in no component; every component's unplaced endpoints are rendered, a vacuous one's included, and the section is left out only when there is no value-domain finding or notice, no component of two or more modules, no unplaced endpoint and no module in no component.

#### LLR-631

- **detail**
  - before: Unless the run asks for the mechanical halves alone, the arch part's judgement half composes one brief and launches one independent critique session on it. The brief carries the audit-critique skill's text whole, read from the skill file at launch, the kit's copy beside the scripts or else an agent's copy in the repository, and asks the session to follow its shared rules and its architecture procedure, then only the session's evidence: the findings bundle's and the architecture map's paths and the bundle's reading, or its head with a marker when the reading is past the excerpt bound, the whole file named either way; it restates no rule of the skill's. With no readable copy of the skill the half refuses with exit 2 before any session. The brief and the session's answer are written into the bundle, and the answer's dispositions are filed through intake.
  - after: Unless the run asks for the mechanical halves alone, the arch part's judgement half composes one brief and launches one independent critique session on it. The brief carries the audit-critique skill's text whole, read from the skill file at launch, the kit's copy beside the scripts or else an agent's copy in the repository, and asks the session to follow its shared rules and its architecture procedure, then only the session's evidence: the findings bundle's and the architecture map's paths and the bundle's reading, whole when it is at most 20,000 characters long and otherwise its first 20,000 characters followed by a cut marker, the whole file named either way; it restates no rule of the skill's. With no readable copy of the skill the half refuses with exit 2 before any session. The brief and the session's answer are written into the bundle, and the answer's dispositions are filed through intake.

#### LLR-633

- **detail**
  - before: A judgement half takes its session's route only from the enabled route pool over the model registry: the entry the run names when the pool holds it, else the router's selection at the strong tier or above. Before any session it refuses with exit 2, naming the enabled-route file and how to enable a route, when that file is absent, empty or comments alone, with no fallback to the loop's single-model settings; and with exit 2 naming the cause when the file cannot be read, carries a malformed line or names a route the registry lacks, when the named entry is not in the pool, or when no enabled route is at the strong tier or above. Before and after each session it reads every file version control tracks or would track under the requirement and test-case registries' directories, and the authored runtime flows; a session that added, changed or removed one is refused, naming the files, with exit 1, and nothing it answered is filed. A clean session's dispositions section is filed through intake's one mint: one queued work item per draft block, a block carrying an open-item brief also minting a pending open item its work item waits on, with the identifier watermark raised in the mint's one commit; an answer with no such section files nothing, a title already queued is not filed again, and a malformed block files nothing at all, exiting 1.
  - after: A judgement half takes its session's route only from the enabled route pool over the model registry: the entry the run names when the pool holds it, else the router's selection at the strong tier or above. Before any session it refuses with exit 2, naming the enabled-route file and how to enable a route, when that file is absent, empty or comments alone, with no fallback to the loop's single-model settings; and with exit 2 naming the cause when the file cannot be read, carries a malformed line or names a route the registry lacks, when the named entry is not in the pool, or, when the run names none, when no enabled route is at the strong tier or above (this clause qualified after review round 1). Before and after each session it reads the requirement, architecture, open-items and test-case registries, the authored runtime flows and every other file kept beside those registries, each that version control tracks or would track; a session that added, changed or removed one is refused, naming the files, with exit 1, and nothing it answered is filed. A clean session's dispositions section is filed through intake's one mint: one queued work item per draft block, a block carrying an open-item brief also minting a pending open item its work item waits on, with the identifier watermark raised in the mint's one commit; an answer with no such section files nothing, a title already queued is not filed again, and a malformed block files nothing at all, exiting 1.
- **rationale**
  - before: No model runs without the operator's consent, so an empty pool refuses instead of degrading to another setting; the critic may not edit what it judges, or an advisory audit would bypass acceptance; and an identifier is allocated only by the one mint, all or nothing.
  - after: No model runs without the operator's consent, so an empty pool refuses instead of degrading to another setting; the critic may not edit what it judges, or an advisory audit would bypass acceptance; and an identifier is allocated only by the one mint, all or nothing, so a malformed answer leaves no work item, open item or raised watermark behind, which is why the row records the integrity perspective.
- **hat_refs**
  - before: None
  - after: ['INTEGRITY-RECOVERABILITY']

#### LLR-634

- **detail**
  - before: The kit ships one audit-critique skill, the one home of the critique rules, whose text each audit brief carries whole. It states the shared rules: the findings bundle read as evidence, a step's nonzero exit code as evidence and a tool not installed as evidence that did not run, the value-domain findings and decomposition candidates as questions and not verdicts; nothing written to the requirement and test-case registries or the runtime flows, a change refusing the whole answer; and every finding filed as one block of a closing dispositions section, a candidate work item, or one carrying an open-item brief for a call only the operator can make. Its architecture procedure judges the components against the architecture-decomposition rubric, cited by its path and its anchor identifiers, not by restating them, calls a component under-decomposed only with a candidate cut argued, and ranks the components by what a refactor would gain. Its perspectives procedure puts each applicable perspective's question to the need's system requirements and files a missing obligation as a candidate work item naming the perspective. The skills index carries the skill, and this repository's agent copies of it are byte for byte the kit's.
  - after: The kit ships one audit-critique skill, the one home of the critique rules, whose text each audit brief carries whole. It states the shared rules: the findings bundle read as evidence, a step's nonzero exit code as evidence and a tool not installed as evidence that did not run, the value-domain findings and decomposition candidates as questions and not verdicts; nothing written to the requirement, architecture, open-items and test-case registries, and the authored runtime flows, the rule naming every location the audit reads before and after a session, a change refusing the whole answer; and every finding filed as one block of a closing dispositions section, a candidate work item, or one carrying an open-item brief for a call only the operator can make. Its architecture procedure judges the components against the architecture-decomposition rubric, cited by its path and its anchor identifiers, not by restating them, calls a component under-decomposed only with a candidate cut argued, and ranks the components by what a refactor would gain. Its perspectives procedure puts each applicable perspective's question to the need's system requirements and files a missing obligation as a candidate work item naming the perspective. The skills index carries the skill, and this repository's agent copies of it are byte for byte the kit's.

#### TC-749

- **method**
  - before: Run the audit over a repository with its mechanical halves alone: with no part name; with each of ruled-cover, arch and hats; and with an unknown name, the retired smoke name, two names and one name twice. Run it through the run menu with an unknown name and with hats. Read each findings bundle, the ruled-cover part's step, and the run section and audit-tools key of the shipped stack profile template and of this repository's stack profile.
  - after: Run the audit over a repository with its mechanical halves alone: with no part name; with each of ruled-cover, arch and hats; and with an unknown name, the retired smoke name, two names and one name twice. Run the ruled-cover part over a repository with no enabled route pool, its judgement halves not turned off, recording each route selection and session launch. Run it through the run menu with an unknown name and with hats. Read each findings bundle, the ruled-cover part's step, and the run section and audit-tools key of the shipped stack profile template and of this repository's stack profile.
- **expected**
  - before: No part name runs ruled-cover, arch and hats in that order; each name runs that part alone and exits 0, the ruled-cover part as one step running the report with its ruled-cover option; each other argument exits 2 with an error naming the parts ruled-cover, arch and hats and leaves no bundle, through the run menu as when run directly; and the template and this repository each declare the audit capability with its description and an empty audit-tools key.
  - after: No part name runs ruled-cover, arch and hats in that order; each name runs that part alone and exits 0, the ruled-cover part as one step running the report with its ruled-cover option; the ruled-cover part run with no enabled route pool and its judgement halves on exits 0 with that one step, selecting no route and launching no session; each other argument exits 2 with an error naming the parts ruled-cover, arch and hats and leaves no bundle, through the run menu as when run directly; and the template and this repository each declare the audit capability with its description and an empty audit-tools key.
- **evidence** (regenerated from the tags): gained `tests/test_audit.py::test_ruled_cover_launches_no_session_with_its_judgement_halves_on`; lost none

#### TC-751

- **method**
  - before: Run the arch part over a committed repository whose enabled route runs a stand-in agent that records its brief and answers with a dispositions section of two candidate work items, one carrying an open-item brief; compose the brief over a long findings bundle, then with the excerpt bound lowered below it; compose it with the kit's copy of the skill absent, then with an agent's copy in the repository; and count the skill's rules in the brief and in the module composing it.
  - after: Run the arch part over a committed repository whose enabled route runs a stand-in agent that records its brief and answers with a dispositions section of two candidate work items, one carrying an open-item brief. With no readable copy of the skill, compose the brief and run the arch part over a committed repository with an enabled route, then compose the brief with an agent's copy of the skill in the repository. Compose the brief over a findings bundle whose reading is exactly 20,000 characters long, then over one of 20,001 characters. Count the skill's rules in the brief and in the module composing it.
- **expected**
  - before: One session is launched, exit 0; its brief carries the skill's text verbatim, and with it the rubric, the anchors cited by id, the components ranked by what a refactor would gain and the spine left unchanged, asks for its architecture procedure, and names and carries the findings bundle; each of the skill's rules appears in the brief only as often as in the skill, and not at all in the composing module; with no copy of the skill the brief is refused naming the copies tried, and an agent's copy is read when the kit's is absent; the brief and the answer are in the bundle; and the two work items are queued. Past the bound the brief carries the bundle's head with the cut marker and still names the whole file.
  - after: One session is launched, exit 0; its brief carries the skill's text verbatim, and with it the rubric, the anchors cited by id, the components ranked by what a refactor would gain and the spine left unchanged, asks for its architecture procedure, names the findings bundle and the architecture map by their paths and carries the bundle's reading; each of the skill's rules appears in the brief only as often as in the skill, and not at all in the composing module; the brief and the answer are in the bundle; and the two work items are queued, the open-item brief minting a pending open item the second work item waits on. With no readable copy of the skill the brief is refused naming the copies tried, and the arch part exits 2 naming the skill, launching no session and writing no brief; an agent's copy is read when the kit's is absent. The 20,000-character reading is carried whole with no cut marker; the 20,001-character one is carried as its first 20,000 characters followed by the cut marker; and the brief names the whole file either way.
- **evidence** (regenerated from the tags): gained `tests/test_audit.py::test_a_bundle_past_twenty_thousand_characters_is_cut_and_named_whole`; lost `tests/test_audit.py::test_a_long_bundle_is_cut_in_the_brief_and_named_whole`

#### TC-753

- **method**
  - before: Over repositories whose stack profile declares the loop's single-model settings, select a route and run the arch part with no enabled-route file, an empty one and one holding a comment alone. Select with an enabled-route file naming an unknown route, one with a malformed line, one that cannot be read, with only a medium-tier route enabled, that route named, and a route the pool lacks named; and run the hats part with that medium-tier route, unnamed and named. Launch sessions on a stand-in agent that changes the test-case registry, adds a requirement registry file, removes the open-items registry and adds the runtime flows, and run the hats part on one. File an answer with two draft blocks, one carrying an open-item brief, twice, reading the commit; file it with a malformed block beside them, and an answer with no dispositions section; and run the hats part on the malformed answer.
  - after: Over repositories whose stack profile declares the loop's single-model settings, select a route and run the arch part with no enabled-route file, an empty one and one holding a comment alone. Select with an enabled-route file naming an unknown route, one with a malformed line, one that cannot be read, with only a medium-tier route enabled, that route named, and a route the pool lacks named; and run the hats part with that medium-tier route, unnamed and named. Launch sessions on a stand-in agent that changes the test-case registry, adds a requirement registry file, removes the open-items registry and adds the runtime flows, and run the hats part on one. Run the arch part twice on a stand-in agent answering with two draft blocks, one carrying an open-item brief, its session changing the component registry, then the interface registry. File an answer with two draft blocks, one carrying an open-item brief, twice, reading the commit; file it with a malformed block beside them, and an answer with no dispositions section; and run the hats part on the malformed answer.
- **expected**
  - before: Each absent, empty or comment-only pool refuses with exit 2 naming the enabled-route file and the registry a route is enabled from, launching no session; the unknown route, the malformed line, the unreadable file, the medium-only pool and the entry the pool lacks each refuse, the medium-only hats run exiting 2 launching nothing, while the named medium route is selected and its hats run launches; each spine change refuses the session naming the file, and the hats run exits 1 filing nothing; the two blocks mint two queued work items and a pending open item the second waits on, in one commit that raises the watermark, and the second filing mints nothing; the malformed block mints nothing and leaves the head where it was, the answer with no section mints nothing, and the hats run on the malformed answer exits 1 after one session, queuing nothing.
  - after: Each absent, empty or comment-only pool refuses with exit 2 naming the enabled-route file and the registry a route is enabled from, launching no session; the unknown route, the malformed line, the unreadable file, the medium-only pool and the entry the pool lacks each refuse, the medium-only hats run exiting 2 launching nothing, while the named medium route is selected and its hats run launches; each spine change refuses the session naming the file, and the hats run exits 1 filing nothing; each arch run whose session changed the component or the interface registry exits 1 naming that file, queuing no work item, minting no open item and leaving the head where it was; the two blocks mint two queued work items and a pending open item the second waits on, in one commit that raises the watermark, and the second filing mints nothing; the malformed block mints nothing and leaves the head where it was, the answer with no section mints nothing, and the hats run on the malformed answer exits 1 after one session, queuing nothing.
- **evidence** (regenerated from the tags): gained `tests/test_audit.py::test_a_session_that_changes_an_architecture_registry_is_refused`; lost none

#### TC-754

- **method**
  - before: Read the shipped audit-critique skill, its row in the skills index and this repository's two agent copies of it, and run the skills index's freshness check and the agent-copy drift check.
  - after: Read the shipped audit-critique skill, its row in the skills index, this repository's two agent copies of it and the locations the audit's spine guard reads, and run the skills index's freshness check and the agent-copy drift check.
- **expected**
  - before: The skill states the shared rules, the bundle as evidence, a tool not installed as unrun, the checks' findings as questions, no change to the registries or the runtime flows and every finding filed as a dispositions block with an open-item brief where the operator must decide; its architecture procedure cites the rubric's path and anchor identifiers and none of their statements, asks for a candidate cut before calling a component under-decomposed, and ranks by what a refactor would gain; its perspectives procedure puts each applicable perspective's question to the need's requirements and names the perspective in what it files; the index lists the skill; the copies are byte for byte the kit's; and both checks pass.
  - after: The skill states the shared rules, the bundle as evidence, a step's nonzero exit code as evidence, a tool not installed as unrun, the checks' findings as questions, nothing written to the requirement, architecture, open-items and test-case registries, and the authored runtime flows, in a rule naming every location the spine guard reads, and every finding filed as a dispositions block with an open-item brief where the operator must decide; its architecture procedure cites the rubric's path and anchor identifiers and none of their statements, asks for a candidate cut before calling a component under-decomposed, and ranks by what a refactor would gain; its perspectives procedure puts each applicable perspective's question to the need's requirements and names the perspective in what it files; the index lists the skill; the copies are byte for byte the kit's; and both checks pass.

The shipped skill's rule 2 (`project-trajectory/skills/audit-critique/SKILL.md`,
and byte for byte `.claude/skills/audit-critique/SKILL.md` and
`.agents/skills/audit-critique/SKILL.md`):

- before: 2. **Write nothing to the spine.** Do not edit, add or delete anything under `docs/requirements/` or `docs/test/`, or `docs/runtime-flows.md`, and commit nothing: the audit reads those files before and after your session, and a changed one refuses your whole answer, so nothing you found is filed.
- after: 2. **Write nothing to the spine.** The spine is the requirement, architecture, open-items and test-case registries, and the authored runtime flows: every file under `docs/requirements/` (the requirement, needs, architecture, open-items, perspective and assumption registries, and every other file kept beside them), every file under `docs/test/` (the test-case registry and the files beside it) and `docs/runtime-flows.md`. Do not edit, add or delete any of them, and commit nothing: the audit reads those files before and after your session, and a changed one refuses your whole answer, so nothing you found is filed.

The skill grows from 4,394 to 4,715 bytes. No byte budget names it (the
`byte-budget-guard` table and `tests/test_bootstrap.py`'s caps cover other
files), and the skills index carries its description, which did not change,
so nothing was re-stamped.

## 3. The choices the build made, and why

- **The protected set, one wording.** "The requirement, architecture,
  open-items and test-case registries, and the authored runtime flows" in
  SR-253's requirement, rationale and criteria, LLR-633, LLR-634, the skill,
  TC-753 (by its cases) and TC-754. The guard (`SPINE_PATHS` in
  `project-trajectory/scripts/audit_session.py`, read by `spine_digest`)
  covers it as the spec settled: `docs/requirements` holds the requirement,
  needs, architecture (`components.toml`, `interfaces.toml`,
  `components.derived.toml`), open-items, perspective (`hats.toml`) and
  assumption registries, and the guard reads every file git tracks or would
  track there, in `docs/test`, and `docs/runtime-flows.md`. LLR-633 names the
  set and adds "every other file kept beside those registries, each that
  version control tracks or would track", which is what the guard reads;
  SR-253 states only the set as the obligation.
- **SR-253's pool clause.** The criteria now say "a judgement half with a
  session to launch refuses, launching none, when the pool holds no eligible
  route: an absent or empty pool and one holding comments alone refuse, as
  does one holding no route at or above the strong tier when the run names
  none". The scope "with a session to launch" is there because LLR-632
  (accepted) has the hats half exit 0, launching nothing, with no roster or
  no live need, before it reads the pool; an unscoped "a judgement half
  refuses" would read as contradicting it. The named-medium-route case
  (eligible when named) is why the strong-tier case says "when the run names
  none".
- **SR-253's SECURITY hat.** `hat_refs` gains `SECURITY`; the rationale's new
  sentence: "It records the security perspective because those two guards
  hold an authority none of its needs asks for: the operator's consent over
  which model runs, and a critic unable to edit what it judges." One
  `shall`, active voice ("The delivered harness shall report ... and offer
  ..."). The fan-out account (eight design rows) is unchanged and still
  accurate.
- **LLR-628's leave-out condition, read from the renderer.**
  `arch_suggestions_block` (`project-trajectory/scripts/rendering/traj_arch_suggest.py`)
  returns "" when `not (check.findings or check.notices or shown or
  report.missing)`, where `shown` is the components that are not vacuous (two
  or more modules) or carry unplaced lines, and `report.missing` is the lines
  with no component plus one per module in no component. So the section is
  left out only when there is no value-domain finding or notice, no
  component of two or more modules, no unplaced endpoint and no module in no
  component: the four clauses the row now states. One nuance is in section
  10: the renderer lists a component's unresolved imports among its
  "Endpoints not placed", so an unresolved import alone also keeps the
  section; the row does not state that as its own clause.
- **LLR-631's bound.** `EXCERPT_CHARS = 20000` is a module constant; no
  command-line option, stack-profile key or environment variable reads or
  sets it (searched across `project-trajectory/scripts/`, `docs/stack.ini`
  and the template). The only thing that ever changed it was the old TC-751
  test's monkeypatch, now gone. So the row states it as the bound, not a
  default: "whole when it is at most 20,000 characters long and otherwise
  its first 20,000 characters followed by a cut marker". `_excerpt` counts
  characters of the decoded text (`len(text) <= EXCERPT_CHARS`), so the unit
  is characters.
- **LLR-633's hat.** `hat_refs = ["INTEGRITY-RECOVERABILITY"]` after
  `sr_refs` (the placement the fourteen LLR rows with `hat_refs` use); the
  rationale's clause: "so a malformed answer leaves no work item, open item
  or raised watermark behind, which is why the row records the integrity
  perspective".
- **LLR-634 and the skill.** The row names the set in contract terms and
  adds "the rule naming every location the audit reads before and after a
  session", which TC-754 now asserts against the guard's own paths. The
  skill names the set in plain terms and every path the guard reads, with
  the registries each folder holds.
- **TC-751 (a) was already driven.** `test_a_brief_reads_an_agent_copy_and_refuses_with_no_skill`
  (tagged TC-751 and TC-752) already ran the arch part with no readable
  skill copy and asserted exit 2 and no prompt; TC-751's text did not say
  so, which is what the sitting read. The test now also asserts the refusal
  names the skill (`arch judgement: the audit-critique skill cannot be
  read`) and that no brief was written to the bundle, and the TC states the
  case.
- **TC-751 (c) under TC-751.** TC-753's `test_valid_findings_mint_work_items_and_an_open_item`
  drives the open-item mint through the filing arm directly. TC-751's arch
  run files the same answer end to end, so the pending open item it mints is
  LLR-631's "the answer's dispositions are filed through intake" seen at the
  arch part, and the return asks for it there: the arch-run test now asserts
  `[open_item.OI-1]` with `status = "pending"` and the second work item
  waiting on it.
- **TC-751 (d) at the real bound.** The old test lowered the bound by
  monkeypatch to 100. It is replaced by
  `test_a_bundle_past_twenty_thousand_characters_is_cut_and_named_whole`,
  which writes readings of exactly 20,000 and 20,001 characters, the value
  written as a literal, so a change to the constant fails it.
- **TC-753's architecture-registry case** runs the arch part end to end on
  the stand-in agent (answering two draft blocks, one with an open-item
  brief) whose session changes `docs/requirements/components.toml`, then
  `docs/requirements/interfaces.toml`, both tracked: exit 1, the refusal
  naming the file, no queued work item, the open-items registry still empty
  and the head unmoved.
- **TC-754's assertions** are scoped to rule 2's own line: the plain-terms
  set, and each of the guard's paths (`session.SPINE_PATHS`), so a guard
  that grows past what the skill names fails the test. The full sentence "A
  step whose exit code is not 0 is evidence, not a crash" replaces the
  fragment the test checked before.
- **No code changed.** S3 says no code, and the guard already covers the
  set. Three code texts still say "requirement and architecture registries"
  (section 10); they were left alone.

## 4. Clause-to-test tables

### TC-749 (LLR-629, and SR-253's ruled-cover criterion)

| Clause | Test (`tests/test_audit.py`) |
|---|---|
| No part name runs ruled-cover, arch and hats in that order | `test_no_part_runs_every_part_in_order` |
| Each name runs that part alone, exit 0; ruled-cover as one step with its ruled-cover option | `test_one_part_name_runs_that_part_alone` |
| Ruled-cover with no enabled route pool and its judgement halves on: exit 0, the one step, no route selected, no session launched (new) | `test_ruled_cover_launches_no_session_with_its_judgement_halves_on` |
| Each other argument exits 2 naming the set, no bundle | `test_any_other_argument_is_refused_naming_the_set` |
| The same through the run menu | `test_the_run_menu_forwards_a_part_to_the_audit` |
| The template and this repository declare the audit and an empty audit-tools key | `test_the_template_and_this_repository_declare_the_audit` |

### TC-751 (LLR-631)

| Clause | Test (`tests/test_audit.py`) |
|---|---|
| One session, exit 0; the brief carries the skill verbatim, the rubric, the anchors by id, the ranking and the spine rule, and asks for the architecture procedure | `test_the_arch_judgement_launches_one_session_and_files_its_findings` |
| The brief names the findings bundle and the architecture map by their paths (map: new) and carries the reading | the same |
| Each rule appears in the brief only as often as in the skill, and not in the composing module | `test_each_brief_carries_the_skill_verbatim_and_no_second_copy` |
| The brief and the answer are in the bundle | `test_the_arch_judgement_launches_one_session_and_files_its_findings` |
| The two work items are queued, the open-item brief minting a pending open item the second waits on (new) | the same |
| No readable skill: the brief refused naming the copies tried; the arch part exits 2 naming the skill, launching no session and writing no brief (strengthened) | `test_a_brief_reads_an_agent_copy_and_refuses_with_no_skill` |
| An agent's copy is read when the kit's is absent | the same |
| 20,000 characters carried whole with no marker; 20,001 cut to its first 20,000 and the marker; the whole file named either way (new) | `test_a_bundle_past_twenty_thousand_characters_is_cut_and_named_whole` |

### TC-753 (LLR-633)

| Clause | Test (`tests/test_audit.py`) |
|---|---|
| Absent, empty, comment-only pool: exit 2 naming the file and the registry, no session | `test_an_absent_or_empty_pool_refuses_with_no_session` |
| Unknown route, medium-only pool, named medium route selected, entry the pool lacks | `test_an_unknown_or_ineligible_route_refuses` |
| Malformed line, unreadable file | `test_a_malformed_or_unreadable_enable_list_refuses` |
| Medium-only hats run exits 2 launching nothing; the named medium route's hats run launches | `test_a_batch_of_one_and_a_named_route` |
| Each spine change (test-case registry, a requirement registry file added, the open-items registry removed, the runtime flows added) refuses naming the file; the hats run exits 1 filing nothing | `test_a_session_that_changes_the_spine_is_refused_and_files_nothing` |
| The component and the interface registry each changed by the arch part's session: exit 1 naming the file, no work item, no open item, the head unmoved (new) | `test_a_session_that_changes_an_architecture_registry_is_refused` |
| Two blocks mint two work items and a pending open item, the second filing mints nothing | `test_valid_findings_mint_work_items_and_an_open_item` |
| One commit raising the watermark | `test_the_mint_raises_the_watermark_in_its_own_commit` |
| The malformed block mints nothing, head unmoved; no section mints nothing; the hats run on it exits 1 after one session | `test_a_malformed_block_files_nothing` |

### TC-754 (LLR-634)

| Clause | Test (`tests/test_audit.py`) |
|---|---|
| The shared rules: the bundle as evidence, a step's nonzero exit code as evidence (full sentence: new), a tool not installed as unrun, the findings as questions | `test_the_skill_states_both_procedures_and_cites_the_rubric` |
| Nothing written to the requirement, architecture, open-items and test-case registries, and the authored runtime flows (new), in a rule naming every location the spine guard reads (new) | the same |
| Every finding a dispositions block, an open-item brief where the operator must decide | the same |
| The architecture procedure cites the rubric's path and anchors, restating none; a candidate cut before under-decomposed; the ranking | the same |
| The perspectives procedure | the same |
| The index lists the skill; the copies are byte for byte the kit's; both checks pass | `test_the_skill_is_indexed_and_its_copies_are_the_kits` |

## 5. The breakage runs

Each by `D:/rt1130/breakage.py` (byte-exact replace of one line, run the one
test, restore the bytes, compare `git status --porcelain
--untracked-files=all` with the status before), at the first commit's tree.
Every new or strengthened test passed on the code first (`6 passed, 24
deselected in 11.42s`).
<!-- fig: cmd="python -I D:/rt1130/breakage.py ." rev="2b2dc5bf4, 2026-12-08" -->

```text
== TC-749 ruled-cover judges (project-trajectory/scripts/audit.py)
   replace: 'return 0' -> 'return _judge(ctx, "ruled-cover", [])'
   E       AssertionError: assert 2 == 0
   E        +  where 2 = _run(WindowsPath('D:/rt1130/pt/brk/test_ruled_cover_launches_no_s0/repo'), 'ruled-cover', bundle=WindowsPath('D:/rt1130/pt/brk/test_ruled_cover_launches_no_s0/bundle'))
   1 failed in 1.04s
   git status unchanged: True
== TC-751 (a) no skill does not refuse the arch part (project-trajectory/scripts/audit.py)
   replace: 'raise Refused("arch judgement: {}".format(why))' -> 'return 0'
   E       AssertionError: assert 0 == 2
   E        +  where 0 = _run(WindowsPath('D:/rt1130/pt/brk/test_a_brief_reads_an_agent_co0/repo'), 'arch', bundle=(WindowsPath('D:/rt1130/pt/brk/test_a_brief_reads_an_agent_co0') / 'arch-bundle'))
   1 failed in 4.08s
   git status unchanged: True
== TC-751 (b) the brief names the bundle directory, not the map (project-trajectory/scripts/audit_session.py)
   replace: 'md, bundle / "arch-map.md"' -> 'md, bundle'
   E       AssertionError: assert 'the architecture map D:\\rt1130\\pt\\brk\\test_the_arch_judgement_launch0\\bundle\\arch-map.md' in 'You are the independent critic the on-demand audit launched fo...
   E        +  where 'the architecture map D:\\rt1130\\pt\\brk\\test_the_arch_judgement_launch0\\bundle\\arch-map.md' = <built-in method format of str object at 0x000001D352184BC0>((WindowsPath('D:...
   1 failed in 6.61s
   git status unchanged: True
== TC-751 (c) the open-item brief is dropped (project-trajectory/scripts/intake.py)
   replace: 'brief = draft.get("open_item")' -> 'brief = None'
   E       AssertionError: assert 'OI-1' in ''
   1 failed in 6.70s
   git status unchanged: True
== TC-751 (d) the bound is exclusive (project-trajectory/scripts/audit_session.py)
   replace: 'if len(text) <= EXCERPT_CHARS:' -> 'if len(text) < EXCERPT_CHARS:'
   E       AssertionError: assert (False)
   E        +  where False = <built-in method endswith of str object at 0x00000177ABB977B0>(('\n\n' + '# The bundle\n\nxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx...
   1 failed in 0.75s
   git status unchanged: True
== TC-751 (d) the bound is 20,001 (project-trajectory/scripts/audit_session.py)
   replace: 'EXCERPT_CHARS = 20000' -> 'EXCERPT_CHARS = 20001'
   E       AssertionError: assert (False)
   E        +  where False = <built-in method endswith of str object at 0x000001F034C923B0>((('\n\n' + '# The bundle\n\nxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx...
   1 failed in 0.66s
   git status unchanged: True
== TC-751 (d) the bound is 19,999 (project-trajectory/scripts/audit_session.py)
   replace: 'EXCERPT_CHARS = 20000' -> 'EXCERPT_CHARS = 19999'
   E       AssertionError: assert (False)
   E        +  where False = <built-in method endswith of str object at 0x000001490C68B200>(('\n\n' + '# The bundle\n\nxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx...
   1 failed in 0.64s
   git status unchanged: True
== TC-753 the guard drops the requirement registries' folder (project-trajectory/scripts/audit_session.py)
   replace: 'SPINE_PATHS = ("docs/requirements", "docs/test", "docs/runtime-flows.md")' -> 'SPINE_PATHS = ("docs/test", "docs/runtime-flows.md")'
   E           AssertionError: docs/requirements/components.toml
   E           assert 0 == 1
   1 failed in 7.60s
   git status unchanged: True
== TC-754 the skill's rule drops the architecture registries (project-trajectory/skills/audit-critique/SKILL.md)
   replace: 'The spine is the requirement, architecture, open-items and test-case registries,' -> 'The spine is the requirement, open-items and test-case registries,'
   E       AssertionError: assert 'the requirement, architecture, open-items and test-case registries, and the authored runtime flows' in '2. **Write nothing to the spine.** The spine is the requir...
   1 failed in 0.74s
   git status unchanged: True
== TC-754 the skill drops the nonzero exit code as evidence (project-trajectory/skills/audit-critique/SKILL.md)
   replace: 'A step whose exit code is not 0 is evidence, not a crash;' -> 'A step whose exit code is not 0 is a crash;'
   E       AssertionError: assert 'A step whose exit code is not 0 is evidence, not a crash' in '---\nname: audit-critique\ndescription: Use when you are the judgement half of the on-demand audit (...
   1 failed in 0.63s
   git status unchanged: True
== TC-754 the guard reads a path the skill does not name (project-trajectory/scripts/audit_session.py)
   replace: 'SPINE_PATHS = ("docs/requirements", "docs/test", "docs/runtime-flows.md")' -> 'SPINE_PATHS = ("docs/requirements", "docs/test", "docs/runtime-flows.md", "docs/stack.ini")'
   E           AssertionError: docs/stack.ini
   E           assert ('`' + 'docs/stack.ini') in '2. **Write nothing to the spine.** The spine is the requirement, architecture, open-items and test-case registries, a...those files before and aft...
   1 failed in 0.63s
   git status unchanged: True
```

## 6. The eight accepted rows against the new SR-253 (rule 3)

None of LLR-627, LLR-629, LLR-630, LLR-632, TC-747, TC-748, TC-750 or
TC-752 was changed (section 2's reader prints no changed cell). Each was
read against the new SR-253:

- **LLR-627** (the value-domain check) and **TC-747**: SR-253's first
  sentence of criteria is unchanged; neither exceeds or contradicts it.
- **LLR-628's verifier TC-748** already states that the headerless module
  alone keeps the section; LLR-628 now agrees with it.
- **LLR-629** (the closed part set; ruled-cover's one step): agrees with the
  criteria's "the ruled-cover part has no judgement half", which TC-749 now
  drives in normal mode.
- **LLR-630** (the arch mechanical half, no tracked file changed) and
  **TC-750**: untouched by the new clauses.
- **LLR-632** (the hats part) and **TC-752**: its "with no roster, or no
  live need, it launches nothing and exits 0" is why the new pool clause is
  scoped to "a judgement half with a session to launch"; with that scope the
  row neither exceeds nor contradicts SR-253. Its refusals of an unknown
  need, a batch size below one and a missing skill are refusals before any
  session, outside the pool clause.

No accepted row needs a word changed, so none is named for judging again.

## 7. The three row rules over every row amended

- **Rule 1 (no code names).** No amended cell names a code file, module,
  function, symbol, CLI flag or test name; the staged change passed the
  commit hook's no-code check (`row_text_gate.py --root . --staged`: `ok
  row-text-no-code  no requirement or architecture row adds a code token or
  a file name its tier may not name`). The mechanical-only flag is "the
  mechanical halves alone" or "its judgement halves not turned off"; the
  guard is "the audit's spine guard"; the excerpt constant is "20,000
  characters". Kept as vocabulary, as the sitting read them in the accepted
  rows: "the audit-critique skill" (the skill's name, as LLR-632 uses it),
  "intake", and the part names ruled-cover, arch and hats (the closed set
  the audit's contract names).
- **Rule 2 (every clause tested).** Each amended row's clauses map to tests
  in section 4; SR-253's new clauses map as follows: the protected set,
  TC-753's six spine cases and TC-754; the pool clause, TC-753's absent,
  empty and comment-only pools (no session) and its unnamed medium-only
  hats run (exit 2, no session); the ruled-cover clause, TC-749's new case;
  the filing, TC-751 and TC-753. LLR-628's fourth clause is TC-748's
  headerless-module case; LLR-631's bound is TC-751's two fixtures on it;
  LLR-633's set, TC-753's cases (the "every other file kept beside" clause
  by the added requirement-registry file); LLR-634's set and "every
  location", TC-754.
- **Rule 3 (child against parent).** LLR-628, LLR-631, LLR-633 and LLR-634
  against the new SR-253: none exceeds it (LLR-633's "every other file kept
  beside those registries" is the requirement registries' folder the set
  names, read whole) or contradicts it. Each TC against the rows it
  verifies: TC-749's new case is SR-253's ruled-cover criterion; TC-751's
  open item is LLR-631's filing through intake; TC-753's and TC-754's new
  cases are their rows' sets. No TC's `verifies` changed: none lists an
  interface (SR-253 and its design row only).

## 7a. No behaviour change

`.venv/Scripts/python.exe -I D:/rt1130/ast_same.py . 3ffdf3f22 HEAD
project-trajectory/scripts` at the first commit: `same 0 differs 0`: no file under `project-trajectory/scripts` differs between the base and the first commit, so no kit behaviour changed (the expected result: no kit script changed at all).

## 8. The dry run (Done-when 3)

In a throwaway clone of the branch at `2b2dc5bf4` under `D:/rt1130/dry`
(`git clone --branch maint/wi-1130`, deleted after the run), a scratch script
(`D:/rt1130/dryrun.py`, WI-1030's) set `status = "Accepted"` on SR-253,
LLR-627 to LLR-634 and TC-747 to TC-754, each read `Drafted` first and the
registries re-parsed; then the act's record copy was written by the kit's own
copy step, `baseline_snapshot.copy_live` (the step `intake.py snapshot`
calls), on the clone. The same run on the uncommitted tree before the first
commit (its row text identical) read the same.

- Flips alone: `trace.py --root . --strict` exit 1, seventeen `FINDING
  (acceptance record)` lines (each flipped row absent from, or `Drafted` in,
  the `docs/archive/last_accepted` copy) and no other finding.
- With the record copy (`record copy written:
  docs/archive/last_accepted/docs/requirements/low-level-requirements.toml,
  .../system-requirements.toml, .../docs/test/test-cases.toml`; `left owed:
  none`): exit 0, no `FINDING` line, no warning naming a flipped row (no
  vague word, "such as", passive or extra `shall`), `Traceability: SN=31
  SR=143 LLR=403 TC=483 orphans=0 integrity=0 verified-mechanized=136
  verified-demonstrated=7 verified-vouched=0 budgets=4 budget-findings=0
  components=4 component-findings=0 interfaces=249 interface-findings=0
  ac-advisories=1 paraphrase-advisories=2 domain-advisories=5`;
  `check_trajectory.py --root . --strict` `clean (1127 work item(s), 1006
  done (89%), 37 cancelled, graph acyclic).`

No form finding, so no row text changed after the dry run.
<!-- fig: cmd="python -I D:/rt1130/dryrun.py <clone> flip|copy; python project-trajectory/scripts/trace.py --root <clone> --strict" rev=2b2dc5bf4 -->

## 9. The tests run, with their summary lines

All with the worktree's `.venv/Scripts/python.exe` (Python 3.11.9), `-p
no:cacheprovider`, `--basetemp` under `D:/rt1130/pt/`.

- The six new or strengthened tests on the code first (with the new skill
  text): `6 passed, 24 deselected in 11.42s`.
- The commit set, 12 modules (`tests/test_audit.py`, holding every test
  tagged TC-749, TC-751, TC-753 and TC-754; `tests/test_arch_checks.py`,
  LLR-628's TC-748; the whole-tree `test_import_layers.py`,
  `test_module_size_ratchet.py`, `test_complexity_ratchet.py`,
  `test_dogfood_sync.py`, `test_resync_pack.py`; the skill's
  `test_skills_index.py`, `test_skills_sync.py`,
  `test_skill_materialization.py`; `test_check_resync.py` and
  `test_no_code_row_text.py`), `-n 6`: `201 passed, 1 skipped in 37.33s`.
  No module imports a changed module: no kit script changed.
- `run_menu.py iterate` (13 changed paths against `3ffdf3f22f`): the five
  lints `ok` (`check_resync: OK, 1 shipped path(s) changed; entry anchored
  at 3ffdf3f22...`; `check_docs: OK - 3944 doc(s), 3946 intra-repo link(s),
  0 broken.`; `trace.py --strict` `Traceability: SN=31 SR=143 LLR=403 TC=483
  orphans=0 integrity=0 ...`; `check_trajectory: clean (1127 work item(s),
  1006 done (89%), 37 cancelled, graph acyclic).`), tests `255 passed in
  73.73s (0:01:13)`, `iterate: passed in 74.3s wall.` It left the system
  requirement and test-case registries unmapped ("named by 58 / 46 test
  files: too broad to focus"), so:
- The deeper run over every test module naming a changed registry, the
  skill or its index, with the commit set (88 modules), `-n 6`: `3436
  passed, 2 skipped, 7 warnings in 4031.20s (1:07:11)` (the two skips: "not
  a coverage-measured run" and an empty dogfood parameter set; the warnings
  are `test_evidence_join.py`'s tier advisories on TC-024, TC-025, TC-035,
  TC-036, TC-055, TC-059 and TC-091, none of this row's; the wall time is
  long because another worktree's suite ran beside it).
- The first commit's hook refused once on `ruff format` (one tuple in
  `tests/test_audit.py` wanted splitting); after `ruff format` (formatting
  only), `run_menu.py iterate` again: the five lints `ok`, `255 passed in
  103.99s (0:01:43)`, `iterate: passed in 105.0s wall.`; then the hook
  `RESULT: PASS` and every step `PASS`. Its one WARN,
  `check_dupes_census: ... 4 group(s) / 4 redundant copy/copies / 41
  redundant line(s) vs the stamped baseline 2 / 2 / 32`, measures
  `project-trajectory/scripts/**/*.py`, which this branch does not change,
  so it reads the same at the base.
- `row_text_gate.py --root . --staged` on the staged rows: `ok
  row-text-no-code`.
- The close-out commit's checks: `run_menu.py iterate` (7 changed paths against `2b2dc5bf42`): `no test - the change is records or lint-held state`; the five lints `ok` (`check_docs: OK - 3946 doc(s), 3948 intra-repo link(s), 0 broken.`; `trace.py --strict` `Traceability: SN=31 SR=143 LLR=403 TC=483 orphans=0 integrity=0 ...`; `check_trajectory: clean (1127 work item(s), 1007 done (89%), 37 cancelled, graph acyclic).`); `iterate: passed in 25.6s wall.` Before it, `check_docs.py --root .` on the moved spec: `OK - 3945 doc(s), 3947 intra-repo link(s), 0 broken.`; `check_figures.py --root . --strict` names none of this row's figures; `gen_open_items.py --root . --check` `open-items view up to date.`
<!-- fig: cmd="python -m pytest <the modules listed> -q -n 6 -p no:cacheprovider; python project-trajectory/scripts/run_menu.py iterate" rev="2b2dc5bf4 (its staged tree), 2026-12-08" -->

## 10. Found, not fixed, or worth the coordinator's eye

- **An unresolved import alone keeps the suggestion section.** The
  renderer lists a component's unresolved imports with its unplaced
  endpoints, so a one-module component whose module has an unresolved import,
  and nothing else in the repository, renders the section. LLR-628 names
  "naming with its importer each import that resolves to no one module" in
  its matrix sentence but its leave-out condition names the four clauses the
  brief asked for; "left out only when" is a necessary condition, so the row
  is not contradicted, but no test drives that case and the row does not name
  it. Stating it would add a clause and a TC-748 fixture (an accepted row),
  so it is left for the coordinator.
- **Three code texts still name the old set.** The refusal message in
  `audit_session.critique` ("a critique writes nothing to the requirement and
  architecture registries"), `audit.py`'s module docstring ("a session that
  changed a requirement or architecture registry is refused") and the kit
  README's audit row say less than the guard does. S3 kept code out of this
  row; a candidate for a later text-only change.
