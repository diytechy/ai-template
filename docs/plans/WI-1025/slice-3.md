# WI-1025 slice 3: the record

The third of the five slices the plan ([plan.md](plan.md), section 4) sets
out: the contract-body migration for CMP-006, with the six CMP-008 bodies its
shared design rows bring forward (IF-071, IF-085, IF-171, IF-172, IF-264 and
IF-309, through LLR-058 and LLR-367), IF-075 (its destination LLR-565, the
acceptance model, since WI-1088 merged) and IF-312's cell. Built on
`maint/wi-1025` from trunk at `57a7cbd72` (slice 2 merged and its sitting's
act taken). The spec stays in `docs/work/queued/` until slice 5 (D8); this
file stands in for the Deliverable until then, as slices 1 and 2's records
did. [Slice 2's record](slice-2.md) is this record's model and its section 19
holds the coordinator's rulings this slice inherits; [slice 1's
record](slice-1.md) describes the mechanism: the reader, the generated cell,
the hand-over check and the `call`-form advisory.

## 1. What slice 3 did

Each of the 96 bodies was split into clauses and each clause classed by the
plan's method (section 3.2), as slice 2 did: **F**, the form, stays in the
body and its cell is generated from it; **S**, a binding name, stays in the
module's docstring outside the body; **C**, commentary, leaves the body (kept
as plain prose where it helps a reader); **B**, behaviour, takes one
disposition: **M** (the constraining row states it; the row's words are
quoted), **E** (another row states it; quoted), **A-T** (written into the
row, a test its case names already driving it, an untagged test taking the
case's tag), **A-N** (written into the row, with a new test shown red against
a one-line breakage), **X** (false of the code: dropped, the code's real
behaviour stated beside it, listed for the coordinator) or **D7** (proposed
to the coordinator as a docstring exception, kept as plain prose outside the
body "pending the coordinator's ruling"; section 15 batches them).

Every crossing `call` form is now `request: ...; answer: ...` naming no
symbol, and the 8 internal `call` rows take the same shape (D10); every slice
3 cell is its body's form, written by the kit's one cell writer. The
regeneration command rewrites every stale cell, so, as in slice 2, each
group's cells were written through the same writer (`arch_tags.write_cells`
over `contract_home.forms_regen`, the scratch driver `regen3.py`) for that
group's interfaces alone, in the commit that changes their bodies. IF-312 is
the one `Accepted` interface row: its cell's change is owed to the acceptance
record (section 13).

**Every touched row settled in its group.** As the brief asks, each row a
group amends carries its whole clause-to-test table in that group's section
(old and new clauses), and each clause no test drove was driven there by a
new test, or cut as CLARITY (a purpose, a rationale, a convention, a fact
about this repository: each cut listed for the coordinator), or, where the
code does not meet it, brought back with its text unchanged (section 16).

**The commits.** One per group of constraining rows. The groups are the
components of the graph joining each body to its constraining rows at the
base, so every row the slice amends is amended in exactly one commit with
every body it constrains; group 7 also carries the one E row it amends
outside the graph (LLR-236) and LLR-239, which states a group 7 clause
though it constrains a group 8 body.

| Group | Bodies | Constraining rows | Rows amended |
|---|---|---|---|
| 1. The spine's carrier | IF-021, IF-102, IF-104, IF-105, IF-106, IF-107, IF-108, IF-109, IF-110, IF-111, IF-112, IF-114, IF-118, IF-119, IF-120, IF-122, IF-133, IF-161, IF-178, IF-270 | LLR-166 | none |
| 2. The carrier and vocabulary migrations and the spine's authoring rules | IF-103, IF-312, IF-051, IF-325, IF-059, IF-023 | LLR-165, LLR-407, LLR-531, LLR-369, LLR-393, LLR-071, LLR-388 | none |
| 3. The traceability check | IF-001, IF-042, IF-075, IF-089, IF-101, IF-141, IF-145, IF-146, IF-166, IF-233 | LLR-001, LLR-002, LLR-565, LLR-362, LLR-363, LLR-526, LLR-183, LLR-263 | LLR-001, LLR-002, LLR-362, LLR-565 |
| 4. Readiness, the schedule, the review set and the derived stage | IF-054, IF-071, IF-073, IF-085, IF-171, IF-172, IF-176, IF-264, IF-265, IF-309, IF-310, IF-311, IF-050, IF-165 | LLR-058, LLR-288, LLR-299, LLR-367, LLR-186 | LLR-058 |
| 5. The trajectory check and the work-item converter | IF-009, IF-024, IF-056, IF-082, IF-083, IF-084, IF-078, IF-079, IF-092, IF-159, IF-177 | LLR-034, LLR-035, LLR-136, LLR-160 | LLR-034 |
| 6. The architecture map, the interface registry and plan coverage | IF-010, IF-025, IF-150, IF-057, IF-060, IF-152, IF-153, IF-132, IF-131, IF-316 | LLR-023, LLR-069, LLR-078, LLR-365, LLR-397 | LLR-023, LLR-069 |
| 7. The assumption and frame rules, authority, held status, secret classes and absolute terms | IF-190, IF-201, IF-216, IF-231, IF-200, IF-208, IF-226, IF-180, IF-195, IF-196, IF-314, IF-252 | LLR-219, LLR-223, LLR-238, LLR-243, LLR-244, LLR-233, LLR-250, LLR-252, LLR-240, LLR-213, LLR-249, LLR-205, LLR-274 | LLR-219, LLR-233, LLR-238, LLR-250, LLR-252, LLR-205; LLR-236 (an E row) and LLR-239 (a group 8 row stating a group 7 clause) |
| 8. The acceptance record and the baseline snapshot | IF-091, IF-129, IF-123, IF-124, IF-125, IF-126, IF-217, IF-220 | LLR-158, LLR-359, LLR-173, LLR-245, LLR-271, LLR-273, LLR-239, LLR-361, LLR-534 | LLR-158, LLR-173, LLR-361, LLR-534 |
| 9. Observations and retirement | IF-214, IF-315, IF-215, IF-257, IF-258 | LLR-234, LLR-235, LLR-286 | LLR-234, LLR-235 |

**The population at the base** (re-measured at `57a7cbd72`, matching the
brief's figures and the plan's for slice 3, with IF-075's destination now
resolved): 96 bodies, 90 owned by CMP-006 (IF-075 and IF-312 among them) and
6 brought forward from CMP-008; 75,603 characters, 400 sentences; 54
crossing `call` rows and 8 internal ones; 55 constraining design rows, all
`Accepted`. At the base 163 cells were stale, the 96 here among them.
<!-- fig: cmd="m3.py (a scratch driver over contract_home.surface_bodies, contract_home.effective_contracts and tomllib) at the worktree" rev="57a7cbd72" -->

**How the groups were prepared.** Each group's classification, its row and
case text, its clause-to-test tables and its new tests were drafted in
scratch by a sub-pass of this builder working on one group, which edited
nothing in the repository and checked its package with the scratch driver
`check3.py` (the mechanical checks of section 10, run over the package's
edits in memory). This builder reviewed each package, applied it, ran its
breakages and its tests, and committed it.

## 2. Group 1: the spine's carrier

### 2.1 The bodies

#### IF-021 (file, CMP-006; LLR-166) in `docs/requirements/README.md`

Old body:

    the requirement spine as one joinable registry set. One
    id-keyed TOML file per tier, one table per row (`[requirement.SR-137]` and
    its siblings), where the id is the TABLE KEY — so a duplicate id is a decode
    error, a refs cell is a typed array rather than a split string, and an unset
    cell is an absent key rather than an empty one. Rows are handed back under
    the registries' own column names, and a `-000` example row is inert. The
    tiers join by id into the traceability graph, together with the off-spine
    registries kept beside them.

New form (the generated cell, joined): the requirement spine: one id-keyed TOML file per tier, one table per row inside the tier's table, the row's id its table key; a reference cell a typed array; an unset cell an absent key

| Clause | Class | Disposition |
|---|---|---|
| "the requirement spine as one joinable registry set." | F | stays: the form |
| "One id-keyed TOML file per tier, one table per row (`[requirement.SR-137]` and its siblings), where the id is the TABLE KEY" | F | stays: the form; the example table's name, which carries an id, leaves the form |
| "— so a duplicate id is a decode error," | B | M, LLR-166: "so an id written twice does not parse" |
| "a refs cell is a typed array rather than a split string," | F | stays: the form |
| "and an unset cell is an absent key rather than an empty one." | F | stays: the form |
| "Rows are handed back under the registries' own column names," | B | M, LLR-166: "It presents every row under TODAY'S COLUMN NAMES through one column map" |
| "and a `-000` example row is inert." | B | M, LLR-166: "with every example row unless the caller asks for them left out" |
| "The tiers join by id into the traceability graph," | B | E, LLR-001: "the join of needs, requirements, design rows and test cases" |
| "together with the off-spine registries kept beside them." | B | E, LLR-005: "Resolves each PB row's Refs to a real SR or LLR id" |

#### IF-102 (call, CMP-006; LLR-166) in `project-trajectory/scripts/spine_carrier.py`

Old body:

    the carrier's whole read surface, as trace.py imports it — and
    as the spine readers that JOINED it read it rather than each restating the
    vocabulary: acceptance_record, check_trajectory, gen_arch_map,
    plan_coverage, spine_rules, traj_status through check_trajectory's module
    attribute, check_test_first, rejudge, and retire. SPINE_TABLE maps an id
    column to its TOML tier table
    (SR-ID -> requirement, LLR-ID -> design, TC-ID -> test) and SPINE_COLUMN
    maps a carrier key to today's column name. rows_from_text(text, id_col,
    carrier) returns {id: row} under those names, or None — never {} — when a
    TOML text does not parse (the file-order, duplicates-kept read is the
    model registry's own row). stem(rel) strips the suffix and carriers(rel)
    names both suffixed paths, for an applicability test that has to span the
    cutover commit. resolve(path) returns the live carrier file and
    RAISES when a stem exists under both, rather than resolving by precedence;
    load(path, id_col) returns rows in file order, the shape csv.DictReader
    returns, [] when the registry is absent and SystemExit when it exists and
    will not parse, or when a requirement tier's row sets a key the tier does
    not declare (`declared=False` reads the approval snapshot without that
    rule). status_cells(text, tables=None) returns {row id: status}
    for every row of every table of a TOML text (or of the named tables only)
    that carries a `status` cell, or None when it does not parse. The `-000`
    example filter is NOT applied here.

New form (the generated cell, joined): request: a registry's path under either carrier suffix with its tier's id column, or a registry's text with its id column and the carrier it was read under, or a TOML text and the tables to read, or a registry's path alone, or an id column or a carrier key; answer: the live registry's rows in file order under today's column names, its example rows kept unless asked to leave them out, none when it is absent, refused naming the file when it will not parse, a cell breaks the carrier's rules, or a requirement tier's row sets a key the tier does not declare unless asked to read without that rule; the text's rows keyed by id, example rows kept, or none when TOML text does not parse; each row's id with its status across every table or the tables named, or none when the text does not parse; the live carrier file, or none when neither carrier exists, refused when both do; the path less its carrier suffix and both carrier paths it can appear under; the tier table an id column is read from and the column name a carrier key is presented under

| Clause | Class | Disposition |
|---|---|---|
| "the carrier's whole read surface," | C | leaves the body; what the seam is |
| "as trace.py imports it — and as the spine readers that JOINED it read it rather than each restating the vocabulary: acceptance_record, check_trajectory, gen_arch_map, plan_coverage, spine_rules, traj_status through check_trajectory's module attribute, check_test_first, rejudge, and retire." | C | leaves the body; who calls it (the row's requestors cell names the components) |
| "SPINE_TABLE" | S | a binding name: docstring prose outside the body |
| "maps an id column to its TOML tier table (SR-ID -> requirement, LLR-ID -> design, TC-ID -> test)" | B | M, LLR-166: "The table a tier is read from is keyed on the tier's ID COLUMN, not on a path" |
| "and SPINE_COLUMN" | S | a binding name: docstring prose outside the body |
| "maps a carrier key to today's column name." | B | M, LLR-166: "It presents every row under TODAY'S COLUMN NAMES through one column map" |
| "rows_from_text(text, id_col, carrier)" | S | a binding name: docstring prose outside the body |
| "returns {id: row} under those names," | B | M, LLR-166: "A registry's text read at a revision gives its rows keyed by id" |
| "or None — never {} — when a TOML text does not parse" | B | M, LLR-166: "and gives none at all, never an empty set, when TOML text does not parse" |
| "(the file-order, duplicates-kept read is the model registry's own row)." | C | leaves the body; a pointer to another interface's form |
| "stem(rel) strips the suffix and carriers(rel) names both suffixed paths," | B | M, LLR-166: "The reader also gives a registry's path less its carrier suffix and BOTH carrier paths it can appear under" |
| "for an applicability test that has to span the cutover commit." | C | leaves the body; a purpose |
| "resolve(path) returns the live carrier file" | B | M, LLR-166: "A registry named under either suffix resolves to its live carrier file, over the row carriers (TOML or CSV)" |
| "and RAISES when a stem exists under both, rather than resolving by precedence;" | B | M, LLR-166: "and is REFUSED, rather than picked by precedence, when both exist" |
| "load(path, id_col) returns rows in file order, the shape csv.DictReader returns," | B | M, LLR-166: "The live loader returns a registry's rows in file order, the shape a CSV dictionary reader returns" |
| "[] when the registry is absent" | B | M, LLR-166: "it returns no rows when the registry is absent" |
| "and SystemExit when it exists and will not parse," | B | M, LLR-166: "and refuses, naming the file, when the file exists and will not parse" |
| "or when a requirement tier's row sets a key the tier does not declare" | B | M, LLR-166: "and so is a requirement tier's undeclared key" |
| "(`declared=False` reads the approval snapshot without that rule)." | B | E, LLR-404: "The approval snapshot's copy is read without the rule" |
| "status_cells(text, tables=None) returns {row id: status} for every row of every table of a TOML text (or of the named tables only) that carries a `status` cell," | B | M, LLR-166: "A TOML text's status cells are read as the id and status of each row that carries one, across every table or across the tables named" |
| "or None when it does not parse." | B | M, LLR-166: "and as none when the text does not parse" |
| "The `-000` example filter is NOT applied here." | B | M, LLR-166: "under the same names with the example rows kept" |

#### IF-104 (call, CMP-006; LLR-166) in `project-trajectory/scripts/spine_carrier.py`

Old body:

    check_doc_refs reads the spine through resolve() and load()
    for its Evidence-class pointer scan. resolve() is asked first, so an absent
    tier SKIPs cleanly instead of reporting every pointer in it as dangling;
    load() then hands back the TC and LLR rows under today's column names
    (Evidence, TestRefs) whichever carrier is live, and raises rather than
    returning [] on a registry that exists and will not parse.

New form (the generated cell, joined): request: a spine registry's path under either carrier suffix and its tier's id column; answer: the live carrier file, or none when neither carrier exists, refused when both do; then the registry's rows in file order under today's column names, none when it is absent, refused naming the file when it will not parse or a cell breaks the carrier's rules, example rows included

| Clause | Class | Disposition |
|---|---|---|
| "check_doc_refs reads the spine" | C | leaves the body; who calls it and for what; the requestor's own use of the answer, not a promise of this seam |
| "through resolve() and load()" | S | a binding name: docstring prose outside the body |
| "for its Evidence-class pointer scan." | C | leaves the body; who calls it and for what; the requestor's own use of the answer, not a promise of this seam |
| "resolve() is asked first, so an absent tier SKIPs cleanly instead of reporting every pointer in it as dangling;" | C | leaves the body; the requestor's own behaviour (it skips a tier the carrier answers absent); no row states it, and it is no promise of this seam |
| "load() then hands back the TC and LLR rows under today's column names (Evidence, TestRefs)" | B | M, LLR-166: "It presents every row under TODAY'S COLUMN NAMES through one column map" |
| "whichever carrier is live," | B | M, LLR-166: "A registry named under either suffix resolves to its live carrier file, over the row carriers (TOML or CSV)" |
| "and raises rather than returning [] on a registry that exists and will not parse." | B | M, LLR-166: "and refuses, naming the file, when the file exists and will not parse" |

#### IF-105 (call, CMP-006; LLR-166) in `project-trajectory/scripts/spine_carrier.py`

Old body:

    check_flows needs id UNIVERSES, not cells. load(path, id_col)
    supplies the SR/LLR/SN/TC keys a runtime-flow diagram's citations are
    validated against — under TOML an id is the table key, so this is the one
    consumer that needs no column vocabulary at all — and
    resolve(path, NEED_CARRIERS) says which need carrier is live, so a
    markdown-era needs registry is still found.

New form (the generated cell, joined): request: a spine registry's path under either carrier suffix and its tier's id column, or the needs registry's path with the need carriers; answer: the registry's rows in file order under today's column names, none when it is absent, refused naming the file when it will not parse or a cell breaks the carrier's rules, example rows included; or the live need carrier file, or none when neither exists, refused when both do

| Clause | Class | Disposition |
|---|---|---|
| "check_flows needs id UNIVERSES, not cells." | C | leaves the body; who calls it and for what; the requestor's own use of the answer, not a promise of this seam |
| "load(path, id_col)" | S | a binding name: docstring prose outside the body |
| "supplies the SR/LLR/SN/TC keys a runtime-flow diagram's citations are validated against" | C | leaves the body; who calls it and for what; the requestor's own use of the answer, not a promise of this seam; the need ids come from the resolved needs file, not the loader |
| "— under TOML an id is the table key, so this is the one consumer that needs no column vocabulary at all —" | C | leaves the body; commentary |
| "and resolve(path, NEED_CARRIERS)" | S | a binding name: docstring prose outside the body |
| "says which need carrier is live," | B | M, LLR-166: "or, when the caller asks, the need carriers (TOML or markdown)" |
| "so a markdown-era needs registry is still found." | C | leaves the body; a purpose |

#### IF-106 (call, CMP-006; LLR-166) in `project-trajectory/scripts/spine_carrier.py`

Old body:

    gen_okf exports the SR, LLR, TC and IF tiers through load()
    and the need tier through needs_for_root(root), which folds each need onto
    the core four with the `-000` examples dropped and the rows id-sorted.
    resolve(), stem(), CARRIERS and NEED_CARRIERS give each emitted source
    pointer the live carrier's own suffix, so a bundle file names the registry
    that exists rather than the one the migration is heading for.

New form (the generated cell, joined): request: a registry's path under either carrier suffix and its tier's id column, a registry's path with the row or the need carriers, or the repository root; answer: the registry's rows in file order under today's column names, none when it is absent, refused naming the file when it will not parse or a cell breaks the carrier's rules, example rows included; the live carrier file, or none when neither carrier exists, refused when both do; the path less its carrier suffix; every need folded onto its id and four core cells, the example need left out, markdown emphasis stripped, in id order

| Clause | Class | Disposition |
|---|---|---|
| "gen_okf exports the SR, LLR, TC and IF tiers" | C | leaves the body; who calls it and for what; the requestor's own use of the answer, not a promise of this seam |
| "through load()" | S | a binding name: docstring prose outside the body |
| "and the need tier through needs_for_root(root)," | S | a binding name: docstring prose outside the body |
| "which folds each need onto the core four" | B | M, LLR-166: "A need folded for a renderer is its id and its four core cells" |
| "with the `-000` examples dropped and the rows id-sorted." | B | M, LLR-166: "leave out the example need, strip markdown emphasis from each cell and come in id order" |
| "resolve(), stem(), CARRIERS and NEED_CARRIERS" | S | a binding name: docstring prose outside the body |
| "give each emitted source pointer the live carrier's own suffix," | B | M, LLR-166: "The reader also gives a registry's path less its carrier suffix and BOTH carrier paths it can appear under" |
| "so a bundle file names the registry that exists rather than the one the migration is heading for." | C | leaves the body; who calls it and for what; the requestor's own use of the answer, not a promise of this seam |

#### IF-107 (call, CMP-006; LLR-166) in `project-trajectory/scripts/spine_carrier.py`

Old body:

    gen_release_checklist groups the SR, TC, LLR and IF rows it
    lists by phase through load(), and reads the need tier through
    folded_needs(). Phase arrives as an int from the TOML carrier and as a
    string from CSV; value_to_cell renders both to the same cell text, so the
    grouping is identical either side of the carrier cutover.

New form (the generated cell, joined): request: a registry's path under either carrier suffix and its tier's id column, or the needs registry's path; answer: the registry's rows in file order under today's column names, none when it is absent, refused naming the file when it will not parse or a cell breaks the carrier's rules, example rows included, each cell the text the legacy carrier held, an integer phase among them; every need folded onto its id and four core cells, the example need left out, markdown emphasis stripped, in id order

| Clause | Class | Disposition |
|---|---|---|
| "gen_release_checklist groups the SR, TC, LLR and IF rows it lists by phase" | C | leaves the body; who calls it and for what; the requestor's own use of the answer, not a promise of this seam |
| "through load()," | S | a binding name: docstring prose outside the body |
| "and reads the need tier through folded_needs()." | S | a binding name: docstring prose outside the body |
| "Phase arrives as an int from the TOML carrier and as a string from CSV; value_to_cell renders both to the same cell text," | B | M, LLR-166: "so a value the TOML carrier types, an integer phase among them, reads as the text the legacy carrier held" |
| "so the grouping is identical either side of the carrier cutover." | C | leaves the body; a consequence for the requestor |

#### IF-108 (call, CMP-006; LLR-166) in `project-trajectory/scripts/spine_carrier.py`

Old body:

    plan_briefs reads the system-requirements and interfaces
    registries through load(root / rel, id_col) — the rows a dual-plan planning
    brief embeds VERBATIM. They arrive in file order under today's column names
    under either carrier; an absent registry is [], and one that exists and
    will not parse raises instead of quietly narrowing what the planner is told.

New form (the generated cell, joined): request: the system-requirement or interface registry's path under either carrier suffix, its tier's id column, and whether its example rows are kept; answer: the registry's rows in file order under today's column names, none when it is absent, refused naming the file when it will not parse or a cell breaks the carrier's rules

| Clause | Class | Disposition |
|---|---|---|
| "plan_briefs reads the system-requirements and interfaces registries" | C | leaves the body; who calls it and for what; the requestor's own use of the answer, not a promise of this seam |
| "through load(root / rel, id_col)" | S | a binding name: docstring prose outside the body |
| "— the rows a dual-plan planning brief embeds VERBATIM." | C | leaves the body; who calls it and for what; the requestor's own use of the answer, not a promise of this seam |
| "They arrive in file order under today's column names" | B | M, LLR-166: "The live loader returns a registry's rows in file order, the shape a CSV dictionary reader returns" |
| "under either carrier;" | B | M, LLR-166: "A registry named under either suffix resolves to its live carrier file, over the row carriers (TOML or CSV)" |
| "an absent registry is []," | B | M, LLR-166: "it returns no rows when the registry is absent" |
| "and one that exists and will not parse raises" | B | M, LLR-166: "and refuses, naming the file, when the file exists and will not parse" |
| "instead of quietly narrowing what the planner is told." | C | leaves the body; a rationale |

#### IF-109 (call, CMP-006; LLR-166) in `project-trajectory/scripts/spine_carrier.py`

Old body:

    agent_brief reads SR and TC rows through load() for two
    purposes at once — the SR VerificationMethod cell decides whether a critique
    round is owed, and SR/TC prose is lifted verbatim into the session brief.
    Both take the same rows under the same column names, so a gate decision and
    the brief beside it can never be drawn from different vocabularies;
    agent_loop re-exports the behavior surface.

New form (the generated cell, joined): request: the system-requirement or test-case registry's path under either carrier suffix and its tier's id column; answer: the registry's rows in file order under today's column names, none when it is absent, refused naming the file when it will not parse or a cell breaks the carrier's rules, example rows included

| Clause | Class | Disposition |
|---|---|---|
| "agent_brief reads SR and TC rows" | C | leaves the body; who calls it and for what; the requestor's own use of the answer, not a promise of this seam |
| "through load()" | S | a binding name: docstring prose outside the body |
| "for two purposes at once —" | C | leaves the body; who calls it and for what; the requestor's own use of the answer, not a promise of this seam |
| "the SR VerificationMethod cell decides whether a critique round is owed," | B | E, LLR-048: "Only a Critique-scoped build schedules the session" |
| "and SR/TC prose is lifted verbatim into the session brief." | C | leaves the body; who calls it and for what; the requestor's own use of the answer, not a promise of this seam |
| "Both take the same rows under the same column names," | B | M, LLR-166: "It presents every row under TODAY'S COLUMN NAMES through one column map" |
| "so a gate decision and the brief beside it can never be drawn from different vocabularies;" | C | leaves the body; a rationale |
| "agent_loop re-exports the behavior surface." | C | leaves the body; who re-exports the requestor's surface |

#### IF-110 (call, CMP-006; LLR-166) in `project-trajectory/scripts/spine_carrier.py`

Old body:

    the unified mint reads the LLR, TC, IF, CMP and open-item
    registries through load() to decide what already exists before it places a
    new row; resolve(), stem(), CARRIERS and NEED_CARRIERS name the live
    carrier of each registry it reports on, and SPINE_TABLE names a tier's TOML
    table. This is the READ half of a read-modify-write — the mint also writes
    Status back — so the carrier must answer the read and the write about the
    same file.

New form (the generated cell, joined): request: a registry's path under either carrier suffix and its tier's id column, a registry's path with the row or the need carriers, or a tier's id column; answer: the registry's rows in file order under today's column names, none when it is absent, refused naming the file when it will not parse or a cell breaks the carrier's rules, example rows included; the live carrier file, or none when neither carrier exists, refused when both do; the path less its carrier suffix; the table the tier is read from

| Clause | Class | Disposition |
|---|---|---|
| "the unified mint reads the LLR, TC, IF, CMP and open-item registries" | C | leaves the body; who calls it and for what; the requestor's own use of the answer, not a promise of this seam |
| "through load()" | S | a binding name: docstring prose outside the body |
| "to decide what already exists before it places a new row;" | C | leaves the body; who calls it and for what; the requestor's own use of the answer, not a promise of this seam |
| "resolve(), stem(), CARRIERS and NEED_CARRIERS" | S | a binding name: docstring prose outside the body |
| "name the live carrier of each registry it reports on," | B | M, LLR-166: "A registry named under either suffix resolves to its live carrier file, over the row carriers (TOML or CSV)" |
| "and SPINE_TABLE" | S | a binding name: docstring prose outside the body |
| "names a tier's TOML table." | B | M, LLR-166: "The table a tier is read from is keyed on the tier's ID COLUMN, not on a path" |
| "This is the READ half of a read-modify-write — the mint also writes Status back —" | C | leaves the body; who calls it and for what; the requestor's own use of the answer, not a promise of this seam |
| "so the carrier must answer the read and the write about the same file." | C | leaves the body; a rationale |

#### IF-111 (call, CMP-006; LLR-166) in `project-trajectory/scripts/spine_carrier.py`

Old body:

    traj_parse renders the dashboard's need tier from
    needs_for_root(root) — folded onto the core four, `-000` rows dropped,
    id-sorted, markdown emphasis stripped — and its row and off-spine tiers
    from load(root / rel, col). The fold has one home here, so two renderers
    cannot disagree about which needs exist.

New form (the generated cell, joined): request: the repository root, or a registry's path under either carrier suffix, its tier's id column and whether its example rows are kept; answer: every need folded onto its id and four core cells, the example need left out, markdown emphasis stripped, in id order; the registry's rows in file order under today's column names, none when it is absent, refused naming the file when it will not parse or a cell breaks the carrier's rules

| Clause | Class | Disposition |
|---|---|---|
| "traj_parse renders the dashboard's need tier" | C | leaves the body; who calls it and for what; the requestor's own use of the answer, not a promise of this seam |
| "from needs_for_root(root) —" | S | a binding name: docstring prose outside the body |
| "folded onto the core four," | B | M, LLR-166: "A need folded for a renderer is its id and its four core cells" |
| "`-000` rows dropped, id-sorted, markdown emphasis stripped —" | B | M, LLR-166: "leave out the example need, strip markdown emphasis from each cell and come in id order" |
| "and its row and off-spine tiers" | C | leaves the body; who calls it and for what; the requestor's own use of the answer, not a promise of this seam |
| "from load(root / rel, col)." | S | a binding name: docstring prose outside the body |
| "The fold has one home here, so two renderers cannot disagree about which needs exist." | C | leaves the body; a rationale |

#### IF-112 (call, CMP-006; LLR-166) in `project-trajectory/scripts/spine_carrier.py`

Old body:

    check_docs holds the root README to the need tier through
    needs_or_refuse(path, text) and is_draft_need(need): the Must/Should
    coverage floor reads each need's own priority and status fields rather than
    a table's header text, under the carrier the file's suffix names, and a
    `.toml` file that does not parse refuses the run naming the file rather
    than reading as markdown. resolve(path, NEED_CARRIERS) decides whether there
    is a registry to hold the README to at all. The same module reads the
    open-items registry through resolve() and load() for its deferred-decision
    detector. Existence checking of cited ids stays check_docs' own whole-file
    scrape; only the floor and the open-items read cross this seam.

New form (the generated cell, joined): request: a needs registry's path with the need carriers, its text with the path that names its carrier, one need, or the open-items registry's path under either carrier suffix; answer: the live carrier file, or none when neither carrier exists, refused when both do; every need of the text read under the carrier its path's suffix names, refused naming the file when that carrier is TOML and will not parse or is no need carrier; whether the need is drafted; the open-items registry's rows in file order under today's column names, example rows included, none when it is absent, refused naming the file when it will not parse or a cell breaks the carrier's rules

| Clause | Class | Disposition |
|---|---|---|
| "check_docs holds the root README to the need tier" | C | leaves the body; who calls it and for what; the requestor's own use of the answer, not a promise of this seam |
| "through needs_or_refuse(path, text) and is_draft_need(need):" | S | a binding name: docstring prose outside the body |
| "the Must/Should coverage floor" | B | E, LLR-012: "or leaving one of its Must or Should needs uncited" |
| "reads each need's own priority and status fields rather than a table's header text," | C | leaves the body; how the requestor reads the answer; the need's fields are the answer's form |
| "under the carrier the file's suffix names," | B | E, LLR-277: "needs_or_refuse(path, text) takes the carrier from the path's suffix" |
| "and a `.toml` file that does not parse refuses the run naming the file rather than reading as markdown." | B | E, LLR-277: "turns that into a refusal naming the file" |
| "resolve(path, NEED_CARRIERS)" | S | a binding name: docstring prose outside the body |
| "decides whether there is a registry to hold the README to at all." | B | M, LLR-166: "or, when the caller asks, the need carriers (TOML or markdown)" |
| "The same module reads the open-items registry" | C | leaves the body; who calls it and for what; the requestor's own use of the answer, not a promise of this seam |
| "through resolve() and load()" | S | a binding name: docstring prose outside the body |
| "for its deferred-decision detector." | C | leaves the body; who calls it and for what; the requestor's own use of the answer, not a promise of this seam |
| "Existence checking of cited ids stays check_docs' own whole-file scrape; only the floor and the open-items read cross this seam." | C | leaves the body; what does not cross the seam |

#### IF-114 (call, CMP-006; LLR-166) in `project-trajectory/scripts/spine_carrier.py`

Old body:

    adjudicate_brief lists an evidence-gap brief's cases from
    load(root / rel, id_col): the TC rows (Verifies, Status, Method, Expected,
    Evidence) and the SR Requirement / LLR Detail text naming the obligation
    each case covers. Every cell it lists is REQUIRED — a row missing one
    refuses rather than rendering a dash. Read-only: nothing on this seam
    writes a registry.

New form (the generated cell, joined): request: a test-case, system-requirement or design-row registry's path under either carrier suffix and its tier's id column; answer: the registry's rows in file order under today's column names, none when it is absent, refused naming the file when it will not parse or a cell breaks the carrier's rules, example rows included

| Clause | Class | Disposition |
|---|---|---|
| "adjudicate_brief lists an evidence-gap brief's cases" | C | leaves the body; who calls it and for what; the requestor's own use of the answer, not a promise of this seam |
| "from load(root / rel, id_col):" | S | a binding name: docstring prose outside the body |
| "the TC rows (Verifies, Status, Method, Expected, Evidence) and the SR Requirement / LLR Detail text naming the obligation each case covers." | B | E, LLR-167: "joins each finding to its test case's method, expected and evidence cells and to the requirement or design text its targets name" |
| "Every cell it lists is REQUIRED — a row missing one refuses rather than rendering a dash." | B | E, LLR-167: "a test case missing a listed cell" |
| "Read-only: nothing on this seam writes a registry." | B | M, LLR-166: "the only files it touches are the registries it resolves and reads" |

#### IF-118 (call, CMP-006; LLR-166) in `project-trajectory/scripts/spine_carrier.py`

Old body:

    the operator decision view reads docs/requirements/open-items
    through resolve() and load(), so it answers whichever carrier is live and
    the rows arrive under today's column names. load() returns [] only when the
    registry is genuinely absent and raises on one that exists and will not
    parse, so an unreadable decision queue can never be published as "0 pending
    decisions".

New form (the generated cell, joined): request: the open-items registry's path under either carrier suffix; answer: the live carrier file, or none when neither carrier exists, refused when both do; then the registry's rows in file order under today's column names, none when it is absent, refused naming the file when it will not parse or a cell breaks the carrier's rules, example rows included

| Clause | Class | Disposition |
|---|---|---|
| "the operator decision view reads docs/requirements/open-items" | C | leaves the body; who calls it and for what; the requestor's own use of the answer, not a promise of this seam |
| "through resolve() and load()," | S | a binding name: docstring prose outside the body |
| "so it answers whichever carrier is live" | B | M, LLR-166: "A registry named under either suffix resolves to its live carrier file, over the row carriers (TOML or CSV)" |
| "and the rows arrive under today's column names." | B | M, LLR-166: "It presents every row under TODAY'S COLUMN NAMES through one column map" |
| "load() returns [] only when the registry is genuinely absent" | B | M, LLR-166: "it returns no rows when the registry is absent" |
| "and raises on one that exists and will not parse," | B | M, LLR-166: "and refuses, naming the file, when the file exists and will not parse" |
| "so an unreadable decision queue can never be published as "0 pending decisions"." | C | leaves the body; a consequence for the requestor |

#### IF-119 (call, CMP-006; LLR-166) in `project-trajectory/scripts/spine_carrier.py`

Old body:

    agent_route reads the model registry docs/agents through
    resolve() and rows_seq_from_text(text, id_col, carrier), so a pair row
    arrives under today's column names whichever carrier is live; the CSV
    branch keeps its own declared-header check, which TOML answers as a decode
    failure instead. An unparseable registry is an ERROR here, never an empty
    routing pool. The `# tag-rank:` line the router parses survives as an
    ordinary TOML comment.

New form (the generated cell, joined): request: the model registry's path under either carrier suffix, then its text with its id column and the carrier it was read under; answer: the live carrier file, or none when neither carrier exists, refused when both do; then the text's rows in file order under today's column names, duplicates and example rows kept, or none when TOML text does not parse

| Clause | Class | Disposition |
|---|---|---|
| "agent_route reads the model registry docs/agents" | C | leaves the body; who calls it and for what; the requestor's own use of the answer, not a promise of this seam |
| "through resolve() and rows_seq_from_text(text, id_col, carrier)," | S | a binding name: docstring prose outside the body |
| "so a pair row arrives under today's column names" | B | M, LLR-166: "It presents every row under TODAY'S COLUMN NAMES through one column map" |
| "whichever carrier is live;" | B | M, LLR-166: "A registry named under either suffix resolves to its live carrier file, over the row carriers (TOML or CSV)" |
| "the CSV branch keeps its own declared-header check, which TOML answers as a decode failure instead." | C | leaves the body; the requestor's own check; no promise of this seam |
| "An unparseable registry is an ERROR here," | C | leaves the body; the requestor's own refusal |
| "never an empty routing pool." | B | M, LLR-166: "and gives none at all, never an empty set, when TOML text does not parse" |
| "The `# tag-rank:` line the router parses survives as an ordinary TOML comment." | C | leaves the body; a fact about TOML and the requestor |

#### IF-120 (call, CMP-006; LLR-166) in `project-trajectory/scripts/spine_carrier.py`

Old body:

    trunk_step asks the carrier one question — resolve(path):
    which carrier of a registry is live — as the applicability predicate for
    its components and open-items freshness steps. None means the registry is
    absent and the step is inapplicable; a stem present under both carriers
    raises rather than being resolved by precedence.

New form (the generated cell, joined): request: a registry's path under either carrier suffix; answer: the live carrier file, or none when neither carrier exists, refused when both do

| Clause | Class | Disposition |
|---|---|---|
| "trunk_step asks the carrier one question —" | C | leaves the body; who calls it and for what; the requestor's own use of the answer, not a promise of this seam |
| "resolve(path):" | S | a binding name: docstring prose outside the body |
| "which carrier of a registry is live —" | B | M, LLR-166: "A registry named under either suffix resolves to its live carrier file, over the row carriers (TOML or CSV)" |
| "as the applicability predicate for its components and open-items freshness steps." | C | leaves the body; who calls it and for what; the requestor's own use of the answer, not a promise of this seam |
| "None means the registry is absent" | B | M, LLR-166: "it resolves to none when neither exists" |
| "and the step is inapplicable;" | C | leaves the body; the requestor's own behaviour; no promise of this seam |
| "a stem present under both carriers raises rather than being resolved by precedence." | B | M, LLR-166: "and is REFUSED, rather than picked by precedence, when both exist" |

#### IF-122 (call, CMP-006; LLR-166) in `project-trajectory/scripts/spine_carrier.py`

Old body:

    check_need_form scans the need tier through load_needs(path),
    with resolve(path, NEED_CARRIERS) as its presence test, so it reads
    whichever of TOML or legacy markdown is live. Three outcomes stay distinct:
    an unreadable carrier REFUSES loudly (SystemExit), a registry present but
    yielding zero scannable need cells is VACUOUS, and an absent registry is
    the pre-scaffold clean skip.

New form (the generated cell, joined): request: the needs registry's path under either need carrier suffix; answer: every need with its fields, read through whichever need carrier is live, none when the registry is absent, refused naming the file when a TOML carrier will not parse; the live need carrier file, or none when neither exists, refused when both do

| Clause | Class | Disposition |
|---|---|---|
| "check_need_form scans the need tier" | C | leaves the body; who calls it and for what; the requestor's own use of the answer, not a promise of this seam |
| "through load_needs(path), with resolve(path, NEED_CARRIERS)" | S | a binding name: docstring prose outside the body |
| "as its presence test," | C | leaves the body; who calls it and for what; the requestor's own use of the answer, not a promise of this seam |
| "so it reads whichever of TOML or legacy markdown is live." | B | M, LLR-166: "The need tier is read through whichever need carrier is live" |
| "Three outcomes stay distinct: an unreadable carrier REFUSES loudly (SystemExit)," | B | M, LLR-166: "and a refusal naming the file when a TOML carrier exists and will not parse" |
| "a registry present but yielding zero scannable need cells is VACUOUS," | B | E, LLR-170: "A registry that is PRESENT but yields zero scannable need cells" |
| "and an absent registry is the pre-scaffold clean skip." | B | E, LLR-170: "an absent registry stays the pre-scaffold clean skip" |

#### IF-133 (call, CMP-006; LLR-166) in `project-trajectory/scripts/spine_carrier.py`

Old body:

    the hats audit worksheet reads the stakeholder-need tier
    through load_needs(), resolve(), NEED_CARRIERS, stem() and folded(), so
    each need arrives under today's column names whichever of TOML or legacy
    markdown is live. An ABSENT registry is [] and the audit prints VACUOUS; a
    carrier that exists and will not parse raises SystemExit, never zero rows.
    The roster read beside it goes to tomllib directly and is no tier of this
    carrier's.

New form (the generated cell, joined): request: the needs registry's path under either need carrier suffix, or one need; answer: the live need carrier file, or none when neither exists, refused when both do; the path less its carrier suffix; every need with its fields, read through whichever need carrier is live, none when the registry is absent, refused naming the file when a TOML carrier will not parse; one need folded onto its id and four core cells

| Clause | Class | Disposition |
|---|---|---|
| "the hats audit worksheet reads the stakeholder-need tier" | C | leaves the body; who calls it and for what; the requestor's own use of the answer, not a promise of this seam |
| "through load_needs(), resolve(), NEED_CARRIERS, stem() and folded()," | S | a binding name: docstring prose outside the body |
| "so each need arrives under today's column names" | B | dropped as false of the code: each need comes back keyed by the need tier's own field names (its id, need, why, priority, acceptance and status among them) under either need carrier, not under today's column names, which are the row loader's |
| "whichever of TOML or legacy markdown is live." | B | M, LLR-166: "The need tier is read through whichever need carrier is live" |
| "An ABSENT registry is []" | B | M, LLR-166: "no needs when the registry is absent" |
| "and the audit prints VACUOUS;" | C | leaves the body; the requestor's own behaviour; no promise of this seam |
| "a carrier that exists and will not parse raises SystemExit, never zero rows." | B | M, LLR-166: "and a refusal naming the file when a TOML carrier exists and will not parse" |
| "The roster read beside it goes to tomllib directly and is no tier of this carrier's." | C | leaves the body; what does not cross the seam |

#### IF-161 (file, CMP-006; LLR-166) in `docs/test/README.md`

Old body:

    the test-case tier's own medium. `test-cases.toml` is id-keyed
    TOML — one `[test.TC-###]` table per case, the id carried by the table key
    alone — and each table states `verifies` (the requirement and design ids the
    case covers), `level`, `method`, `expected`, `tier`, `automated`, `evidence`
    (the test path or command that produces the result), `status`, and `phase`
    where the repo is phased. A row whose id ends `-000` is the shipped example
    and is skipped by every reader. Readers reach the file through the shared
    spine carrier, which resolves the legacy row-per-line `test-cases.csv` when
    no TOML file is present and REFUSES a repo carrying both. `report.md` beside
    it is the trace run's generated output, rewritten whole on every run, and is
    never part of the registry.

New form (the generated cell, joined): the test-case registry: id-keyed TOML, one table per case inside the test table, the case's id its table key alone; each case's cells the requirement and design ids it verifies, its level, method, expected result, tier, whether it is automated, its evidence (the test path or command that produces the result), its status and, where the repository is phased, its phase, beside the further keys the tier's schema declares; a row whose id ends -000 is the shipped example

| Clause | Class | Disposition |
|---|---|---|
| "the test-case tier's own medium." | F | stays: the form |
| "`test-cases.toml` is id-keyed TOML — one `[test.TC-###]` table per case, the id carried by the table key alone —" | F | stays: the form; the file's name leaves the form for its class |
| "and each table states `verifies` (the requirement and design ids the case covers), `level`, `method`, `expected`, `tier`, `automated`, `evidence` (the test path or command that produces the result), `status`, and `phase` where the repo is phased." | F | stays: the form; the form adds that the tier's schema declares further keys, since the body's list is not the whole schema |
| "A row whose id ends `-000` is the shipped example" | F | stays: the form |
| "and is skipped by every reader." | B | dropped as false of the code: the carrier's live loader returns the example row unless its caller asks for it left out, and its text readers keep it (LLR-166: "with every example row unless the caller asks for them left out"); each consumer leaves it out itself |
| "Readers reach the file through the shared spine carrier," | C | leaves the body; who reads it |
| "which resolves the legacy row-per-line `test-cases.csv` when no TOML file is present" | B | M, LLR-166: "A registry named under either suffix resolves to its live carrier file, over the row carriers (TOML or CSV)" |
| "and REFUSES a repo carrying both." | B | M, LLR-166: "and is REFUSED, rather than picked by precedence, when both exist" |
| "`report.md` beside it is the trace run's generated output, rewritten whole on every run," | B | E, LLR-001: "Every run that judges the registries rewrites the report file whole" |
| "and is never part of the registry." | C | leaves the body; what the artifact is not |

#### IF-178 (call, CMP-006; LLR-166) in `project-trajectory/scripts/spine_carrier.py`

Old body:

    `resolve(path, suffixes=CARRIERS) -> Path | None`, the live
    carrier file for a registry named under either suffix, read by the
    consolidation's spine digest so it hashes the same bytes every other spine
    reader loads. None when neither carrier exists, which the digest hashes as
    an empty registry; both carriers present is REFUSED by raising, never
    resolved by precedence, so a half-finished migration cannot be read.

New form (the generated cell, joined): request: a spine registry's path under either carrier suffix; answer: the live carrier file, or none when neither carrier exists, refused when both do

| Clause | Class | Disposition |
|---|---|---|
| "`resolve(path, suffixes=CARRIERS) -> Path \| None`," | S | a binding name: docstring prose outside the body |
| "the live carrier file for a registry named under either suffix," | B | M, LLR-166: "A registry named under either suffix resolves to its live carrier file, over the row carriers (TOML or CSV)" |
| "read by the consolidation's spine digest so it hashes the same bytes every other spine reader loads." | C | leaves the body; who calls it and for what; the requestor's own use of the answer, not a promise of this seam |
| "None when neither carrier exists," | B | M, LLR-166: "it resolves to none when neither exists" |
| "which the digest hashes as an empty registry;" | C | leaves the body; the requestor's own behaviour; no row states it, and it is no promise of this seam |
| "both carriers present is REFUSED by raising, never resolved by precedence," | B | M, LLR-166: "and is REFUSED, rather than picked by precedence, when both exist" |
| "so a half-finished migration cannot be read." | C | leaves the body; a rationale |

#### IF-270 (call, CMP-006; LLR-166) in `project-trajectory/scripts/spine_carrier.py`

Old body:

    SPINE_COLUMN maps TOML registry keys to legacy column names. Together
    with kitlib.spine.REGISTRY_KEYS it supplies the complete ordered header of a
    registry tier, including cells a generated automated case leaves blank.

New form (the generated cell, joined): request: a key of a spine tier's declared schema; answer: the column name its cell is presented under, every declared key mapped

| Clause | Class | Disposition |
|---|---|---|
| "SPINE_COLUMN" | S | a binding name: docstring prose outside the body |
| "maps TOML registry keys to legacy column names." | B | M, LLR-166: "It presents every row under TODAY'S COLUMN NAMES through one column map" |
| "Together with kitlib.spine.REGISTRY_KEYS" | S | a binding name: docstring prose outside the body |
| "it supplies the complete ordered header of a registry tier, including cells a generated automated case leaves blank." | B | M, LLR-166: "every key a tier's declared schema names maps to a column, so a header built from a tier's schema keys names every cell, blank ones included" |

### 2.2 Group 1's rows and cases

**No row and no case is amended.** Every behavioural clause of the twenty
bodies is either already stated by LLR-166 (58 clauses, M) or by another row
(12 clauses, E: LLR-001 twice, LLR-005, LLR-012, LLR-048, LLR-167 twice,
LLR-170 twice, LLR-277 twice, LLR-404), or is false of the code (2 clauses,
X, below). No clause needed adding, so LLR-166 (3,149 characters) and TC-160
keep their accepted text, and the sitting owes nothing for this group.

Every LLR-166 clause the bodies' M lines quote is driven by a test TC-160
names (each node below is in TC-160's evidence or carries its tag):

| LLR-166's quoted clause | Test |
|---|---|
| the only files it touches are the registries it resolves and reads | `tests/test_spine_carrier.py::test_the_reader_runs_no_git_reads_no_command_line_and_writes_nothing`; `tests/test_spine_carrier.py::test_reading_a_populated_tree_changes_no_file_and_starts_no_process` |
| every row under today's column names through one column map | `tests/test_rule_sync.py::test_the_two_spine_carrier_readers_agree`; `tests/test_rule_sync.py::test_the_readers_are_the_exact_inverse_of_the_writer` |
| every key a tier's declared schema names maps to a column, so a header built from the schema keys names every cell | `tests/test_spine_carrier.py::test_every_tier_schema_key_is_one_the_carrier_can_map`; `tests/test_gen_cases.py::test_csv_format_stays_available_for_the_legacy_carrier` |
| the table a tier is read from is keyed on the tier's id column | `tests/test_spine_carrier.py::test_every_tier_schema_key_is_one_the_carrier_can_map` |
| an id written twice does not parse | `tests/test_spine_carrier.py::test_a_duplicate_id_is_a_PARSE_error_not_a_check` |
| a typed value, an integer phase among them, reads as the legacy cell text | `tests/test_spine_carrier.py::test_the_live_loader_keeps_file_order_and_the_examples_unless_asked_to_drop_them` |
| either suffix resolves to the live carrier, over the row carriers or, when asked, the need carriers; none when neither exists | `tests/test_spine_carrier.py::test_resolve_names_the_live_carrier_under_either_suffix_or_none` |
| refused, not picked by precedence, when both exist | `tests/test_spine_carrier.py::test_BOTH_homes_at_once_is_refused_rather_than_resolved`; `tests/test_spine_carrier.py::test_both_carriers_at_once_is_refused_for_the_new_registries` |
| the path less its suffix and both carrier paths | `tests/test_spine_carrier.py::test_resolve_names_the_live_carrier_under_either_suffix_or_none` |
| the live loader's rows in file order, examples kept unless asked to leave them out | `tests/test_spine_carrier.py::test_the_live_loader_keeps_file_order_and_the_examples_unless_asked_to_drop_them` |
| no rows when the registry is absent | `tests/test_spine_carrier.py::test_an_absent_registry_is_still_an_empty_list` |
| refused, naming the file, when it exists and will not parse | `tests/test_spine_carrier.py::test_an_open_items_registry_that_does_not_parse_is_absent_never_empty` |
| a text read gives its rows keyed by id, example rows kept | `tests/test_spine_carrier.py::test_the_live_loader_keeps_file_order_and_the_examples_unless_asked_to_drop_them` |
| none, never an empty set, when TOML text does not parse | `tests/test_spine_carrier.py::test_status_cells_and_the_text_readers_answer_none_for_toml_that_does_not_parse` |
| status cells across every table or the tables named, none when the text does not parse | `tests/test_spine_carrier.py::test_status_cells_and_the_text_readers_answer_none_for_toml_that_does_not_parse` |
| the need tier through whichever need carrier is live; none absent; refused naming the file | `tests/test_spine_carrier.py::test_the_need_tier_reads_through_either_carrier_and_refuses_an_unreadable_one` |
| a folded need; the folded needs from the path or the root, examples out, emphasis stripped, id order | `tests/test_spine_carrier.py::test_the_folded_needs_are_the_core_four_in_id_order_without_examples_or_emphasis` |

(The undeclared-key refusal LLR-166 points at is LLR-404's, and the M line
that quotes it, IF-102's, quotes LLR-166's pointer to it.)

**Two readings, for the reviewer.** IF-021's "a `-000` example row is inert"
is M on LLR-166's "with every example row unless the caller asks for them left
out", as the plan's worked sample (section 3.3, entry 6) has it: the carrier
hands the example row back and each caller leaves it out. IF-118's "load()
returns [] only when the registry is genuinely absent" is M on "it returns no
rows when the registry is absent": its "only" is set against the refusal of an
unreadable registry in the same sentence (a present registry holding no row
also answers no rows, which is not an unreadable one).

**Quotes into rows other groups or slices touch.** IF-021's and IF-161's E
lines quote LLR-001, which group 3 may amend ("the join of needs,
requirements, design rows and test cases"; "Every run that judges the
registries rewrites the report file whole"); the mechanical check re-reads
every quote at each commit.

### 2.3 Group 1's new tests, red first

None: no clause of this group needed a new test.

### 2.4 Group 1's items for the coordinator

- **D7 proposals:** none.
- **Clauses false of the code (X), dropped:**
  - IF-133's "so each need arrives under today's column names": the need
    reader hands each need back keyed by the need tier's own field names
    (its id, need, why, priority, acceptance and status among them) under
    either need carrier; today's column names are the row loader's.
  - IF-161's "and is skipped by every reader": the carrier's live loader
    hands the example row back unless its caller asks for it left out, and
    its text readers keep it (LLR-166); each consumer leaves it out itself.
- **The requestors' own behaviour, classed C (no row states it, and it is no
  promise of this seam), for information:** IF-104's "an absent tier SKIPs
  cleanly instead of reporting every pointer in it as dangling" (the
  reference checker); IF-119's CSV header check and "an ERROR here" (the
  model router); IF-120's "the step is inapplicable" (the trunk step);
  IF-133's "the audit prints VACUOUS" (the hats audit); IF-178's "which the
  digest hashes as an empty registry" (the consolidation digest; LLR-210
  states the spine digest but not the absent case); IF-109's "SR/TC prose is
  lifted verbatim into the session brief" (the session brief). Each requestor's
  own row is CMP-007's, CMP-008's or CMP-009's; none of these clauses was a
  claim about the carrier.
- **CLARITY cuts, obligations brought back, rows of other groups touched:**
  none.
- **Found, not fixed:**
  - The carrier's module docstring holds a paragraph with no
    `Contract IF-###:` opener between IF-122's and IF-133's bodies
    ("`baseline_snapshot` resolves and reads every snapshotted registry
    through resolve(), carriers(), stem(), load(), load_needs(), CARRIERS
    and NEED_CARRIERS, ..."): a body whose opener was lost, or prose that
    belongs to a baseline-snapshot interface. No reader takes it as a body,
    and slice 3 leaves it as it is.
  - IF-105's body said the loader supplies the need ids a flow's citations
    are checked against; the flow check reads them from the resolved needs
    file through the shared need-id reader. The clause was the requestor's
    use (C) and leaves the body.
- **Pins to re-pin:** none. No test reads the carrier's docstring or either
  README's header text, the carrier builds no help text, and it has no write
  site the newline pin counts; the interface reference regenerates.

## 3. Group 2: the carrier and vocabulary migrations and the spine's authoring rules

### 3.1 The bodies

#### IF-103 (bytes, CMP-006; LLR-165, LLR-407, LLR-531) in `project-trajectory/scripts/migrate_carrier.py`

Old body:

    this CLI rewrites the registries under
    `docs/requirements` in place, and the bytes it writes are the whole seam —
    it reads them and writes beside them, consuming no other kit module. The
    default arm converts each `.md`/`.csv` registry to its `.toml` carrier;
    `--if-shape` rewrites an old-shape `interfaces.toml` to the owner /
    requestors-or-consumers / channel / data shape; `--llr-trace-cells`
    removes `module`, `code_symbol` and `component` from every design row of
    `low-level-requirements.toml`, refusing unless the rewrite re-reads as
    the same rows less exactly those cells. EVERY conversion is
    round-tripped against an oracle built from the RAW source, never from the
    converter's own parse: each cell that does not survive is printed as a
    `migrate_carrier: LOSSY - ...` line on stderr and the run exits 1, so a
    dropped cell is named at the conversion rather than in a gate three commits
    later. `--check` performs that same conversion and comparison in memory and
    writes nothing. A writing run of the default arm converts and compares
    every registry before it writes any, and writes none of them when a cell
    does not survive. Carrier only: a Status word the converter does not
    recognize is COPIED, never mapped, so a conversion can never launder a
    re-blessing an operator still owes.

New form (the generated cell, joined): the requirement registries' bytes: each markdown or comma-separated spine and off-spine registry, read, and its TOML carrier, written beside it and identical to it cell for cell; the interface registry in its earlier shape, rewritten in place to the owner, far side, channel and data shape; the design-row registry, rewritten in place as the same rows less their file, symbol and component cells

| Clause | Class | Disposition |
|---|---|---|
| "this CLI rewrites the registries under `docs/requirements` in place," | F | stays: the form; the content's class; the directory becomes the class, and "in place" is stated of the two arms that rewrite in place, the conversion writing beside its source |
| "and the bytes it writes are the whole seam — it reads them and writes beside them," | C | leaves the body; what the seam is |
| "consuming no other kit module." | C | leaves the body; a design note, and not so: the module imports the kit's shared spine package; dropped |
| "The default arm converts each `.md`/`.csv` registry to its `.toml` carrier;" | F | stays: the form; the content's class: the markdown and comma-separated registries read, their TOML carrier written |
| "`--if-shape` rewrites an old-shape `interfaces.toml` to the owner / requestors-or-consumers / channel / data shape;" | F | stays: the form; the content's class: the interface registry in its earlier shape and the shape it is rewritten to |
| "`--llr-trace-cells` removes `module`, `code_symbol` and `component` from every design row of `low-level-requirements.toml`," | B | M, LLR-407: "the migration removes the file, symbol and component cells from every design row in place" |
| "refusing unless the rewrite re-reads as the same rows less exactly those cells." | B | M, LLR-407: "It re-reads the result and refuses, writing nothing, unless it parses to the same rows less exactly those cells." |
| "EVERY conversion is round-tripped against an oracle built from the RAW source, never from the converter's own parse:" | B | M, LLR-165: "The comparison re-reads what was emitted and compares it with a projection of each row's cells built from the raw source under either carrier" |
| "each cell that does not survive is printed as a `migrate_carrier: LOSSY - ...` line on stderr" | B | M, LLR-165: "each cell that does not survive the round trip is printed on the error stream as a LOSSY line naming the registry, the row and the cell" |
| "and the run exits 1," | B | M, LLR-165: "and exits 1, having written nothing" |
| "so a dropped cell is named at the conversion rather than in a gate three commits later." | C | leaves the body; rationale |
| "`--check` performs that same conversion and comparison in memory and writes nothing." | B | M, LLR-165: "its check mode converts and compares in memory and writes nothing" |
| "A writing run of the default arm converts and compares every registry before it writes any, and writes none of them when a cell does not survive." | B | M, LLR-165: "A writing run, too, converts and compares in memory every registry it converts, the spine tiers and the off-spine registries alike, before it writes any: when any cell of any of them does not survive the round trip it writes none of them" |
| "Carrier only:" | C | leaves the body; what the arm is not |
| "a Status word the converter does not recognize is COPIED, never mapped," | B | M, LLR-165: "A status word the converter does not recognise is copied, never mapped." |
| "so a conversion can never launder a re-blessing an operator still owes." | C | leaves the body; rationale |

#### IF-312 (call, CMP-006; LLR-369) in `project-trajectory/scripts/migrate_vocabulary.py`

Old body:

    `spellings_owed(root)` for `check_vocab`, which reports what
    a repository still stores in an earlier spelling. The answer is a list of
    lines, one per value owed and one per file that cannot be rewritten
    safely, worded as `--check` words them, with the record's copies left
    out; over a row-by-row record that still stores an earlier spelling,
    the refusal's lines alone. It writes nothing. The requestor reports each
    line unchanged as a finding and adds the fix.

New form (the generated cell, joined): request: a repository root; answer: one line per value the repository still stores in an earlier spelling and one per file that cannot be rewritten safely, the acceptance record's copies left out; or, over an acceptance record that refuses the rewrite, the refusal's lines alone

| Clause | Class | Disposition |
|---|---|---|
| "`spellings_owed(root)`" | S | a binding name: docstring prose outside the body |
| "for `check_vocab`," | C | leaves the body; who calls it (the row's requestors cell) |
| "which reports what a repository still stores in an earlier spelling." | C | leaves the body; what the requestor does with the answer |
| "The answer is a list of lines, one per value owed and one per file that cannot be rewritten safely," | F | stays: the form |
| "worded as `--check` words them," | B | M, LLR-369: "returns one line per owed item and per problem, worded as check mode words them" |
| "with the record's copies left out;" | F | stays: the form; the answer's extent |
| "over a row-by-row record that still stores an earlier spelling," | B | M, LLR-369: "Finding one, it runs no step and writes no file" |
| "the refusal's lines alone." | F | stays: the form; the refusal, part of the answer's alphabet |
| "It writes nothing." | B | E, SR-247: "In check mode nothing is written" |
| "The requestor reports each line unchanged as a finding" | B | E, LLR-369: "the vocabulary check reports the lines as findings at its own severity" |
| "and adds the fix." | B | E, SR-247: "naming the migrator as the fix" |

#### IF-051 (file, CMP-006; LLR-393) in `docs/requirements/README.md`

Old body:

    the registries read as MATURITY evidence. Each SR, LLR and TC
    row offers its `status`, and the stakeholder needs offer their section
    state, and those together decide which ladder rung a row set stands at.
    `-000` example rows are dropped, and an ABSENT registry and an EMPTY one are
    deliberately different answers, so the applies-when flag travels with the
    rows it qualifies.

New form (the generated cell, joined): the requirement registries read as maturity evidence: each system-requirement, design-row and test-case row's status, and each need's status, or under the markdown carrier the section holding it

| Clause | Class | Disposition |
|---|---|---|
| "the registries read as MATURITY evidence." | F | stays: the form; the artifact's class |
| "Each SR, LLR and TC row offers its `status`," | F | stays: the form; the cell read |
| "and the stakeholder needs offer their section state," | F | stays: the form; the form states it as the code reads it: the need's status cell under the TOML carrier, the section holding it under the markdown carrier |
| "and those together decide which ladder rung a row set stands at." | B | M, LLR-393: "A row reading Drafted puts its tier in work and one reading Accepted settles it" |
| "`-000` example rows are dropped," | B | M, LLR-393: "every example row is left out" |
| "and an ABSENT registry and an EMPTY one are deliberately different answers, so the applies-when flag travels with the rows it qualifies." | B | M, LLR-393: "with them come the need tier's drafted set and whether the boundary frame's registry and the component registry exist" |

#### IF-325 (call, CMP-006; LLR-393) in `project-trajectory/scripts/spine_rules.py`

Old body:

    the dashboard's source module reads which tiers hold each
    rung, and the rows those tiers hold, from here rather than restating them.
    `RUNG_TIERS` maps every rung of the stage ladder, and only those, to a
    tuple of `(tier, keyword)` pairs: the tier's id prefix (or, for the one
    input that is not a row set, its name) and the `spine_stage` keyword that
    carries its rows. A tier is named at one rung only; `DevStg-Release` maps
    to an empty tuple. `load_spine(docs)` returns, under those keywords, the
    rows the derivation reads, example rows dropped; `evidence_passed` is the
    one keyword it does not return, because `derive_stage` supplies the
    harness verdict itself. Neither call writes anything.

New form (the generated cell, joined): request: nothing for the rung table, or a documentation root for the rows; answer: the rung table, mapping each rung of the stage ladder to the tiers that hold it, each tier named by its id prefix, or by its name for the evidence record, beside the input name that carries its rows; or, under those input names, the rows each tier holds, the need tier as its set of ids, with the need tier's drafted set and whether the boundary frame's registry and the component registry exist, the evidence record never among them

| Clause | Class | Disposition |
|---|---|---|
| "the dashboard's source module reads which tiers hold each rung, and the rows those tiers hold, from here rather than restating them." | C | leaves the body; who calls it, and why the seam is drawn here |
| "`RUNG_TIERS`" | S | a binding name: docstring prose outside the body |
| "maps every rung of the stage ladder, and only those," | B | M, LLR-393: "maps every rung of the stage ladder, and only those" |
| "to a tuple of `(tier, keyword)` pairs:" | F | stays: the form |
| "the tier's id prefix (or, for the one input that is not a row set, its name)" | F | stays: the form |
| "and the `spine_stage` keyword that carries its rows." | F | stays: the form; the input name, in plain words |
| "A tier is named at one rung only;" | B | M, LLR-393: "A tier is named at one rung only." |
| "`DevStg-Release` maps to an empty tuple." | B | M, LLR-393: "DevStg-Release to none" |
| "`load_spine(docs)`" | S | a binding name: docstring prose outside the body |
| "returns, under those keywords, the rows the derivation reads," | F | stays: the form; the answer, stated as the loader gives it: with the rows come the need tier's drafted set and the two registries' existence, which the old body left out |
| "example rows dropped;" | B | M, LLR-393: "every example row is left out" |
| "`evidence_passed` is the one keyword it does not return, because `derive_stage` supplies the harness verdict itself." | B | M, LLR-393: "except the evidence record, which the stage derivation supplies itself" |
| "Neither call writes anything." | B | M, LLR-393: "Neither the table nor the loader writes anything." |

#### IF-059 (file, CMP-006; LLR-071) in `docs/requirements/README.md`

Old body:

    the two registries a planning brief may embed, and nothing
    else. The system requirements offer id, title and requirement text; the
    interface rows offer id, owner, far side, channel and data. Both are handed
    to a planner VERBATIM as authority, so each cell is written as a link list
    and never as narrative. The two-file read IS the redaction boundary: the
    status blackboard, the log and every self-assessment are unreachable from it
    by construction.

New form (the generated cell, joined): the two registries a planning brief embeds: each system requirement's id, title and requirement text; each interface row's id, owner, far side (its requestors and consumers), channel and data

| Clause | Class | Disposition |
|---|---|---|
| "the two registries a planning brief may embed," | F | stays: the form; the artifact's class |
| "and nothing else." | B | M, LLR-071: "Builds planner, critic and arbiter briefs only from the system-requirement and interface registries" |
| "The system requirements offer id, title and requirement text;" | F | stays: the form |
| "the interface rows offer id, owner, far side, channel and data." | F | stays: the form |
| "Both are handed to a planner VERBATIM" | B | M, LLR-071: "The system-requirement surface gives each real row's id, title and requirement text, and the interface surface gives each real row's id, owner, requestors, consumers, channel and data and no other cell" |
| "as authority," | C | leaves the body; how the planner is to take them |
| "so each cell is written as a link list and never as narrative." | C | leaves the body; an authoring convention for whoever writes the cells; no code reads it; kept as prose |
| "The two-file read IS the redaction boundary:" | C | leaves the body; why the seam is drawn here |
| "the status blackboard, the log and every self-assessment are unreachable from it by construction." | B | M, LLR-071: "Status, log and self-assessment data are excluded by construction" |

#### IF-023 (file, CMP-006; LLR-388) in `docs/work/README.md`

Old body:

    the work-item registry as the validated registry. One row is
    one Markdown spec file whose `+++` frontmatter carries `id`, `title`,
    `workstream`, `sr_refs`, `needs` and the optional scheduling keys, and whose
    `## Deliverable` body is the backward-only record; the filename repeats the
    id. STATUS IS THE DIRECTORY, so a spec under a directory outside the
    declared set RAISES rather than being skipped — inventing a folder takes
    rows out of the registry instead of adding a state to it. This directory
    holds the rows still in flight and `../archive/work/` the four terminal
    states; both are read as ONE registry, so a closed row is still a
    predecessor, a trace link and a counted row.

New form (the generated cell, joined): the work-item registry: one Markdown spec file per row, named for its id, opening with TOML front matter between two fence lines that carries id, title, workstream, sr_refs, needs and the optional scheduling keys, then a body that is empty or one Deliverable section; a row's status is the directory holding it, the work folder holding the rows in flight and its archive the four terminal states

| Clause | Class | Disposition |
|---|---|---|
| "the work-item registry as the validated registry." | F | stays: the form; the artifact's class |
| "One row is one Markdown spec file whose `+++` frontmatter carries `id`, `title`, `workstream`, `sr_refs`, `needs` and the optional scheduling keys," | F | stays: the form; the layout; member names inside it |
| "and whose `## Deliverable` body is the backward-only record;" | F | stays: the form; the section; "backward-only record" is commentary and leaves |
| "the filename repeats the id." | F | stays: the form; the layout |
| "STATUS IS THE DIRECTORY," | F | stays: the form; the layout |
| "so a spec under a directory outside the declared set RAISES" | B | M, LLR-388: "a spec under any other directory is refused naming that directory" |
| "rather than being skipped" | B | dropped as false of the code: the one parse refuses such a spec, and the registry's row reader then reports it to its caller's error sink, where one is given, and skips it (silently with none), as LLR-388 states: "reports a spec the parse refuses to the error sink its caller gives, if any, and skips it"; tests/test_wi_folder_loaders.py::test_an_unknown_status_directory_is_refused_not_bucketed asserts the report and the empty row list |
| "— inventing a folder takes rows out of the registry instead of adding a state to it." | C | leaves the body; rationale |
| "This directory holds the rows still in flight and `../archive/work/` the four terminal states;" | F | stays: the form; the layout; the archive's path becomes its class |
| "both are read as ONE registry," | B | M, LLR-388: "The registry's row reader reads the work folder and its archive as one registry" |
| "so a closed row is still a predecessor, a trace link and a counted row." | C | leaves the body; a consequence for the registry's readers, each stated by its own row |

### 3.2 Group 2's rows and cases

**No row and no case is amended.** Every behavioural clause of the six bodies is
M or E, or X (one clause, false of the code), so none of the seven constraining
rows gains text and none is owed to a sitting by this group: LLR-165 (3,953
characters), LLR-407, LLR-531, LLR-369 (8,172), LLR-393, LLR-071 and LLR-388
stand as they were. No clause-to-test table is owed, since a sitting reads only
a touched row. The E clauses land in rows that already state them: IF-312's
"It writes nothing" in SR-247's acceptance criteria ("In check mode nothing is
written", IF-312's answer being the steps run in check mode, as LLR-369 says),
its requestor's reporting in LLR-369's last sentence and SR-247's acceptance
criteria.

Two forms state the answer the code gives where the old body said less or
other: IF-325's loader returns, beside the rows, the need tier's drafted set
and whether the boundary frame's registry and the component registry exist
(the old body: "the rows the derivation reads"); IF-051's need tier offers its
status cell under the TOML carrier and the section holding it under the
markdown carrier (the old body: "their section state", the markdown carrier's
reading alone).

### 2.3 Group 2's new tests, red first

None: the group adds no clause to a row and so owes no test.

### 3.3 Group 2's new tests, red first

None: no clause of this group needed a new test.

### 3.4 Group 2's items for the coordinator

- **IF-312 is `Accepted`.** Its `data` cell becomes the generated form
  ("request: a repository root; answer: one line per value the repository still
  stores in an earlier spelling and one per file that cannot be rewritten
  safely, the acceptance record's copies left out; or, over an acceptance record
  that refuses the rewrite, the refusal's lines alone"), a change to an accepted
  interface row's cell, owed to the acceptance record (its `data` cell) like
  any amendment.
- **X (dropped as false of the code): IF-023's "rather than being skipped".**
  A spec under a directory outside the declared set is refused by the one spec
  parse, naming the directory (M, LLR-388); the registry's row reader then
  reports the refusal to its caller's error sink, where one is given, and skips
  the spec, silently with none. LLR-388 already states the true behaviour ("reports
  a spec the parse refuses to the error sink its caller gives, if any, and skips
  it"), and `tests/test_wi_folder_loaders.py::test_an_unknown_status_directory_is_refused_not_bucketed`
  asserts both the report and the empty row list. No row changes.
- For information, not for a ruling:
  - IF-103's "consuming no other kit module" is a design note (C) and is not so:
    the converter imports the kit's shared spine package. Dropped with the rest
    of the commentary.
  - IF-051's "an ABSENT registry and an EMPTY one are deliberately different
    answers" holds for the boundary frame's registry and the component registry
    alone, whose existence the loader returns beside their rows (M, LLR-393);
    every other tier reads an absent registry as an empty one. The clause is
    recorded M against the two existence flags LLR-393 states; the broader
    reading leaves with the body.
- **D7 proposals**: none. **CLARITY cuts**: none. **Obligations brought back**:
  none. **E rows touched**: none (each E row already states its clause).
- **Pins**: none found. No test pins a phrase of the six bodies. No body has a
  twin: the two README headers (the requirements directory's and the work
  directory's) have no template copy, and the interface reference that renders
  them is generated (the trunk step's regeneration). The vocabulary migrator
  builds its help from its docstring's first paragraph only, which the change
  leaves alone; the carrier converter's help is fixed text; the spine rules have
  no command line. None of the three modules holds a source-line pin
  (`tests/test_generated_newlines.py` pins a site in the open-items generator).

## The rest of this record

The remaining groups' sections and the closing sections (the counts, the mechanical checks, the rows and cases amended, the acts owed, the tests run, the D7 proposals, the clauses brought back and found-not-fixed) follow in the slice's later commits.
