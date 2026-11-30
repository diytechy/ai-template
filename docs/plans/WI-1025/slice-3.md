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
body "pending the coordinator's ruling"; section 17 batches them, and section
22 records the coordinator's rulings on them).

Every crossing `call` form is now `request: ...; answer: ...` naming no
symbol, and the 8 internal `call` rows take the same shape (D10); every slice
3 cell is its body's form, written by the kit's one cell writer. The
regeneration command rewrites every stale cell, so, as in slice 2, each
group's cells were written through the same writer (`arch_tags.write_cells`
over `contract_home.forms_regen`, the scratch driver `regen3.py`) for that
group's interfaces alone, in the commit that changes their bodies. IF-312 is
the one `Accepted` interface row: its cell's change is owed to the acceptance
record (section 15).

**Every touched row settled in its group.** As the brief asks, each row a
group amends carries its whole clause-to-test table in that group's section
(old and new clauses), and each clause no test drove was driven there by a
new test, or cut as CLARITY (a purpose, a rationale, a convention, a fact
about this repository: each cut listed for the coordinator), or, where the
code does not meet it, brought back with its text unchanged (section 18).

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
`check3.py` (the mechanical checks of section 12, run over the package's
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

### 3.3 Group 2's new tests, red first

None: the group adds no clause to a row and so owes no test.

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

## 4. Group 3: the traceability check

### 4.1 The bodies

#### IF-001 (stdout, CMP-006; LLR-001) in `project-trajectory/scripts/trace.py`

Old body:

    SR-157's obligation delivered as a CLI here. Joins the
    SN -> SR -> LLR -> TC spine with the off-spine registries under `--docs`
    and prints the orphan, integrity, status and advisory findings on stdout
    for the harness to capture and print whole, never summarised away. An
    absent optional registry and a `-000` example row are ignored, so a fresh
    scaffold reports clean instead of failing.

New form (the generated cell, joined): four kinds of line: `WARNING (advisory): <text>`; `FINDING (<class>): <text>`, and `... +<n> more <class> finding(s) in the report` closing a class cut short; the count lines `placement: ...` and `interface coverage: ...`; and the summary `Traceability: SN=<n> SR=<n> LLR=<n> TC=<n> orphans=<n> integrity=<n>`, further `<key>=<n>` counts, then `. Report -> <report path>`

| Clause | Class | Disposition |
|---|---|---|
| "SR-157's obligation delivered as a CLI here." | C | leaves the body; a requirement citation |
| "Joins the SN -> SR -> LLR -> TC spine" | B | M, LLR-001: "Loads the four registries" |
| "with the off-spine registries under `--docs`" | B | E, LLR-201: "The off-spine resolutions join the same way" |
| "and prints the orphan, integrity, status and advisory findings on stdout" | B | M, LLR-001: "On standard output the run prints its advisories as warning lines and, under a strict flag, the findings that flag fails on as lines naming their class" |
| "for the harness to capture and print whole, never summarised away." | C | leaves the body; who reads the lines and what the harness does with them; the line grammar is the form |
| "An absent optional registry" | B | M, LLR-001: "an absent optional registry loading empty" |
| "and a `-000` example row are ignored," | B | A-N, LLR-001 gains "An example row, its id ending -000, is never part of the join and is no orphan."; driven by `tests/test_trace.py::test_an_example_row_joins_nothing_and_orphans_nothing`; breakage: the working set keeps example rows |
| "so a fresh scaffold reports clean instead of failing." | C | leaves the body; rationale |

#### IF-042 (exit-code, CMP-006; LLR-002) in `project-trajectory/scripts/trace.py`

Old body:

    the always-valid integrity floor, run over staged content.
    `--strict-integrity` exits 1 when an integrity finding exists — a duplicate
    or malformed id, a data row whose column count differs from its header, an
    incoherent SR;LLR citation pair, an id-watermark breach — and 0 otherwise.
    Orphan and status findings are gate-scoped and never gate this flag, so the
    floor is safe to run on every commit at any stage.

New form (the generated cell, joined): --strict-integrity: 0 no integrity finding · 1 an integrity finding

| Clause | Class | Disposition |
|---|---|---|
| "the always-valid integrity floor," | C | leaves the body; what the seam is |
| "run over staged content." | C | leaves the body; who runs it: the commit hook, over the staged tree |
| "`--strict-integrity` exits 1 when an integrity finding exists" | B | M, LLR-002: "Asked for alone, the integrity floor exits 1 when the run holds any integrity finding" |
| "— a duplicate or malformed id, a data row whose column count differs from its header, an incoherent SR;LLR citation pair," | B | M, LLR-002: "Detects a duplicate or malformed id against the declared id patterns, checks each row of every comma-separated registry against its header's column count, and checks, for a test case citing both, that each design row it cites decomposes one of the system requirements it cites; each runs on the always-valid integrity floor" |
| "an id-watermark breach" | B | A-T, LLR-002 gains "A breach of the id watermark's rules is an integrity finding too: a live id above its space's mark, or a mark risen past what its records justify."; driven by `tests/test_id_watermark.py::test_the_rules_are_actually_WIRED_INTO_the_integrity_floor`; `tests/test_id_watermark.py::test_a_rise_above_every_record_is_refused`; both tests drive the integrity floor's exit code; each gains TC-002's tag |
| "— and 0 otherwise." | B | M, LLR-002: "and 0 when it holds none" |
| "Orphan and status findings are gate-scoped and never gate this flag," | B | M, LLR-002: "and orphans never affect its verdict" |
| "so the floor is safe to run on every commit at any stage." | C | leaves the body; rationale |

#### IF-075 (call, CMP-006; LLR-565) in `project-trajectory/scripts/trace.py`

Old body:

    `reaccept_model(root, srs, llrs, tcs, snapshot=...)`, reached
    through `load_registries(docs)` — the ONE computation of what a spine row
    owing an operator act looks like against its copy in
    `docs/archive/last_accepted/`: the chain rows, each row's changed cells
    before and after, and the baseline revision and date. It returns structured
    entries rather than text, so every renderer consumes this model and none
    re-derives it; `reaccept_lines` renders the same entries as the markdown
    brief. `snapshot=None` compares against nothing and falls back to the
    first-acceptance arm alone. An EMPTY model is a real answer, not a failure —
    no row differing from its snapshot copy and none awaiting a first acceptance
    means there is nothing to judge — and the caller is handed that emptiness
    to refuse on instead of a fabricated brief. Its sibling for the
    assumptions registry is `assumption_owing_model(root, srs, tcs)`: each
    assumption and surrogate owing an acceptance — `Drafted`, Status-less, or
    accepted with its accepted cells moved from their recorded copy — as
    `(id, why, moved cells, chain)`, the chain being
    `assumption_rules.assumption_chain`'s, in assumption-then-surrogate order;
    the brief's assumption section and the open-items page render the same
    rows, and an empty list is again a real answer.

New form (the generated cell, joined): request: a repository root with the requirement, design-row and test-case rows, and the recorded acceptance copies to compare against or none; or, for the assumptions, a repository root with the requirement and test-case rows; answer: one entry per requirement whose chain owes an acceptance act, marked a first acceptance or a re-acceptance, carrying each registry's recorded-copy stamp and its chain rows, each row with its state (changed, added, removed, current or drafted), whether it owes a first acceptance, and its moved cells before and after, the accepted cells and the adjudicated links among them named; or each assumption and surrogate owing an acceptance with its id, why it owes, its moved cells and its chain; either empty when nothing is owed

| Clause | Class | Disposition |
|---|---|---|
| "`reaccept_model(root, srs, llrs, tcs, snapshot=...)`," | S | a binding name: docstring prose outside the body |
| "reached through `load_registries(docs)`" | S | a binding name: docstring prose outside the body; the rows' loader |
| "— the ONE computation of what a spine row owing an operator act looks like against its copy in `docs/archive/last_accepted/`:" | B | M, LLR-565: "The acceptance model is the one computation of the spine rows owing an act, measured against their recorded copies" |
| "the chain rows, each row's changed cells before and after," | B | M, LLR-565: "a changed row with its moved cells before and after" |
| "and the baseline revision and date." | B | M, LLR-565: "Each entry carries the stamp of each spine registry's recorded copy (LLR-273)." |
| "It returns structured entries rather than text," | F | stays: the form; the answer's kind: entries |
| "so every renderer consumes this model and none re-derives it;" | B | M, LLR-565: "as the model the judging and acceptance briefs compose their rows from" |
| "`reaccept_lines` renders the same entries as the markdown brief." | S | a binding name: docstring prose outside the body; the renderer's name; that the acceptance brief composes from the model is the clause above |
| "`snapshot=None` compares against nothing and falls back to the first-acceptance arm alone." | B | M, LLR-565: "With no record at all nothing is compared, so only a chain holding a row that owes its first acceptance is listed" |
| "An EMPTY model is a real answer, not a failure — no row differing from its snapshot copy and none awaiting a first acceptance means there is nothing to judge —" | B | M, LLR-565: "Either model empty is an answer, not a failure: nothing is owed" |
| "and the caller is handed that emptiness to refuse on instead of a fabricated brief." | B | M, LLR-565: "and a judging brief whose scope it leaves empty refuses, naming that scope (LLR-167)" |
| "Its sibling for the assumptions registry is `assumption_owing_model(root, srs, tcs)`:" | S | a binding name: docstring prose outside the body |
| "each assumption and surrogate owing an acceptance — `Drafted`, Status-less, or accepted with its accepted cells moved from their recorded copy — as `(id, why, moved cells, chain)`," | B | M, LLR-565: "the assumption model gives each assumption and surrogate the owing rule lists (LLR-271)" |
| "the chain being `assumption_rules.assumption_chain`'s," | B | M, LLR-565: "with its identity, why it owes, its moved cells and the chain LLR-240 states" |
| "in assumption-then-surrogate order;" | B | A-T, LLR-565 gains "assumptions before surrogates"; driven by `tests/test_acceptance_model.py::test_the_assumption_model_gives_each_owing_row_its_chain_and_nothing_when_none_owes`; the module is tagged by TC-664 |
| "the brief's assumption section" | B | M, LLR-565: "and the acceptance brief's assumption section renders that model" |
| "and the open-items page render the same rows," | B | E, LLR-118: "the owing assumptions and surrogates, the pending pointers and the record findings are read from the derivations the acceptance brief and the pending-action read model use, never re-derived" |
| "and an empty list is again a real answer." | B | M, LLR-565: "Either model empty is an answer, not a failure" |

#### IF-089 (call, CMP-006; LLR-001) in `project-trajectory/scripts/trace.py`

Old body:

    `load_registries(docs)` then `analyze(reg, AnalysisFlags(...))`
    — the single orphan/status engine offered as a library call.
    `load_registries` loads and analyses nothing; `analyze` is pure over the
    loaded bag, does no I/O, and returns the findings bag whose `orphans` and
    `status_findings` name the registry gaps. Absent optional registries load
    empty, so a scaffold with no spine yields no findings rather than an error.

New form (the generated cell, joined): request: a documentation directory, then the registries loaded from it with the analysis switches (the phase scope, whether verification is required, whether example rows are findings, whether the schema is checked); answer: the loaded registries, each tier's rows raw and with its example rows left out; then the findings judged from them, the orphans and the status findings among them

| Clause | Class | Disposition |
|---|---|---|
| "`load_registries(docs)` then `analyze(reg, AnalysisFlags(...))`" | S | a binding name: docstring prose outside the body |
| "— the single orphan/status engine offered as a library call." | C | leaves the body; what the seam is |
| "`load_registries` loads and analyses nothing;" | B | M, LLR-001: "The loading and the judging are also offered as two library calls: loading returns the registries' rows" |
| "`analyze` is pure over the loaded bag," | B | X (section 22, item 1, by extension of the coordinator's ruling on the clause below, confirmed as the coordinator's ruling on 2026-11-30): `analyze` reads files beyond the loaded bag (section 22.3). Classed M on LLR-001's "judging returns the findings from what was loaded" before the ruling; that clause is true read as the findings over the loaded rows, and states no purity |
| "does no I/O," | B | X (the coordinator refused it as a docstring exception, section 22, item 1): `analyze` reads the interface registry's columns, the knowledge packs' presence, the source surface and more (section 22.3). Proposed as D7 before the ruling, as purity |
| "and returns the findings bag whose `orphans` and `status_findings` name the registry gaps." | B | M, LLR-001: "the orphans and the status findings among them" |
| "Absent optional registries load empty," | B | M, LLR-001: "an absent optional registry loading empty" |
| "so a scaffold with no spine yields no findings rather than an error." | B | M, LLR-001: "so a tree holding no registry has no finding" |

#### IF-101 (call, CMP-006; LLR-362, LLR-363, LLR-526) in `project-trajectory/scripts/trace.py`

Old body:

    `read_watermark(root) -> {space: int}` reads
    `docs/id-watermark`, the only record of which ids have ever been allocated,
    and RAISES on an absent or malformed file rather than degrading to zero —
    the degrade would free every id space at once. It supplies the floor a mint
    counts from: the next id in a space is `max(mark, live maximum) + 1`, so an
    id held anywhere is an id taken. `bump_watermark(root) -> (marks, raised)`
    records the result, raising every mark to the live maximum, propagating a
    malformed file's error and starting from zero only on the file's first
    creation, so a mark only ever rises and a deleted id is never re-minted. It
    reads the LIVE tree, so a minting caller may only call it once the minted
    artifact is on disk, or it records a number nothing holds. It carries every
    `# reservation: <SPACE> <low>-<high> (<WI-NNN>)` record verbatim, as every
    writer of the file does. `reserve_ids(root, wi, counts) -> ranges` reserves
    ids for a work item the trunk claim holds on the id carrier
    (`refs/heads/id-carrier`, one commit per reservation, moved by
    compare-and-swap), for every watermark space except WI, OI and DP, which
    stay trunk-minted; each range starts one above the larger of the carrier's
    mark and trunk's committed mark, and every refusal writes nothing.
    `fold_watermark(root)` folds the carrier tip's records, and the marks they
    justify, into the working file, both sides of a conflicted one included:
    each space's maximum, the union of the records, and the basis from the
    live ids. `landing_id_refusal(root,
    landing_rev, parent_rev, wi_ids, claim_source=...) -> refusal or None` is
    the one landing check both landing routes ask (the merge slot passes the
    lane's base, its merge base with trunk, as the parent; a hand squash,
    HEAD). A landing adding no carrier-space id passes. Otherwise the ids live in the landing tree and
    not in its parent must sit in a carrier record naming one of the claimed
    work items, and the landing's watermark may carry no record that neither
    the carrier nor the parent holds; ids added with no carrier, or with no
    claimed work item (`claim_source` names the claim read), refuse.
    `landing_fold_lag(root, rev) -> lines` names how the watermark at a
    commit or the index's tree lags the carrier's fold: a recorded carrier
    mark above its own, or a carrier record it lacks; [] with no carrier.

New form (the generated cell, joined): request: a repository root, to read or bump the watermark or fold the carrier into it; a repository root, a work item and per-space counts, to reserve; a repository root, a landing tree, its parent tree, the claimed work items and where they were read, to judge a landing; or a repository root and a commit or index tree, to measure its lag; answer: each id space's mark, refused for an absent or malformed watermark; the marks after a bump with each raised space's old and new mark, refused for a malformed watermark; each reserved space's inclusive range, or a refusal naming why; the folded marks, or a refusal when there is nothing to fold; one refusal naming the ids and why, or none when the landing passes; or one line per way the watermark lags the carrier's fold, none when it does not

| Clause | Class | Disposition |
|---|---|---|
| "`read_watermark(root) -> {space: int}`" | S | a binding name: docstring prose outside the body |
| "reads `docs/id-watermark`, the only record of which ids have ever been allocated," | B | M, LLR-526: "The id watermark records each id space's mark, the highest id ever allocated in it." |
| "and RAISES on an absent or malformed file rather than degrading to zero" | B | M, LLR-526: "Reading it refuses a watermark that is absent, or that holds a line other than a blank line, a comment, or a space and a whole number, rather than reading any space as holding no id." |
| "— the degrade would free every id space at once." | C | leaves the body; rationale |
| "It supplies the floor a mint counts from: the next id in a space is `max(mark, live maximum) + 1`," | B | E, LLR-153: "next_wi_id counts from max(the docs/id-watermark mark, the sweep of every spec FILENAME under docs/work/ and docs/archive/work/, active/<branch>/ included) + 1 - never max(live) alone" |
| "so an id held anywhere is an id taken." | C | leaves the body; rationale |
| "`bump_watermark(root) -> (marks, raised)`" | S | a binding name: docstring prose outside the body |
| "records the result, raising every mark to the live maximum," | B | M, LLR-526: "A bump raises each declared space's mark to the highest id live in that space, never lowering a mark" |
| "propagating a malformed file's error" | B | M, LLR-526: "A watermark it cannot read is refused and left as it was." |
| "and starting from zero only on the file's first creation," | B | M, LLR-526: "a space the watermark holds no line for starts from zero, as every space does when the bump creates the watermark" |
| "so a mark only ever rises" | B | M, LLR-526: "never lowering a mark" |
| "and a deleted id is never re-minted." | C | leaves the body; the consequence, SR-174's obligation |
| "It reads the LIVE tree," | B | M, LLR-526: "the highest id live in that space" |
| "so a minting caller may only call it once the minted artifact is on disk, or it records a number nothing holds." | C | leaves the body; an instruction to the caller; kept as docstring prose |
| "It carries every `# reservation: <SPACE> <low>-<high> (<WI-NNN>)` record verbatim," | B | M, LLR-526: "keeps every correction and reservation record the watermark carries" |
| "as every writer of the file does." | B | M, LLR-362: "Every watermark writer preserves the records it receives." |
| "`reserve_ids(root, wi, counts) -> ranges`" | S | a binding name: docstring prose outside the body |
| "reserves ids for a work item the trunk claim holds" | B | A-T, LLR-362 gains "A reservation names one work item, refused unless a claimed spec on the integration branch's tip holds it"; driven by `tests/test_id_carrier.py::test_each_reserve_refusal_writes_nothing[wi-not-claimed]`; the module is tagged by TC-401 |
| "on the id carrier" | B | M, LLR-362: "The carrier is a shared ref holding the id watermark for every lane-minted space apart from any lane's branch." |
| "(`refs/heads/id-carrier`," | S | a binding name: docstring prose outside the body; the carrier ref's name |
| "one commit per reservation," | B | A-N, LLR-362 gains "it moves the carrier by one commit, parented on the tip it read, by compare-and-swap"; driven by `tests/test_id_carrier_git.py::test_each_reservation_is_one_commit_on_the_carrier`; breakage: each carrier commit is written with no parent |
| "moved by compare-and-swap)," | B | M, LLR-362: "A refused reserve argument or lost compare-and-swap writes neither the carrier nor the receiving watermark." |
| "for every watermark space except WI, OI and DP, which stay trunk-minted;" | B | A-T, LLR-362 gains "The lane-minted spaces are every watermark space but the work-item, open-item and dual-plan spaces, which the integration branch mints."; driven by `tests/test_id_carrier.py::test_the_carrier_spaces_are_every_space_but_the_trunk_minted_three`; the module is tagged by TC-401 |
| "each range starts one above the larger of the carrier's mark and trunk's committed mark," | B | M, LLR-362: "Each range starts one above the larger of the carrier's mark and the integration branch's committed mark" |
| "and every refusal writes nothing." | B | M, LLR-362: "A refused reserve argument or lost compare-and-swap writes neither the carrier nor the receiving watermark." |
| "`fold_watermark(root)`" | S | a binding name: docstring prose outside the body |
| "folds the carrier tip's records" | B | M, LLR-362: "only a fold copies one into a watermark" |
| ", and the marks they justify," | B | A-T, LLR-362 gains "the carrier contributing only its records and the marks they justify"; driven by `tests/test_id_carrier.py::test_the_carrier_contributes_only_its_records_and_the_marks_they_justify`; the module is tagged by TC-401 |
| "into the working file, both sides of a conflicted one included:" | B | A-T, LLR-362 gains "A fold reads both sides of a conflicted watermark"; driven by `tests/test_id_carrier_git.py::test_fold_ids_on_a_conflicted_watermark`; tagged TC-401 |
| "each space's maximum, the union of the records, and the basis from the live ids." | B | M, LLR-362: "each space's maximum mark, the union of reservation and correction records, and a basis computed from the receiving tree's live ids" |
| "`landing_id_refusal(root, landing_rev, parent_rev, wi_ids, claim_source=...) -> refusal or None`" | S | a binding name: docstring prose outside the body |
| "is the one landing check both landing routes ask" | C | leaves the body; who calls it |
| "(the merge slot passes the lane's base, its merge base with trunk, as the parent; a hand squash, HEAD)." | B | M, LLR-363: "An identity is added when the lane's tip holds it and its merge base with the integration branch does not, and a hand landing also judges an identity its staged tree adds over the integration branch's tip." |
| "A landing adding no carrier-space id passes." | B | M, LLR-363: "A landing with no added carrier-space identity passes without a reservation." |
| "Otherwise the ids live in the landing tree and not in its parent must sit in a carrier record naming one of the claimed work items," | B | M, LLR-363: "A landing whose added carrier-space identities all lie in records naming its claimed work item passes; an added identity outside such a record" |
| "and the landing's watermark may carry no record that neither the carrier nor the parent holds;" | B | M, LLR-363: "or a landing-only record refuses before landing" |
| "ids added with no carrier, or with no claimed work item" | B | M, LLR-363: "an unreadable claim when identities were added, a missing carrier" |
| "(`claim_source` names the claim read)," | S | a binding name: docstring prose outside the body; the parameter's meaning |
| "refuse." | B | M, LLR-363: "refuses before landing" |
| "`landing_fold_lag(root, rev) -> lines`" | S | a binding name: docstring prose outside the body |
| "names how the watermark at a commit or the index's tree lags the carrier's fold:" | B | M, LLR-363: "Each landing carries the fold of the carrier tip it read: the automated landing refreshes a lagging tip, and the hand landing folds its staged watermark and refuses while it still lags." |
| "a recorded carrier mark above its own, or a carrier record it lacks;" | B | A-T, LLR-362 gains "A watermark lags the carrier when the carrier's records justify a mark above its own or hold a record it lacks, each lag named"; driven by `tests/test_id_carrier.py::test_a_recorded_mark_above_the_files_is_a_lag`; `tests/test_id_carrier.py::test_a_carrier_record_the_file_lacks_is_a_lag`; `tests/test_id_carrier.py::test_a_file_ahead_of_the_carrier_does_not_lag`; the module is tagged by TC-401 |
| "[] with no carrier." | B | A-T, LLR-362 gains "with no carrier nothing lags"; driven by `tests/test_id_carrier.py::test_no_lag_when_the_file_holds_the_fold_or_there_is_no_carrier`; the module is tagged by TC-401 |

#### IF-141 (call, CMP-006; LLR-183) in `project-trajectory/scripts/trace.py`

Old body:

    `effective_hats(row, sr_by_id, srs_of=None) -> sorted hat
    names` — one design row's effective perspective set: its own `Hat-Refs`
    unioned with those of its SR parents (a child's read up its parent chain
    when `srs_of`, the requirement tree's up map, is given), derived on every
    read instead of copied down at
    authoring time, so a re-ruled parent propagates with no child edit. A
    dangling `SR-Refs` contributes nothing and does not raise; unresolved
    parentage is the orphan pass's finding, not this derivation's.

New form (the generated cell, joined): request: one design row, the requirements by id and, optionally, the requirement tree's upward map; answer: the row's effective perspective names, sorted

| Clause | Class | Disposition |
|---|---|---|
| "`effective_hats(row, sr_by_id, srs_of=None) -> sorted hat names`" | S | a binding name: docstring prose outside the body |
| "— one design row's effective perspective set: its own `Hat-Refs` unioned with those of its SR parents" | B | M, LLR-183: "A design row's effective set is derived as its own names unioned with those of its system-requirement parents, sorted and each name once" |
| "(a child's read up its parent chain when `srs_of`, the requirement tree's up map, is given)," | B | M, LLR-183: "where the requirement tree's upward relation is given, those its parent chain reaches" |
| "derived on every read instead of copied down at authoring time," | B | M, LLR-183: "so the design row's cell holds only what its own decomposition raised" |
| "so a re-ruled parent propagates with no child edit." | C | leaves the body; the consequence of deriving |
| "A dangling `SR-Refs` contributes nothing and does not raise;" | B | M, LLR-183: "a dangling parent contributes nothing rather than raising" |
| "unresolved parentage is the orphan pass's finding, not this derivation's." | C | leaves the body; whose finding it is |

#### IF-145 (exit-code, CMP-006; LLR-001, LLR-002) in `project-trajectory/scripts/trace.py`

Old body:

    the gate verdict the harness reads back from this CLI. Every
    checking arm answers in 0 and 1: `--strict` exits 1 when any orphan,
    status, integrity, placeholder, schema or off-spine finding exists;
    `--strict-integrity` exits 1 on an integrity finding alone, leaving the
    gate-scoped classes ungated; `--accept modified --check` exits 1 only when
    a brief exists, a row still owes an operator act, and the rendered text differs
    from the file. Without a strict flag a checking run exits 0 having still
    printed every finding, so a harness reading the code alone must pass one.
    The writer arms (`--bump-ids`, `--reserve-ids`, `--fold-ids`,
    `--correct-mark`, `--mint-acceptance-brief`) and the `--tests-for` listing
    run no checks and exit on their own refusal instead.

New form (the generated cell, joined): checking runs: 0 clean · 1 a finding under --strict, an integrity finding under --strict-integrity, or a stale brief under --accept modified --check

| Clause | Class | Disposition |
|---|---|---|
| "the gate verdict the harness reads back from this CLI." | C | leaves the body; who reads it |
| "Every checking arm answers in 0 and 1:" | F | stays: the form |
| "`--strict` exits 1 when any orphan, status, integrity, placeholder, schema or off-spine finding exists;" | B | M, LLR-001: "Under the strict flag the run exits 1 when it holds any finding a declared rule fails the strict check on, an orphan among them" |
| "`--strict-integrity` exits 1 on an integrity finding alone, leaving the gate-scoped classes ungated;" | B | M, LLR-002: "Asked for alone, the integrity floor exits 1 when the run holds any integrity finding and 0 when it holds none" |
| "`--accept modified --check` exits 1 only when a brief exists, a row still owes an operator act, and the rendered text differs from the file." | B | A-T, LLR-001 gains "Asked to check the acceptance brief's freshness, the run exits 1 when the brief exists, an act is owed and the brief's content differs from its rendering, the derived stamp lines aside, and 0 when there is no brief, when no act is owed or when the content agrees."; driven by `tests/test_trace_briefs.py::test_a_changed_cell_makes_it_stale`; `tests/test_trace_briefs.py::test_a_row_added_after_the_brief_makes_it_stale`; `tests/test_trace_briefs.py::test_a_current_brief_passes_the_check`; `tests/test_trace_briefs.py::test_a_missing_brief_is_a_no_op_not_a_failure`; `tests/test_trace_briefs.py::test_a_closed_window_is_a_no_op`; `tests/test_trace_briefs.py::test_a_SNAPSHOT_README_ONLY_commit_leaves_the_brief_FRESH`; no row stated the brief's freshness check (plan 3.3 expected LLR-565, whose parents are about prompts and the assumption section, so the exit contract goes to LLR-001 under SR-157, whose inventory names the checkers' exit contracts); each test gains TC-001's tag |
| "Without a strict flag a checking run exits 0" | B | A-T, LLR-001 gains "without a strict flag a run that judges the registries exits 0 whatever it holds"; driven by `tests/test_trace.py::test_orphan_node_flagged_in_outline_and_graph`; the module is tagged by TC-001 |
| "having still printed every finding," | B | dropped as false of the code: without a strict flag no finding line prints on standard output: the gating printer prints nothing, only the advisories and the three always-printed classes print as warning lines, and the report lists every finding |
| "so a harness reading the code alone must pass one." | C | leaves the body; rationale |
| "The writer arms (`--bump-ids`, `--reserve-ids`, `--fold-ids`, `--correct-mark`, `--mint-acceptance-brief`) and the `--tests-for` listing run no checks" | B | A-N, LLR-001 gains "A writer arm or the test listing does only that and runs no check: a strict flag beside it gates nothing and no report is written."; driven by `tests/test_trace.py::test_a_writer_arm_or_the_listing_runs_no_check`; breakage: the bump arm is not dispatched before the checks; the listing arm likewise |
| "and exit on their own refusal instead." | B | M, LLR-263: "It runs no check and exits 0, or 1 when the name resolves to no indexed file, or 2 naming the candidates when it resolves to several." |

#### IF-146 (file, CMP-006; LLR-001) in `project-trajectory/scripts/trace.py`

Old body:

    `docs/test/report.md`, rewritten whole on every checking run
    under `--docs`. It carries the metric counts, the SR -> LLR -> TC matrix,
    the orphan, integrity, status and advisory sections, the flag-gated
    off-spine, draft, area and status sections, the vouched-vs-mechanized
    acceptance split, and two renderings of one join: a line-reviewable
    SN -> SR -> LLR -> TC outline and a small, diff-friendly Mermaid DAG
    coloured by orphan and draft state. It is a composite artifact written for
    reading, never a parsing surface: no reader is promised a stable grammar,
    and the reviewed truth stays the registries it joins.

New form (the generated cell, joined): the traceability report, Markdown: the metric counts, the requirement-to-design-to-test matrix, the orphan, integrity, status and advisory sections, the flag-gated off-spine, draft, area and status sections, the verification split (mechanized, demonstrated, vouched), and two renderings of one join of needs, requirements, design rows and test cases, an indented outline and a Mermaid graph coloured by orphan and draft state; a surface for reading that promises a parser no grammar

| Clause | Class | Disposition |
|---|---|---|
| "`docs/test/report.md`," | F | stays: the form; the path becomes the artifact's class |
| "rewritten whole on every checking run" | B | M, LLR-001: "Every run that judges the registries rewrites the report file whole" |
| "under `--docs`." | F | stays: the form; where it sits becomes the class too; the form names no path |
| "It carries the metric counts, the SR -> LLR -> TC matrix, the orphan, integrity, status and advisory sections, the flag-gated off-spine, draft, area and status sections, the vouched-vs-mechanized acceptance split, and two renderings of one join: a" | F | stays: the form |
| "line-reviewable" | C | leaves the body; why |
| "SN -> SR -> LLR -> TC outline and a" | F | stays: the form |
| "small, diff-friendly" | C | leaves the body; why |
| "Mermaid DAG coloured by orphan and draft state." | F | stays: the form |
| "It is a composite artifact written for reading, never a parsing surface: no reader is promised a stable grammar," | F | stays: the form; the format's promise |
| "and the reviewed truth stays the registries it joins." | C | leaves the body; where the truth lives |

#### IF-166 (file, CMP-006; LLR-001) in `project-trajectory/scripts/trace.py`

Old body:

    `docs/test/report.html`, written only under `--html` and
    rewritten whole on every run that passes it — a run without the flag leaves
    whatever the last one wrote. One self-contained page, inline CSS and zero
    JS, carrying the SN -> SR -> LLR -> TC forest as a collapsible `<details>`
    tree: every node labelled with its status, its orphan flag and its title,
    orphan and draft nodes coloured. It renders the join `docs/test/report.md`
    states and promises no parser a grammar.

New form (the generated cell, joined): the traceability page, one self-contained HTML document, styles inline and no script: the joined forest of needs, requirements, design rows and test cases as a collapsible tree of details elements, every node labelled with its status, its orphan flag and its title, orphan and draft nodes coloured; a surface for reading that promises a parser no grammar

| Clause | Class | Disposition |
|---|---|---|
| "`docs/test/report.html`," | F | stays: the form; the path becomes the artifact's class |
| "written only under `--html`" | B | M, LLR-001: "Asked for its HTML view, the run also writes one self-contained page" |
| "and rewritten whole on every run that passes it" | B | M, LLR-001: "Asked for its HTML view, the run also writes one self-contained page" |
| "— a run without the flag leaves whatever the last one wrote." | B | M, LLR-001: "a run that does not ask for the page leaves the last one as it was" |
| "One self-contained page, inline CSS and zero JS," | F | stays: the form |
| "carrying the SN -> SR -> LLR -> TC forest as a collapsible `<details>` tree: every node labelled with its status, its orphan flag and its title, orphan and draft nodes coloured." | F | stays: the form |
| "It renders the join `docs/test/report.md` states" | B | M, LLR-001: "holding the same join as a collapsible tree" |
| "and promises no parser a grammar." | F | stays: the form; the format's promise |

#### IF-233 (cli, CMP-006; LLR-263) in `project-trajectory/scripts/trace.py`

Old body:

    `--tests-for MODULE` prints, one per line and sorted, the test
    files the spine links to a file: the design rows whose `Implements:` tags
    the file carries (the Implements index of the repository holding the docs
    directory), the test cases whose `Verifies` names one of those rows, and
    the paths under the declared test root (`stack.ini` `[paths] tests` in the
    docs directory, default `tests`) in those cases' `Evidence`. The registries
    and `stack.ini` are read from the directory `--docs` names, else
    `<root>/docs`. MODULE is an indexed file's path, a trailing part of one, or
    a stem. It runs no checks and exits 0 with the listing, possibly empty; 1
    when no file an `Implements:` tag names matches MODULE; 2, naming the
    candidates, when it matches more than one.

New form (the generated cell, joined): --tests-for MODULE, MODULE an indexed file's path, a trailing part of one, or its stem, with the optional --docs DIR and --root DIR: the linked test files, one path per line · exit 0 listed, 1 no indexed file matches, 2 several match, naming them

| Clause | Class | Disposition |
|---|---|---|
| "`--tests-for MODULE`" | F | stays: the form |
| "prints, one per line" | B | M, LLR-263: "The spine checker's command-line arm prints the listing for the one file the name resolves to, one path per line" |
| "and sorted, the test files the spine links to a file:" | B | M, LLR-263: "The listing for a file is, sorted and distinct, the evidence paths under the declared test root of every test case" |
| "the design rows whose `Implements:` tags the file carries (the Implements index of the repository holding the docs directory)," | B | M, LLR-263: "the back-link index from the repository holding that directory" |
| "the test cases whose `Verifies` names one of those rows," | B | M, LLR-263: "of every test case, of any status, whose Verifies names a design row the back-link index names that file for" |
| "and the paths under the declared test root (`stack.ini` `[paths] tests` in the docs directory, default `tests`) in those cases' `Evidence`." | B | M, LLR-263: "and the test root from the stack profile's declared tests path (default tests)" |
| "The registries and `stack.ini` are read from the directory `--docs` names, else `<root>/docs`." | B | M, LLR-263: "the test-case registry and the stack profile are read from the docs directory the command is pointed at, else the repository's own" |
| "MODULE is an indexed file's path, a trailing part of one, or a stem." | F | stays: the form; the argument's value; how a name resolves is LLR-263's |
| "It runs no checks and exits 0 with the listing, possibly empty;" | B | M, LLR-263: "It runs no check and exits 0" |
| "1 when no file an `Implements:` tag names matches MODULE;" | B | M, LLR-263: "or 1 when the name resolves to no indexed file" |
| "2, naming the candidates, when it matches more than one." | B | M, LLR-263: "or 2 naming the candidates when it resolves to several" |

### 4.2 Group 3's rows and cases

**LLR-001** (CLARITY; detail 1,966 to 2,523 characters: over 2,000; 2,577 once
review round 1 amended one clause, section 22.8). Gains four
clauses: an example row (its id ending -000) is never part of the join and is
no orphan (IF-001); without a strict flag a run that judges the registries
exits 0 whatever it holds (IF-145); a writer arm or the test listing does only
that and runs no check, a strict flag beside it gating nothing and no report
written (IF-145); and the acceptance brief's freshness check, exit 1 when the
brief exists, an act is owed and its content differs from its rendering (the
derived stamp lines aside), exit 0 with no brief, no act owed or the content
agreeing (IF-145). No row stated the freshness check: plan 3.3 pointed it at
LLR-565, whose parents (SR-146, SR-203) are about prompts and the assumption
section, so the exit contract lands here under SR-157, whose inventory names
"the strict flag families and their stated exit contracts". Clause to test
(TC-001; `tests/test_trace.py` module-tagged, the three golden nodes, and the
six freshness-check tests, which gain TC-001's tag):

| Clause | Test |
|---|---|
| loads the four registries | `tests/test_trace.py::test_the_engine_is_a_load_call_then_a_judging_call` |
| the orphan set: a requirement with no design row or test case | `tests/test_trace.py::test_orphan_sr_fails_strict` |
| a design row or test case with no parent | `tests/test_trace.py::test_a_design_row_or_a_case_with_no_parent_is_an_orphan` (new: no TC-001 test drove it; the drivers were TC-560's and an unregistered unit test) |
| a need with no requirement | `tests/test_trace.py::test_sr_with_no_sn_link_is_an_orphan` |
| exits 1 under the strict flag | `tests/test_trace.py::test_orphan_sr_fails_strict` |
| a fully linked chain exits 0 under it | `tests/test_trace.py::test_happy_chain_is_orphan_free` |
| the orphan report names each at-fault id | `tests/test_trace.py::test_orphan_sr_fails_strict`; `tests/test_trace_golden.py::test_golden_orphaned_spine` |
| an example row is never part of the join (new) | `tests/test_trace.py::test_an_example_row_joins_nothing_and_orphans_nothing` (new) |
| under the strict flag, exit 1 on any finding a declared rule fails, an orphan among them, 0 on none | `tests/test_trace.py::test_orphan_sr_fails_strict`; `tests/test_trace.py::test_accepted_blank_phase_fails_strict_schema`; `tests/test_trace.py::test_happy_chain_is_orphan_free` |
| without a strict flag, exit 0 whatever it holds (new) | `tests/test_trace.py::test_orphan_node_flagged_in_outline_and_graph` |
| a writer arm or the listing runs no check, the strict flag gating nothing, no report written (new) | `tests/test_trace.py::test_a_writer_arm_or_the_listing_runs_no_check` (new) |
| the freshness check: exit 1 when the brief exists, an act is owed and the content differs (new) | `tests/test_trace_briefs.py::test_a_changed_cell_makes_it_stale`; `tests/test_trace_briefs.py::test_a_row_added_after_the_brief_makes_it_stale` |
| the derived stamp lines aside (new) | `tests/test_trace_briefs.py::test_a_SNAPSHOT_README_ONLY_commit_leaves_the_brief_FRESH` |
| exit 0 with no brief, no act owed, or the content agreeing (new) | `tests/test_trace_briefs.py::test_a_missing_brief_is_a_no_op_not_a_failure`; `tests/test_trace_briefs.py::test_a_closed_window_is_a_no_op`; `tests/test_trace_briefs.py::test_a_current_brief_passes_the_check` |
| two library calls: loading returns the rows, an absent registry empty; judging returns the findings, orphans and status findings among them; no registry, no finding | `tests/test_trace.py::test_the_engine_is_a_load_call_then_a_judging_call` |
| every judging run rewrites the report whole | `tests/test_trace.py::test_every_checking_run_writes_the_report_anew` |
| the report's counts, matrix, orphan, integrity and advisory sections, the flag- and row-called sections, the status findings, the verification split | `tests/test_trace_golden.py::test_golden_clean_spine`; `tests/test_trace_golden.py::test_golden_offspine_rich_spine`; `tests/test_trace_golden.py::test_golden_orphaned_spine` |
| the join as an indented outline and a graph marking orphan and drafted rows | `tests/test_trace.py::test_report_has_text_outline_and_mermaid_graph`; `tests/test_trace.py::test_orphan_node_flagged_in_outline_and_graph`; `tests/test_trace.py::test_draft_sn_is_exempt_from_sr_rule` (`class SN_002 draft`) |
| the HTML view: self-contained, styles inline, no script, the collapsible tree, each node's id, status, orphan flag and title, orphan and drafted rows marked | `tests/test_trace.py::test_html_view_is_self_contained`; `tests/test_trace.py::test_the_html_view_labels_each_node_and_a_run_without_the_flag_leaves_it` |
| a run not asking for the page leaves the last one | `tests/test_trace.py::test_the_html_view_labels_each_node_and_a_run_without_the_flag_leaves_it` |
| advisories as warning lines | `tests/test_trace.py::test_the_console_caps_each_failing_class_and_closes_on_the_summary` |
| under a strict flag, the failing findings as lines naming their class | `tests/test_trace.py::test_strict_failure_prints_findings_to_console` |
| the orphan class cut at ten with one line counting the rest | `tests/test_trace.py::test_the_console_caps_each_failing_class_and_closes_on_the_summary` |
| the integrity class likewise | `tests/test_trace.py::test_the_integrity_cut_counts_only_what_it_leaves_unprinted` |
| the status class likewise | `tests/test_trace.py::test_the_status_class_is_cut_at_ten_lines_too` (new: no test drove the status class's cut) |
| the last line one summary counting each tier's rows, the orphans and the integrity findings | `tests/test_trace.py::test_the_console_caps_each_failing_class_and_closes_on_the_summary` |

**LLR-002** (CLARITY; 648 to 795). Gains "A breach of the id watermark's rules
is an integrity finding too: a live id above its space's mark, or a mark risen
past what its records justify." (IF-042's "an id-watermark breach"). Clause to
test (TC-002; `tests/test_registry_checks.py` module-tagged, its node in
`tests/test_trace.py`, and the two watermark tests, which gain TC-002's tag):

| Clause | Test |
|---|---|
| a duplicate id | `tests/test_registry_checks.py::test_duplicate_id_fails_strict`; `tests/test_registry_checks.py::test_a_duplicate_id_fails_the_integrity_floor_alone` (new: no test ran a duplicate under the floor alone) |
| a malformed id against the declared patterns | `tests/test_registry_checks.py::test_malformed_id_fails_strict`; `tests/test_trace.py::test_strict_integrity_ignores_orphans_but_fails_bad_ids` |
| each comma-separated registry's rows against its header's column count | `tests/test_registry_checks.py::test_short_row_fails_strict_integrity`; `tests/test_registry_checks.py::test_unquoted_comma_fails_strict_integrity_with_loud_detail`; `tests/test_registry_checks.py::test_structure_swept_across_all_registry_csvs`; control `tests/test_registry_checks.py::test_quoted_comma_control_passes` |
| a test case's design row decomposing one of its requirements | `tests/test_registry_checks.py::test_incoherent_sr_llr_pair_fails_strict_integrity`; control `tests/test_registry_checks.py::test_coherent_sr_llr_pairs_pass` |
| each runs on the always-valid integrity floor | the floor runs above, and `tests/test_registry_checks.py::test_harness_runs_registry_integrity_at_g1` (the harness runs it from its lowest rung) |
| the id vocabulary spans the ten spaces (MOD the legacy id for REPO rows) | `tests/test_registry_checks.py::test_the_id_vocabulary_spans_the_ten_id_spaces` (new, one case per space: no test checked the off-spine spaces' patterns) |
| a watermark breach is an integrity finding: a live id above its mark (new) | `tests/test_id_watermark.py::test_the_rules_are_actually_WIRED_INTO_the_integrity_floor` |
| a mark risen past what its records justify (new) | `tests/test_id_watermark.py::test_a_rise_above_every_record_is_refused` |
| alone, the floor exits 1 on any integrity finding, 0 on none; a clean set exits 0; orphans never affect it | `tests/test_trace.py::test_strict_integrity_ignores_orphans_but_fails_bad_ids` |

**LLR-362** (CLARITY; 1,055 to 1,608). Gains: the lane-minted spaces (every
watermark space but the work-item, open-item and dual-plan spaces, which the
integration branch mints); a reservation names one work item, refused unless a
claimed spec on the integration branch's tip holds it; it moves the carrier by
one commit, parented on the tip it read; a fold reads both sides of a
conflicted watermark, the carrier contributing only its records and the marks
they justify; and what a lag is (the carrier's records justifying a mark above
the watermark's own or holding a record it lacks, each lag named; with no
carrier nothing lags). Three standing clauses (a committed record unchanged
across every parent, every writer preserving the records, a mark rising only by
allocation, a ruled correction or a covering record) were driven only by
TC-158's tests, which verify the requirement and the interface but no design
row; those tests gain TC-401's tag. Clause to test (TC-401;
`tests/test_id_carrier.py` module-tagged, the `tests/test_id_carrier_git.py`
nodes, and the tagged watermark tests):

| Clause | Test |
|---|---|
| a shared ref holding the watermark for every lane-minted space, apart from any lane's branch | `tests/test_id_carrier_git.py::test_first_reservation_seeds_the_carrier_from_trunk` (one orphan commit whose tree is the one file; the lane's file left uncommitted) |
| the lane-minted spaces (new) | `tests/test_id_carrier.py::test_the_carrier_spaces_are_every_space_but_the_trunk_minted_three` |
| a reservation names one work item, refused unless a claimed spec holds it (new) | `tests/test_id_carrier.py::test_each_reserve_refusal_writes_nothing` (`wi-not-claimed`, and the empty, listed and malformed items); `tests/test_id_carrier.py::test_the_work_item_refuses_anything_but_one_id` |
| one commit, parented on the tip it read (new) | `tests/test_id_carrier_git.py::test_each_reservation_is_one_commit_on_the_carrier` (new) |
| by compare-and-swap | `tests/test_id_carrier_git.py::test_a_lost_race_refuses_with_nothing_written` |
| one record per requested space, its inclusive range and work item | `tests/test_id_carrier_git.py::test_sequential_reservations_are_disjoint` |
| each range one above the larger of the carrier's and the integration branch's mark | `tests/test_id_carrier.py::test_a_range_starts_one_above_the_larger_of_carrier_and_trunk`; `tests/test_id_carrier_git.py::test_stale_base_reservations_are_disjoint` |
| reservations in sequence or at once, from any bases, disjoint | `tests/test_id_carrier_git.py::test_sequential_reservations_are_disjoint`; `tests/test_id_carrier_git.py::test_stale_base_reservations_are_disjoint` |
| a refused argument or a lost swap writes neither the carrier nor the watermark | `tests/test_id_carrier.py::test_each_reserve_refusal_writes_nothing`; `tests/test_id_carrier_git.py::test_a_lost_race_refuses_with_nothing_written` |
| the first reservation creates the carrier from the committed watermark | `tests/test_id_carrier_git.py::test_first_reservation_seeds_the_carrier_from_trunk` |
| only a reservation writes a record, only a fold copies one | `tests/test_id_watermark.py::test_bump_ids_keeps_every_reservation_record`; `tests/test_id_watermark.py::test_correct_mark_keeps_every_reservation_record` (each writes none; tagged); `tests/test_id_carrier_git.py::test_first_reservation_seeds_the_carrier_from_trunk` (the verb's fold) |
| a fold reads both sides of a conflicted watermark (new) | `tests/test_id_carrier_git.py::test_fold_ids_on_a_conflicted_watermark` |
| the carrier contributes only its records and the marks they justify (new) | `tests/test_id_carrier.py::test_the_carrier_contributes_only_its_records_and_the_marks_they_justify` |
| each space's maximum mark, the union of the records, the basis from live ids | `tests/test_id_carrier.py::test_the_fold_takes_each_spaces_maximum_and_the_union_of_records`; `tests/test_id_carrier.py::test_the_fold_collapses_duplicates_and_sorts_by_space_then_low`; `tests/test_id_carrier_git.py::test_fold_ids_on_a_conflicted_watermark` (the basis) |
| a lag: a justified mark above its own, or a record it lacks, each named (new) | `tests/test_id_carrier.py::test_a_recorded_mark_above_the_files_is_a_lag`; `tests/test_id_carrier.py::test_a_carrier_record_the_file_lacks_is_a_lag`; `tests/test_id_carrier.py::test_a_file_ahead_of_the_carrier_does_not_lag` |
| with no carrier nothing lags (new) | `tests/test_id_carrier.py::test_no_lag_when_the_file_holds_the_fold_or_there_is_no_carrier` |
| a committed record unchanged across every parent | `tests/test_id_watermark.py::test_an_altered_committed_record_is_refused`; `tests/test_id_watermark.py::test_a_deleted_committed_record_is_refused`; `tests/test_id_watermark.py::test_a_merge_dropping_one_parents_record_is_refused` (tagged) |
| every writer preserves the records it receives | `tests/test_id_watermark.py::test_bump_ids_keeps_every_reservation_record`; `tests/test_id_watermark.py::test_correct_mark_keeps_every_reservation_record` (tagged); `tests/test_id_carrier_git.py::test_fold_ids_on_a_conflicted_watermark` |
| a mark rises only by allocation, a ruled correction or a covering record | `tests/test_id_watermark.py::test_a_hand_raised_mark_is_a_finding` (nothing justifies more than the live maximum); `tests/test_id_watermark.py::test_the_sanctioned_correction_still_passes_every_arm`; `tests/test_id_watermark.py::test_a_rise_covered_by_a_reservation_record_passes`; `tests/test_id_watermark.py::test_a_rise_above_every_record_is_refused` (tagged) |

**LLR-565** (CLARITY; 2,035 to 2,067: over 2,000). Gains "assumptions before
surrogates" (IF-075's assumption-then-surrogate order). Clause to test (TC-664;
`tests/test_acceptance_model.py` module-tagged and the nodes its evidence names):

| Clause | Test |
|---|---|
| the one computation of the rows owing an act, against their recorded copies | `tests/test_acceptance_model.py::test_an_entry_with_no_row_owing_a_first_acceptance_is_a_re_acceptance` |
| the judging briefs compose their rows from it: the first-acceptance brief its requirements' chains, the amendment brief its moved rows | `tests/test_adjudicate_brief.py::test_the_first_acceptance_brief_carries_the_WHOLE_CHAIN`; `tests/test_amendment_brief_links.py::test_the_brief_shows_each_moved_link_beside_its_accepted_cells` |
| one entry per requirement whose chain (the requirement, every design row beneath it, the cases verifying them) holds an owing row | `tests/test_requirement_tree.py::test_the_re_acceptance_model_owes_a_drafted_grandchilds_first_acceptance`; `tests/test_routed_link_owed.py::test_the_model_lists_the_moved_chains_and_not_the_unjudged_one` |
| a Drafted or status-less row owes its first acceptance, under an accepted unmoved requirement too | `tests/test_trace_briefs.py::test_reaccept_brief_owes_a_drafted_llr_under_an_accepted_undrifted_sr`; `tests/test_snapshot_readers.py::test_a_row_missing_its_status_or_phase_cell_is_an_integrity_finding` |
| an accepted row whose accepted cells or adjudicated links moved owes a sitting | `tests/test_routed_link_owed.py::test_a_link_moved_alone_puts_its_chain_in_the_model`; `tests/test_trace_briefs.py::test_reaccept_brief_shows_before_after_and_added_rows` |
| first acceptance when any row of the chain owes one, else a re-acceptance | `tests/test_acceptance_model.py::test_an_entry_with_no_row_owing_a_first_acceptance_is_a_re_acceptance` |
| against a record: changed (moved cells before and after), added, removed and drafted rows only | `tests/test_trace_briefs.py::test_reaccept_brief_shows_before_after_and_added_rows`; `tests/test_trace_briefs.py::test_a_released_rungs_re_acceptance_renders_its_diff_in_the_collapsed_block` (removed); `tests/test_acceptance_model.py::test_a_drafted_row_unchanged_since_its_record_is_listed_as_drafted` |
| with no record, only a chain owing a first acceptance, its entry stating nothing is accepted and listing every row | `tests/test_acceptance_model.py::test_with_no_record_only_a_chain_owing_a_first_acceptance_is_listed_whole` (new: the existing driver, the grandchild test, asserted neither the statement nor the whole chain) |
| a requirement the record lacks awaits its first acceptance, every row listed | `tests/test_acceptance_model.py::test_a_requirement_the_record_lacks_awaits_its_first_acceptance_with_every_row` |
| each entry carries each registry's recorded-copy stamp | `tests/test_snapshot_readers.py::test_the_operators_brief_and_open_items_name_each_registrys_own_copy` |
| the assumption model: each owing assumption and surrogate with identity, why, moved cells and chain | `tests/test_acceptance_model.py::test_the_assumption_model_gives_each_owing_row_its_chain_and_nothing_when_none_owes` |
| assumptions before surrogates (new) | same test (`["DA-001", "DA-002", "SUR-001", "SUR-002"]`) |
| the brief's assumption section renders that model | `tests/test_open_items_assumptions.py::test_the_page_renders_the_briefs_model_and_counts_it` (the brief's headings are the model's rows) |
| either model empty is an answer: nothing owed | `tests/test_trace_briefs.py::test_reaccept_brief_empty_when_nothing_is_modified`; the assumption-model test's settled tree |
| a judging brief left empty refuses, naming its scope | `tests/test_adjudicate_brief.py::test_an_amendment_scope_that_no_longer_differs_REFUSES_by_naming_it`; `tests/test_adjudicate_brief.py::test_the_first_acceptance_brief_REFUSES_once_the_rows_are_ruled` |

**Cases amended** (text only, each `Accepted`): TC-001's method and expected,
which said only "Run the trace suite; a linked chain is orphan-free and an
injected orphan fails --strict" and "Satisfies the acceptance folded into
LLR-001", now state each LLR-001 clause its tests drive, the flag and the suite
names scrubbed (149 to 2,233 characters); TC-002's likewise for LLR-002, the
ten spaces and the watermark breach (161 to 1,154); TC-401's gain the carrier's
spaces, the unclaimed work item, one commit per reservation, what the carrier
contributes to a fold, the lag, the writers keeping records and the floor's
record and rise rules (815 to 2,080); TC-664's expected gains "assumptions
before surrogates" (1,637 to 1,668). No case states a clause another row owns.

The constraining rows this group does **not** amend (every clause of their
bodies M, E, F, S, C, X or D7, or A in another row): LLR-183 (IF-141), LLR-263
(IF-233), LLR-363 and LLR-526 (IF-101).

### 4.3 Group 3's new tests, red first

Each new test passed against the tree, then failed against a one-line breakage of the code it
drives (one byte-exact replace, the module's bytecode cleared, one test by node id, the source
restored in the same process):

| Breakage | Test | Failing assertion | Result |
|---|---|---|---|
| a design row naming no requirement is no orphan | `test_a_design_row_or_a_case_with_no_parent_is_an_orphan` | `AssertionError: # Coverage & Traceability Report` | 1 failed in 5.96s |
| a test case verifying nothing is no orphan | `test_a_design_row_or_a_case_with_no_parent_is_an_orphan` | `AssertionError: # Coverage & Traceability Report` | 1 failed in 5.85s |
| the status class prints none of its findings | `test_the_status_class_is_cut_at_ten_lines_too` | `AssertionError: ['WARNING (advisory): id-watermark monotonicity NOT checked — no committed docs/id-watermark to compare against (first...no LLR (and V` | 1 failed in 5.75s |
| the working set keeps example rows | `test_an_example_row_joins_nothing_and_orphans_nothing` | `AssertionError: WARNING (advisory): IF IF-000 names both Requestors and Consumers — the far side names the DIRECTION (requestors put information into ` | 1 failed in 5.81s |
| the bump arm is not dispatched before the checks | `test_a_writer_arm_or_the_listing_runs_no_check` | `AssertionError: WARNING (advisory): id-watermark monotonicity NOT checked — no committed docs/id-watermark to compare against (first commit, shallow c` | 1 failed in 7.12s |
| the listing arm is not dispatched before the checks | `test_a_writer_arm_or_the_listing_runs_no_check` | `AssertionError:` | 1 failed in 6.45s |
| the performance-budget space has no id pattern | `test_the_id_vocabulary_spans_the_ten_id_spaces` | `KeyError: 'PB'` | 1 failed, 9 passed in 0.34s |
| a repeated id is not reported | `test_a_duplicate_id_fails_the_integrity_floor_alone` | `AssertionError: WARNING (advisory): id-watermark monotonicity NOT checked — no committed docs/id-watermark to compare against (first commit, shallow c` | 1 failed in 5.57s |
| each carrier commit is written with no parent | `test_each_reservation_is_one_commit_on_the_carrier` | `AssertionError: assert '1' == '2'` | 1 failed in 3.41s |
| with no record, an entry claims a record exists | `test_with_no_record_only_a_chain_owing_a_first_acceptance_is_listed_whole` | `AssertionError: {'id': 'SR-002', 'title': 'Requirement 2', 'kind': 'accept', 'baseline': '', ...}` | 1 failed in 0.25s |
| with no record, an accepted chain is listed too | `test_with_no_record_only_a_chain_owing_a_first_acceptance_is_listed_whole` | `AssertionError: [{'id': 'SR-001', 'title': 'Requirement 1', 'kind': 'reaccept', 'baseline': '', ...}, {'id': 'SR-002', 'title': 'Requi... 'reaccept', ` | 1 failed in 0.25s |
<!-- fig: cmd="brk.py (a scratch runner outside the repository): one byte-exact replace per row, one pytest node, restore" rev="the worktree ahead of the group 3 commit" -->

### 4.4 Group 3's items for the coordinator

- **D7 proposed, refused**: IF-089's "`analyze` ... does no I/O" (purity: the
  judging call's result is stated as the findings from what was loaded,
  LLR-001's words; no consumer observes a read; slice 2's IF-199 purity clause
  was granted). The coordinator refused it as false of the code: it is X,
  with "is pure over the loaded bag" beside it (section 22).
- **X (false of the code, dropped)**: IF-145's "having still printed every
  finding" (without a strict flag): the gating printer prints nothing without a
  strict flag; only the advisories and the three always-printed classes print,
  as warning lines, and the report lists every finding. The rest of the clause
  ("exits 0") is A-T in LLR-001.
- **Where a clause landed against the plan**: IF-145's acceptance-brief clause
  is A-T in LLR-001, not E in LLR-565 (plan 3.3, entry 1): no row states the
  freshness check, and LLR-565's parents (SR-146, SR-203) do not cover an exit
  contract, where SR-157's inventory does. Six existing tests in
  `tests/test_trace_briefs.py` gain TC-001's tag.
- **Tags crossing cases**: TC-158 (verifying SR-174 and IF-101, no design row)
  held the only drivers of three LLR-362 clauses; nine of its tests gain
  TC-401's tag, two of them TC-002's too. Found, not fixed: TC-158 verifies an
  interface and a requirement but no design row.
- **CLARITY cuts made**: none. **Obligations brought back**: none.
- **E rows quoted, not touched**: LLR-118 (IF-075's open-items page), LLR-153
  (IF-101's mint), LLR-201 (IF-001's off-spine joins), LLR-263 (IF-145's
  listing exits).
- **Found, not fixed**: LLR-001's "the orphan, integrity and status classes cut
  at ten lines each" names three classes; the gating printer cuts every failing
  class the same way. True as written; not widened.
- **Pins re-pinned (found by the group's run, fixed in this commit)**: four
  test fixtures keyed on IF-001's old cell, which the group's regeneration
  turned from a one-line string into the multi-line form its body generates.
  `tests/test_baseline_snapshot.py` drove off-spine drift by replacing the
  old cell's words "printed whole for the harness" (six tests failed, "fixture
  substring not found"); it now replaces "four kinds of line", words of the new
  form. `tests/test_gen_open_items.py`, `tests/test_trace_briefs.py` and
  `tests/test_snapshot_readers.py` found the cell by its one-line shape and
  wrote an amendment that no longer parsed (three tests failed, "does not
  parse as TOML"); each now finds the cell in either shape and writes the
  amendment before its closing quotes. The group's run: `9 failed, 3857
  passed, 3 skipped` before the fix; the nine then `9 passed`, and the four
  modules whole `303 passed`.
- **Pins in the scripts**: none. `trace.py` has no source-line pin
  (`tests/test_generated_newlines.py` pins one site, in the open-items
  generator) and no test pins its module docstring; `docs/interface-reference.md`
  is the generated view of these bodies (the trunk step's regeneration
  rewrites it). `trace.py --help` prints the whole module docstring
  (`argparse` description), so its ten contract paragraphs change for the
  RESYNC entry's help-text sentence.

## 5. Group 4: readiness, the schedule, the review set and the derived stage

### 5.1 The bodies

#### IF-054 (file, CMP-006; LLR-058, LLR-288) in `docs/work/README.md`

Old body:

    the same registry read for READINESS. A row offers its status,
    its `needs` edges (an entry prefixed `~` is a SOFT edge and never blocks)
    and the optional `priority`, `exclusive`, `est_tokens` and
    `safety_class` keys. An absent optional key reads as its documented default,
    and the defaults are chosen to fail closed: an absent safety class is
    `unclassified` and is never scheduled, an absent priority is 0, an absent
    exclusive is empty. A hard edge is satisfied only by an integrated `done`
    predecessor — a cancelled one never satisfies it. An `OI-###` entry in
    `needs` is the row's edge to an open item (IF-073,
    requirements/open-items.toml): satisfied once the item leaves `pending`,
    and until then the row reads `blocked`, the item named. A placeholder row
    may hold nothing but its item — a title, a safety class, the `OI-###`
    edge and a `specref` naming the item's registry record. RULING an item
    updates every open row citing it in the same commit: its Done-when gains
    the decided criteria citing the item (a gate on a person's act gets a
    confirmation criterion), its `specref` names a real spec, and its title,
    build tier, `sr_refs` and safety class move where the ruling changes them
    — or the row closes. A commit that rules an item while a citing row's
    Done-when stays untouched is refused, at the pre-commit hook and for every
    lane commit at the merge slot.

New form (the generated cell, joined): the work registry read for readiness: each row's status; its needs edges, each a work-item or open-item id, a tilde marking a soft edge; the optional priority (an integer, absent 0), exclusive keys (absent empty), estimated tokens and safety class (absent unclassified); a placeholder row holding a title, a safety class, its open-item edge and a spec reference

| Clause | Class | Disposition |
|---|---|---|
| "the same registry read for READINESS." | C | leaves the body; what the seam is |
| "A row offers its status, its `needs` edges" | F | stays: the form |
| "(an entry prefixed `~` is a SOFT edge" | F | stays: the form |
| "and never blocks)" | B | M, LLR-058: "A soft edge, a needs entry marked with a tilde, never blocks" |
| "and the optional `priority`, `exclusive`, `est_tokens` and `safety_class` keys." | F | stays: the form |
| "An absent optional key reads as its documented default," | F | stays: the form; the schema's documented default, as plan 3.3's worked sample for this body puts it in the form |
| "and the defaults are chosen to fail closed:" | C | leaves the body; rationale |
| "an absent safety class is `unclassified`" | F | stays: the form; the documented default |
| "and is never scheduled," | B | M, LLR-058: "a work item whose declared safety class is absent or outside the vocabulary, or contradicts its dual plan mode or the kind its structural evidence implies, reads as unclassified and is never on the frontier" |
| "an absent priority is 0, an absent exclusive is empty." | F | stays: the form; the documented defaults |
| "A hard edge is satisfied only by an integrated `done` predecessor — a cancelled one never satisfies it." | B | M, LLR-058: "The ready set contains exactly the work items whose hard work-item predecessors are done" |
| "An `OI-###` entry in `needs` is the row's edge to an open item" | F | stays: the form; a needs edge may be an open-item id |
| "(IF-073, requirements/open-items.toml):" | C | leaves the body; an interface citation and a path |
| "satisfied once the item leaves `pending`," | B | M, LLR-058: "whose open-item edges name only items present in the open-items registry and not pending" |
| "and until then the row reads `blocked`, the item named." | B | M, LLR-288: "such a row reads blocked, with one reason code per holding item naming it pending or unknown" |
| "A placeholder row may hold nothing but its item — a title, a safety class, the `OI-###` edge and a `specref` naming the item's registry record." | F | stays: the form; the placeholder row's shape, as plan 3.3's worked sample puts it in the form |
| "RULING an item updates every open row citing it in the same commit:" | B | E, LLR-298: "Every work row open in the parent tree whose needs cite the item must, in the same commit, close by moving under the archive, be removed, or keep a non-empty Done-when section whose raw text differs from its parent text" |
| "its Done-when gains the decided criteria citing the item (a gate on a person's act gets a confirmation criterion)," | C | leaves the body; an authoring instruction (the process document's open-items section); no reader checks what the criteria say; kept as docstring prose |
| "its `specref` names a real spec," | B | E, LLR-299: "report the row when the spec reference carries an open-item anchor naming an item its needs do not cite, and when none of the items it cites is pending or absent from the registry" |
| "and its title, build tier, `sr_refs` and safety class move where the ruling changes them" | C | leaves the body; an authoring instruction; no reader checks it; kept as docstring prose |
| "— or the row closes." | B | E, LLR-298: "close by moving under the archive, be removed" |
| "A commit that rules an item while a citing row's Done-when stays untouched is refused," | B | E, LLR-298: "otherwise the commit is refused, naming the row and the item" |
| "at the pre-commit hook" | B | E, LLR-298: "The pre-commit hook's ruling-sync step applies the comparison to HEAD and the staged tree" |
| "and for every lane commit at the merge slot." | B | E, LLR-298: "merge admission applies it to the lane's commits one at a time" |

#### IF-073 (file, CMP-006; LLR-288, LLR-299) in `docs/requirements/open-items.toml`

Old body:

    one `[open_item.OI-###]` table per owner decision, carrying
    `title`, `status`, `raised`, `one_line`, `decision`, `blast_radius`,
    `options` and `recommendation`. `status` is `pending` or `ruled`. WORK
    ITEMS POINT TO OPEN ITEMS (WI-790): what an item is, and when one is
    filed, is process.md §5, "Open items". The held work item
    cites the item in its own `needs` and reads `blocked` until the item
    leaves `pending`; an open item carries no work-item pointer. Rows filed
    before WI-790 may carry `wi_refs`: it is history, preserved as written,
    and no reader derives a relationship from it; new rows carry none.
    Every pending row is filed together with a queued or claimed work item
    citing it: a queued citer is the item's placeholder, and a claimed citer
    holds a step its Done-when names. Only a pending row such a work item
    cites renders as a brief card, and a pending row no queued or claimed
    work item cites is an error. RULING an item
    updates the rows that cite it IN THE SAME COMMIT: each citing row's
    Done-when gains the decided criteria citing the item (a gate on a
    person's act gets a confirmation criterion, e.g. "OI-98 ruled
    2026-10-NN: the re-sync was performed"), its `specref` leaves this
    registry for a real spec, and its `title`, `buildtier`, `sr_refs` and
    `safety_class` move where the ruling changes them — or the row closes.
    A commit that rules an item and leaves a citing row's Done-when
    untouched is refused. A claimed citer's Done-when already names the
    step: the ruling commit ticks that item and adds no evidence there.
    A ruled row is history, and the Decisions log is
    its record. What a ruling asked for stays findable: a ruled item is
    carried when a work item in an open or complete directory names it in
    its text, when a later open item names it and is `pending` (or `ruled`
    and itself carried), or when its optional `follow_up` cell says what
    carried the ruling out, or `none — <why>`. A follow-up item names the
    item it continues. `gen_open_items.py --ruled-cover` reports each ruled
    item none of these carries, warn-only. `-000` example rows are dropped,
    and an absent registry renders an empty queue rather than failing, so a
    repo carrying no decisions still has the surface.

New form (the generated cell, joined): the open-items registry, TOML: one open_item table per owner decision, keyed by its open-item id, carrying title, status (pending or ruled), raised, one_line, decision, blast_radius, options and recommendation; an optional follow_up on a ruled item, saying what carried the ruling out or none with the reason; and, on rows filed before work items cited their items, a historical wi_refs

| Clause | Class | Disposition |
|---|---|---|
| "one `[open_item.OI-###]` table per owner decision, carrying `title`, `status`, `raised`, `one_line`, `decision`, `blast_radius`, `options` and `recommendation`." | F | stays: the form |
| "`status` is `pending` or `ruled`." | F | stays: the form |
| "WORK ITEMS POINT TO OPEN ITEMS (WI-790): what an item is, and when one is filed, is process.md §5, "Open items"." | C | leaves the body; a work-item citation and a pointer to the process document; kept as prose |
| "The held work item cites the item in its own `needs`" | B | M, LLR-288: "Attach to each work row the id and title of every open item its needs cite" |
| "and reads `blocked` until the item leaves `pending`;" | B | M, LLR-288: "is unmet while a cited item is pending or absent from the open-items registry; such a row reads blocked" |
| "an open item carries no work-item pointer." | B | E, LLR-153: "with no work-item pointer" |
| "Rows filed before WI-790 may carry `wi_refs`: it is history, preserved as written," | F | stays: the form; the historical optional key; the work-item citation leaves the form |
| "and no reader derives a relationship from it;" | B | E, LLR-153: "an open item's wi_refs joins nothing" |
| "new rows carry none." | B | E, LLR-153: "a draft carrying an [open_item] table also mints a pending open item from it, with no work-item pointer" |
| "Every pending row is filed together with a queued or claimed work item citing it:" | B | M, LLR-299: "a pending open item that no queued or claimed work item cites in its needs" |
| "a queued citer is the item's placeholder, and a claimed citer holds a step its Done-when names." | C | leaves the body; an authoring definition; no reader distinguishes the two beyond counting both as citers; kept as prose |
| "Only a pending row such a work item cites renders as a brief card," | B | E, LLR-118: "the pending open items that queued or claimed work items cite in their needs, as decision briefs beside the queued or claimed rows citing them" |
| "and a pending row no queued or claimed work item cites is an error." | B | M, LLR-299: "Report as an error, whatever the gate and before the checker's no-work-items return, a pending open item that no queued or claimed work item cites in its needs" |
| "RULING an item updates the rows that cite it IN THE SAME COMMIT:" | B | E, LLR-298: "Every work row open in the parent tree whose needs cite the item must, in the same commit, close by moving under the archive, be removed, or keep a non-empty Done-when section whose raw text differs from its parent text" |
| "each citing row's Done-when gains the decided criteria citing the item (a gate on a person's act gets a confirmation criterion, e.g. "OI-98 ruled 2026-10-NN: the re-sync was performed")," | C | leaves the body; an authoring instruction; no reader checks what the criteria say; kept as prose |
| "its `specref` leaves this registry for a real spec," | B | M, LLR-299: "report the row when the spec reference carries an open-item anchor naming an item its needs do not cite, and when none of the items it cites is pending or absent from the registry" |
| "and its `title`, `buildtier`, `sr_refs` and `safety_class` move where the ruling changes them" | C | leaves the body; an authoring instruction; no reader checks it; kept as prose |
| "— or the row closes." | B | E, LLR-298: "close by moving under the archive, be removed" |
| "A commit that rules an item and leaves a citing row's Done-when untouched is refused." | B | E, LLR-298: "otherwise the commit is refused, naming the row and the item" |
| "A claimed citer's Done-when already names the step: the ruling commit ticks that item and adds no evidence there." | C | leaves the body; an authoring instruction; kept as prose |
| "A ruled row is history, and the Decisions log is its record." | C | leaves the body; history; kept as prose |
| "What a ruling asked for stays findable:" | C | leaves the body; purpose |
| "a ruled item is carried when a work item in an open or complete directory names it in its text, when a later open item names it and is `pending` (or `ruled` and itself carried)," | B | E, LLR-370: "first covers each ruled item that a work item with a status in COVERING_STATUSES names (draft, queued, active and deferred, and done for complete/), each whose follow_up cell is not blank after trimming, and each that a later pending item names; it then covers each earlier ruled item that a covered ruled item names" |
| "or when its optional `follow_up` cell says what carried the ruling out, or `none — <why>`." | F | stays: the form; the optional key and its value (whether it covers the item is LLR-370's, above) |
| "A follow-up item names the item it continues." | C | leaves the body; an authoring instruction; kept as prose |
| "`gen_open_items.py --ruled-cover` reports each ruled item none of these carries, warn-only." | B | E, LLR-370: "ruled_cover_lines renders the report: one WARN line per finding naming the item and its title, then the count, or one vacuous line with no registry" |
| "`-000` example rows are dropped," | B | E, LLR-058: "the example row and a row whose id is not an open-item id left out" |
| "and an absent registry renders an empty queue rather than failing," | B | E, LLR-118: "the page claiming an empty queue only when there is neither" |
| "so a repo carrying no decisions still has the surface." | C | leaves the body; rationale |

#### IF-071 (call, CMP-008; LLR-058) in `project-trajectory/scripts/schedule.py`

Old body:

    the frontier read a generated surface projects. The same
    loaders and `frontier`/`evaluate` give a renderer the ordering an integrator
    acts on, so the ranking is derived ONCE here and never recomputed in a
    second ranker that could disagree. OPTIONAL by construction: this module may
    be absent from a scaffold, and a guarded import that yields nothing must
    degrade to an empty frontier block rather than an error.

New form (the generated cell, joined): request: a repository root, then the work items read from it with the open-item states and, optionally, the reserved work items; answer: the work items, then each work item's readiness record in the deterministic order, or the ready ones alone

| Clause | Class | Disposition |
|---|---|---|
| "the frontier read a generated surface projects." | C | leaves the body; who reads it |
| "The same loaders and `frontier`/`evaluate`" | S | a binding name: docstring prose outside the body |
| "give a renderer the ordering an integrator acts on," | B | M, LLR-058: "The status page's generated frontier block is drawn from this derivation, in its order" |
| "so the ranking is derived ONCE here and never recomputed in a second ranker that could disagree." | C | leaves the body; rationale; kept as prose |
| "OPTIONAL by construction: this module may be absent from a scaffold," | C | leaves the body; a fact about deployment; the requestor's posture is the next clause |
| "and a guarded import that yields nothing must degrade to an empty frontier block rather than an error." | B | M, LLR-058: "a generator that finds no scheduler renders no frontier block rather than failing" |

#### IF-085 (call, CMP-008; LLR-058) in `project-trajectory/scripts/schedule.py`

Old body:

    the same frontier read held at ONE import site for a family of
    readers. Importing this module has no side effects — it defines constants
    and functions and runs nothing, its CLI entry sitting behind the main guard
    — so a single guarded import may be shared by siblings that read it through
    that one home, and the absent case is a plain `None` every reader can test.

New form (the generated cell, joined): request: one import of the scheduler, shared by its readers; answer: the scheduler, or none where the kit carries no scheduler

| Clause | Class | Disposition |
|---|---|---|
| "the same frontier read held at ONE import site for a family of readers." | C | leaves the body; what the seam is |
| "Importing this module has no side effects — it defines constants and functions and runs nothing, its CLI entry sitting behind the main guard —" | B | A-N, LLR-058 gains "importing the scheduler runs nothing: its command runs only when it is invoked"; driven by `tests/test_schedule.py::test_importing_the_scheduler_runs_nothing`; a line printed at import |
| "so a single guarded import may be shared by siblings that read it through that one home," | C | leaves the body; rationale (the requestors' arrangement); kept as prose |
| "and the absent case is a plain `None` every reader can test." | F | stays: the form; the answer when absent |

#### IF-171 (cli, CMP-008; LLR-058) in `project-trajectory/scripts/schedule.py`

Old body:

    the argv surface of the derivation, one required subcommand
    deep. `--root` (default the cwd) belongs to the top-level parser and is
    accepted ONLY before the subcommand; `ready` takes `--explain` (every WI
    with its disposition and reason codes, not only the frontier) and
    `--format text|json`; `simulate` takes `--jobs N` (default 2) and the same
    `--format`. Nothing here writes, spawns or touches git — the surface
    loads the work registry, derives, prints and exits. With no subcommand it
    prints help and returns 2, the code an unknown subcommand or an unknown
    flag also returns; a `--jobs` below 1 is refused with 2 like any malformed
    flag.

New form (the generated cell, joined): [--root DIR] before one required command: ready [--explain] [--format text|json], or simulate [--jobs N] [--format text|json], N an integer of at least 1

| Clause | Class | Disposition |
|---|---|---|
| "the argv surface of the derivation, one required subcommand deep." | F | stays: the form; the grammar: one required command (what the seam is leaves) |
| "`--root`" | F | stays: the form |
| "(default the cwd)" | B | A-N, LLR-058 gains "reading the project root it is given, else the working directory"; driven by `tests/test_schedule.py::test_the_command_reads_the_working_directory_and_two_workers_when_given_neither`; the root's default moved off the working directory |
| "belongs to the top-level parser and is accepted ONLY before the subcommand;" | F | stays: the form; the grammar's order; its refusal after the command is the unknown-option clause below |
| "`ready` takes `--explain`" | F | stays: the form |
| "(every WI with its disposition and reason codes, not only the frontier)" | B | M, LLR-058: "or with its explanation every work item with its disposition and reason codes" |
| "and `--format text\|json`;" | F | stays: the form |
| "`simulate` takes `--jobs N`" | F | stays: the form |
| "(default 2)" | B | A-N, LLR-058 gains "simulating over the worker count it is given, else two"; driven by `tests/test_schedule.py::test_the_command_reads_the_working_directory_and_two_workers_when_given_neither`; the worker count's default one, not two |
| "and the same `--format`." | F | stays: the form |
| "Nothing here writes, spawns or touches git — the surface loads the work registry, derives, prints and exits." | B | A-N, LLR-058 gains "The derivation and its command write no file and start no process"; driven by `tests/test_schedule.py::test_the_derivation_and_its_command_write_no_file_and_start_no_process`; the ready command writes a file; the simulate command starts a process |
| "With no subcommand it prints help and returns 2," | B | M, LLR-058: "Given no command, it prints its usage and exits 2" |
| "the code an unknown subcommand or an unknown flag also returns;" | B | A-N, LLR-058 gains "A worker count below one, an unknown command or option and a root given after the command are each refused as a usage error, exiting 2."; driven by `tests/test_schedule.py::test_an_unknown_command_or_option_or_a_root_after_the_command_is_a_usage_error`; unknown arguments passed over (parse_known_args) |
| "a `--jobs` below 1 is refused with 2 like any malformed flag." | B | A-T, LLR-058 (the usage-error clause added above, which now states the exit for a worker count below one); driven by `tests/test_schedule.py::test_cli_simulate_refuses_a_jobs_ceiling_below_one` |

#### IF-172 (stdout, CMP-008; LLR-058) in `project-trajectory/scripts/schedule.py`

Old body:

    what the derivation PRINTS, two shapes over one computation.
    `--format json` emits the same records the library returns: `ready` a JSON
    array of per-WI objects keyed `id`, `status`, `concurrency`, `rank`,
    `disposition`, `priority`, `downstream`, `hard_path`, `exclusive_keys` and
    `reasons`, two-space indent with sorted keys, and `simulate` one object
    carrying `jobs` and `rounds`, each round a list of WI ids. `--format text`
    emits one fixed-width line per record — id, concurrency, rank, priority,
    downstream count, hard-path length, with `--explain` adding the
    disposition and the `;`-joined reason codes — or one `round N (k): ids`
    line per simulated round. An empty answer is a printed sentence, never a
    silent empty stream.

New form (the generated cell, joined): ready, JSON: an array of per-work-item objects keyed id, status, concurrency, rank, disposition, priority, downstream, hard_path, exclusive_keys, reasons and open_items (each holding item's id and title), two-space indented with sorted keys; simulate, JSON: one object carrying jobs and rounds, each round a list of work-item ids, two-space indented; text: one fixed-width line per record giving its id, concurrency, rank=, P and its priority, down= and path=, the explained line adding its disposition after the id and its semicolon-joined reason codes last; one round N (k): ids line per simulated round; an empty text answer is one line: schedule: no ready work items, schedule: (empty registry) or schedule: nothing to schedule

| Clause | Class | Disposition |
|---|---|---|
| "what the derivation PRINTS, two shapes over one computation." | C | leaves the body; what the seam is |
| "`--format json` emits the same records the library returns:" | B | M, LLR-058: "or as JSON (an array of the per-item records, an object carrying the rounds)" |
| "`ready` a JSON array of per-WI objects keyed `id`, `status`, `concurrency`, `rank`, `disposition`, `priority`, `downstream`, `hard_path`, `exclusive_keys` and `reasons`," | F | stays: the form; the form adds open_items, the eleventh key the code emits (each holding item's id and title, since the open-item readiness change); the body's list was short of it |
| "two-space indent with sorted keys," | F | stays: the form |
| "and `simulate` one object carrying `jobs` and `rounds`, each round a list of WI ids." | F | stays: the form |
| "`--format text` emits one fixed-width line per record — id, concurrency, rank, priority, downstream count, hard-path length, with `--explain` adding the disposition and the `;`-joined reason codes —" | F | stays: the form |
| "or one `round N (k): ids` line per simulated round." | F | stays: the form |
| "An empty answer is a printed sentence, never a silent empty stream." | B | M, LLR-058: "a text answer with nothing in it is one line saying so: that no work item is ready, that the registry is empty, or that there is nothing to schedule" |

#### IF-176 (call, CMP-006; LLR-058) in `project-trajectory/scripts/trace.py`

Old body:

    `open_item_states(root) -> {OI-###: status} | None` — the
    one reading of `docs/requirements/open-items.toml` the scheduler's
    readiness gate shares with the spine checks. Each minted row maps to its
    `status` stripped and lowercased; a `-000` example row, and a row whose id
    does not start `OI-`, is left out. An absent registry answers None, never
    `{}`: None means there is nothing to resolve an open-item edge against,
    while an empty map means every named id is unresolved. The caller reads the
    answer and writes nothing back.

New form (the generated cell, joined): request: a repository root; answer: each open item's id with its status, or none where the repository carries no open-items registry, or a refusal naming a registry that does not parse

| Clause | Class | Disposition |
|---|---|---|
| "`open_item_states(root) -> {OI-###: status} \| None` —" | S | a binding name: docstring prose outside the body; the call and its signature; the answer's shape is the form |
| "the one reading of `docs/requirements/open-items.toml` the scheduler's readiness gate shares with the spine checks." | B | M, LLR-058: "Those states are the spine checker's one reading of that registry" |
| "Each minted row maps to its `status` stripped and lowercased;" | B | M, LLR-058: "each open-item row's status, trimmed and in lower case" |
| "a `-000` example row, and a row whose id does not start `OI-`, is left out." | B | M, LLR-058: "the example row and a row whose id is not an open-item id left out" |
| "An absent registry answers None, never `{}`:" | F | stays: the form; the answer's alphabet: none, not an empty map |
| "None means there is nothing to resolve an open-item edge against, while an empty map means every named id is unresolved." | C | leaves the body; what the two answers mean to a caller; kept as prose |
| "The caller reads the answer and writes nothing back." | B | A-N, LLR-058 (the clause added for IF-171); driven by `tests/test_schedule.py::test_the_derivation_and_its_command_write_no_file_and_start_no_process` |

#### IF-264 (call, CMP-008; LLR-288) in `project-trajectory/scripts/schedule.py`

Old body:

    `_load(root)` reads the work registry and the IF-073 operator
    registry together; `load_wis(rows, open_items=())` attaches to each row the
    id and title of every open item its `needs` cites. `hard_preds_satisfied`
    is the shared readiness predicate, used by disposition and mutex selection:
    an open-item edge is met once the item leaves `pending`. `evaluate` reads a
    row held by an unmet open-item edge as `blocked`, its record's
    `open_items` naming each item that holds it. Neither registry is mutated.
    The open item carries no pointer to the row; the row cites the item.

New form (the generated cell, joined): request: a repository root, or work rows with the open items they cite; then a work item with the work items' statuses and the open-item states; answer: the work items, each carrying the id and title of every open item its needs cite; whether the work item's every hard edge is met; and each work item's readiness record, naming the open items that hold it

| Clause | Class | Disposition |
|---|---|---|
| "`_load(root)`" | S | a binding name: docstring prose outside the body |
| "reads the work registry and the IF-073 operator registry together;" | B | M, LLR-288: "the titles read from the open-items registry through the shared registry carrier in either of its forms" |
| "`load_wis(rows, open_items=())`" | S | a binding name: docstring prose outside the body |
| "attaches to each row the id and title of every open item its `needs` cites." | B | M, LLR-288: "Attach to each work row the id and title of every open item its needs cite" |
| "`hard_preds_satisfied`" | S | a binding name: docstring prose outside the body |
| "is the shared readiness predicate, used by disposition and mutex selection:" | B | M, LLR-288: "The shared readiness predicate, which mutex candidacy also reads" |
| "an open-item edge is met once the item leaves `pending`." | B | M, LLR-288: "is unmet while a cited item is pending or absent from the open-items registry" |
| "`evaluate` reads a row held by an unmet open-item edge as `blocked`," | B | M, LLR-288: "such a row reads blocked" |
| "its record's `open_items` naming each item that holds it." | B | M, LLR-288: "its record lists exactly the holding items with their titles" |
| "Neither registry is mutated." | B | E, LLR-058: "The derivation and its command write no file and start no process" |
| "The open item carries no pointer to the row;" | B | E, LLR-153: "an open item's wi_refs joins nothing" |
| "the row cites the item." | B | M, LLR-288: "every open item its needs cite" |

#### IF-265 (call, CMP-006; LLR-288) in `project-trajectory/scripts/spine_carrier.py`

Old body:

    `load(path, "OI-ID")` supplies the scheduler's IF-073
    operator-registry rows under carrier-neutral column names. An absent file
    returns no rows; malformed content raises rather than publishing an empty
    queue. Both TOML and legacy CSV use the same load boundary.

New form (the generated cell, joined): request: the open-items registry's path under either carrier's spelling; answer: its rows under the carrier-neutral column names, no rows when neither carrier exists, or a refusal naming a registry that does not parse or stands under both carriers

| Clause | Class | Disposition |
|---|---|---|
| "`load(path, "OI-ID")`" | S | a binding name: docstring prose outside the body |
| "supplies the scheduler's IF-073 operator-registry rows under carrier-neutral column names." | F | stays: the form; the answer (the requestor and the interface citation leave) |
| "An absent file returns no rows;" | F | stays: the form; the answer when the registry is absent |
| "malformed content raises rather than publishing an empty queue." | B | M, LLR-288: "one that does not parse is refused, naming the file, rather than read as holding no item" |
| "Both TOML and legacy CSV use the same load boundary." | B | M, LLR-288: "through the shared registry carrier in either of its forms, the TOML file or the legacy CSV" |

#### IF-309 (call, CMP-008; LLR-367) in `project-trajectory/scripts/review_set.py`

Old body:

    `derive(lane, branch)` answers `(ReviewSet, None)` or `(None,
    refusal)` and never raises for a bad input: a refusal is a value, opening
    with its kind (`names no SR`, `malformed`, `empty`, `partial`), so the loop
    can route it as a failure. `ReviewSet` supplies `files` (the sorted test paths,
    the list a record digests), `listed` (evidence beside the set, never run),
    `gaps` (reported on a row touching no code), `code_touching`, and the
    printed `lines()` and `notes()`. Requestors do not interpret the derivation
    or take a hand list.

New form (the generated cell, joined): request: a lane checkout and the branch it is on; answer: the lane's review test set, holding its test files sorted, the evidence listed beside it, its gaps, whether the row touches code, and its printed lines and notes; or no set and a refusal opening with its kind: names no SR, malformed, empty or partial

| Clause | Class | Disposition |
|---|---|---|
| "`derive(lane, branch)`" | S | a binding name: docstring prose outside the body |
| "answers `(ReviewSet, None)` or `(None, refusal)`" | F | stays: the form |
| "and never raises for a bad input: a refusal is a value," | F | stays: the form; the answer's alphabet: a refusal is returned as the answer, not raised |
| "opening with its kind (`names no SR`, `malformed`, `empty`, `partial`)," | F | stays: the form |
| "so the loop can route it as a failure." | C | leaves the body; who calls it; kept as prose |
| "`ReviewSet` supplies `files` (the sorted test paths," | F | stays: the form; the answer; the row also states it: "It returns the sorted union of tagged test files" |
| "the list a record digests)," | C | leaves the body; the requestor's use; kept as prose |
| "`listed` (evidence beside the set," | F | stays: the form |
| "never run)," | B | M, LLR-367: "lists a tagged test case's non-test evidence and declared non-executable evidence without running it" |
| "`gaps`" | F | stays: the form |
| "(reported on a row touching no code)," | B | M, LLR-367: "a row not touching code reports gaps without refusal" |
| "`code_touching`, and the printed `lines()` and `notes()`." | F | stays: the form; the answer (the names stay as prose) |
| "Requestors do not interpret the derivation or take a hand list." | B | E, LLR-207: "it reads the commit checks and derived test set from the lane's own declarations, with no default" |

#### IF-310 (call, CMP-006; LLR-367) in `project-trajectory/scripts/gen_arch_map.py`

Old body:

    `read_test_tags(root, tests_dir, live_tcs)` for `review_set`,
    which reads a row's tagged files from the lane checkout. The answer is
    `({TC id: sorted node ids}, [finding])`; the requestor refuses on any
    finding, passing its file, line and detail through unchanged.

New form (the generated cell, joined): request: a repository root, its declared tests root and the live test-case ids; answer: each live test case's id with its sorted test node ids, and the findings, each naming its file, line, shape (misplaced, malformed, unknown or unreadable) and detail

| Clause | Class | Disposition |
|---|---|---|
| "`read_test_tags(root, tests_dir, live_tcs)`" | S | a binding name: docstring prose outside the body |
| "for `review_set`," | C | leaves the body; who calls it |
| "which reads a row's tagged files from the lane checkout." | B | M, LLR-367: "The derivation reads the lane's own tree" |
| "The answer is `({TC id: sorted node ids}, [finding])`;" | F | stays: the form |
| "the requestor refuses on any finding," | B | M, LLR-367: "or a test-declaration refusal refuse by name" |
| "passing its file, line and detail through unchanged." | B | M, LLR-367: "A test-declaration refusal carries each of the tag reader's findings unchanged, one to a line: its file, its line in that file, its shape and its detail" |

#### IF-311 (call, CMP-006; LLR-367) in `project-trajectory/scripts/spine_carrier.py`

Old body:

    `review_set` reads the SR, LLR and TC tiers of a lane checkout
    through `resolve(path)` then `load(live, id_col, keep_examples=False)`, the
    live rows with the examples left out. An absent carrier is the requestor's
    refusal, and the `SystemExit` a carrier that does not parse raises is its
    refusal too, so a broken registry never reads as an empty one.

New form (the generated cell, joined): request: a system-requirement, design-row or test-case registry's path in a lane checkout; answer: the live carrier's path, or none when neither carrier exists; then that registry's rows, its example rows left out, or a refusal naming a registry that does not parse or stands under both carriers

| Clause | Class | Disposition |
|---|---|---|
| "`review_set` reads the SR, LLR and TC tiers of a lane checkout" | F | stays: the form; the request (who calls it leaves) |
| "through `resolve(path)` then `load(live, id_col, keep_examples=False)`," | S | a binding name: docstring prose outside the body |
| "the live rows with the examples left out." | F | stays: the form |
| "An absent carrier is the requestor's refusal," | B | M, LLR-367: "unreadable or malformed registries" |
| "and the `SystemExit` a carrier that does not parse raises is its refusal too," | B | M, LLR-367: "unreadable or malformed registries" |
| "so a broken registry never reads as an empty one." | C | leaves the body; rationale |

#### IF-050 (file, CMP-006; LLR-186) in `project-trajectory/scripts/derive_stage.py`

Old body:

    the derived stage RECORD at `docs/stage`. A plain run writes the
    effective rung, its ordinal, the unfloored settled and live readings, the
    per-phase and per-phase-live breakdowns, the drafted count and a SHA-256
    FINGERPRINT of the declared derivation inputs, one `key = value` per line
    under a comment header. Every field is addressed BY NAME, so a reordered
    record can never hand a reader the wrong value. The fingerprint is the
    contract for the two reading postures: a selection or acceptance consumer
    reads through `kitlib.stage.read_stage`, which recomputes the fingerprint
    and trusts the recorded values only on a match, deriving fresh in memory
    otherwise, so none can act on a stale rung; a render leaf parses the
    committed record as it stands, so the page and the file it cites describe
    one commit. The record is DERIVED and never hand-set: it moves by accepting
    artifacts in a reviewed commit, and a hand-edited or cross-ladder value
    raises rather than reading as a rung.

New form (the generated cell, joined): the derived stage record, plain text with LF line ends: a comment header, then one key = value line per field, addressed by name: stage (the effective rung), stage-ord (its ordinal), stage-of (the ladder's length), floored (yes or no), settled-stage, live-stage, phase (a number, or (none)), per-phase and per-phase-live (phase=rung pairs joined by semicolons, or (none)), drafted (a count) and fingerprint (sha256: and the hex digest of the declared derivation inputs); then a comment line giving the date and revision it was computed at

| Clause | Class | Disposition |
|---|---|---|
| "the derived stage RECORD at `docs/stage`." | F | stays: the form; the artifact's class; the path leaves |
| "A plain run writes" | B | M, LLR-186: "The producer that turns registry rows into the stage record" |
| "the effective rung, its ordinal, the unfloored settled and live readings, the per-phase and per-phase-live breakdowns, the drafted count and a SHA-256 FINGERPRINT of the declared derivation inputs," | F | stays: the form; the fields; the form names all eleven the code writes (the body's list was short of stage-of, floored and phase), as the row does: "The file records the effective value, its derived position, the floored flag, the settled and live readings, the derived phase, both per-phase breakdowns, the draft count and the input fingerprint" |
| "one `key = value` per line under a comment header." | F | stays: the form |
| "Every field is addressed BY NAME," | F | stays: the form |
| "so a reordered record can never hand a reader the wrong value." | C | leaves the body; rationale |
| "The fingerprint is the contract for the two reading postures:" | C | leaves the body; what the seam is |
| "a selection or acceptance consumer reads through `kitlib.stage.read_stage`, which recomputes the fingerprint and trusts the recorded values only on a match, deriving fresh in memory otherwise," | B | E, LLR-185: "read_stage recomputes the fingerprint, returns the recorded record on a match with no registry parse, and derives fresh IN MEMORY otherwise" |
| "so none can act on a stale rung;" | C | leaves the body; rationale |
| "a render leaf parses the committed record as it stands, so the page and the file it cites describe one commit." | B | E, LLR-394: "The row whose rung is the recorded stage is marked current" |
| "The record is DERIVED and never hand-set:" | B | E, SR-049: "caching it as a derived value" |
| "it moves by accepting artifacts in a reviewed commit," | C | leaves the body; process; kept as prose |
| "and a hand-edited or cross-ladder value raises rather than reading as a rung." | B | E, LLR-185: "the require_rung guard that REFUSES rather than truncating" |

#### IF-165 (exit-code, CMP-006; LLR-186) in `project-trajectory/scripts/derive_stage.py`

Old body:

    the verdict every arm of this CLI answers in, 0 and 1 alone.
    `--check` returns 1 on an ABSENT `docs/stage` and on a record the recompute
    no longer reproduces, and 0 both on a record that still holds and on a file
    carrying no stage field — the scaffold placeholder, never derived and stale
    relative to nothing. The write run, `--print` and `--next-phase` return 0
    having done their work; `--phase-rule` returns 0 on a warned finding and 1
    only under `--strict`.

New form (the generated cell, joined): 0 the record current, or the placeholder, under the freshness check; a write, print or next-phase run done; or a phase-rule run that only warns · 1 an absent or stale record under the freshness check, or a phase-rule finding under the strict switch · 2 a malformed command line

| Clause | Class | Disposition |
|---|---|---|
| "the verdict every arm of this CLI answers in, 0 and 1" | F | stays: the form; the alphabet (what the seam is leaves) |
| "alone." | B | dropped as false of the code: a malformed command line is the argument parser's usage error, exit 2, which the form now lists |
| "`--check` returns 1 on an ABSENT `docs/stage` and on a record the recompute no longer reproduces," | B | M, LLR-186: "The freshness check exits 1, saying why on standard error, when the record is absent or the recompute no longer reproduces its field block" |
| "and 0 both on a record that still holds and on a file carrying no stage field —" | B | M, LLR-186: "and 0 when it does or the file is that placeholder" |
| "the scaffold placeholder, never derived and stale relative to nothing." | B | M, LLR-186: "treats the comment-only scaffold placeholder as not-yet-derived rather than stale" |
| "The write run, `--print` and `--next-phase` return 0 having done their work;" | B | M, LLR-186: "the write run, the run printing the record without writing it and the run printing the next phase each exit 0" |
| "`--phase-rule` returns 0 on a warned finding" | B | E, LLR-209: "findings print as WARN and exit 0" |
| "and 1 only under `--strict`." | B | E, LLR-209: "and `--strict` alone promotes them to FAIL" |

### 5.2 Group 4's rows and cases

**LLR-058** (CLARITY; detail 1,857 to 2,218 characters: over 2,000; 2,207 once the
coordinator's ruling cut "protected", section 22). Gains: the
command reads the project root it is given, else the working directory, and
simulates over the worker count it is given, else two; a worker count below
one, an unknown command or option and a root given after the command are each
refused as a usage error, exiting 2 (the existing "refusing a worker count
below one as a usage error" folds into this sentence, which now states the
exit its test already asserted); the derivation and its command write no file
and start no process; importing the scheduler runs nothing, its command
running only when it is invoked. No existing clause is corrected; one is
brought back unchanged ("protected", below). Clause to test (TC-058;
`tests/test_schedule.py` module-tagged; TC-253's three nodes in the same
module):

| Clause | Test |
|---|---|
| derived from the work-item registry | `tests/test_schedule.py::test_cli_ready_json_matches_library` (over a temporary registry) |
| the states of the open items its rows cite | `tests/test_schedule.py::test_oi_edge_pending_holds_the_wi_blocked`; `tests/test_schedule.py::test_oi_edge_satisfied_once_ruled` |
| the dispatcher reservations | `tests/test_schedule.py::test_deferred_reserved_excluded_with_reason_codes` |
| never from prose | `tests/test_schedule.py::test_readiness_is_derived_from_the_registry_never_from_prose` (new: it had no test) |
| terminally closed work excluded with its reason code | `tests/test_schedule.py::test_cancelled_wi_is_terminal_never_ready`; `tests/test_schedule.py::test_a_restructured_row_is_terminal_with_the_absorbed_reason_code`; `tests/test_handback.py::test_the_closed_spec_leaves_the_ready_frontier` (partial; gains TC-058's tag) |
| deferred work excluded | `tests/test_schedule.py::test_deferred_reserved_excluded_with_reason_codes`; `tests/test_schedule.py::test_draft_is_never_ready_and_keeps_its_own_reason_code` |
| reserved work excluded | `tests/test_schedule.py::test_deferred_reserved_excluded_with_reason_codes` |
| "protected" work excluded | **false of the code; brought back unchanged** (items, below): `tests/test_schedule.py::test_the_frontier_orders_one_concurrency_group_by_rank` puts a protected row on the frontier at rank 3 |
| exclusive-conflicting work excluded with its reason code | `tests/test_schedule.py::test_shared_exclusive_key_serializes`; `tests/test_schedule.py::test_reserved_wi_keeps_its_exclusive_key_even_unclassified` |
| a command printing the frontier | `tests/test_schedule.py::test_cli_prints_the_frontier_and_the_simulation_as_text_lines` |
| with its explanation, every work item with its disposition and reason codes | `tests/test_schedule.py::test_cli_explain_reports_every_wi_and_reasons`; `tests/test_schedule.py::test_cli_explain_text_formats_reason_lists` |
| a simulated schedule over a given number of workers | `tests/test_schedule.py::test_cli_simulate_serial_and_parallel` |
| text lines, one per record and one per round | `tests/test_schedule.py::test_cli_prints_the_frontier_and_the_simulation_as_text_lines` |
| JSON: an array of the per-item records, an object carrying the rounds | `tests/test_schedule.py::test_cli_ready_json_matches_library`; `tests/test_schedule.py::test_cli_explain_reports_every_wi_and_reasons`; `tests/test_schedule.py::test_cli_simulate_serial_and_parallel` |
| the root it is given, else the working directory (new) | `tests/test_schedule.py::test_the_command_reads_the_working_directory_and_two_workers_when_given_neither` (new); a given root by every command test above |
| the worker count it is given, else two (new) | the same new test; a given count by `tests/test_schedule.py::test_cli_simulate_serial_and_parallel` |
| a worker count below one: a usage error, exit 2 | `tests/test_schedule.py::test_cli_simulate_refuses_a_jobs_ceiling_below_one` |
| an unknown command or option, or a root after the command: a usage error, exit 2 (new) | `tests/test_schedule.py::test_an_unknown_command_or_option_or_a_root_after_the_command_is_a_usage_error` (new) |
| given no command, its usage and exit 2 | `tests/test_schedule.py::test_no_command_prints_the_usage_and_an_empty_text_answer_says_so` |
| an empty text answer is one line: no ready work item, an empty registry, nothing to schedule | the same test |
| the ready set: hard work-item predecessors done | `tests/test_schedule.py::test_hard_pred_satisfied_by_done_predecessor`; `tests/test_schedule.py::test_direct_and_transitive_hard_deps_never_coschedule`; `tests/test_schedule.py::test_cancelled_predecessor_does_not_satisfy_a_hard_dependency`; `tests/test_schedule.py::test_dangling_hard_pred_fails_closed` |
| open-item edges naming only items present and not pending | `tests/test_schedule.py::test_oi_edge_pending_holds_the_wi_blocked`; `tests/test_schedule.py::test_oi_edge_satisfied_once_ruled`; `tests/test_schedule.py::test_absent_oi_edge_fails_closed`; `tests/test_schedule.py::test_mixed_wi_and_oi_edges_both_gate` |
| the states are the spine checker's one reading | `tests/test_schedule.py::test_load_oi_status_resolves_a_real_open_items_registry`; `tests/test_schedule.py::test_load_oi_status_answers_empty_where_the_repo_has_no_registry` |
| each status trimmed and in lower case; the example row and a non-open-item id left out | `tests/test_schedule.py::test_an_open_items_state_is_its_trimmed_status_and_only_open_item_ids_count`; `tests/test_schedule.py::test_load_oi_status_resolves_a_real_open_items_registry` |
| no registry, no state, every open-item edge failing closed | `tests/test_schedule.py::test_load_oi_status_answers_empty_where_the_repo_has_no_registry` |
| a soft edge never blocks | `tests/test_schedule.py::test_soft_edge_does_not_block` |
| a safety class absent or outside the vocabulary: unclassified, never on the frontier, the others schedulable | `tests/test_schedule.py::test_missing_and_unknown_safetyclass_fail_closed_only_for_that_wi` |
| contradicting its dual plan mode | `tests/test_schedule.py::test_planmode_dual_contradicting_safetyclass_quarantines` (the row excluded) |
| contradicting the kind its structural evidence implies | `tests/test_schedule.py::test_ordinary_declaration_with_structural_spine_fails_closed` (it reads as unclassified), with an unclassified item never ready by `test_missing_and_unknown_safetyclass_fail_closed_only_for_that_wi` (items, below: no caller hands the frontier structural evidence) |
| a lane stopped early leaves the frontier through its terminal partial move | `tests/test_handback.py::test_the_closed_spec_leaves_the_ready_frontier` (ready before the claim, terminal after the partial close; gains TC-058's tag) |
| the status page's block drawn from the derivation, in its order | `tests/test_schedule.py::test_a_generated_view_projects_the_frontier_and_omits_it_without_the_scheduler` |
| a generator with no scheduler renders no block rather than failing | the same test |
| the derivation and its command write no file and start no process (new) | `tests/test_schedule.py::test_the_derivation_and_its_command_write_no_file_and_start_no_process` (new: every arm of the command over a registry citing an open item; the tree byte-identical and no process started) |
| importing the scheduler runs nothing; its command runs only when invoked (new) | `tests/test_schedule.py::test_importing_the_scheduler_runs_nothing` (new) |

Every clause is driven but the brought-back "protected". The row's text names
no code. Against SR-148 (rule 3): the new clauses are the command's defaults,
its usage refusals and that reading the registries writes and starts nothing,
inside SR-148's "from the repository's tracked registries and git history
alone"; none exceeds or contradicts it.

**Rows constraining a group 4 body and not amended** (every clause of their
bodies F, S, C, M, E or X): LLR-288 (IF-054, IF-073, IF-264, IF-265), LLR-299
(IF-073), LLR-367 (IF-309, IF-310, IF-311), LLR-186 (IF-050, IF-165).

**Cases amended** (text only): TC-058's `method`, which named the scheduler's
script and its flags ("Run schedule.py ...; ... across ready --explain, ready
--format json, simulate, and the dispatcher; ... Priority outranks ..."), now
states in contract prose each LLR-058 clause its tests drive (prose taking no
part, the defaults, the usage refusals at exit 2, no file written or process
started, an import running nothing, the partial lane leaving the frontier)
beside the LLR-123 ordering it already stated; its `expected`
("Satisfies SR-148 AcceptanceCriteria via the LLR-058 and LLR-123 detail
contracts") now says what holds. "And the dispatcher" is dropped: no test the
case names drives the dispatcher, and LLR-123 names none, so the case no longer
exceeds its rows. It does not state "protected" (brought back). Sizes: method
311 to 1,686, expected 80 to 562. No other case moves; TC-253's tests drive no
new clause.

**Tags.** `tests/test_handback.py::test_the_closed_spec_leaves_the_ready_frontier`
gains TC-058's function tag (its module is tagged TC-138, TC-156 and TC-184);
`tests/test_handback.py` is a slow module (`SLOW_MODULES`), and it joins the
group's run.

### 5.3 Group 4's new tests, red first

Each new test passed against the tree, then failed against a one-line breakage of the code it
drives (one byte-exact replace, the module's bytecode cleared, one test by node id, the source
restored in the same process):

| Breakage | Test | Failing assertion | Result |
|---|---|---|---|
| the root's default is the docs directory, not the working directory | `test_the_command_reads_the_working_directory_and_two_workers_when_given_neither` | `AssertionError: assert ['schedule:'] == ['WI-001', 'WI-002', 'WI-003']` | 1 failed in 0.33s |
| the worker count's default is one, not two | `test_the_command_reads_the_working_directory_and_two_workers_when_given_neither` | `AssertionError: assert ['round 1   (... (1): WI-003'] == ['round 1   (... (1): WI-003']` | 1 failed in 0.40s |
| unknown arguments are passed over rather than refused | `test_an_unknown_command_or_option_or_a_root_after_the_command_is_a_usage_error[unknown-option]` | `Failed: DID NOT RAISE SystemExit` | 1 failed in 0.33s |
| a root after the command is passed over rather than refused | `test_an_unknown_command_or_option_or_a_root_after_the_command_is_a_usage_error[root-after-the-command]` | `Failed: DID NOT RAISE SystemExit` | 1 failed in 0.33s |
| the ready command writes a log file | `test_the_derivation_and_its_command_write_no_file_and_start_no_process` | `AssertionError: assert {'docs/requir...\n+++\n', ...} == {'docs/requir...r = 3\n+++\n'}` | 1 failed in 0.38s |
| the simulate command starts a git process | `test_the_derivation_and_its_command_write_no_file_and_start_no_process` | `AssertionError: the scheduler started a process: (['git', '--version'],)` | 1 failed in 0.41s |
| an import prints a line | `test_importing_the_scheduler_runs_nothing` | `AssertionError: assert ('imported\n', '') == ('', '')` | 1 failed in 0.32s |
| a row's title is read for predecessor edges | `test_readiness_is_derived_from_the_registry_never_from_prose` | `AssertionError: assert [] == ['WI-001', 'WI-002']` | 1 failed in 0.29s |
<!-- fig: cmd="brk.py (a scratch runner outside the repository): one byte-exact replace per row, one pytest node, restore" rev="the worktree ahead of the group 4 commit" -->

### 5.4 Group 4's items for the coordinator

- **Brought back, unchanged: LLR-058's "protected" exclusion is false of the
  code.** The row says the frontier "excludes terminally closed, deferred,
  reserved, protected and exclusive-conflicting work". A protected work item
  is an exclusive kind at rank 3 and is ready once its edges are met
  (`tests/test_schedule.py::test_the_frontier_orders_one_concurrency_group_by_rank`
  puts one on the frontier). The word is a remnant: the pre-carrier text read
  "excludes blocked/deferred/reserved/protected-/exclusive-conflicting WIs",
  meaning protected-serial and exclusive conflicts, before the safety ladder
  was collapsed to two axes and the slashes were written out. The builder
  proposes cutting "protected" (MEANING: it removes an exclusion the frontier
  does not make; the dispatcher's exclusive barrier, not the frontier, is what
  runs a protected item alone).
- **A judgement, for confirmation: IF-165's "1 only under `--strict`"** is E to
  LLR-209 ("findings print as WARN and exit 0, and `--strict` alone promotes
  them to FAIL"); the exit 1 is stated by LLR-209's case TC-207 ("promotes the
  same finding to FAIL and exit 1") and driven by
  `tests/test_phase_rule.py::test_the_CLI_is_WARN_FIRST_and_STRICT_promotes`.
  The row says FAIL, not exit 1. The alternatives are A in LLR-209 (a
  2,200-character row whose text names code, so a full scrub and table) or A
  in LLR-186, IF-165's constraining row, whose parents SR-139 and SR-049 do not
  cover the phase rule (SR-181's), so the clause would exceed them.
- **X: IF-165's "0 and 1 alone".** A malformed command line is the argument
  parser's usage error, exit 2; the form lists "2 a malformed command line".
- **Form corrections (F, not behaviour):** IF-172's JSON key list lacked
  `open_items`, the eleventh key the code emits (each holding item's id and
  title); IF-050's field list lacked `stage-of`, `floored` and `phase`, which
  the code writes and LLR-186 already lists.
- **Authoring instructions classed C** (IF-054, IF-073): a citing row's
  Done-when gaining the decided criteria (a confirmation criterion for a gate
  on a person's act), its title, build tier, `sr_refs` and safety class moving
  with the ruling, a claimed citer's ticked step, a follow-up item naming the
  item it continues, and what a queued and a claimed citer are. No reader
  checks them; LLR-298 enforces only that each citing row's Done-when changes
  or the row closes, which is E there. They stay as docstring prose. Plan 3.3's
  sample read IF-054's ruling clause as "E twice, LLR-298 states both"; this
  narrows it to the enforced half.
- **Defaults in a file form** (IF-054: absent priority 0, exclusive keys empty,
  safety class unclassified; the placeholder row's shape) are F, as plan 3.3's
  worked sample for IF-054 has them; IF-171's command-line defaults are B (A-N
  in LLR-058), as slice 2 classed command-line defaults.
- **E judgements without a touch:** IF-073's "an absent registry renders an
  empty queue rather than failing" is E to LLR-118's "the page claiming an
  empty queue only when there is neither" (an absent registry holds neither);
  IF-309's "requestors do not ... take a hand list" is E to LLR-207's "it reads
  the commit checks and derived test set from the lane's own declarations, with
  no default"; IF-311's absent registry is M to LLR-367's "unreadable or
  malformed registries", which its case drives with three absent-registry arms
  (`tests/test_review_set.py::test_each_unreadable_input_refuses_by_name`).
  Quoted rows not touched: LLR-118, LLR-153, LLR-185, LLR-207, LLR-209,
  LLR-298, LLR-299, LLR-370, LLR-394, SR-049.
- **Found, not fixed:** nothing hands the scheduler's frontier structural
  evidence. The classifier's structural arm runs only on a direct call (the
  evaluation classifies with none, and no script passes any), so LLR-058's
  structural clause holds only as the composition of its two driven halves.
- **No D7 proposal.** IF-085's "importing has no side effects" (a purity kind)
  and IF-171's "writes nothing" are A-N with new tests instead.
- **Pins:** none. No test pins these bodies' prose or a source line in their
  files (`tests/test_generated_newlines.py` pins only the open-items
  generator's write site); the work README's twin comparison
  (`tests/test_dogfood_sync.py`) skips the leading comment header that holds
  IF-054; the open-items template carries no contract body. The scheduler's
  and the stage producer's `--help` is built from their module docstrings, so
  the contract paragraphs there print the forms.
- **Imports:** the new tests need `import runpy`, `import subprocess` and
  `import sys` in `tests/test_schedule.py`.

## 6. Group 5: the trajectory check and the work-item converter

### 6.1 The bodies

#### IF-009 (exit-code, CMP-006; LLR-034) in `project-trajectory/scripts/check_trajectory.py`

Old body:

    the work-item registry's verdict, delivered as a CLI. Exit 0 when
    the registry is clean, absent, placeholder-only or opted out; 1 on a hard
    integrity error — a malformed or duplicated `WI-###`, a predecessor that
    resolves to nothing, a cycle over the hard edges, a stray `work-items.csv`,
    or a `Deliverable` that disagrees with `Status` (R-A); 2 on usage or
    environment. R-A gates every run. R-D, R-E, R-F, the test-file tag rule and
    the How-SW top-view bound are WARN plain and ERROR under `--strict`.
    Architecture-connectivity coverage, the soft-edge cycle warn, the
    long-Title warn and the phase-drop detector are advisory at every stage and
    never reach the exit code.

New form (the generated cell, joined): 0 clean, vacuous or opted out · 1 an error · 2 a command line it does not accept

| Clause | Class | Disposition |
|---|---|---|
| "the work-item registry's verdict, delivered as a CLI." | C | leaves the body; what the seam is |
| "Exit 0 when the registry is clean," | B | M, LLR-034: "The check exits 1 when it reports an error and 0 when it reports none, its warnings included" |
| "absent, placeholder-only or opted out;" | B | M, LLR-034: "respects the absent/placeholder/opt-out vacuity rules" |
| "1 on a hard integrity error —" | B | M, LLR-034: "The check exits 1 when it reports an error" |
| "a malformed or duplicated `WI-###`," | B | M, LLR-034: "a malformed or duplicated id being a finding" |
| "a predecessor that resolves to nothing," | B | M, LLR-034: "validates work-item ids, predecessor resolution, and hard-edge acyclicity" |
| "a cycle over the hard edges," | B | M, LLR-034: "validates work-item ids, predecessor resolution, and hard-edge acyclicity" |
| "a stray `work-items.csv`," | B | M, LLR-034: "a stray registry file in the retired comma-separated form is itself an integrity finding, never a second home" |
| "or a `Deliverable` that disagrees with `Status` (R-A);" | B | E, LLR-077: "Enforces Deliverable iff done on every run" |
| "2 on usage" | B | M, LLR-034: "a command line it does not accept exits 2" |
| "or environment." | B | dropped as false of the code: no environment condition exits 2: the check's only exit 2 is the argument parser's refusal of a command line it does not accept; a missing or unreadable input reads vacuous or is a finding (the Usage line's "2 usage/environment", docstring prose outside the body, says the same and is left: found, not fixed) |
| "R-A gates every run." | B | E, LLR-077: "Enforces Deliverable iff done on every run" |
| "R-D," | B | E, LLR-075: "reporting each as a warning in the plain check and as an error that fails the strict check" |
| "R-E," | B | E, LLR-077: "resolvable open-WI SpecRef under strict mode" |
| "R-F," | B | E, LLR-097: "riding main's warn-plain/error-under-strict tier" |
| "the test-file tag rule" | B | E, LLR-366: "Findings warn without strict checking and error under strict checking" |
| "and the How-SW top-view bound are WARN plain and ERROR under `--strict`." | B | E, LLR-049: "An oversized uncontained view warns plain and fails --strict" |
| "Architecture-connectivity coverage," | B | E, LLR-042: "The trajectory check prints each as a warning in its strict mode as in its plain one, and none changes its exit status" |
| "the soft-edge cycle warn," | B | A-N, LLR-034 gains "A cycle closed only through soft edges, an open work item whose title runs over 120 characters, and a phase whose live stage reads below the rung a done phase-anchor work item recorded for it each draw a warning, while a closed work item's long title draws none; none of the three changes the exit code, under the strict mode as without it."; driven by `tests/test_trajectory.py::test_soft_only_cycle_warns_but_passes`; `tests/test_trajectory.py::test_the_soft_cycle_and_long_title_warnings_never_fail_the_check_even_under_strict`; the plain side driven by the existing test; the strict side by the new one (red first) |
| "the long-Title warn" | B | A-N, LLR-034 (the advisory sentence added for IF-009); driven by `tests/test_trajectory.py::test_overlong_open_title_warns_but_passes`; `tests/test_trajectory.py::test_overlong_closed_title_is_excluded_as_historical`; `tests/test_trajectory.py::test_the_soft_cycle_and_long_title_warnings_never_fail_the_check_even_under_strict`; the two existing tests gain TC-037's tag; the strict side and the 120-character bound by the new test |
| "and the phase-drop detector are advisory at every stage and never reach the exit code." | B | A-N, LLR-034 (the advisory sentence added for IF-009); driven by `tests/test_trajectory_phase.py::test_phase_drop_detector_warns`; `tests/test_trajectory_phase.py::test_a_phase_drop_warns_and_never_fails_the_check_even_under_strict`; the existing detector test gains TC-037's tag; the exit code, plain and strict, by the new test (red first) |

#### IF-024 (file, CMP-006; LLR-035) in `docs/work/README.md`

Old body:

    the same registry read as the roadmap DAG — each row's id,
    title and `needs` edges, with status taken from the directory — so a
    rendered roadmap shows what is queued, claimed, deferred and closed without
    a second statement of state anywhere.

New form (the generated cell, joined): the work-item registry read as the roadmap graph: each row's id, title and needs edges, its status the directory its spec file sits in

| Clause | Class | Disposition |
|---|---|---|
| "the same registry read as the roadmap DAG — each row's id, title and `needs` edges," | F | stays: the form |
| "with status taken from the directory —" | F | stays: the form |
| "so a rendered roadmap shows what is queued, claimed, deferred and closed" | B | M, LLR-035: "The roadmap draws each work item by its id with its title and marks it with its own registry status, done, active, queued, draft, deferred and cancelled each reaching the page as itself" |
| "without a second statement of state anywhere." | C | leaves the body; rationale |

#### IF-056 (call, CMP-006; LLR-035) in `project-trajectory/scripts/check_trajectory.py`

Old body:

    the derivation-loader surface the dashboard renders THROUGH.
    `gen_trajectory` imports this module and takes `validate`,
    `read_registry_rows`, `load_wis`, `load_known_srs`,
    `read_trajectory_enabled`, `WI_CSV` and `TOP_VIEW_MAX` from it, so the
    registry parse, the validity verdict and the right-sizing bound have one
    home and the render can never disagree with the check. The loaders are
    importable without side effects and the two modules are re-synced together.

New form (the generated cell, joined): request: a repository root; a work-item registry location and, optionally, a list to take findings; the registry's rows; or the parsed work items with the known requirement and open-item ids; answer: whether the work-item check is on, the registry's legacy location, the registry's rows read from the work folder beside it (a stray legacy file and a malformed spec added to the findings list when one is passed), the work items parsed from the rows with their integrity findings, the system-requirement ids, the open-item ids (none without an open-items registry), and the graph's errors

| Clause | Class | Disposition |
|---|---|---|
| "the derivation-loader surface the dashboard renders THROUGH." | C | leaves the body; what the seam is |
| "`gen_trajectory` imports this module and takes" | C | leaves the body; who calls it |
| "`validate`, `read_registry_rows`, `load_wis`, `load_known_srs`, `read_trajectory_enabled`, `WI_CSV`" | S | a binding name: docstring prose outside the body; the names the dashboard takes, kept as docstring prose (with `load_known_ois`, which the body's list left out and the dashboard also takes: the form states the open-item ids it answers) |
| "and `TOP_VIEW_MAX` from it," | B | dropped as false of the code: the dashboard's main module names the bound only in a comment and takes no bound through this surface; the software view takes it through IF-083's |
| "so the registry parse, the validity verdict" | B | M, LLR-035: "the check's opt-out, the registry's rows and the work items parsed from them, the check's graph validation" |
| "and the right-sizing bound have one home" | B | M, LLR-035: "the software view counts the top view the check's right-sizing rule counts" |
| "and the render can never disagree with the check." | C | leaves the body; rationale |
| "The loaders are importable without side effects" | B | D7 proposed (docstring prose outside the body, pending the coordinator): an import-hygiene note, the module's purity at import (slice 2's IF-199 "The function is pure" was granted); no test drives it, and importing the module from an empty directory was seen to print and write nothing |
| "and the two modules are re-synced together." | C | leaves the body; a fact about how the kit ships (the scaffold mapping) |

#### IF-082 (call, CMP-006; LLR-035) in `project-trajectory/scripts/check_trajectory.py`

Old body:

    the same loader surface as taken by `traj_parse`, the dashboard's
    registry/doc/git source layer: `read_rows`, `spine_carrier`, `SR_CSV` and
    `_arch_scan_profile` — the declared source-root profile the How-SW scan
    walks. One parse of the spine registries feeds both validation and the view.

New form (the generated cell, joined): request: a repository root, a registry path, a reference cell, or an interface row; answer: the system-requirement registry's location, the spine carrier that reads a registry's rows, the declared source root and scan mode, a reference cell's ids, and an interface row's owner and far side

| Clause | Class | Disposition |
|---|---|---|
| "the same loader surface as taken by `traj_parse`, the dashboard's registry/doc/git source layer:" | C | leaves the body; who calls it |
| "`read_rows`," | B | dropped as false of the code: the dashboard's source layer does not call the CSV row reader: it reads the spine tiers through the carrier (its own comment says so), and names the reader only in prose |
| "`spine_carrier`, `SR_CSV` and `_arch_scan_profile`" | S | a binding name: docstring prose outside the body; the names taken, kept as docstring prose with the two the body's list left out (`_split_refs` and the shared kernel's seam readers), which the form states |
| "— the declared source-root profile the How-SW scan walks." | F | stays: the form |
| "One parse of the spine registries feeds both validation and the view." | B | M, LLR-035: "It takes its inputs from the work-item check's own loaders rather than reading them a second way" |

#### IF-083 (call, CMP-006; LLR-035) in `project-trajectory/scripts/check_trajectory.py`

Old body:

    the same loader surface as taken by `traj_views`, the
    What/When/How-SW renderer: `read_rows`, `load_seams`, `component_top_view`,
    `_norm_module`, `_split_refs`, `SR_CSV` and `TOP_VIEW_MAX`. The picture and
    the top-view bound this module enforces are computed by one join, so a
    diagram that renders cannot contradict the finding that would fail it.

New form (the generated cell, joined): request: a repository root, a module name, or a reference cell; answer: the interface rows, each resolved into its owner and far side; the software top view's containment, its source modules, components, their nesting, each module's components, the top-level roots, the uncontained modules and the item count; a module name made canonical; a reference cell's ids; the system-requirement registry's location; and the top view's bound

| Clause | Class | Disposition |
|---|---|---|
| "the same loader surface as taken by `traj_views`, the What/When/How-SW renderer:" | C | leaves the body; who calls it |
| "`read_rows`," | B | dropped as false of the code: the renderer does not call the CSV row reader: it reads the requirement tier through the carrier (its own comment says so) |
| "`load_seams`, `component_top_view`, `_norm_module`, `_split_refs`, `SR_CSV` and `TOP_VIEW_MAX`." | S | a binding name: docstring prose outside the body; the names taken, kept as docstring prose; the form states what each answers |
| "The picture and the top-view bound this module enforces are computed by one join," | B | M, LLR-035: "the software view counts the top view the check's right-sizing rule counts" |
| "so a diagram that renders cannot contradict the finding that would fail it." | C | leaves the body; rationale |

#### IF-084 (call, CMP-006; LLR-035) in `project-trajectory/scripts/check_trajectory.py`

Old body:

    the same loader surface as taken by `traj_status`, the `--status`
    snapshot layer: `load_ifs`, `IF_CSV` and `spine_carrier`. The seam rows the
    generated status block reports are the rows validation reads.

New form (the generated cell, joined): request: a repository root or the interface registry's rows; answer: the interface registry's location, the spine carrier that reads a registry's rows and resolves its live file, and the real interface rows, each resolved into its owner and far side

| Clause | Class | Disposition |
|---|---|---|
| "the same loader surface as taken by `traj_status`, the `--status` snapshot layer:" | C | leaves the body; who calls it |
| "`load_ifs`, `IF_CSV` and `spine_carrier`." | S | a binding name: docstring prose outside the body; the names taken, kept as docstring prose |
| "The seam rows the generated status block reports are the rows validation reads." | B | M, LLR-035: "the status block counts the interface rows the check reads, the example row left out" |

#### IF-177 (call, CMP-006; LLR-160) in `project-trajectory/scripts/check_trajectory.py`

Old body:

    `queue_conflict_pairs(wis) -> [(first_id, second_id, finding)]`,
    the queue-conflict detector's overlaps as edges rather than warn lines, read
    by the consolidation census as its cluster seeds. `wis` is the loader's row
    shape (`id`, `title`, `status`, `srs`, `specref`), and only rows in an open
    status pair. Three signals, a near-identical title, a shared `SR-Refs` id and
    a shared anchor-stripped `SpecRef`, each give one finding per pair, the ids
    in sorted order, and the list is sorted. Pure and warn-only: no I/O, and the
    validator's own rendering of the same pairs never reaches the exit code.

New form (the generated cell, joined): request: the work items, each with its id, title, status, requirement ids and spec reference; answer: the overlapping pairs, each the first id, the second id and one finding

| Clause | Class | Disposition |
|---|---|---|
| "`queue_conflict_pairs(wis) -> [(first_id, second_id, finding)]`," | S | a binding name: docstring prose outside the body; the call and its signature |
| "the queue-conflict detector's overlaps as edges" | F | stays: the form |
| "rather than warn lines," | C | leaves the body; the contrast with the warning rendering |
| "read by the consolidation census as its cluster seeds." | C | leaves the body; who calls it |
| "`wis` is the loader's row shape (`id`, `title`, `status`, `srs`, `specref`)," | F | stays: the form |
| "and only rows in an open status pair." | B | M, LLR-160: "Three signals over open rows only" |
| "Three signals, a near-identical title," | B | M, LLR-160: "Jaccard over title token sets at a deliberately high threshold" |
| "a shared `SR-Refs` id" | B | M, LLR-160: "a requirement id both rows' SR-Refs cells name" |
| "and a shared anchor-stripped `SpecRef`," | B | dropped as false of the code: references are not compared anchor-stripped: two references share a spec when their files match and either their anchors are equal or one has none, so two sections of one document are two specs (LLR-160 states the code's rule) |
| "each give one finding per pair," | B | M, LLR-160: "each reported once per pair per signal with both ids, in sorted order" |
| "the ids in sorted order," | B | M, LLR-160: "one entry per pair per signal holding the first id, the second id and the finding, the list in sorted order" |
| "and the list is sorted." | B | M, LLR-160: "one entry per pair per signal holding the first id, the second id and the finding, the list in sorted order" |
| "Pure and warn-only: no I/O," | B | D7 proposed (docstring prose outside the body, pending the coordinator): purity (slice 2's IF-199 "The function is pure" was granted); LLR-160 already states the answer is "computed from the rows it passes", and no test drives the absence of I/O |
| "and the validator's own rendering of the same pairs never reaches the exit code." | B | M, LLR-160: "the findings stay out of the exit code even under the strict mode" |

#### IF-078 (call, CMP-006; LLR-136) in `project-trajectory/scripts/wi_convert.py`

Old body:

    plan_artifacts files a selected Plan-WI as a spec through this
    module's write side — `work_dir_for(csv_path)` and `spec_paths(work_dir)`
    to find the folder and what is already in it, then
    `write_spec_file(work_dir, row)` to materialize the row. The filing home is
    resolved from the row's own Status by `status_dir`, so a selected plan row
    lands under `docs/work/queued/`; an unrecognized Status raises ConvertError
    rather than being filed under a catch-all. Every write self-verifies —
    the file is read back and reconstructed against the source row before the
    relative path is returned — so a caller never receives the path of a spec
    that does not read back as what it was given.

New form (the generated cell, joined): request: the work-item registry's legacy location, a work folder, or a work folder and one registry row; answer: the work folder beside that location, the spec files under the folder's status directories, or the written spec's path relative to the folder, refused when the row's status has no directory or the written file does not read back as the row

| Clause | Class | Disposition |
|---|---|---|
| "plan_artifacts files a selected Plan-WI as a spec through this module's write side —" | C | leaves the body; who calls it |
| "`work_dir_for(csv_path)` and `spec_paths(work_dir)`" | S | a binding name: docstring prose outside the body; the two calls, kept as docstring prose |
| "to find the folder and what is already in it," | F | stays: the form |
| "then `write_spec_file(work_dir, row)`" | S | a binding name: docstring prose outside the body; the writer's call, kept as docstring prose |
| "to materialize the row." | F | stays: the form |
| "The filing home is resolved from the row's own Status by `status_dir`," | B | M, LLR-136: "It writes one row as one spec file under the row's status directory" |
| "so a selected plan row lands under `docs/work/queued/`;" | C | leaves the body; the requestor's behaviour: the planner files its rows queued (no row states it; for the coordinator, the planner's own row, slice 4) |
| "an unrecognized Status raises ConvertError rather than being filed under a catch-all." | B | M, LLR-136: "The converter refuses an unknown status naming its row" |
| "Every write self-verifies — the file is read back and reconstructed against the source row before the relative path is returned —" | B | M, LLR-136: "then re-reads and re-parses the file before returning its path" |
| "so a caller never receives the path of a spec that does not read back as what it was given." | B | M, LLR-136: "a file that does not reconstruct its source row cell-exact, the order key included, is refused naming the file and each mismatching cell and is left where it was written, and no path is returned for it" |

#### IF-079 (file, CMP-006; LLR-136) in `docs/work/README.md`

Old body:

    the registry as one of the two interchangeable FORMS. The
    frontmatter keys, the filename rule and the status-by-directory bijection
    are this format's definition, and the legacy row-per-line CSV is the other
    form, kept for migrating in and exporting out. The verify mode round-trips
    the whole registry through a temporary directory and compares cell-exact,
    writing to neither live home; byte identity is reported, never asserted.

New form (the generated cell, joined): the work-item registry in two interchangeable forms: the spec folder, one Markdown file per row with TOML frontmatter between fence lines and the deliverable in its body, its filename the row's id and a slug of its title, its status the directory it sits in; and the legacy comma-separated form, one row per line

| Clause | Class | Disposition |
|---|---|---|
| "the registry as one of the two interchangeable FORMS." | F | stays: the form |
| "The frontmatter keys, the filename rule and the status-by-directory bijection are this format's definition," | F | stays: the form |
| "and the legacy row-per-line CSV is the other form," | F | stays: the form |
| "kept for migrating in and exporting out." | C | leaves the body; purpose |
| "The verify mode round-trips the whole registry through a temporary directory and compares cell-exact," | B | M, LLR-136: "Its verify mode round-trips the CSV to spec files and back to CSV in a temporary directory, writing neither home, exits nonzero on any cell mismatch" |
| "writing to neither live home;" | B | M, LLR-136: "writing neither home" |
| "byte identity is reported, never asserted." | B | M, LLR-136: "and reports byte identity, with a reason when the bytes differ" |

#### IF-092 (call, CMP-006; LLR-136) in `project-trajectory/scripts/wi_convert.py`

Old body:

    the unified mint builds its row against COLUMNS, the
    schema this module owns, with AuthoringTags (the authoring tags,
    `;`-joined, or empty), and materializes it with
    `write_spec_file(work_dir, row)` — the format's single writer, so no spec
    can be produced by a path that skips the read-back verification. A row this
    module cannot file raises ConvertError, which is the mint's
    all-or-nothing refusal input: nothing partially written, nothing filed
    under a status the format does not know.

New form (the generated cell, joined): request: the converter's column list, then a work folder and one registry row keyed by it, its authoring-tags cell the tags joined by semicolons or empty; answer: the column list, then the written spec's path relative to the folder, refused when the row's status has no directory or the written file does not read back as the row

| Clause | Class | Disposition |
|---|---|---|
| "the unified mint builds its row against COLUMNS," | S | a binding name: docstring prose outside the body; the column list's name, kept as docstring prose |
| "the schema this module owns," | B | M, LLR-136: "The schema those rows are keyed by is the converter's column list" |
| "with AuthoringTags (the authoring tags, `;`-joined, or empty)," | F | stays: the form |
| "and materializes it with `write_spec_file(work_dir, row)` —" | S | a binding name: docstring prose outside the body; the writer's call |
| "the format's single writer," | B | M, LLR-136: "The spec writer is the format's single writer" |
| "so no spec can be produced by a path that skips the read-back verification." | C | leaves the body; rationale |
| "A row this module cannot file raises ConvertError," | B | M, LLR-136: "The converter refuses an unknown status naming its row" |
| "which is the mint's all-or-nothing refusal input: nothing partially written," | C | leaves the body; the requestor's behaviour: the mint restores what it wrote on a refusal (no row states it; for the coordinator, the mint's own row, slice 4) |
| "nothing filed under a status the format does not know." | B | M, LLR-136: "The converter refuses an unknown status naming its row" |

#### IF-159 (file, CMP-006; LLR-136) in `docs/work/README.md`

Old body:

    the WRITE side of this directory, and the format's single
    writer — one registry row rendered as one spec file under the row's status
    directory, the filename repeating the id, UTF-8 with LF endings on every
    platform. The file is RE-READ and re-parsed before its path is returned: a
    spec whose frontmatter does not reconstruct its source row cell-exact, the
    order key included, raises — the mismatching file stays where the caller
    can inspect it, and no path is returned for it. Bulk conversion
    and single-item filing both go through it, so no spec is produced by a path
    that skips that check. Moving a file between the status directories is a
    state change, not a write of this format.

New form (the generated cell, joined): one work item's spec file under its status directory: TOML frontmatter between fence lines, the deliverable in the body, the filename the row's id and a slug of its title, UTF-8 with LF line ends on every platform

| Clause | Class | Disposition |
|---|---|---|
| "the WRITE side of this directory," | C | leaves the body; what the seam is |
| "and the format's single writer —" | B | M, LLR-136: "The spec writer is the format's single writer" |
| "one registry row rendered as one spec file under the row's status directory," | F | stays: the form |
| "the filename repeating the id," | F | stays: the form |
| "UTF-8 with LF endings on every platform." | F | stays: the form |
| "The file is RE-READ and re-parsed before its path is returned:" | B | M, LLR-136: "then re-reads and re-parses the file before returning its path" |
| "a spec whose frontmatter does not reconstruct its source row cell-exact, the order key included, raises —" | B | M, LLR-136: "a file that does not reconstruct its source row cell-exact, the order key included, is refused naming the file and each mismatching cell" |
| "the mismatching file stays where the caller can inspect it," | B | M, LLR-136: "and is left where it was written" |
| "and no path is returned for it." | B | M, LLR-136: "and no path is returned for it" |
| "Bulk conversion and single-item filing both go through it," | B | M, LLR-136: "the bulk conversion and the filing of planned work items both go through it" |
| "so no spec is produced by a path that skips that check." | C | leaves the body; rationale |
| "Moving a file between the status directories is a state change, not a write of this format." | C | leaves the body; what the seam leaves out; kept as prose |

### 6.2 Group 5's rows and cases

**LLR-034** (CLARITY; detail 771 to 1,032 characters). Gains, for IF-009's
advisory clauses: "A cycle closed only through soft edges, an open work item
whose title runs over 120 characters, and a phase whose live stage reads below
the rung a done phase-anchor work item recorded for it each draw a warning,
while a closed work item's long title draws none; none of the three changes the
exit code, under the strict mode as without it." Two clauses are cut as
CLARITY, each a statement of history or policy no code reads: "since the
comma-separated registry home retired" (the stray-file clause now names "the
retired comma-separated form" itself) and "while the declared migration window
stays open" (the legacy one-word file is read whenever the dial is not
declared; no code closes a window). Clause to test (TC-037; its tests are
tagged one by one in `tests/test_trajectory.py`, with one in
`tests/test_wi_folder_loaders.py` and two in `tests/test_trajectory_phase.py`):

| Clause | Test |
|---|---|
| loads the registry from the spec folder, its one home | `tests/test_trajectory.py::test_valid_graph_passes` (three work items read from the folder) |
| a stray registry file in the retired comma-separated form is an integrity finding | `tests/test_wi_folder_loaders.py::test_the_validator_fails_the_run_on_a_stray_csv` |
| validates work-item ids: a malformed id a finding | `tests/test_trajectory.py::test_malformed_id_fails` |
| a duplicated id a finding | `tests/test_trajectory.py::test_duplicate_id_fails` |
| predecessor resolution | `tests/test_trajectory.py::test_unresolved_predecessor_fails` |
| hard-edge acyclicity | `tests/test_trajectory.py::test_cycle_fails` |
| the absent vacuity rule | `tests/test_trajectory.py::test_absent_registry_is_vacuously_clean` |
| the placeholder vacuity rule | `tests/test_trajectory.py::test_placeholder_only_is_vacuously_clean` |
| the opt-out vacuity rule; the declared dial set to false | `tests/test_trajectory.py::test_opt_out_silences_even_a_broken_registry` (the dial, once the legacy file is gone) |
| the legacy one-word opt-out file still read | same test (the file reading off) |
| findings name the offending row | `tests/test_trajectory.py::test_duplicate_id_fails` (the finding names WI-001) |
| a cycle closed only through soft edges draws a warning (new) | `tests/test_trajectory.py::test_soft_only_cycle_warns_but_passes` (plain); `tests/test_trajectory.py::test_the_soft_cycle_and_long_title_warnings_never_fail_the_check_even_under_strict` (new: plain and strict) |
| an open work item's title over 120 characters draws a warning (new) | `tests/test_trajectory.py::test_overlong_open_title_warns_but_passes` (150 characters; now tagged); the new test (121 characters warns, 120 does not, plain and strict) |
| a closed work item's long title draws none (new) | `tests/test_trajectory.py::test_overlong_closed_title_is_excluded_as_historical` (now tagged) |
| a phase below the rung its done anchor recorded draws a warning (new) | `tests/test_trajectory_phase.py::test_phase_drop_detector_warns` (and none back at the rung; now tagged); `tests/test_trajectory_phase.py::test_a_phase_drop_warns_and_never_fails_the_check_even_under_strict` (new: the whole check, plain and strict) |
| none of the three changes the exit code, under the strict mode as without it (new) | the two new tests (exit 0 and no error line in both modes) |
| exits 1 when it reports an error | `tests/test_trajectory.py::test_cycle_fails` |
| exits 0 when it reports none, its warnings included | `tests/test_trajectory.py::test_valid_graph_passes`; `tests/test_trajectory.py::test_soft_only_cycle_warns_but_passes` |
| a command line it does not accept exits 2 | `tests/test_trajectory.py::test_a_command_line_the_check_does_not_accept_exits_2` |

Complete. The row stays within SR-157, whose requirement already says that
advisory classes never change the exit code.

**The constraining rows not amended** (every clause of their bodies F, S, C,
M, E, X or D7): LLR-035 (IF-024, IF-056, IF-082, IF-083, IF-084), LLR-136
(IF-078, IF-079, IF-092, IF-159) and LLR-160 (IF-177). IF-009's E clauses
quote LLR-077, LLR-075, LLR-097, LLR-366, LLR-049 and LLR-042, none of them
amended.

**Cases amended** (text only): TC-037's method, which listed only the id,
predecessor, cycle, placeholder, absent-registry and opt-out cases, and its
expected, which said only that valid graphs pass and the broken ones fail with
named offenders, now state every LLR-034 clause its tests drive: the stray file,
the dial and the legacy file, the usage exit, and the three advisory findings
with their exit code in the plain and the strict mode (method 90 to 688,
expected 112 to 518 characters). It names no code. Its generated evidence gains
the two new tests and the three newly tagged ones.

### 6.3 Group 5's new tests, red first

Each new test passed against the tree, then failed against a one-line breakage of the code it
drives (one byte-exact replace, the module's bytecode cleared, one test by node id, the source
restored in the same process):

| Breakage | Test | Failing assertion | Result |
|---|---|---|---|
| the long-title warning becomes an error under the strict mode | `test_the_soft_cycle_and_long_title_warnings_never_fail_the_check_even_under_strict` | `AssertionError: (('--strict',), 'check_trajectory: WARN - 1 open work item(s) carry a Title over 120 characters — keep the Title a con...nd put rati` | 1 failed in 1.24s |
| the concise bound moves from 120 to 121 characters | `test_the_soft_cycle_and_long_title_warnings_never_fail_the_check_even_under_strict` | `AssertionError: ((), 'check_trajectory: WARN - soft-edge cycle (advisory ordering hints conflict; not a blocker): WI-001 -> WI-002 -> WI-001` | 1 failed in 0.80s |
| a cycle closed through soft edges is taken as a hard cycle | `test_the_soft_cycle_and_long_title_warnings_never_fail_the_check_even_under_strict` | `AssertionError: ((), 'check_trajectory: WARN - 1 open work item(s) carry a Title over 120 characters — keep the Title a concise name a...ncheck_traj` | 1 failed in 0.81s |
| a phase drop becomes an error under the strict mode | `test_a_phase_drop_warns_and_never_fails_the_check_even_under_strict` | `AssertionError: (['--strict'], "check_trajectory: WARN - phase 'v2' dropped to DevStg-Tests but its closed [v2]-[DevStg-Impl] anchor r...new [v2]-[Dev` | 1 failed in 0.44s |
| the phase-drop detector no longer compares the live stage with the recorded reach | `test_a_phase_drop_warns_and_never_fails_the_check_even_under_strict` | `AssertionError: ([], '')` | 1 failed in 0.36s |
<!-- fig: cmd="brk.py (a scratch runner outside the repository): one byte-exact replace per row, one pytest node, restore" rev="the worktree ahead of the group 5 commit" -->

### 6.4 Group 5's items for the coordinator

- **D7 proposals** (kept as docstring prose outside the bodies, pending the
  coordinator's ruling): IF-056's "The loaders are importable without side
  effects" (purity at import; importing the module from an empty directory was
  seen to print and write nothing; no test drives it) and IF-177's "Pure ...: no
  I/O" (purity; LLR-160 already says the answer is "computed from the rows it
  passes"). Both are the kind slice 2's IF-199 purity exception was granted
  under.
- **X clauses** (false of the code, dropped):
  - IF-009's "or environment": the check exits 2 only when the argument parser
    refuses a command line; no environment condition exits 2.
  - IF-056's `TOP_VIEW_MAX`: the dashboard's main module names the bound only in
    a comment. The software view takes the bound through IF-083.
  - IF-082's and IF-083's `read_rows`: the dashboard's source layer and its
    renderer read the spine tiers through the carrier and never call the CSV
    row reader. Each module's own comment says so.
  - IF-177's "anchor-stripped" spec reference: two references share a spec when
    their files match and either their anchors are equal or one of them has
    none. LLR-160 states that rule.
- **CLARITY cuts made in LLR-034**: "since the comma-separated registry home
  retired" and "while the declared migration window stays open" (above).
- **Forms that state more than the old body listed**: IF-056's form states the
  open-item ids, which the dashboard also takes (`load_known_ois`). IF-082's
  form states the reference-cell split and an interface row's owner and far
  side (`_split_refs`, and the shared kernel's seam readers reached through
  this module), which the source layer also takes. Each is what crosses today.
- **The requestors' behaviour no row states**, classed C here and left for
  slice 4 (CMP-008):
  - IF-078's "a selected plan row lands under queued": the planner files its
    rows queued.
  - IF-092's "the mint's all-or-nothing refusal input: nothing partially
    written": the mint restores what it wrote when it refuses.
- **Found, not fixed**: `check_trajectory.py`'s docstring Usage line, outside
  the body, still says "2 usage/environment" (IF-009's X).
- **Pins**: none. No test pins these bodies' prose or line numbers.
  `tests/test_generated_newlines.py` pins a site in the open-items generator
  only. The scripts' `--help`, built from their docstrings, is asserted by no
  test. The `docs/work/README.md` header is excluded from the dogfood
  byte-compare with its template (`_without_contract_header`).
  `tests/test_module_size_ratchet.py` counts no docstring line. The interface
  reference is regenerated by the trunk step.

## 7. Group 6: the architecture map, the interface registry and plan coverage

### 7.1 The bodies

#### IF-010 (cli, CMP-006; LLR-023) in `project-trajectory/scripts/gen_arch_map.py`

Old body:

    this generator's own invocation surface. `--doc`, `--cli-doc` and
    `--contracts-doc` are repeatable targets, each spliced in place between its
    marker pair; `--src` is repeatable and defaults to `src`; `--mode files`
    fills the same MODULE MAP block from file rows when no parser is handy.
    `--check` writes nothing and only reports; `--strict-parse` grades the
    scanned tree for parseability independently of staleness;
    `--backlink-coverage` is a report mode needing no `--doc`, measuring
    reverse `Implements:` coverage against the declared `[checks]
    backlink_coverage_min` minimum, with `--strict-backlinks` promoting a
    below-minimum reading from a warning.

New form (the generated cell, joined): --doc FILE, --cli-doc FILE and --contracts-doc FILE, each repeatable · --src SRC, repeatable · --mode symbols or files · --check, --strict-parse, --backlink-coverage and --strict-backlinks, each taking no value

| Clause | Class | Disposition |
|---|---|---|
| "this generator's own invocation surface." | C | leaves the body; what the seam is |
| "`--doc`, `--cli-doc` and `--contracts-doc` are repeatable targets," | F | stays: the form |
| "each spliced in place between its marker pair; (a map target)" | B | M, LLR-023: "Regenerates the symbol map inside its generated begin and end marker pair in each map target a run names" |
| "(a reference target) each spliced in place between its marker pair;" | B | M, LLR-023: "each spliced between its own marker pair and honouring the check mode" |
| "`--src` is repeatable" | F | stays: the form |
| "and defaults to `src`;" | B | M, LLR-023: "under the source roots a run names, the source directory when it names none" |
| "`--mode files`" | F | stays: the form |
| "fills the same MODULE MAP block from file rows" | B | M, LLR-023: "The files mode fills the same block with one row per file, read from its leading comment" |
| "when no parser is handy." | C | leaves the body; rationale |
| "`--check` writes nothing and only reports;" | B | M, LLR-023: "The check mode writes nothing" |
| "`--strict-parse` grades the scanned tree for parseability independently of staleness;" | B | M, LLR-023: "The parse mode exits 1 naming each scanned module that does not parse, whether or not the map is stale" |
| "`--backlink-coverage` is a report mode needing no `--doc`," | B | A-T, LLR-023 gains "none needing a map target"; driven by `tests/test_gen_arch_map.py::test_backlink_cli_is_warn_first_and_strict_only_on_demand`; the report runs with no map target; the module is tagged by TC-023 |
| "measuring reverse `Implements:` coverage against the declared `[checks] backlink_coverage_min` minimum," | B | E, LLR-204: "scan_backlinks runs that grammar over the declared source roots and implements_report joins its result against the live design rows; read_backlink_min reads the threshold from the one policy home" |
| "with `--strict-backlinks` promoting a below-minimum reading from a warning." | B | E, LLR-204: "the report WARNS at exit zero below that threshold, failing only when the caller asks for the strict arm" |

#### IF-025 (file, CMP-006; LLR-023) in `project-trajectory/scripts/README.md`

Old body:

    the declared source root read as the AST-INVENTORY surface.
    Every `*.py` beneath it offers, from its own syntax tree, a module summary,
    its public symbols with their signatures, the in-tree modules it imports and
    the seam ids its `Contracts:` marker declares — the material for the symbol
    map and the internal-import diagram. A file that cannot be decoded fails the
    generating pass loudly and is dropped from the advisory readers rather than
    silently mis-reported; a module contributing no summary, import, contract or
    symbol is skipped instead of rendered empty.

New form (the generated cell, joined): the declared source root read as the syntax-tree inventory surface: each Python file beneath it offers, from its own syntax tree, a module summary, its public symbols with their signatures, the in-tree modules it imports and the interface ids its contracts marker declares

| Clause | Class | Disposition |
|---|---|---|
| "the declared source root read as the AST-INVENTORY surface." | F | stays: the form |
| "Every `*.py` beneath it offers, from its own syntax tree, a module summary, its public symbols with their signatures, the in-tree modules it imports and the seam ids its `Contracts:` marker declares —" | F | stays: the form |
| "the material for the symbol map and the internal-import diagram." | C | leaves the body; what reads it |
| "A file that cannot be decoded fails the generating pass loudly" | B | M, LLR-023: "a module that cannot be decoded fails the regeneration" |
| "and is dropped from the advisory readers rather than silently mis-reported;" | B | M, LLR-023: "while a reader taking the same walk as data drops it" |
| "a module contributing no summary, import, contract or symbol is skipped instead of rendered empty." | B | M, LLR-023: "a module carrying none of these is left out" |

#### IF-150 (exit-code, CMP-006; LLR-023) in `project-trajectory/scripts/gen_arch_map.py`

Old body:

    the freshness and parse verdict the harness reads back. 0 says
    every named target is current; 1 is returned when a `--doc`, `--cli-doc` or
    `--contracts-doc` target is stale under `--check`, when a module in the
    scanned tree fails to parse under `--strict-parse`, and when reverse
    `Implements:` coverage reads below the declared `[checks]
    backlink_coverage_min` minimum under `--strict-backlinks`. An absent
    `--cli-doc` or `--contracts-doc` target is vacuous and exits 0, while an
    absent `--doc` target, a `--doc` file missing its MODULE MAP marker pair,
    and no `--doc` at all are hard refusals with a message on stderr.

New form (the generated cell, joined): 0 every named target current · 1 a stale target under --check, an unparseable module under --strict-parse, back-link coverage below its declared minimum under --strict-backlinks, or a refused run: no --doc, a --doc target that does not exist, or one missing its marker pair

| Clause | Class | Disposition |
|---|---|---|
| "the freshness and parse verdict the harness reads back." | C | leaves the body; who reads it |
| "0 says every named target is current;" | F | stays: the form |
| "1 is returned when a `--doc` ... target is stale under `--check`," | B | M, LLR-023: "otherwise names each stale target and exits 1" |
| "1 is returned when a ... `--cli-doc` or `--contracts-doc` target is stale under `--check`," | B | M, LLR-023: "each spliced between its own marker pair and honouring the check mode" |
| "when a module in the scanned tree fails to parse under `--strict-parse`," | B | M, LLR-023: "The parse mode exits 1 naming each scanned module that does not parse" |
| "and when reverse `Implements:` coverage reads below the declared `[checks] backlink_coverage_min` minimum under `--strict-backlinks`." | B | E, LLR-204: "the report WARNS at exit zero below that threshold, failing only when the caller asks for the strict arm" |
| "An absent `--cli-doc` or `--contracts-doc` target is vacuous and exits 0," | B | M, LLR-023: "an absent target of either being vacuous and exiting 0" |
| "while an absent `--doc` target, a `--doc` file missing its MODULE MAP marker pair, and no `--doc` at all are hard refusals" | B | M, LLR-023: "A run naming no map target, a target that does not exist and a target missing the marker pair are each refused with a message" |
| "with a message on stderr." | B | A-T, LLR-023 gains "each refused with a message on the error stream and a nonzero exit"; driven by `tests/test_gen_arch_map.py::test_the_map_targets_are_refused_unless_present_and_marked`; each refusal's message is asserted on the error stream; the module is tagged by TC-023 |

#### IF-057 (file, CMP-006; LLR-069) in `docs/requirements/interfaces.toml`

Old body:

    this registry as a RESOLUTION surface — one
    `[interface.IF-###]` table per seam, addressable by id, its cells as
    documented above. An `IF-###` cite in a proposed decomposition resolves
    against these ids: a cite matching no table is a finding, and an absent
    registry leaves such cites unvalidated with an honest note rather than
    manufacturing findings against a file that is not there.

New form (the generated cell, joined): the interface registry read as a resolution surface: one interface table per seam, keyed and addressable by its id, its cells as the header above defines them

| Clause | Class | Disposition |
|---|---|---|
| "this registry as a RESOLUTION surface —" | F | stays: the form |
| "one `[interface.IF-###]` table per seam, addressable by id, its cells as documented above." | F | stays: the form |
| "An `IF-###` cite in a proposed decomposition resolves against these ids:" | B | M, LLR-069: "Resolves clause, SR, TC and interface references" |
| "a cite matching no table is a finding," | B | M, LLR-069: "Findings (these gaps, and bad references, plan graphs or exclusions) exit 1" |
| "and an absent registry leaves such cites unvalidated with an honest note" | B | M, LLR-069: "an absent registry notes without failing" |
| "rather than manufacturing findings against a file that is not there." | C | leaves the body; rationale |

#### IF-060 (exit-code, CMP-006; LLR-069) in `project-trajectory/scripts/plan_coverage.py`

Old body:

    the exit alphabet the coverage step decides on. 0 clean, 1
    findings, 2 malformed input, and the three are kept distinct because they
    mean different things to a round — 1 says the plans were read and something
    in them is wrong, so the `plan_coverage: FAIL - <planfile>:` lines on
    stdout name which plan is implicated; 2 says the inputs could not be read
    at all (no numbered clauses in the goal, no Done-when in the item, a
    missing file, no `Plan-WI` table in a plan) and the caller bounces the
    plans rather than reading a stale report. In either run an unexplained
    clause gap is a finding, so a plan cannot narrow its goal or item
    silently; a rival plan that is honestly incomplete says so with an
    `Excludes:` line.

New form (the generated cell, joined): 0 clean · 1 findings · 2 malformed input

| Clause | Class | Disposition |
|---|---|---|
| "the exit alphabet the coverage step decides on." | C | leaves the body; who reads it |
| "0 clean, 1 findings, 2 malformed input," | F | stays: the form |
| "and the three are kept distinct because they mean different things to a round —" | C | leaves the body; rationale |
| "1 says the plans were read and something in them is wrong," | C | leaves the body; a gloss of the alphabet's second code, which the form keeps as findings |
| "so the `plan_coverage: FAIL - <planfile>:` lines on stdout name which plan is implicated;" | B | M, LLR-069: "then a FAIL line naming the plan for each finding" |
| "2 says the inputs could not be read at all (no numbered clauses in the goal," | B | M, LLR-069: "a goal declaring no clauses and a plan holding no plan table are malformed input too" |
| "no Done-when in the item," | B | M, LLR-069: "malformed input (including an item with no Done-when items) exits 2" |
| "a missing file," | B | M, LLR-069: "an input file that does not exist" |
| "no `Plan-WI` table in a plan)" | B | M, LLR-069: "a plan holding no plan table are malformed input too" |
| "and the caller bounces the plans rather than reading a stale report." | B | E, LLR-073: "malformed is distinct from findings and fails closed" |
| "In either run an unexplained clause gap is a finding," | B | M, LLR-069: "Either run treats an unexplained clause gap as a finding" |
| "so a plan cannot narrow its goal or item silently;" | C | leaves the body; rationale |
| "a rival plan that is honestly incomplete says so with an `Excludes:` line." | B | M, LLR-069: "validates dependencies and reasoned exclusions" |

#### IF-152 (cli, CMP-006; LLR-069) in `project-trajectory/scripts/plan_coverage.py`

Old body:

    the headless argv surface. Exactly one of `--goal GOAL.md`
    (DUAL) or `--item SPEC.md` (SINGLE) is required, and one or more plan
    paths are positional; `--findings FINDINGS.md` adds the `F#` clauses and
    is only valid with `--item`; `--root` (default `.`) names the repo root
    holding docs/requirements/ and docs/test/ for the SR, IF and TC reference
    checks, and `--out` names a file to write the report to as well as stdout.
    No other flag exists, and an absent input file is a malformed run rather
    than a finding.

New form (the generated cell, joined): exactly one of --goal GOAL or --item SPEC · --findings FINDINGS, only with --item · --root DIR · --out FILE · then one or more plan paths · no other flag

| Clause | Class | Disposition |
|---|---|---|
| "the headless argv surface." | C | leaves the body; what the seam is |
| "Exactly one of `--goal GOAL.md` (DUAL) or `--item SPEC.md` (SINGLE) is required, and one or more plan paths are positional;" | F | stays: the form |
| "`--findings FINDINGS.md`" | F | stays: the form |
| "adds the `F#` clauses" | B | M, LLR-069: "A findings input either declares F# clauses" |
| "and is only valid with `--item`;" | F | stays: the form |
| "`--root`" | F | stays: the form |
| "(default `.`)" | B | A-N, LLR-069 gains "references resolve in the repository root the run is given, else the working directory"; driven by `tests/test_plan_coverage.py::test_with_no_root_given_references_resolve_in_the_working_directory`; see the breakage table |
| "names the repo root holding docs/requirements/ and docs/test/ for the SR, IF and TC reference checks," | B | M, LLR-069: "references resolve in the repository root the run is given" |
| "and `--out` names a file to write the report to as well as stdout." | B | M, LLR-069: "a report file it is given receives the report as well as the console" |
| "No other flag exists," | F | stays: the form |
| "and an absent input file is a malformed run rather than a finding." | B | M, LLR-069: "an input file that does not exist" |

#### IF-153 (file, CMP-006; LLR-069) in `project-trajectory/scripts/plan_coverage.py`

Old body:

    the `--out` report file. It is the same markdown the run
    prints — per-plan rows, covered, UNCOVERED and excluded clause lists,
    multi-covered clauses, a SINGLE run's SR/TC diff, then a pairwise
    `only A / only B / both / neither` diff — with the FAIL, OK and note lines
    deliberately left out, so it is the clean payload a critic brief embeds.
    It is written on a clean or findings run and NOT on a malformed one, which
    is why a leftover file from an earlier stage must never be read as this
    run's.

New form (the generated cell, joined): the plan coverage report, Markdown: per plan its row count, its covered, uncovered and excluded clause lists and its multi-covered clauses, and a single run's diff of the item's requirements and the test cases verifying them; then a pairwise diff of each two plans: only the one, only the other, both, neither

| Clause | Class | Disposition |
|---|---|---|
| "the `--out` report file." | F | stays: the form |
| "It is the same markdown the run prints —" | B | M, LLR-069: "The report file holds the printed report without the FAIL, OK and note lines" |
| "per-plan rows, covered, UNCOVERED and excluded clause lists, multi-covered clauses, a SINGLE run's SR/TC diff, then a pairwise `only A / only B / both / neither` diff —" | F | stays: the form |
| "with the FAIL, OK and note lines deliberately left out," | B | M, LLR-069: "The report file holds the printed report without the FAIL, OK and note lines" |
| "so it is the clean payload a critic brief embeds." | C | leaves the body; who reads it |
| "It is written on a clean or findings run and NOT on a malformed one," | B | M, LLR-069: "and is written by a run that reports findings or none, not by a malformed run" |
| "which is why a leftover file from an earlier stage must never be read as this run's." | C | leaves the body; advice to the reader |

#### IF-132 (call, CMP-006; LLR-078) in `project-trajectory/scripts/gen_arch_map.py`

Old body:

    the dashboard's How-SW module source — `scan_inventory(src_roots)`
    over the declared src root, from which the view keeps the modules carrying
    at least one public function symbol. Files mode and an absent src root
    yield no inventory, and the view omits itself rather than rendering half a
    picture.

New form (the generated cell, joined): request: the declared source roots; answer: one record per module of the source tree, its path, summary, imports, contract declarations and public rows, each public function's row carrying its signature

| Clause | Class | Disposition |
|---|---|---|
| "the dashboard's How-SW module source —" | C | leaves the body; who reads it |
| "`scan_inventory(src_roots)`" | S | a binding name: docstring prose outside the body |
| "over the declared src root," | F | stays: the form |
| "from which the view keeps the modules carrying at least one public function symbol." | B | M, LLR-078: "The software view's modules are those the source scan under the declared source root finds carrying at least one public function" |
| "Files mode and an absent src root yield no inventory," | B | M, LLR-078: "under the declared files mode, or with the source root absent, the scan gives it no module" |
| "and the view omits itself" | B | M, LLR-078: "and the view is omitted" |
| "rather than rendering half a picture." | C | leaves the body; rationale |

#### IF-131 (call, CMP-006; LLR-365) in `project-trajectory/scripts/gen_arch_map.py`

Old body:

    the ARCH-INVENTORY and seam-declaration grammar the spine checks
    read. `scan_inventory(src_roots)` hands the coverage, containment and
    cross-component rules the live source AST, and
    `contracts_grammar_findings`, `file_contracts`, `file_grammar_findings`,
    `header_files`, `source_files` and
    `ContractsGrammarError` hand them the `Contracts:` marker, the
    `Contract IF-###:` body grammar and the scan surface they read. `resolve_import(token, importer,
    modules, packages)` names the one module an inventory import token reaches
    from its importer, or None for a token that names no module, names
    several, or climbs past the top; `package_paths(src_roots)` gives the
    `packages` it reads, the module paths whose file is an `__init__.py`. Every
    entry point is optional at the
    call site: an absent or older copy of this module degrades those rules to
    silence rather than breaking a run that also serves the pre-commit hook.
    `read_test_tags(root, tests_dir, live_tcs)` is the one exception. It hands
    the test-file tag rule `({TC id: sorted node ids}, [finding])`, each finding
    carrying `file`, `line`, `shape` (`misplaced`, `malformed`, `unknown` or
    `unreadable`) and `detail`, and its caller keeps no guard for an older copy,
    so a stale module fails loudly and never reads as a tree with no tags.

New form (the generated cell, joined): request: source roots; or a module or a file header; or an import token, its importer, the module paths and the package paths; or a repository root, a tests root and the live test cases; answer: per module its path, summary, imports, contract declarations and public rows; the contracts marker, the contract bodies and the grammar findings a module or file states, and the scan surface's files, a marker the grammar cannot read refused; the one module the import token reaches, or none; the package module paths; each test case with its sorted test nodes, and the findings, each naming its file, line, shape (misplaced, malformed, unknown or unreadable) and detail

| Clause | Class | Disposition |
|---|---|---|
| "the ARCH-INVENTORY and seam-declaration grammar the spine checks read." | C | leaves the body; what the seam is and who reads it |
| "`scan_inventory(src_roots)`" | S | a binding name: docstring prose outside the body |
| "hands the coverage, containment and cross-component rules" | C | leaves the body; who calls it |
| "the live source AST," | F | stays: the form |
| "and `contracts_grammar_findings`, `file_contracts`, `file_grammar_findings`, `header_files`, `source_files` and `ContractsGrammarError`" | S | a binding name: docstring prose outside the body |
| "hand them the `Contracts:` marker, the `Contract IF-###:` body grammar and the scan surface they read." | F | stays: the form |
| "`resolve_import(token, importer, modules, packages)`" | S | a binding name: docstring prose outside the body |
| "names the one module an inventory import token reaches from its importer," | F | stays: the form |
| "or None" | F | stays: the form |
| "for a token that names no module," | B | E, LLR-374: "returns one module or None" |
| "names several," | B | E, LLR-374: "two matches return None" |
| "or climbs past the top;" | B | E, LLR-374: "returns None for a climb past the top" |
| "`package_paths(src_roots)`" | S | a binding name: docstring prose outside the body |
| "gives the `packages` it reads, the module paths whose file is an `__init__.py`." | F | stays: the form |
| "Every entry point is optional at the call site: an absent or older copy of this module degrades those rules to silence (the import resolution)" | B | E, LLR-374: "a gen_arch_map without resolve_import or package_paths leaves the rule silent" |
| "(the inventory, contract-grammar and scan-surface entry points) Every entry point is optional at the call site: an absent or older copy of this module degrades those rules to silence" | B | D7 proposed (docstring prose outside the body, pending the coordinator): a mixed-version copy of the kit's own scripts, which ship and resync together, is outside the supported workflows; no consumer relies on the degradation and no test drives it (the import resolution's half is LLR-374's, above) |
| "rather than breaking a run that also serves the pre-commit hook." | C | leaves the body; rationale |
| "`read_test_tags(root, tests_dir, live_tcs)`" | S | a binding name: docstring prose outside the body |
| "is the one exception." | C | leaves the body; a pointer to the no-guard clause below |
| "It hands the test-file tag rule `({TC id: sorted node ids}, [finding])`, each finding carrying `file`, `line`, `shape` (`misplaced`, `malformed`, `unknown` or `unreadable`) and `detail`," | F | stays: the form |
| "and its caller keeps no guard for an older copy, so a stale module fails loudly and never reads as a tree with no tags." | B | D7 proposed (docstring prose outside the body, pending the coordinator): the same mixed-version copy, outside the supported workflows; no consumer relies on the loud failure and no test drives it |

#### IF-316 (call, CMP-006; LLR-397) in `project-trajectory/scripts/arch_inputs.py`

Old body:

    the architecture rules' shared inputs. `load_ifs(rows)` and
    `load_seams(root)` give the real interface rows, each resolved into its
    `owner` and its far side; `load_cmps(rows)` gives the real component rows;
    `arch_inventory(root)` gives the module names, their `Contracts:`
    declarations and their internal imports under the declared scan root, empty
    where that root is absent, the scan is files mode, or `gen_arch_map` is not
    beside this script; `_arch_scan_profile(root)` gives the `(src, mode)` it
    scans; `read_interfaces_check_enabled(root)` and
    `read_components_check_enabled(root)` read the two opt-out dials, on by
    default; `component_headers(root)` gives each in-scope file's `Component:`
    declaration and the census's findings, `({}, [])` with no live component
    row; `implements_index(root)` gives `{spine id: [file, ...]}` from the
    `Implements:` tags on that same surface, `{}` with none. The registry paths
    are repository-relative constants. Every reader is lenient, and none writes.

New form (the generated cell, joined): request: a repository root, or the interface or component rows read from it; answer: the live interface rows, each resolved into its owner and its far side; the live component rows; the source inventory's module names with their contract declarations and internal imports; the declared source root and scan mode; whether the interfaces check and the components check are on; each in-scope file's component declaration, with the component census's findings; and each spine id with the files whose back-link declarations name it

| Clause | Class | Disposition |
|---|---|---|
| "the architecture rules' shared inputs." | C | leaves the body; what the seam is |
| "`load_ifs(rows)` and `load_seams(root)`" | S | a binding name: docstring prose outside the body |
| "give the real interface rows, each resolved into its `owner` and its far side;" | F | stays: the form |
| "`load_cmps(rows)`" | S | a binding name: docstring prose outside the body |
| "gives the real component rows;" | F | stays: the form |
| "`arch_inventory(root)`" | S | a binding name: docstring prose outside the body |
| "gives the module names, their `Contracts:` declarations and their internal imports under the declared scan root," | F | stays: the form |
| "empty where that root is absent, the scan is files mode," | B | E, LLR-078: "under the declared files mode, or with the source root absent, the scan gives it no module" |
| "or `gen_arch_map` is not beside this script;" | B | D7 proposed (docstring prose outside the body, pending the coordinator): the kit ships the generator beside this module, so a copy without it is outside the supported workflows; no consumer relies on the empty inventory there and no test drives it |
| "`_arch_scan_profile(root)`" | S | a binding name: docstring prose outside the body |
| "gives the `(src, mode)` it scans;" | F | stays: the form |
| "`read_interfaces_check_enabled(root)` and `read_components_check_enabled(root)`" | S | a binding name: docstring prose outside the body |
| "read the two opt-out dials," | F | stays: the form |
| "on by default; (the interfaces check)" | B | E, LLR-042: "The process configuration's interface-check opt-out silences them all" |
| "(the components check) on by default;" | B | E, LLR-049: "opt-out ([checks] components_check = false)" |
| "`component_headers(root)`" | S | a binding name: docstring prose outside the body |
| "gives each in-scope file's `Component:` declaration and the census's findings," | F | stays: the form |
| "`({}, [])` with no live component row;" | B | M, LLR-397: "With no live component row the rule is vacuous and no file belongs to any component." |
| "`implements_index(root)`" | S | a binding name: docstring prose outside the body |
| "gives `{spine id: [file, ...]}` from the `Implements:` tags on that same surface," | F | stays: the form |
| "`{}` with none." | B | E, LLR-405: "a row no declaration names is absent from it" |
| "The registry paths are repository-relative constants." | S | a binding name: docstring prose outside the body; the registry path constants |
| "Every reader is lenient," | B | dropped as false of the code: the interface and component rows are read through the registry carrier, which refuses a registry that exists and does not parse (it exits naming the file), so the interface-row reader and the component census are not lenient there; only the row loaders' skip of a malformed id, the inventory's dropping of a module it cannot read and the scan profile's defaults are |
| "and none writes." | B | D7 proposed (docstring prose outside the body, pending the coordinator): purity, the kind slice 2's ruling 3 granted (IF-199): no consumer relies on it and no test drives it |

### 7.2 Group 6's rows and cases

Two constraining rows are amended; LLR-078, LLR-365 and LLR-397 are not (every
clause of IF-132, IF-131 and IF-316 is F, S, C, M, E, X or D7). The E quotes
fall in rows the slice does not touch: LLR-073, LLR-042, LLR-049, LLR-204,
LLR-374 and LLR-405 (and LLR-078 for IF-316).

**LLR-023** (CLARITY; detail 1,714 to 1,648). Gains "none needing a map
target" in its report-mode sentence (IF-010: the back-link coverage report needs
no map target) and "on the error stream" in its refusal sentence (IF-150: each
refusal's message goes to the error stream). Cut as CLARITY, a statement about
this repository's history: "The architecture-map target surface is ruled to
retire; the obligation moves with the flows/dashboard rendering." Clause to test
(TC-023; `tests/test_gen_arch_map.py` module-tagged, and
`tests/test_registry_checks.py::test_strict_parse_cli_fails_only_with_flag`):

| Clause | Test |
|---|---|
| regenerates the symbol map inside its marker pair in each map target a run names | `tests/test_gen_arch_map.py::test_the_map_targets_are_refused_unless_present_and_marked` (a regenerating run, then a passing check); `tests/test_gen_arch_map.py::test_splice_replaces_between_markers` |
| its check mode fails when a committed map has drifted | `tests/test_gen_arch_map.py::test_the_map_targets_are_refused_unless_present_and_marked` |
| the check mode writes nothing | same (the stale target is left as it was) |
| it passes when the committed map is current | same |
| otherwise it names each stale target and exits 1 | `tests/test_gen_arch_map.py::test_the_check_mode_names_each_stale_map_target` (new: two stale targets both named, then only the one still stale) |
| regeneration rewrites only the marker block, the surrounding text untouched | `tests/test_gen_arch_map.py::test_splice_replaces_between_markers` |
| a run naming no map target, a target that does not exist and one missing the marker pair are each refused | `tests/test_gen_arch_map.py::test_the_map_targets_are_refused_unless_present_and_marked` |
| with a message on the error stream (new) and a nonzero exit | same (each message asserted on the error stream, each exit nonzero) |
| the map read from each module's syntax tree under the source roots a run names | `tests/test_gen_arch_map.py::test_the_map_targets_are_refused_unless_present_and_marked`; `tests/test_gen_arch_map.py::test_map_harvests_summaries_and_implements` |
| the source directory when it names none | `tests/test_registry_checks.py::test_strict_parse_cli_fails_only_with_flag` and `tests/test_gen_arch_map.py::test_files_mode_end_to_end_and_staleness` (each run names no source root and reads the scaffold's source directory) |
| the module's summary, its public symbols and their signatures | `tests/test_gen_arch_map.py::test_map_harvests_summaries_and_implements` |
| the interface ids its contracts marker declares | `tests/test_gen_arch_map.py::test_contracts_and_if_edges` |
| the dependency diagram drawing the internal imports the walk reads | `tests/test_gen_arch_map.py::test_the_dependency_diagram_draws_imports_only` |
| a module carrying none of these is left out | `tests/test_gen_arch_map.py::test_an_empty_module_is_left_out_and_an_undecodable_one_fails_only_the_map` |
| a module that cannot be decoded fails the regeneration, a data reader drops it | same |
| the files mode fills the same block with one row per file, from its leading comment | `tests/test_gen_arch_map.py::test_files_mode_reflects_tree_changes`; `tests/test_gen_arch_map.py::test_first_comment_summary_variants`; `tests/test_gen_arch_map.py::test_files_mode_end_to_end_and_staleness` |
| the parse mode exits 1 naming each module that does not parse, whether or not the map is stale | `tests/test_registry_checks.py::test_strict_parse_cli_fails_only_with_flag` (the map current, exit 1, the parse failure printed); `tests/test_gen_arch_map.py::test_collect_parse_errors_flags_bad_module` (the module named) |
| the reference targets are report modes needing no map target, each spliced between its own markers and honouring the check mode | `tests/test_gen_arch_map.py::test_cli_doc_splices_and_check_reds_on_drift`; `tests/test_gen_arch_map.py::test_contracts_doc_splices_and_check_reds_on_drift` |
| an absent reference target is vacuous and exits 0 | `tests/test_gen_arch_map.py::test_cli_doc_is_vacuous_when_the_target_is_absent`; `tests/test_gen_arch_map.py::test_contracts_doc_is_vacuous_when_the_target_is_absent` |
| every report mode a run names runs, none needing a map target (new), the back-link coverage and mapping-purpose reports among them, the run exiting with the worst code | `tests/test_gen_arch_map.py::test_both_doc_targets_are_processed_on_one_invocation`; `tests/test_gen_arch_map.py::test_backlink_cli_is_warn_first_and_strict_only_on_demand` (the back-link report with no map target); `tests/test_gen_arch_map.py::test_every_report_mode_a_run_names_runs_and_the_worst_code_wins` (new: a gating mapping-purpose report beside a reference target fails the run and the reference is still written; a back-link report beside a current reference passes) |
| (cut) "The architecture-map target surface is ruled to retire; the obligation moves with the flows/dashboard rendering." | cut, CLARITY |

Complete. The row names no code; its two row ids (LLR-204, LLR-276) are
references, not code names.

**LLR-069** (CLARITY; detail 2,424 to 2,452: over 2,000). Gains "else the
working directory" in "references resolve in the repository root the run is
given" (IF-152: the repository root defaults to the working directory). Clause
to test (TC-069; its tests are function-tagged, in
`tests/test_plan_coverage.py`, `tests/test_plan_coverage_shapes.py`,
`tests/test_plan_coverage_step.py`, `tests/test_plan_filing.py` and
`tests/test_coordinator_adjudicate.py`). Twelve existing tests in
`tests/test_plan_coverage.py` drove clauses of this row, and states of TC-069's
text, with no case's tag; each now carries TC-069's (marked "tagged" below):

| Clause | Test |
|---|---|
| one plan-table grammar for dual goal and single item runs | `tests/test_plan_coverage.py::test_two_plans_pass_with_coverage_diff` (dual); `tests/test_plan_coverage.py::test_single_plan_covering_or_excluding_every_clause_passes` (single; tagged) |
| resolves clause and SR references | `tests/test_plan_coverage.py::test_unknown_clause_and_sr_refs_fail` |
| resolves TC references | `tests/test_plan_coverage.py::test_a_single_plan_citing_an_unknown_tc_is_a_finding` (new) |
| resolves interface references | `tests/test_plan_coverage.py::test_unresolvable_if_and_rationale_less_proposed_fail` |
| validates dependencies | `tests/test_plan_coverage.py::test_predecessor_cycle_and_unknown_pred_fail`, `tests/test_plan_coverage.py::test_unknown_predecessor_fails`, `tests/test_plan_coverage.py::test_duplicate_plan_wi_id_fails` (each tagged) |
| validates reasoned exclusions | `tests/test_plan_coverage.py::test_an_exclusion_without_a_reason_is_a_finding`, `tests/test_plan_coverage.py::test_an_exclusion_of_an_undeclared_clause_is_a_finding` (each tagged); `tests/test_plan_coverage.py::test_two_plans_pass_with_coverage_diff` (reasoned exclusions pass) |
| emits coverage and pairwise differences | `tests/test_plan_coverage.py::test_two_plans_pass_with_coverage_diff` |
| a findings input declares F# clauses or supplies a verdict whose finding lines become ordered F1..Fn | `tests/test_plan_coverage.py::test_the_shared_step_turns_a_real_verdict_into_F_clauses`; `tests/test_plan_coverage.py::test_a_bracketed_word_that_is_not_a_severity_never_shifts_the_F_ids` |
| mixing the forms is malformed | `tests/test_plan_coverage.py::test_a_findings_file_mixing_both_shapes_is_malformed` |
| an F# exclusion citing a dispute verdict resolves only on a recorded DISMISS or SUCCESSOR of that finding, as the recorded findings file shows it; otherwise a finding | `tests/test_plan_coverage.py::test_a_dismissed_dispute_citing_its_ruling_passes`; `tests/test_plan_coverage.py::test_a_dispute_ruling_cited_by_its_own_id_passes`; `tests/test_plan_coverage.py::test_a_successor_ruling_citing_its_verdict_passes`; `tests/test_plan_coverage.py::test_a_dismissal_of_an_unrelated_finding_refuses`; `tests/test_plan_coverage.py::test_a_dismissal_from_another_round_under_the_same_id_refuses`; `tests/test_plan_coverage.py::test_a_successor_ruling_of_another_finding_refuses`; `tests/test_plan_coverage.py::test_a_ruling_of_the_same_finding_passes_through_typographic_drift`; `tests/test_plan_coverage.py::test_two_dispute_rounds_reusing_ids_each_resolve_their_own_finding`; `tests/test_plan_coverage.py::test_round_ones_verdict_cited_for_round_twos_same_id_finding_refuses` |
| read in the same reading as the verdict and its binding | `tests/test_plan_filing.py::test_at_the_cap_a_dismissal_bound_without_its_findings_file_is_refused` (the reading at the commit); `tests/test_coordinator_adjudicate.py::test_the_entry_points_dispute_binding_resolves_only_its_own_rounds_finding` |
| a binding recording no findings file refuses by name | `tests/test_plan_coverage.py::test_a_binding_without_the_findings_record_refuses_and_reads_no_sibling`; `tests/test_plan_coverage.py::test_a_dismissal_whose_finding_cannot_be_shown_refuses` |
| so does a recorded file that cannot be read, is outside the shape, records no such id or another text | `tests/test_plan_coverage.py::test_a_recorded_findings_file_that_cannot_show_the_finding_refuses`; `tests/test_plan_coverage.py::test_a_dismissal_of_an_unrelated_finding_refuses` |
| no other findings file is read | `tests/test_plan_coverage.py::test_a_binding_without_the_findings_record_refuses_and_reads_no_sibling` |
| an exclusion without a verdict remains reasoned | `tests/test_plan_coverage.py::test_covered_or_excluded_review_findings_pass` |
| either run treats an unexplained clause gap as a finding | `tests/test_plan_coverage.py::test_dual_report_bytes_unchanged_and_unexplained_dual_gaps_fail` (dual); `tests/test_plan_coverage.py::test_single_plan_missing_a_done_when_item_exits_1_naming_it` (single, a Done-when item; tagged); `tests/test_plan_coverage.py::test_an_uncovered_review_finding_refuses_the_dispatch` (single, a finding) |
| a single run treats an uncited item SR, or a TC verifying one that no row names nor excludes, as findings | `tests/test_plan_coverage.py::test_single_sr_tc_diff_names_an_uncovered_sr_and_an_unnamed_tc` (tagged); `tests/test_plan_coverage.py::test_single_tc_excluded_with_a_reason_passes` (the excluded side; tagged); `tests/test_plan_coverage.py::test_a_tc_verifying_only_a_non_item_sr_stays_out_of_the_single_diff` (a TC verifying no item SR; tagged) |
| an item SR cannot be excluded | `tests/test_plan_coverage.py::test_an_item_sr_cannot_be_excluded_only_cited` (tagged) |
| findings exit 1 | each finding test above |
| malformed input, an item with no Done-when items among it, exits 2 | `tests/test_plan_coverage.py::test_an_item_without_done_when_is_a_malformed_input` (tagged); `tests/test_plan_coverage.py::test_goal_without_clauses_is_a_malformed_input` |
| an absent registry notes without failing | `tests/test_plan_coverage.py::test_absent_registries_degrade_to_notes_not_findings` |
| a verdict cited for the plan-cap condition remains DISMISS-only | `tests/test_plan_coverage.py::test_where_only_a_dismissal_resolves_a_successor_ruling_resolves_nothing` (new: the ruling reader's default, which the plan cap reads, refuses a recorded SUCCESSOR of the same finding and resolves a dismissal; only TC-333's full-tier test drove it before) |
| a cited ruling other than DISMISS or SUCCESSOR is refused naming both | `tests/test_plan_coverage.py::test_a_cited_ruling_that_does_not_dismiss_refuses`; `tests/test_plan_coverage.py::test_a_real_dispute_verdict_ruling_FIX_refuses_its_exclusion` |
| exactly one goal or one item, and one or more plan files; a findings input only beside an item | `tests/test_plan_coverage_shapes.py::test_the_argument_shapes_an_absent_input_and_a_malformed_runs_report` |
| references resolve in the repository root the run is given | every test above (each passes the root) |
| else the working directory (new) | `tests/test_plan_coverage.py::test_with_no_root_given_references_resolve_in_the_working_directory` (new) |
| a report file it is given receives the report as well as the console | `tests/test_plan_coverage.py::test_out_writes_the_report_file`; `tests/test_plan_coverage.py::test_dual_report_bytes_unchanged_and_unexplained_dual_gaps_fail` (the file's bytes are the printed report) |
| another argument shape, a missing input file, a goal declaring no clauses, a plan holding no plan table: malformed | `tests/test_plan_coverage_shapes.py::test_the_argument_shapes_an_absent_input_and_a_malformed_runs_report`; `tests/test_plan_coverage.py::test_goal_without_clauses_is_a_malformed_input`; `tests/test_plan_coverage.py::test_plan_without_table_is_a_malformed_input` |
| the run prints its report, then a FAIL line naming the plan for each finding | `tests/test_plan_coverage.py::test_dual_report_bytes_unchanged_and_unexplained_dual_gaps_fail`; `tests/test_plan_coverage.py::test_a_dual_gap_fails_naming_only_its_plan` |
| or one OK line counting the plans and the clauses, exiting 0 with no finding | `tests/test_plan_coverage.py::test_two_plans_pass_with_coverage_diff` |
| the report file holds the printed report without the FAIL lines | `tests/test_plan_coverage.py::test_dual_report_bytes_unchanged_and_unexplained_dual_gaps_fail` |
| without the OK and note lines | `tests/test_plan_coverage.py::test_the_report_file_leaves_out_the_ok_and_note_lines` (new) |
| written by a run reporting findings or none, not by a malformed run | `tests/test_plan_coverage.py::test_dual_report_bytes_unchanged_and_unexplained_dual_gaps_fail` (findings); `tests/test_plan_coverage.py::test_out_writes_the_report_file` (none); `tests/test_plan_coverage_shapes.py::test_the_argument_shapes_an_absent_input_and_a_malformed_runs_report` (malformed: no file) |

Complete. The row names no code (F#, F1..Fn, DISMISS, SUCCESSOR, FIX and
ESCALATE are the verdict grammar's tokens).

**Cases amended** (text only): TC-023's `method` and `expected`, which named the
script's suite and its check flag, are rewritten whole in contract voice: they
now state each LLR-023 clause its module drives, the error-stream refusal, each
stale target named and only those, and every report mode running with no map
target, the worst code winning. TC-069's `method` and `expected` keep their
text and gain: a single plan covering or excluding every clause passes, a test
case excluded with a reason passes, a test case verifying no item SR stays out
of the diff, an unknown test case exits 1 by name; with no root given,
references resolve in the working directory; the report file leaves out its OK
and note lines; and, where only a dismissal resolves a finding (as the plan cap
reads a verdict), a successor ruling of the same finding resolves nothing. Their
generated `evidence` cells follow the tags (TC-069 gains the twelve tagged tests
and the four new ones; TC-023's names its module, unchanged).

### 7.3 Group 6's new tests, red first

Each new test passed against the tree, then failed against a one-line breakage of the code it
drives (one byte-exact replace, the module's bytecode cleared, one test by node id, the source
restored in the same process):

| Breakage | Test | Failing assertion | Result |
|---|---|---|---|
| the check mode's stale line names no target | `test_the_check_mode_names_each_stale_map_target` | `AssertionError: code map STALE: run `python scripts/gen_arch_map.py`` | 1 failed in 0.62s |
| only the first report mode a run names runs | `test_every_report_mode_a_run_names_runs_and_the_worst_code_wins` | `AssertionError: assert '--tier' in '# CLI\n\n<!-- BEGIN GENERATED CLI REFERENCE -->\n<!-- END GENERATED CLI REFERENCE -->\n'` | 1 failed in 0.75s |
| the run exits with the best of the report modes' codes | `test_every_report_mode_a_run_names_runs_and_the_worst_code_wins` | `AssertionError: CLI reference regenerated -> D:\rt1025\bt\brkg62\test_every_report_mode_a_run_n0\cli-reference.md` | 1 failed in 0.93s |
| with no root given the registries are read under docs/ | `test_with_no_root_given_references_resolve_in_the_working_directory` | `AssertionError: # Plan coverage report` | 1 failed in 0.58s |
| a single run's TC references go unvalidated | `test_a_single_plan_citing_an_unknown_tc_is_a_finding` | `AssertionError: # Plan coverage report` | 1 failed in 0.58s |
| the report file carries an OK line | `test_the_report_file_leaves_out_the_ok_and_note_lines` | `AssertionError: # Plan coverage report` | 1 failed in 0.60s |
| the ruling reader's default resolves a SUCCESSOR as well | `test_where_only_a_dismissal_resolves_a_successor_ruling_resolves_nothing` | `AssertionError: None` | 1 failed in 0.27s |
<!-- fig: cmd="brk.py (a scratch runner outside the repository): one byte-exact replace per row, one pytest node, restore" rev="the worktree ahead of the group 6 commit" -->

### 7.4 Group 6's items for the coordinator

- **D7 proposals** (kept as docstring prose outside the bodies, pending the
  coordinator's ruling):
  - IF-131: "every entry point is optional at the call site: an absent or older
    copy of this module degrades those rules to silence", for the inventory,
    contract-grammar and scan-surface entry points (the import resolution's
    half is LLR-374's, E): a mixed-version copy of the kit's own scripts, which
    ship and resync together, is outside the supported workflows; no consumer
    relies on it and no test drives it.
  - IF-131: "its caller keeps no guard for an older copy, so a stale module
    fails loudly and never reads as a tree with no tags": the same reason.
  - IF-316: the inventory is "empty where `gen_arch_map` is not beside this
    script": the kit ships the generator beside the module; no consumer relies
    on it and no test drives it.
  - IF-316: "none writes": purity, the kind slice 2's ruling 3 granted (IF-199).
- **X, dropped as false of the code**: IF-316's "Every reader is lenient". The
  interface rows and the component census are read through the registry
  carrier, which refuses (exits naming the file) a registry that exists and
  does not parse; only the row loaders' skip of a malformed id, the inventory's
  dropping of a module it cannot read and the scan profile's defaults are
  lenient.
- **CLARITY cut made**: LLR-023's "The architecture-map target surface is ruled
  to retire; the obligation moves with the flows/dashboard rendering." (a
  statement of a ruling and of this repository's history; it states no
  behaviour a test could drive).
- **Brought back**: none. **E rows touched**: none.
- **Rows over 2,000 characters**: LLR-069 (2,452).
- **Found, not fixed**: LLR-204, LLR-374 and LLR-067, each quoted here as an E
  row and untouched, name code (functions, modules, a flag, a file); a slice
  that amends them must scrub them. IF-028's slice 2 form says "public function
  rows" where the record's rows include a class's; not this group's.
- **Pins**: none. No test pins the prose of these ten bodies; no source line
  pinned by `tests/test_generated_newlines.py` sits in `gen_arch_map.py`,
  `plan_coverage.py` or `arch_inputs.py`. `docs/interface-reference.md` carries
  the old bodies and is regenerated with the registries. IF-057's body is in the
  live interface registry's header only: the template's header carries no body,
  and the dogfood sync test compares the two registries' key sets, not their
  header comments, so no twin moves. For the RESYNC entry: `gen_arch_map.py`
  builds its `--help` from its module docstring, so its help prints the four new
  forms (IF-010, IF-131, IF-132, IF-150) where it printed the bodies;
  `plan_coverage.py`'s help is a fixed description, and `arch_inputs.py` has no
  command line.

## 8. Group 7: the assumption and frame rules, authority, held status, secret classes and absolute terms

### 8.1 The bodies

#### IF-190 (call, CMP-006; LLR-219, LLR-223) in `project-trajectory/scripts/assumption_rules.py`

Old body:

    the assumption tier's rule surface `trace.py` imports. Rows in,
    findings out, and nothing else: no I/O, no git, no filesystem, no argv.
    `assumption_tier_findings(srs, das, surs, exts, bifs)` is the tier as the
    checker composes it and returns `(frame, integrity, advisories)`: the
    frame list joins the frame class and `trace.py --strict`'s exit code, the
    integrity list joins the always-on `--strict-integrity` floor, and the
    advisories ride the warn pipe and never join a failure set. It returns
    three empty lists when `bifs` declares no crossing, and asks no requirement
    for a form until `das` holds a real assumption row. The rules it composes
    are public and callable alone: `assumption_row_findings(das, bifs)` returns
    failures, `surrogate_findings(surs, das, exts, bifs)`,
    `sr_classification_advisories(srs, das)` and `sr_form_findings(srs)`
    return `(failures, advisories)`, and `uncited_assumption_advisories(das,
    srs)` and `no_falsifier_advisories(das)` return advisories. Two data reads
    ride the same seam: `da_citing_srs(srs)` maps each cited assumption id to
    the requirement ids citing it, and `classify_srs(srs, das)` maps each
    requirement id to one of `SR_CLASSES`. A row whose id ends `-000` is the
    template's example and is never judged.
    Two reach reports ride the same seam as advisories, composed by the checker
    beside the tier: `assumption_reach_advisories(das, srs, needs, stks, exts,
    bifs, surs)`, silent when `bifs` declares no crossing and one count line
    while no stakeholder is agreed, and
    `need_frame_gap_advisories(needs, stks, srs, bifs, das)`, silent with no
    operation crossing or no agreed stakeholder. `needs` are
    `spine_carrier.load_needs`' rows. `reaching_parties(needs, stks, exts)` is
    their data read: each need id mapped to the set of entities a crossing
    must belong to in order to reach it.

New form (the generated cell, joined): request: the requirement, assumption, surrogate, entity and crossing rows; or the rows one rule of the tier reads alone; or the requirement rows; or the requirement and assumption rows; or, for the two reach reports, the assumption, requirement, need, stakeholder, entity, crossing and surrogate rows; or the need, stakeholder and entity rows; answer: the tier's frame failures, its integrity failures and its advisories; that rule's failures, its failures and advisories, or its advisories; each assumption the requirements cite, with the requirements citing it; each requirement's class, bridged, joint, coincident, unclassified or both, a requirement naming an undeclared assumption or sibling having none; the reach advisories and the need-frame gap advisories; or each need with the entities a crossing must belong to in order to reach it

| Clause | Class | Disposition |
|---|---|---|
| "the assumption tier's rule surface `trace.py` imports." | C | leaves the body; what the seam is; who calls it |
| "Rows in, findings out," | F | stays: the form |
| "and nothing else: no I/O, no git, no filesystem, no argv." | B | D7 proposed (docstring prose outside the body, pending the coordinator): purity, the kind the coordinator granted for slice 2's IF-199 ("The function is pure"); no consumer observes it and no test drives it |
| "`assumption_tier_findings(srs, das, surs, exts, bifs)`" | S | a binding name: docstring prose outside the body |
| "is the tier as the checker composes it and returns `(frame, integrity, advisories)`:" | F | stays: the form |
| "the frame list joins the frame class" | B | M, LLR-219: "fails, in the frame class the traceability check composes" |
| "and `trace.py --strict`'s exit code," | B | E, LLR-001: "Under the strict flag the run exits 1 when it holds any finding a declared rule fails the strict check on" |
| "the integrity list joins the always-on `--strict-integrity` floor," | B | E, LLR-224: "a failure composed into the always-on integrity class" |
| "and the advisories ride the warn pipe and never join a failure set." | B | E, SR-157: "advisory classes never join the exit code" |
| "It returns three empty lists when `bifs` declares no crossing," | B | M, LLR-219: "Vacuous when the frame declares no crossing" |
| "and asks no requirement for a form until `das` holds a real assumption row." | B | E, LLR-224: "Vacuous when the assumptions registry holds no real assumption row, so a repo that never adopts the tier is never asked for a form" |
| "The rules it composes are public and callable alone:" | C | leaves the body; the request alternatives are the form's; this says only that they are offered |
| "`assumption_row_findings(das, bifs)` returns failures, `surrogate_findings(surs, das, exts, bifs)`, `sr_classification_advisories(srs, das)` and `sr_form_findings(srs)` return `(failures, advisories)`, and `uncited_assumption_advisories(das, srs)` and `no_falsifier_advisories(das)` return advisories." | F | stays: the form; the answer shapes stay in the form; the six names are S, kept outside the body |
| "Two data reads ride the same seam: `da_citing_srs(srs)`" | S | a binding name: docstring prose outside the body |
| "maps each cited assumption id to the requirement ids citing it," | B | M, LLR-223: "The one derivation of an assumption's citing requirements maps each assumption a requirement's DA-Refs cites to the requirements citing it" |
| "and `classify_srs(srs, das)` maps each requirement id to one of `SR_CLASSES`." | F | stays: the form; the answer stays in the form, which also says what the code leaves out: a requirement naming an undeclared assumption or sibling has no class; the names are S |
| "A row whose id ends `-000` is the template's example" | C | leaves the body; the template's convention |
| "and is never judged." | B | A-N, LLR-219 gains "A template example row, its id ending -000, is never judged by the tier's rules."; driven by `tests/test_assumption_rules.py::test_no_rule_of_the_tier_judges_a_template_example_row`; new, tagged TC-217; red first against the row reader keeping example rows (the existing example-row tests, untagged for TC-217, cover the row and surrogate rules and the derivation, not the classification or form rules) |
| "Two reach reports ride the same seam as advisories, composed by the checker beside the tier:" | C | leaves the body; who composes them; their class is in the clauses below |
| "`assumption_reach_advisories(das, srs, needs, stks, exts, bifs, surs)`," | S | a binding name: docstring prose outside the body |
| "silent when `bifs` declares no crossing" | B | A-T, LLR-219 gains "with no crossing declared, the tier's other rules composed beside this one (the surrogate, classification, form, uncited-assumption and falsifier rules) and the reach check report nothing either."; driven by `tests/test_assumption_rules.py::test_the_reach_check_is_silent_with_no_crossing_declared`; `tests/test_assumption_rules.py::test_with_no_crossing_declared_an_assumption_with_no_falsifier_reports_nothing`; the first gains TC-217's tag; the second is new (red first against the tier answering the falsifier advisories with no crossing declared), since the existing vacuity test's assumption carries a falsifier |
| "and one count line while no stakeholder is agreed," | B | E, LLR-227: "while none is, it returns one line in their place giving the count and asking for the stakeholders to be accepted. assumption_reach_advisories returns its lines through it" |
| "and `need_frame_gap_advisories(needs, stks, srs, bifs, das)`," | S | a binding name: docstring prose outside the body |
| "silent with no operation crossing or no agreed stakeholder." | B | E, LLR-214: "reads only Accepted stakeholder rows. A need is in scope when the party of one of its accepted stakeholders is itself the entity of an operation crossing" |
| "`needs` are `spine_carrier.load_needs`' rows." | F | stays: the form; the request's need rows; the reader's name is S |
| "`reaching_parties(needs, stks, exts)` is their data read:" | S | a binding name: docstring prose outside the body |
| "each need id mapped to the set of entities a crossing must belong to in order to reach it." | B | M, LLR-227: "reaching_parties(needs, stks, exts) returns, per need, the parties of its Accepted stakeholders plus every entity whose `mediates` names one of them" |

#### IF-200 (call, CMP-006; LLR-233) in `project-trajectory/scripts/assumption_rules.py`

Old body:

    the observation test declaration's rules `trace.py` imports.
    Rows in, findings out, with no I/O. `observation_tc_findings(tcs)` returns
    `(failures, advisories)`: the failures join the always-on
    `--strict-integrity` floor and the advisories ride the warn pipe, each
    naming its row. It applies whatever the frame declares. Two reads ride the
    same seam: `is_observation_tc(tc)`, true when the `Automated` cell reads
    No, and `sampling_model_declared(tc)`, true only for a sampled case whose
    sample size and acceptance rule are both valid. A `-000` row is never
    judged. `input_escape(name)` says why a declared input names a path
    outside the repository (absolute, drive-qualified or still climbing with
    `..` once normalized, in either separator style), or None; such an input
    is a failure here, the observation writer refuses its case and digests it
    without reading it, and the checkpoint re-judge reads it the same way.
    `input_path(name)` is the repository-relative path an inside input names,
    normalized, or None for an escaping one.

New form (the generated cell, joined): request: the test-case rows; or one test case; or one declared input; answer: the declaration failures and advisories, each naming its row; whether the case is an observation case, or whether it declares a sampling model; why the input names a path outside the repository, or none; or the repository-relative path an input inside it names, or none for one outside

| Clause | Class | Disposition |
|---|---|---|
| "the observation test declaration's rules `trace.py` imports." | C | leaves the body; what the seam is; who calls it |
| "Rows in, findings out," | F | stays: the form |
| "with no I/O." | B | D7 proposed (docstring prose outside the body, pending the coordinator): purity, the kind the coordinator granted for slice 2's IF-199 ("The function is pure"); no consumer observes it and no test drives it |
| "`observation_tc_findings(tcs)`" | S | a binding name: docstring prose outside the body |
| "returns `(failures, advisories)`:" | F | stays: the form |
| "the failures join the always-on `--strict-integrity` floor" | B | M, LLR-233: "are failures composed into the always-on integrity class naming the row" |
| "and the advisories ride the warn pipe," | B | M, LLR-233: "is an advisory naming the row" |
| "each naming its row." | B | M, LLR-233: "naming the row" |
| "It applies whatever the frame declares." | B | A-N, LLR-233 gains "The declaration rule applies whether or not a frame is declared, and never judges a template example case, its id ending -000."; driven by `tests/test_assumption_rules.py::test_declaration_bridging_and_obstacle_rules_run_with_or_without_a_crossing`; `tests/test_assumption_rules.py::test_a_malformed_observation_declaration_joins_the_integrity_floor`; the first is new, red first against the checker composing the declaration rule only beside a crossing; the second, already in the case's module, drives the no-frame side |
| "Two reads ride the same seam: `is_observation_tc(tc)`," | S | a binding name: docstring prose outside the body |
| "true when the `Automated` cell reads No," | B | M, LLR-233: "A test case is an observation test case when its Automated cell reads No" |
| "and `sampling_model_declared(tc)`," | S | a binding name: docstring prose outside the body |
| "true only for a sampled case whose sample size and acceptance rule are both valid." | B | M, LLR-233: "A case declares a sampling model only when it is sampled and carries both model cells valid" |
| "A `-000` row is never judged." | B | A-T, LLR-233 (the clause added for IF-200, above); driven by `tests/test_assumption_rules.py::test_the_example_case_is_never_judged` |
| "`input_escape(name)`" | S | a binding name: docstring prose outside the body |
| "says why a declared input names a path outside the repository" | F | stays: the form |
| "(absolute, drive-qualified or still climbing with `..` once normalized, in either separator style)," | B | M, LLR-233: "a declared input naming a path outside the repository (absolute, drive-qualified, or still climbing out with a parent-directory step once normalized, in either separator style, so a climb that ends inside the repository stays inside)" |
| "or None;" | F | stays: the form |
| "such an input is a failure here," | B | M, LLR-233: "are failures composed into the always-on integrity class naming the row" |
| "the observation writer refuses its case" | B | E, LLR-235: "and it refuses a case declaring an input outside the repository, naming the input" |
| "and digests it without reading it," | B | E, LLR-235: "and a path outside the repository are never read" |
| "and the checkpoint re-judge reads it the same way." | C | leaves the body; who else applies the one rule; the checkpoint's own handling of an input is its row's (LLR-254) |
| "`input_path(name)`" | S | a binding name: docstring prose outside the body |
| "is the repository-relative path an inside input names, normalized, or None for an escaping one." | B | M, LLR-233: "An input inside the repository is read as the repository-relative path it names, in forward slashes with its inner climbs resolved, and an escaping input names no path" |

#### IF-201 (call, CMP-006; LLR-223) in `project-trajectory/scripts/assumption_rules.py`

Old body:

    the one derivation of an assumption's citing requirements,
    `da_citing_srs(srs) -> {assumption id: [requirement ids]}` in row order,
    read by the stage derivation and the evidence-gap census. Pure over requirement
    rows in the carrier's column names; a `-000` row contributes nothing, and a
    requirement citing no assumption appears nowhere in the map.

New form (the generated cell, joined): request: the requirement rows; answer: each assumption the rows cite, with the requirements citing it

| Clause | Class | Disposition |
|---|---|---|
| "the one derivation of an assumption's citing requirements," | B | M, LLR-223: "The one derivation of an assumption's citing requirements" |
| "`da_citing_srs(srs) -> {assumption id: [requirement ids]}`" | S | a binding name: docstring prose outside the body; the call; its answer is the form's |
| "in row order," | B | M, LLR-223: "in row order and each requirement once" |
| "read by the stage derivation and the evidence-gap census." | C | leaves the body; who calls it |
| "Pure" | B | D7 proposed (docstring prose outside the body, pending the coordinator): purity, the kind the coordinator granted for slice 2's IF-199 ("The function is pure"); no consumer observes it and no test drives it |
| "over requirement rows in the carrier's column names;" | F | stays: the form |
| "a `-000` row contributes nothing," | B | M, LLR-223: "the template's example requirement contributing nothing" |
| "and a requirement citing no assumption appears nowhere in the map." | B | M, LLR-223: "a requirement citing no assumption appearing nowhere" |

#### IF-208 (call, CMP-006; LLR-250, LLR-252) in `project-trajectory/scripts/assumption_rules.py`

Old body:

    the tier's two pointer rules that land in OTHER classes, which
    `trace.py` imports beside the tier entry point and composes itself. Rows in,
    findings out, on the same terms as IF-190. `interface_bridge_findings(ifs,
    das)` returns `(failures, advisories)` over boundary interfaces alone
    (a from- or to-external tie-back): the failures, a `BridgedBy` entry naming
    an undeclared assumption, join the interface class and `--strict`'s exit
    code; the advisories, a boundary interface with neither `BridgedBy` nor
    `Coincident`, ride the warn pipe. Both are empty until `das` holds a real
    assumption row. `obstacle_hat_findings(das, hat_names)` returns failures,
    each an `ObstacleHats` entry the roster names in `hat_names` do not hold,
    joining the dangling-hat class; an empty `hat_names` means no roster, so
    every named perspective fails. Neither waits for a declared crossing.

New form (the generated cell, joined): request: the interface and assumption rows; or the assumption rows with the roster's perspective names, none where there is no roster; answer: the bridging failures and advisories; or the obstacle-perspective failures

| Clause | Class | Disposition |
|---|---|---|
| "the tier's two pointer rules that land in OTHER classes, which `trace.py` imports beside the tier entry point and composes itself." | C | leaves the body; what the seam is; who calls it |
| "Rows in, findings out," | F | stays: the form |
| "on the same terms as IF-190." | C | leaves the body; a pointer to another interface's body |
| "`interface_bridge_findings(ifs, das)`" | S | a binding name: docstring prose outside the body |
| "returns `(failures, advisories)`" | F | stays: the form |
| "over boundary interfaces alone (a from- or to-external tie-back):" | B | M, LLR-250: "The bridging rule reads only boundary interfaces, those with a from- or to-external tie-back" |
| "the failures, a `BridgedBy` entry naming an undeclared assumption, join the interface class" | B | M, LLR-250: "a BridgedBy entry naming an undeclared assumption is a failure composed into the interface class" |
| "and `--strict`'s exit code;" | B | E, LLR-001: "Under the strict flag the run exits 1 when it holds any finding a declared rule fails the strict check on" |
| "the advisories, a boundary interface with neither `BridgedBy` nor `Coincident`, ride the warn pipe." | B | M, LLR-250: "one with neither cell is an advisory naming it" |
| "Both are empty until `das` holds a real assumption row." | B | M, LLR-250: "Vacuous until the assumptions registry holds a real assumption row" |
| "`obstacle_hat_findings(das, hat_names)`" | S | a binding name: docstring prose outside the body |
| "returns failures," | F | stays: the form |
| "each an `ObstacleHats` entry the roster names in `hat_names` do not hold," | B | M, LLR-252: "A name absent from the roster, including every name when there is no roster, is a failure" |
| "joining the dangling-hat class;" | B | M, LLR-252: "composed into the dangling-hat class naming the assumption and the name" |
| "an empty `hat_names` means no roster, so every named perspective fails." | B | M, LLR-252: "including every name when there is no roster" |
| "Neither waits for a declared crossing." | B | A-N, LLR-250 gains "The bridging rule runs whether or not the frame declares a crossing."; driven by `tests/test_assumption_rules.py::test_declaration_bridging_and_obstacle_rules_run_with_or_without_a_crossing`; new, tagged TC-244; red first against the checker composing the bridging rule only beside a crossing, and again (for LLR-252's sentence, "The rule runs whether or not the frame declares a crossing.") against it composing the obstacle rule only beside one |

#### IF-216 (call, CMP-006; LLR-238, LLR-243) in `project-trajectory/scripts/assumption_rules.py`

Old body:

    the observation results and what they can falsify, the rules
    `trace.py` composes and the writer's one policy read. Rows and already-read
    inputs in, findings and readings out, with no I/O, no git and no clock.
    `observation_evidence_findings(srs, das, tcs, needs, bifs, *, records,
    raw_files, views, gate=False)` returns `(integrity, advisories)`: every
    record file that is not a whole record or that its case does not allow
    joins the integrity floor, naming the file, with or without a frame; where
    the frame declares a crossing, the falsification worklist and each
    unproven accepted risk ride the warn pipe, the risk worded as reopened
    only where an act accepted it. Its rules are public:
    `record_policy_problem(tid, tc, observed_at, expires)` (the writer's
    refusal and the checker's finding, one statement),
    `observation_record_findings`, `falsification_worklist` and
    `accepted_risk_state` (one of `RISK_COVERED`, `RISK_UNPROVEN`, with its
    reasons; with no act found, its one reason says whether the record, read
    whole, holds no act accepting the risk or could not be read whole). A
    view is `baseline_snapshot.risk_acceptance_view`'s dict.

New form (the generated cell, joined): request: the requirement, assumption, test-case and need rows, the crossings, the observation records and record files already read, each assumption's acceptance view and whether the assumption gate is on; or a case, its row or none, with one record's observation and expiry instants; or the records, the record files and the test cases; or the assumption, requirement and test-case rows with the records and whether the gate is on; or one assumption with its acceptance view, the needs, the test cases and the records; answer: the integrity failures and the advisories; why the case does not allow the record, or none; the record failures, each naming its file; the falsification worklist's lines; or the accepted risk's reading, covered, or unproven with its reasons, none when the assumption records no accepted risk

| Clause | Class | Disposition |
|---|---|---|
| "the observation results and what they can falsify, the rules `trace.py` composes and the writer's one policy read." | C | leaves the body; what the seam is; who calls it |
| "Rows and already-read inputs in, findings and readings out," | F | stays: the form |
| "with no I/O, no git" | B | D7 proposed (docstring prose outside the body, pending the coordinator): purity, the kind the coordinator granted for slice 2's IF-199 ("The function is pure"); no consumer observes it and no test drives it |
| "and no clock." | B | E, LLR-239: "Time is never read." |
| "`observation_evidence_findings(srs, das, tcs, needs, bifs, *, records, raw_files, views, gate=False)`" | S | a binding name: docstring prose outside the body |
| "returns `(integrity, advisories)`:" | F | stays: the form |
| "every record file that is not a whole record or that its case does not allow joins the integrity floor, naming the file, with or without a frame;" | B | A-N, LLR-236 gains "fails, in the always-on integrity class and naming the file, whether or not the frame declares a crossing"; driven by `tests/test_observation_writer.py::test_no_lifetime_record_fails_the_integrity_floor_with_or_without_a_frame`; `tests/test_observation_writer.py::test_each_malformed_or_out_of_policy_record_fails_strict_naming_the_file`; E row: LLR-236 states the record check but not its class or the frame; it is rewritten whole (scrubbed) in this group and flagged; the first test is new, red first against the checker joining the record failures to the warn pipe, and against the composer reading the records only with no crossing declared |
| "where the frame declares a crossing, the falsification worklist" | B | A-N, LLR-238 gains "The worklist is reported only where the frame declares a crossing; with none declared nothing is listed."; driven by `tests/test_assumption_rules.py::test_worklist_and_unproven_risk_report_only_where_a_crossing_is_declared`; new; red first against the composer returning the worklist with no crossing declared |
| "and each unproven accepted risk" | B | A-N, LLR-239 gains "An unproven accepted risk is reported only where the frame declares a crossing; with none declared it is not reported."; driven by `tests/test_assumption_rules.py::test_worklist_and_unproven_risk_report_only_where_a_crossing_is_declared`; LLR-239 constrains IF-217 (group 8's body); group 7 carries its amendment, since group 7 commits before group 8, which amends no LLR-239 text; the test, tagged TC-234, is new, red first against the composer returning the risk advisories with no crossing declared |
| "ride the warn pipe," | B | M, LLR-238: "The list is advisory" |
| "the risk worded as reopened only where an act accepted it." | B | E, LLR-239: "for a risk an act accepted and a later difference or failing record undid, it says the risk has reopened" |
| "Its rules are public:" | C | leaves the body; the request alternatives are the form's |
| "`record_policy_problem(tid, tc, observed_at, expires)`" | S | a binding name: docstring prose outside the body |
| "(the writer's refusal and the checker's finding, one statement)," | B | D7 proposed (docstring prose outside the body, pending the coordinator): a design note no consumer observes (one function shared by the writer and the checker); what each side refuses is LLR-235's and LLR-236's, and LLR-236 now states the one condition it lacked (a case declaring no usable lifetime) |
| "`observation_record_findings`, `falsification_worklist` and `accepted_risk_state`" | S | a binding name: docstring prose outside the body |
| "(one of `RISK_COVERED`, `RISK_UNPROVEN`, with its reasons;" | F | stays: the form; the form's answer; it also states what the code returns for an assumption recording no accepted risk (none), which the body left out |
| "with no act found, its one reason says whether the record, read whole, holds no act accepting the risk or could not be read whole)." | B | E, LLR-239: "History too shallow to find the act, or no git history to read at all, reads unproven with the reason stated" |
| "A view is `baseline_snapshot.risk_acceptance_view`'s dict." | S | a binding name: docstring prose outside the body; the reader's name; the form says each assumption's acceptance view |

#### IF-226 (call, CMP-006; LLR-240) in `project-trajectory/scripts/assumption_rules.py`

Old body:

    the chain the acceptance brief renders for one assumption or
    surrogate, read by `trace.py`'s brief. `assumption_chain(da_id, reg)`
    returns a dict, or None for an id the registry does not declare, and reads
    no file: `reg` maps `srs`, `needs`, `das`, `surs`, `exts`, `bifs` and
    `tcs` to what the caller already read, a missing key reading as empty. An
    assumption's chain carries `citing` as `(id, title, requirement)`, `needs`
    as `(id, need)`, `landing` as `(crossing, entity, name)`, `cases` (the
    test cases that can falsify it), `falsifier` and, for a fidelity
    assumption, `surrogate`, that surrogate's chain; a surrogate's carries
    `emulates` as `(id, name)` and `named_by` as `(id, assumption)`. Both
    carry `row`, the row itself.

New form (the generated cell, joined): request: an assumption or surrogate id and the rows already read, the requirements, needs, assumptions, surrogates, entities, crossings and test cases, a kind not given reading as none; answer: for an assumption, its row, its citing requirements each with id, title and text, its needs each with id and text, each landing crossing with its entity and the entity's name, the cases that can falsify it, its falsifier and, for a fidelity assumption, its surrogate's chain; for a surrogate, its row, the entities it emulates each with id and name, and the assumptions naming it each with id and text; or none for an id the rows do not declare

| Clause | Class | Disposition |
|---|---|---|
| "the chain the acceptance brief renders for one assumption or surrogate, read by `trace.py`'s brief." | C | leaves the body; what the seam is; who calls it |
| "`assumption_chain(da_id, reg)`" | S | a binding name: docstring prose outside the body |
| "returns a dict," | F | stays: the form |
| "or None for an id the registry does not declare," | B | M, LLR-240: "an id the registries do not declare has no chain" |
| "and reads no file:" | B | D7 proposed (docstring prose outside the body, pending the coordinator): purity, the kind the coordinator granted for slice 2's IF-199 ("The function is pure"); no consumer observes it and no test drives it |
| "`reg` maps `srs`, `needs`, `das`, `surs`, `exts`, `bifs` and `tcs` to what the caller already read," | F | stays: the form; the request's members; the key names are S |
| "a missing key reading as empty." | F | stays: the form; the request's optional members, stated in the form |
| "An assumption's chain carries `citing` as `(id, title, requirement)`, `needs` as `(id, need)`, `landing` as `(crossing, entity, name)`," | F | stays: the form; the answer's members; the key names are S |
| "`cases` (the test cases that can falsify it)," | B | M, LLR-240: "the test cases naming it in Assumption-Refs, rendered as the cases that can falsify it" |
| "`falsifier` and, for a fidelity assumption, `surrogate`, that surrogate's chain;" | B | M, LLR-240: "its falsifier, and, for a fidelity assumption, its surrogate with the emulated entities" |
| "a surrogate's carries `emulates` as `(id, name)` and `named_by` as `(id, assumption)`." | B | M, LLR-240: "A surrogate's chain gives its cells, the entities it emulates and the assumptions naming it with their text" |
| "Both carry `row`, the row itself." | B | M, LLR-240: "The assumption chain gathers an assumption's cells" |

#### IF-231 (call, CMP-006; LLR-243, LLR-244) in `project-trajectory/scripts/assumption_rules.py`

Old body:

    the assumption gate's rules, read by the gate's check step
    (`check_assumption_gate.py`). Rows and already-derived readings in,
    finding strings out, with no I/O; whether a finding fails or advises is
    the step's. `boundary_gate_findings(srs, das, surs, reach, have_frame)`
    (SR-205), with `reach` from `reach_gaps(das, srs, needs, stks, exts, bifs,
    surs) -> {assumption id: [reasons]}`, the reach check's own derivation;
    `crossing_gate_findings(srs, das, bifs)` and
    `interface_form_gate_findings(srs, ifs, llrs, homes, index, tcs)`
    (SR-212's Boundary and Arch arms), over `if_reached_srs(ifs, llrs, homes,
    index, tcs) -> {interface id: [requirement ids]}`, `homes` mapping each
    interface id to the one file stating its body, `index` the Implements
    index (`{spine id: [file, ...]}`) and `tcs` the test-case rows, and
    `module_srs(llrs, index) -> {file: [requirement ids]}`; and
    `release_gate_findings(das, srs, risks)` (SR-206), with `risks` mapping
    each assumption id to its `accepted_risk_state` pair. A `-000` row is never
    judged. `held_until_agreed(lines, stks, what)` returns reach-caused
    `lines`, or one count line in their place while no stakeholder is agreed.

New form (the generated cell, joined): request: the requirement, assumption and surrogate rows, each assumption's reach reasons and whether a frame is declared; or, for the reach reasons, the assumption, requirement, need, stakeholder, entity, crossing and surrogate rows; or the requirement and assumption rows with the crossings; or the requirement, interface and design rows, each interface's body file, none where no source is scanned, the back-link index and the test cases; or the design rows and the back-link index; or the assumption and requirement rows with each assumption's accepted-risk reading; or reach-caused lines, the stakeholder rows and what the lines count; answer: the boundary gate's findings; each assumption the reach check reports, with its reasons; the boundary arm's findings; the architecture arm's findings, or each boundary interface with the requirements it reaches; each realizing file with its requirements; the release gate's findings; or the lines, or one count line in their place while no stakeholder is agreed

| Clause | Class | Disposition |
|---|---|---|
| "the assumption gate's rules, read by the gate's check step (`check_assumption_gate.py`)." | C | leaves the body; what the seam is; who calls it |
| "Rows and already-derived readings in, finding strings out," | F | stays: the form |
| "with no I/O;" | B | D7 proposed (docstring prose outside the body, pending the coordinator): purity, the kind the coordinator granted for slice 2's IF-199 ("The function is pure"); no consumer observes it and no test drives it |
| "whether a finding fails or advises is the step's." | B | E, LLR-242: "with the gate on, each finding prints as a failure line and the step exits 1, and with it off the same findings print as advisories and the step passes" |
| "`boundary_gate_findings(srs, das, surs, reach, have_frame)` (SR-205)," | S | a binding name: docstring prose outside the body; the call and a requirement citation |
| "with `reach` from `reach_gaps(das, srs, needs, stks, exts, bifs, surs) -> {assumption id: [reasons]}`," | F | stays: the form; the request's reach reasons and that answer; the names are S |
| "the reach check's own derivation;" | B | E, LLR-242: "which the reach check reports" |
| "`crossing_gate_findings(srs, das, bifs)` and `interface_form_gate_findings(srs, ifs, llrs, homes, index, tcs)` (SR-212's Boundary and Arch arms)," | B | M, LLR-244: "The architecture arm judges each requirement whose form is interface against every boundary interface reaching it" |
| "over `if_reached_srs(ifs, llrs, homes, index, tcs) -> {interface id: [requirement ids]}`," | B | M, LLR-244: "Each boundary interface, one carrying a from- or to-external tie-back, reaches the requirements named in SR-Refs by the design rows realized in the one file stating its contract body" |
| "`homes` mapping each interface id to the one file stating its body, `index` the Implements index (`{spine id: [file, ...]}`) and `tcs` the test-case rows," | F | stays: the form; the request's members; the form adds what the code also takes, none for the body files where no source is scanned |
| "and `module_srs(llrs, index) -> {file: [requirement ids]}`;" | B | M, LLR-244: "the files realizing a design row are those the back-link index names for it" |
| "and `release_gate_findings(das, srs, risks)` (SR-206), with `risks` mapping each assumption id to its `accepted_risk_state` pair." | B | M, LLR-243: "The release gate fails each assumption that at least one requirement cites and whose standing reads falsified, unless its accepted risk reads covered by the accepted-risk reading" |
| "A `-000` row is never judged." | B | D7 proposed (docstring prose outside the body, pending the coordinator): no consumer relies on the rules' own skip: their one caller, the gate's step, hands them the checker's working sets, which already leave every template example row out, and no test drives the skip; stating it would touch LLR-243 and LLR-244 for a defence the step never reaches (and the boundary half's skip is LLR-242's, slice 2's row) |
| "`held_until_agreed(lines, stks, what)` returns reach-caused `lines`, or one count line in their place while no stakeholder is agreed." | B | E, LLR-227: "held_until_agreed(lines, stks, what) passes the reach-caused lines through unchanged once a stakeholder is agreed (Accepted or Founded, with a Party); while none is, it returns one line in their place giving the count and asking for the stakeholders to be accepted" |

#### IF-180 (call, CMP-006; LLR-213) in `project-trajectory/scripts/frame_rules.py`

Old body:

    the frame and need-tier rule surface `trace.py` imports. Rows
    in, findings out, and nothing else: no I/O, no git, no filesystem, no argv.
    `frame_system_findings(bifs)` returns `(failures, advisories)`: the
    failures join the frame class and `trace.py --strict`'s exit code, the
    advisories ride the warn pipe and never join a failure set.
    `sr_system_advisories(srs, bifs)` returns warn-only advisories, and
    `crossing_systems(bifs)` returns a crossing-id to system map.
    `stakeholder_findings(sn_needs, stks, exts)` returns `(failures,
    advisories)` on the same two pipes. `source_documents(sn_needs)` returns
    the sorted documents the needs' `source` cells name, and
    `need_source_findings(sn_needs, anchors)` returns gating failures, where
    `anchors` maps each of those documents to the set of anchors it exposes, or
    to None when it is not a file in the repository. Rows are the carrier's
    column-keyed dicts (the needs: `load_needs`' lower-case keys), and no
    function writes to a row it is handed.
    `mediation_findings(exts)` returns gating failures: an entity's `Mediates`
    naming an undeclared entity or the entity itself.

New form (the generated cell, joined): request: the crossing rows; or the requirement rows with the crossings; or the needs with the stakeholder and entity rows; or the needs alone; or the needs with each source document's anchors, none for one that is not a file in the repository; or the entity rows; answer: the crossings' system failures and advisories; the mixed-system advisories; each crossing whose system is one of the pair, with that system; the stakeholder failures and advisories; the distinct documents the needs' sources name, sorted; the source failures; or the mediation failures

| Clause | Class | Disposition |
|---|---|---|
| "the frame and need-tier rule surface `trace.py` imports." | C | leaves the body; what the seam is; who calls it |
| "Rows in, findings out," | F | stays: the form |
| "and nothing else: no I/O, no git, no filesystem, no argv." | B | D7 proposed (docstring prose outside the body, pending the coordinator): purity, the kind the coordinator granted for slice 2's IF-199 ("The function is pure"); no consumer observes it and no test drives it |
| "`frame_system_findings(bifs)`" | S | a binding name: docstring prose outside the body |
| "returns `(failures, advisories)`:" | F | stays: the form |
| "the failures join the frame class and `trace.py --strict`'s exit code," | B | E, LLR-212: "is a failure naming the crossing and joins the frame class that fails --strict" |
| "the advisories ride the warn pipe and never join a failure set." | B | E, LLR-212: "a crossing carrying no value is an advisory naming it and joins the warn pipe" |
| "`sr_system_advisories(srs, bifs)`" | S | a binding name: docstring prose outside the body |
| "returns warn-only advisories," | B | M, LLR-213: "a requirement whose mapped systems include both values is one advisory naming it and one crossing from each system" |
| "and `crossing_systems(bifs)`" | S | a binding name: docstring prose outside the body |
| "returns a crossing-id to system map." | B | M, LLR-213: "derived from a map of each crossing to its declared system, which leaves out a crossing that declares none and one whose value is outside the closed pair" |
| "`stakeholder_findings(sn_needs, stks, exts)`" | S | a binding name: docstring prose outside the body |
| "returns `(failures, advisories)`" | F | stays: the form |
| "on the same two pipes." | B | E, LLR-216: "are failures, composed into the frame class so they fail wherever the frame check runs" |
| "`source_documents(sn_needs)`" | S | a binding name: docstring prose outside the body |
| "returns the sorted documents the needs' `source` cells name," | F | stays: the form |
| "and `need_source_findings(sn_needs, anchors)`" | S | a binding name: docstring prose outside the body |
| "returns gating failures," | B | E, LLR-217: "fails --strict naming the need and the entry" |
| "where `anchors` maps each of those documents to the set of anchors it exposes, or to None when it is not a file in the repository." | F | stays: the form |
| "Rows are the carrier's column-keyed dicts (the needs: `load_needs`' lower-case keys)," | F | stays: the form; the request's rows; the reader's name is S |
| "and no function writes to a row it is handed." | B | D7 proposed (docstring prose outside the body, pending the coordinator): purity, the kind the coordinator granted for slice 2's IF-199 ("The function is pure"); no consumer observes it and no test drives it; the placement's own no-write-back is LLR-213's ("Nothing is written back to a requirement cell") |
| "`mediation_findings(exts)`" | S | a binding name: docstring prose outside the body |
| "returns gating failures: an entity's `Mediates` naming an undeclared entity or the entity itself." | B | E, LLR-226: "fails, in the frame class, when it names an undeclared entity or the entity itself" |

#### IF-195 (call, CMP-006; LLR-249) in `project-trajectory/scripts/kitlib/authority.py`

Old body:

    the acceptance-authority vocabulary, by importer.
    `ACCEPTANCE_RUNGS` (off-spine registry stem -> rung) and
    `SPINE_ACCEPTANCE_RUNGS` (spine registry path stem -> rung) are the one pair
    of tables; `rung_for(registry)` maps a registry path, stem or bare name to
    its rung - the needs file, both of its tiers, to `DevStg-Needs` - or None
    when nothing maps it, which every caller reads as held.
    `dial_from_config(policy)` returns the `[authority]
    operator_accepts_through` rung of a parsed policy, `DevStg-Below` included,
    or the most-held rung for anything absent, wrong-typed or unrecognised,
    printing nothing; `dial_at(root, rev="HEAD")` returns that rung for `rev`'s
    tree, or the index's when `rev` is None, printing nothing, and the
    most-held rung when nothing is declared or git cannot answer.
    `holds_under(dial, rung)` is True when the dial holds the rung for an
    operator: never at `DevStg-Below`, always for an unrecognised dial or rung,
    otherwise when the rung sits at or below the dial on the ladder.

New form (the generated cell, joined): request: a registry's path, path stem or bare name; or a parsed policy; or a repository root with a revision, or none for the index; or a dial and a rung; answer: the registry's rung, or none when no map names it; the dial the policy declares, a rung or below the ladder, else the most-held rung; that dial for the revision's tree or the index, else the most-held rung; or whether the dial holds the rung for an operator; with the two rung maps, an off-spine registry's stem and a spine registry's path stem each to its rung

| Clause | Class | Disposition |
|---|---|---|
| "the acceptance-authority vocabulary, by importer." | C | leaves the body; what the seam is |
| "`ACCEPTANCE_RUNGS` (off-spine registry stem -> rung) and `SPINE_ACCEPTANCE_RUNGS` (spine registry path stem -> rung)" | F | stays: the form; the two maps' shape; the names are S |
| "are the one pair of tables;" | B | M, LLR-249: "The off-spine and spine rung maps live beside the comparison, and the shared coordinator library re-exports those same tables rather than keeping a copy" |
| "`rung_for(registry)`" | S | a binding name: docstring prose outside the body |
| "maps a registry path, stem or bare name to its rung" | F | stays: the form |
| "- the needs file, both of its tiers, to `DevStg-Needs` -" | B | E, LLR-246: "the needs file, needs and stakeholders alike, at DevStg-Needs" |
| "or None when nothing maps it," | F | stays: the form |
| "which every caller reads as held." | B | E, LLR-246: "an unmapped registry reads held" |
| "`dial_from_config(policy)`" | S | a binding name: docstring prose outside the body |
| "returns the `[authority] operator_accepts_through` rung of a parsed policy, `DevStg-Below` included, or the most-held rung for anything absent, wrong-typed or unrecognised, printing nothing;" | B | M, LLR-249: "The dial is read from a parsed policy's operator-acceptance setting in its authority table: a rung or DevStg-Below is taken as written, and an absent, wrong-typed, legacy or unrecognised value reads as the most-held rung, with no printed warning." |
| "`dial_at(root, rev="HEAD")`" | S | a binding name: docstring prose outside the body |
| "returns that rung for `rev`'s tree, or the index's when `rev` is None, printing nothing, and the most-held rung when nothing is declared or git cannot answer." | B | E, LLR-246: "which reads the dial committed in a named tree, or staged in the index, reading it as agent_common.acceptance_through does, an absent or unrecognised dial as the most-held rung, and printing nothing" |
| "`holds_under(dial, rung)`" | S | a binding name: docstring prose outside the body |
| "is True when the dial holds the rung for an operator: never at `DevStg-Below`, always for an unrecognised dial or rung, otherwise when the rung sits at or below the dial on the ladder." | B | M, LLR-249: "The comparison holds a rung for an operator when the rung sits at or below the dial on the ladder, never under DevStg-Below, and always when the dial or the rung is not one it recognises." |

#### IF-196 (call, CMP-006; LLR-249) in `project-trajectory/scripts/held_status.py`

Old body:

    the held status, read from a delta. `staged_status_moves(root,
    base, head, paths)` returns every change to a status cell of an off-spine
    registry in `HELD_STATUS_REGISTRIES` between two trees, or between `base`
    and the index when `head` is None - a changed cell, and a row added or
    removed with a status - as `{"registry", "id", "before", "after"}`,
    an absent side reading ""; `head` may be a tree, and `paths` narrows the
    registries to those among them. The needs file is read for its stakeholder
    tier alone (`STATUS_TABLES`). `merge_status_moves(root, parents)` is the
    index's moves against the first of `parents` that differ from EVERY one of
    them - a staged merge result's own - and `pending_status_moves(root)` the
    moves of the commit in progress, merge or not. `committed_status_moves(root,
    rev)` is the same as `staged_status_moves` for one commit against its first
    parent, or the empty tree for a root commit, across the spine registries
    too, the needs tier included, each row once. `held_status_lines(dial,
    moves)` returns one line naming the registry, the row and the rung of every
    move whose rung the dial holds, a registry the rung map does not name read
    as held; `held_status_refusal(dial, moves)` joins them into the refusal,
    or returns None. A delta git cannot read is `[]`; a registry
    side that does not parse is one move naming the registry.
    THE HELD-RUNG RULE. `HELD_TIERS` is every tier of the snapshotted
    registries and `registry_held(dial, registry)` the dial test, an unmapped
    registry held. `held_claims(after, before, held)` returns `{(row id,
    registry, id column): "a" | "b"}` for each acceptance claim one side makes
    against another, each side `{(registry, id column): (live rows, copy
    rows)}`: (a) a live move into acceptance, a row born accepted included; (b)
    a copy that claims acceptance and entered, or moved in an accepted cell or
    `Status`, or that retired a row it held accepted. `held_acceptance_lines(root,
    bases, head, dial)` returns one line per claim the tree `head` (None: the
    index) makes against EVERY tree of `bases` on a held rung, naming the tree,
    the row, its rung and the dial, except a (b) claim whose live row is
    unchanged, accepting on both sides and equal to its copy, ruled CLARITY by
    an accepted amendment verdict in the tree whose binding records the row's
    accepted-text digest (IF-287, IF-129); a carrier listed but unreadable or
    unparseable on the head side, a list git cannot produce and a search git
    cannot run are lines naming them, and a base side that fails counts every
    accepting row as a claim. `commit_held_acceptance_lines(root, rev)` is that
    rule for one commit against every parent of its commit object, under the
    dial committed at HEAD: the rider of the merge slot's lane-commit walk.
    `marked_refusal(root, base, head, dial, paths)` is the narrowed marker arm:
    the refusal for a held status move, off-spine or on the need, requirement,
    design and test tiers, or a held copy claim, with no exception, or None.
    `HELD_PATHS` are the carriers the rule reads, live and under the record.

New form (the generated cell, joined): request: a repository root with a base tree, a head tree or none for the index, and optionally the registry paths to read; or a root with a merge's parents; or a root alone; or a root with one commit; or a dial with status moves; or a dial with a registry; or two sides' live and copy rows by registry and id column, with which registries are held; or a root with base trees, a head tree or none for the index, and a dial; or a root with one commit, for its claims; or a root with a base, a head, a dial and the registry paths; answer: each status move as its registry, its row id and the values before and after, an absent side empty; the merge result's own moves; the moves of the commit in progress; one commit's moves against its first parent; one line per held move; the refusal joining them, or none; whether the dial holds the registry; each acceptance claim keyed by row, registry and id column, of kind a or b; one line per held claim; one line per held claim of that commit; or the marked arm's refusal, or none; with the held tiers and the carriers the rule reads, live and under the record

| Clause | Class | Disposition |
|---|---|---|
| "the held status, read from a delta." | C | leaves the body; what the seam is |
| "`staged_status_moves(root, base, head, paths)`" | S | a binding name: docstring prose outside the body |
| "returns every change to a status cell of an off-spine registry in `HELD_STATUS_REGISTRIES` between two trees, or between `base` and the index when `head` is None - a changed cell, and a row added or removed with a status -" | B | E, LLR-246: "staged_status_moves(root, base, head) reports every change to a status cell of an off-spine registry between two trees or between a base and the index, rows added or removed with a status included" |
| "as `{"registry", "id", "before", "after"}`, an absent side reading "";" | F | stays: the form |
| "`head` may be a tree, and `paths` narrows the registries to those among them." | F | stays: the form; the request's optional members and their meaning, stated in the form |
| "The needs file is read for its stakeholder tier alone (`STATUS_TABLES`)." | B | E, LLR-246: "the needs file is read for its stakeholder tier" |
| "`merge_status_moves(root, parents)`" | S | a binding name: docstring prose outside the body |
| "is the index's moves against the first of `parents` that differ from EVERY one of them - a staged merge result's own -" | B | E, LLR-246: "during a merge it judges the staged result against its first parent, less each status a merged side already carries" |
| "and `pending_status_moves(root)` the moves of the commit in progress, merge or not." | B | E, LLR-246: "judging the index against the dial committed at HEAD; during a merge it judges the staged result against its first parent" |
| "`committed_status_moves(root, rev)`" | S | a binding name: docstring prose outside the body |
| "is the same as `staged_status_moves` for one commit against its first parent, or the empty tree for a root commit," | B | M, LLR-249: "A commit's status moves are listed between it and its first parent" |
| "across the spine registries too, the needs tier included, each row once." | B | M, LLR-249: "across the spine and off-spine registries, the needs file's needs and stakeholders each once although both tiers are read from the one file" |
| "`held_status_lines(dial, moves)`" | S | a binding name: docstring prose outside the body |
| "returns one line naming the registry, the row and the rung of every move whose rung the dial holds," | B | E, LLR-246: "held_status_refusal(dial, moves) refuses each move whose registry rung the dial holds" |
| "a registry the rung map does not name read as held;" | B | E, LLR-246: "an unmapped registry reads held" |
| "`held_status_refusal(dial, moves)` joins them into the refusal," | B | E, LLR-246: "held_status_refusal(dial, moves) refuses each move whose registry rung the dial holds" |
| "or returns None." | F | stays: the form |
| "A delta git cannot read is `[]`;" | B | D7 proposed (docstring prose outside the body, pending the coordinator): brought back, kept as docstring prose pending the coordinator: no row states it; the held-status refusal's row, LLR-246 (SR-208), constrains no interface and lies outside slice 3, and stating it there means amending and scrubbing a 3,378-character row; it is the moves' answer when git cannot read the delta (the history check's committed moves too), a fail-open the coordinator may want stated or changed |
| "a registry side that does not parse is one move naming the registry." | B | E, LLR-246: "An unreadable or unparseable live registry or copy yields a refusal naming it." |
| "THE HELD-RUNG RULE. `HELD_TIERS` is every tier of the snapshotted registries" | B | E, LLR-246: "The held set is every tier of the snapshotted registries, with an unmapped registry held." |
| "and `registry_held(dial, registry)` the dial test, an unmapped registry held." | B | E, LLR-246: "The held set is every tier of the snapshotted registries, with an unmapped registry held." |
| "`held_claims(after, before, held)` returns `{(row id, registry, id column): "a" \| "b"}` for each acceptance claim one side makes against another, each side `{(registry, id column): (live rows, copy rows)}`:" | F | stays: the form; the request and answer shapes; the name is S |
| "(a) a live move into acceptance, a row born accepted included; (b) a copy that claims acceptance and entered, or moved in an accepted cell or `Status`, or that retired a row it held accepted." | B | E, LLR-246: "A held acceptance claim is a live status move into acceptance, a born-accepted row, an acceptance-cell or Status movement in its copy, or a copied accepted row's retirement" |
| "`held_acceptance_lines(root, bases, head, dial)`" | S | a binding name: docstring prose outside the body |
| "returns one line per claim the tree `head` (None: the index) makes against EVERY tree of `bases` on a held rung," | B | E, LLR-246: "it is a claim only when it is present against every parent" |
| "naming the tree, the row, its rung and the dial," | B | D7 proposed (docstring prose outside the body, pending the coordinator): a line's wording, the kind the coordinator granted for slice 2's IF-169 (a reason "naming the dial and the value it read"); the refusal it joins is LLR-246's |
| "except a (b) claim whose live row is unchanged, accepting on both sides and equal to its copy, ruled CLARITY by an accepted amendment verdict in the tree whose binding records the row's accepted-text digest (IF-287, IF-129);" | B | E, LLR-246: "A held claim is refused unless it is a copy claim whose live Status is unchanged and accepting on both sides, equals its copy at the commit, and has an accepted CLARITY amendment verdict binding its equal accepted-text digest." |
| "a carrier listed but unreadable or unparseable on the head side," | B | E, LLR-246: "An unreadable or unparseable live registry or copy yields a refusal naming it." |
| "a list git cannot produce and a search git cannot run are lines naming them," | B | D7 proposed (docstring prose outside the body, pending the coordinator): brought back, kept as docstring prose pending the coordinator: no row states it; the held-status refusal's row, LLR-246 (SR-208), constrains no interface and lies outside slice 3, and stating it there means amending and scrubbing a 3,378-character row; a refusal line for each git failure |
| "and a base side that fails counts every accepting row as a claim." | B | D7 proposed (docstring prose outside the body, pending the coordinator): brought back, kept as docstring prose pending the coordinator: no row states it; the held-status refusal's row, LLR-246 (SR-208), constrains no interface and lies outside slice 3, and stating it there means amending and scrubbing a 3,378-character row; the fail-safe reading of a base the rule cannot read |
| "`commit_held_acceptance_lines(root, rev)` is that rule for one commit against every parent of its commit object," | B | E, LLR-246: "A lane rider judges each lane commit after parent-first, and the merge slot and an admitted squash use that rider" |
| "under the dial committed at HEAD:" | B | E, LLR-246: "The dial is read at trunk HEAD for a landing" |
| "the rider of the merge slot's lane-commit walk." | C | leaves the body; who calls it |
| "`marked_refusal(root, base, head, dial, paths)` is the narrowed marker arm: the refusal for a held status move, off-spine or on the need, requirement, design and test tiers, or a held copy claim," | B | E, LLR-246: "Under the loop marker, a commit outside a claimed lane, other than a squash landing, is refused when it moves a held status or makes a held acceptance claim" |
| "with no exception," | B | D7 proposed (docstring prose outside the body, pending the coordinator): brought back, kept as docstring prose pending the coordinator: no row states it; the held-status refusal's row, LLR-246 (SR-208), constrains no interface and lies outside slice 3, and stating it there means amending and scrubbing a 3,378-character row; and LLR-246 reads otherwise: it grants the CLARITY exception to every held claim ("A held claim is refused unless it is a copy claim ..."), while the marked arm grants none (found, not fixed) |
| "or None." | F | stays: the form |
| "`HELD_PATHS` are the carriers the rule reads, live and under the record." | F | stays: the form; stated in the form's answer; the name is S |

#### IF-314 (call, CMP-006; LLR-205) in `project-trajectory/scripts/kitlib/secret_classes.py`

Old body:

    the credential class table, as data its two readers derive
    their patterns from. `SECRET_CLASSES` is a tuple of `SecretClass` entries,
    each a `name`, a `scan_pattern` the commit floor matches and a
    `redact_pattern` the transcript redactor matches, either a compiled pattern
    or None for a class that side deliberately leaves alone. The redact pattern
    may be looser than the scan pattern, never tighter.
    `SECRET_CLASSES_BY_NAME` is a read-only mapping from each name to its
    entry. `check_privacy` builds `KEY_RE` and `TOKEN_RES` from the scan side
    and `agent_common` builds `_SECRET_RES` from the redact side, so a class
    added or dropped here reaches both. Importing the module reads no file and
    imports no sibling.

New form (the generated cell, joined): request: none, the table is read as data; answer: one entry per credential class, each its name, the pattern the commit floor scans for and the pattern the transcript redactor removes, either absent where that side leaves the class alone, and a lookup from each name to its entry

| Clause | Class | Disposition |
|---|---|---|
| "the credential class table," | F | stays: the form |
| "as data its two readers derive their patterns from." | B | M, LLR-205: "The privacy scan's patterns and the redactor's are derived from this table" |
| "`SECRET_CLASSES` is a tuple of `SecretClass` entries, each a `name`, a `scan_pattern` the commit floor matches and a `redact_pattern` the transcript redactor matches," | B | M, LLR-205: "each a name, the pattern the commit floor scans for and the pattern the transcript redactor removes" |
| "either a compiled pattern or None for a class that side deliberately leaves alone." | B | M, LLR-205: "either pattern may be absent, a stated per-class decision rather than an omission" |
| "The redact pattern may be looser than the scan pattern, never tighter." | B | A-N, LLR-205 gains "Where a class declares both patterns, the redactor's matches whatever the floor's does: it may be looser, never tighter."; driven by `tests/test_kitlib_secret_classes.py::test_where_both_sides_declare_a_class_the_redactor_matches_whatever_the_floor_does`; new; red first against a redact pattern made tighter than its class's scan pattern |
| "`SECRET_CLASSES_BY_NAME` is a" | S | a binding name: docstring prose outside the body |
| "read-only" | B | D7 proposed (docstring prose outside the body, pending the coordinator): a design note no consumer observes (the lookup's immutability; no consumer writes to it) and no test drives |
| "mapping from each name to its entry." | F | stays: the form |
| "`check_privacy` builds `KEY_RE` and `TOKEN_RES` from the scan side and `agent_common` builds `_SECRET_RES` from the redact side," | B | M, LLR-205: "each taking its own side's pattern from every class that declares one" |
| "so a class added or dropped here reaches both." | C | leaves the body; rationale |
| "Importing the module reads no file" | B | D7 proposed (docstring prose outside the body, pending the coordinator): purity, the kind the coordinator granted for slice 2's IF-199 ("The function is pure"); no consumer observes it and no test drives it |
| "and imports no sibling." | B | E, LLR-181: "and the package imports no sibling at all" |

#### IF-252 (call, CMP-006; LLR-274) in `project-trajectory/scripts/absolute_terms.py`

Old body:

    the absolute-term rule surface `trace.py` imports. Rows in,
    advisories out, and nothing else: no I/O, no git, no filesystem, no argv.
    `absolute_advisories(needs, srs, llrs)` returns warn-only advisory strings,
    one per row and scanned cell, each opening `<tier> <id> <cell> ` and naming
    every unsuppressed absolute with the words that follow it; they never join a
    failure set. `absolute_summary(advisories)` returns zero lines or one: the
    console's count per tier, the list itself being the report's, whose section
    `absolute_report_lines(advisories)` returns as lines. `absolutes(cell)`
    returns one cell's unsuppressed `(term, context)` pairs, the tokenization and
    predicate above. Needs are `spine_carrier.load_needs`' lower-case dicts keyed
    `id`; requirement and design rows are the carrier's column-keyed dicts.
    `ABSOLUTE_CELLS` is the tier matrix, and it has no test-case entry.

New form (the generated cell, joined): request: the need, requirement and design rows; or the advisories; or one cell's text; answer: one warn-only advisory per row and scanned cell, each opening with the tier, the id and the cell and naming each absolute over no closed domain with the words after it; the console's one line counting them per tier, or none; the report's section listing them, or a line saying there are none; or the cell's absolutes over no closed domain, each a term with its context; with the scanned-cell matrix per tier, which has no test-case tier

| Clause | Class | Disposition |
|---|---|---|
| "the absolute-term rule surface `trace.py` imports." | C | leaves the body; what the seam is; who calls it |
| "Rows in, advisories out," | F | stays: the form |
| "and nothing else: no I/O, no git, no filesystem, no argv." | B | D7 proposed (docstring prose outside the body, pending the coordinator): purity, the kind the coordinator granted for slice 2's IF-199 ("The function is pure"); no consumer observes it and no test drives it |
| "`absolute_advisories(needs, srs, llrs)`" | S | a binding name: docstring prose outside the body |
| "returns warn-only advisory strings," | B | M, LLR-274: "neither joins a failure set" |
| "one per row and scanned cell," | B | M, LLR-274: "The advisories come one per row and scanned cell" |
| "each opening `<tier> <id> <cell> `" | F | stays: the form; the line grammar |
| "and naming every unsuppressed absolute with the words that follow it;" | B | M, LLR-274: "the rest are reported with the words that follow them" |
| "they never join a failure set." | B | M, LLR-274: "neither joins a failure set" |
| "`absolute_summary(advisories)`" | S | a binding name: docstring prose outside the body |
| "returns zero lines or one: the console's count per tier," | B | M, LLR-274: "the console gets one line counting them per tier, or none when there are none" |
| "the list itself being the report's, whose section `absolute_report_lines(advisories)` returns as lines." | B | M, LLR-274: "the report gets its own section listing them, or a line saying there are none" |
| "`absolutes(cell)`" | S | a binding name: docstring prose outside the body |
| "returns one cell's unsuppressed `(term, context)` pairs," | F | stays: the form |
| "the tokenization and predicate above." | C | leaves the body; a pointer to the module's prose; the rule is LLR-274's |
| "Needs are `spine_carrier.load_needs`' lower-case dicts keyed `id`; requirement and design rows are the carrier's column-keyed dicts." | F | stays: the form; the request's rows; the reader's name is S |
| "`ABSOLUTE_CELLS` is the tier matrix," | S | a binding name: docstring prose outside the body; the name; the matrix is in the form |
| "and it has no test-case entry." | B | M, LLR-274: "The table carries no test-case tier" |

### 8.2 Group 7's rows and cases

Eight accepted design rows are amended, text only, each drifting and owed to
a sitting: six constraining rows (LLR-205, LLR-219, LLR-233, LLR-238, LLR-250,
LLR-252); LLR-239, which constrains group 8's IF-217 and which this group carries
because IF-216's body reaches it and group 7 commits before group 8, which
amends no LLR-239 text (section 8.4, item 1); and one E row, LLR-236, which IF-216's record
clause reaches (flagged in section 8.4). Seven constraining rows are not amended:
every clause of their bodies is M, E, F, S, C or D7 (LLR-213, LLR-223,
LLR-240, LLR-243, LLR-244, LLR-249, LLR-274).

**LLR-219** (CLARITY; detail 1,058 to 1,122 characters). Gains the reach check
among the rules silent with no crossing declared, and "A template example row,
its id ending -000, is never judged by the tier's rules." Two passages are cut
as CLARITY: "which reaches only DevStg-Impl" (a fact about another check) and
"the live watermark and" (a fact about this repository; the template's line
stays and is driven). Clause to test (TC-217; `tests/test_assumptions_registry.py`
module-tagged, and the nodes it names or now tags):

| Clause | Test |
|---|---|
| fails, in the frame class, an assumption missing any required cell | `tests/test_assumptions_registry.py::test_each_defect_fails_the_strict_run_naming_the_row_and_the_cell` (`FINDING (frame)`, exit 1, one defect per required cell) |
| a status outside the closed vocabulary; a standing other than active or falsified | same test (the status and standing value defects) |
| landing on a crossing the frame does not declare | same test (the landing defect) |
| each failure naming the row and the cell | same test |
| it runs outside the strict schema check, so the rows fail wherever the frame check runs | same test (the plain strict run, no schema mode) |
| the assumption and surrogate id spaces join the watermark's declared spaces and the off-spine ids it gathers | `tests/test_assumptions_registry.py::test_an_id_above_its_watermark_mark_is_refused` (the DA and SUR marks written, DA-005 and SUR-005 refused) |
| with a line each in the watermark's template | `tests/test_assumptions_registry.py::test_a_fresh_scaffold_receives_the_blank_form_and_passes_strict` (`DA = 0`, `SUR = 0` in the scaffold's marks) |
| so a spent id is never issued again | `tests/test_assumptions_registry.py::test_an_id_above_its_watermark_mark_is_refused` |
| vacuous when the frame declares no crossing, as when no frame is declared | `tests/test_assumptions_registry.py::test_a_project_with_no_frame_file_hears_nothing_from_the_registry`; `tests/test_assumption_rules.py::test_with_no_crossing_declared_the_whole_tier_is_vacuous` |
| or when the registry holds only example rows | `tests/test_assumptions_registry.py::test_the_example_rows_are_inert_beside_a_declared_frame` |
| with no crossing declared the surrogate, classification, form and uncited-assumption rules report nothing | `tests/test_assumption_rules.py::test_with_no_crossing_declared_the_whole_tier_is_vacuous` |
| ... and the falsifier rule | `tests/test_assumption_rules.py::test_with_no_crossing_declared_an_assumption_with_no_falsifier_reports_nothing` (new: the existing vacuity test's assumption carries a falsifier, so it never drove this rule) |
| ... and the reach check (new) | `tests/test_assumption_rules.py::test_the_reach_check_is_silent_with_no_crossing_declared` (gains TC-217's tag) |
| a template example row is never judged by the tier's rules (new) | `tests/test_assumption_rules.py::test_no_rule_of_the_tier_judges_a_template_example_row` (new) |

**LLR-233** (CLARITY; 1,743 to 1,744). Gains "The declaration rule applies
whether or not a frame is declared, and never judges a template example case,
its id ending -000." Cut as CLARITY: "the one marker covering every judgment
the harness cannot rerun, since the Level and Verification cells disagree
across rows" (a rationale); "that cell alone is read" stays and is now driven.
Clause to test (TC-228 module-tags `tests/test_assumption_rules.py`; TC-276
names `tests/test_registry_id_inputs.py` and one node):

| Clause | Test |
|---|---|
| an observation case when its Automated cell reads No | `test_the_one_marker_is_the_automated_cell` |
| that cell alone is read | `test_only_the_automated_cell_marks_an_observation_case` (new) |
| a declared input is a repository path or a registry row id | `test_a_registry_row_id_is_a_legal_declared_input` |
| the id standing for the row's cells as the writer's digest reads them | `tests/test_registry_id_inputs.py::test_changing_only_the_named_row_changes_its_digest` |
| an id is inside the repository and never judged as an escaping path | `test_a_registry_row_id_is_a_legal_declared_input` |
| an observation case with no inputs, no lifetime, or (citing assumptions) no sampling policy is an advisory naming the row | `test_each_omission_is_one_advisory_naming_the_row`; `test_a_case_citing_no_assumption_is_not_asked_for_a_sampling_policy` |
| a lifetime below the seven-day floor or not whole fails | `test_the_lifetime_is_a_whole_number_of_days_at_least_seven` |
| an input outside the repository fails (absolute, drive-qualified, climbing out, either separator), a climb ending inside staying inside | `test_an_input_outside_the_repository_fails_naming_the_row_and_input`; `test_an_input_inside_the_repository_passes` |
| a sampling policy outside the pair fails | `test_a_policy_outside_the_pair_fails_naming_the_row` |
| a sample size not a whole number of at least one fails | `test_a_sample_size_that_is_not_a_whole_number_of_at_least_one_fails` |
| an empty or whitespace acceptance rule fails | `test_a_whitespace_only_rule_fails_as_empty_with_or_without_a_size`; `test_an_empty_rule_beside_a_size_is_a_size_without_a_rule` |
| one model cell without the other fails | `test_a_size_without_a_rule_and_a_rule_without_a_size_fail` |
| the failures composed into the always-on integrity class naming the row | `test_a_malformed_observation_declaration_joins_the_integrity_floor` |
| an automated case carrying any of these cells is an advisory | `test_an_automated_case_carrying_a_declaration_cell_is_an_advisory` |
| an inside input read as its repository-relative path; an escaping one names no path | `test_an_inside_input_is_read_as_the_repository_relative_path_it_names` |
| a sampling model declared only when sampled with both cells valid | `test_a_sampled_case_with_no_model_is_valid_but_not_model_declared`; `test_a_sampled_case_with_a_size_and_a_rule_is_model_declared` |
| whether the rule justifies the claim is judged at acceptance (the check judges any non-empty rule valid) | `test_a_sampled_case_with_a_size_and_a_rule_is_model_declared` |
| applies whether or not a frame is declared (new) | `test_declaration_bridging_and_obstacle_rules_run_with_or_without_a_crossing` (new: both sides); `test_a_malformed_observation_declaration_joins_the_integrity_floor` (no frame) |
| never judges a template example case (new) | `test_the_example_case_is_never_judged` |

All nodes but the TC-276 one are in `tests/test_assumption_rules.py`.

**LLR-238** (CLARITY; 618 to 723). Gains "The worklist is reported only where
the frame declares a crossing; with none declared nothing is listed." Clause to
test (TC-233 module-tags `tests/test_assumption_rules.py`):

| Clause | Test |
|---|---|
| takes each assumption whose standing reads falsified | `test_a_falsified_assumption_lists_each_relying_row_exactly_once` |
| or whose latest record for a case that can falsify it failed | `test_a_failing_latest_record_is_falsification_evidence_and_leaves_the_standing`; `test_an_active_assumption_with_no_failing_record_produces_nothing` (a failing record followed by a passing one is not listed) |
| lists the citing requirements, their needs and the citing cases, each row once | `test_a_falsified_assumption_lists_each_relying_row_exactly_once` |
| a failing record is reported as falsification evidence and never writes the standing | `test_a_failing_latest_record_is_falsification_evidence_and_leaves_the_standing` |
| the list is advisory | `test_a_failing_record_is_the_one_signal_reported` (the composer's advisories) |
| with the gate enabled a falsified assumption is not listed (it fails at the boundary gate instead, LLR-242's) | `test_with_the_gate_on_a_falsified_assumption_is_not_listed_twice` |
| reported only where the frame declares a crossing (new) | `test_worklist_and_unproven_risk_report_only_where_a_crossing_is_declared` (new) |

**LLR-239** (CLARITY; 2,081 to 2,119: over 2,000). Carried by group 7 (section 8.4,
item 1). Gains "An unproven accepted risk is reported only where the frame
declares a crossing; with none declared it is not reported." Cut as CLARITY:
"because the comparison is with the acceptance act, not the latest recorded
copy" (a rationale; the comparison with the act is the row's earlier clause,
and the obligation, that a later re-acceptance of a changed need does not
clear the reading, stays). Two existing clauses had no driving test and now
have one each (new): the cells the act does not bind (the status and the
accepted risk), and the needs bound being those served at the act, read
through that commit's requirements, with their need cell as well as their
acceptance cell. No clause is false of the code; SR-202 is not contradicted
(its reading is unchanged; the report's frame condition is SR-191's
applies-when, as for LLR-238). Clause to test (TC-234 module-tags
`tests/test_accepted_risk.py`; TC-500 names three of its nodes):

| Clause | Test |
|---|---|
| the anchor is the latest commit whose act record names the assumption, accepted or re-accepted | `test_the_act_that_accepted_it_is_the_anchor`; `test_two_identical_re_acceptances_on_one_day_are_two_acts` |
| while its accepted-risk cell is non-empty | `test_the_advisory_says_a_risk_no_act_accepted_was_never_accepted` (an act accepting the row with no risk recorded is no anchor) |
| re-accepting a risk moves the anchor even when no byte of the row changes | `test_a_need_amended_then_re_accepted_on_its_own_still_reads_unproven` (its restorations: the unchanged row re-accepted reads covered) |
| where no act names the row there is no anchor | `test_a_risk_no_act_names_is_unanchored_and_no_history_is_walked` |
| the reader walks no history of the live registry for a stand-in commit | same test (the git calls spied) |
| it reports the risk unanchored, naming the assumption and the act owed | same test |
| and the risk reads unproven with that reason | same test |
| the reading compares the assumption's cells at the act and now | `test_amending_the_assumptions_own_text_reads_unproven` |
| other than its status and accepted-risk cells | `test_the_status_and_accepted_risk_cells_bind_nothing` (new) |
| and the need and acceptance cells of each need it served then, derived through that commit's requirements | `test_a_need_amended_then_re_accepted_on_its_own_still_reads_unproven` (acceptance); `test_an_unrelated_needs_amendment_does_not_reopen_it` (only served needs); `test_a_need_served_at_the_act_stays_bound_by_its_need_and_acceptance_cells` (new: the need cell, and the act's requirements) |
| any difference reads it unproven and is an advisory naming the trigger | `test_the_checker_reports_a_reopened_risk_naming_its_trigger`; `test_amending_the_assumptions_own_text_reads_unproven` |
| a later re-acceptance of a changed need does not clear it | `test_a_need_amended_then_re_accepted_on_its_own_still_reads_unproven` |
| a failing record added in a commit that is not an ancestor of the act reads it unproven, by ancestry not clock | `test_a_failing_record_added_after_the_act_reads_unproven_whatever_its_timestamp`; `test_a_failing_record_the_act_already_held_does_not_reopen_it` |
| time is never read | `test_advancing_the_clock_by_a_year_changes_nothing` |
| history too shallow, or no git at all, reads unproven with the reason | `test_a_shallow_clone_missing_the_act_reads_unproven_with_the_reason`; `test_with_no_git_to_read_there_is_no_anchor_and_the_reason_says_so` |
| the advisory says reopened for a risk an act accepted and a change undid | `test_the_advisory_says_a_risk_an_act_accepted_has_reopened` |
| never accepted where the record read whole holds no act accepting it (no act names the row, or none recorded a risk) | `test_the_advisory_says_a_risk_no_act_accepted_was_never_accepted` (both histories) |
| neither, with the reason, where the record could not be read whole (a shallow clone, a malformed act record, no git) | `test_the_advisory_claims_neither_where_the_record_cannot_be_read_whole` (shallow, malformed); `test_with_no_git_to_read_there_is_no_anchor_and_the_reason_says_so` (no git: the unread lead, which the advisory words as neither) |
| an unproven risk reported only where the frame declares a crossing (new) | `tests/test_assumption_rules.py::test_worklist_and_unproven_risk_report_only_where_a_crossing_is_declared` (new, tagged TC-234) |

All nodes but the last are in `tests/test_accepted_risk.py`.

**LLR-236** (CLARITY, an E row; 506 to 615). IF-216's body says a record file
that is not a whole record, or whose case does not allow it, joins the
always-on integrity class, with or without a frame. LLR-236 owned the record
check but said only "fails --strict", and it listed neither a misnamed record
nor a case declaring no usable lifetime, which the checker also fails. It is
rewritten whole, its code names scrubbed (the checker's entry point, its pure
judging pass, the check's function and arguments, the record parser, three
record keys and the strict flag): "trace.main reads the records once after
analyze, which stays free of file reads" is cut as CLARITY (how and when the
check reads them). Clause to test (TC-231; `tests/test_observation_writer.py`):

| Clause | Test |
|---|---|
| fails each record file that does not parse as a record: unparseable, a non-canonical instant, an expiry before the observation, an empty provenance | `test_each_malformed_or_out_of_policy_record_fails_strict_naming_the_file` (exit 1, a `FINDING` line naming the file) |
| or a name other than its case's and instant's (new) | same test (its misnamed defect) |
| each record naming an undeclared or automated case | same test |
| or a case declaring no usable lifetime (new) | `test_no_lifetime_record_fails_the_integrity_floor_with_or_without_a_frame` (new) |
| each record expiring later than its observation plus the lifetime | `test_each_malformed_or_out_of_policy_record_fails_strict_naming_the_file` (too-long) |
| naming the file | both tests |
| in the always-on integrity class (new) | `test_no_lifetime_record_fails_the_integrity_floor_with_or_without_a_frame` (the integrity-only run, a `FINDING (integrity)` line) |
| whether or not the frame declares a crossing (new) | same test (no crossing, then one) |
| a file with a leading-dot name is never read | `test_a_leading_dot_file_is_ignored` |

SR-199's acceptance ("fails the check when found") holds the integrity class
and the no-lifetime case; no SR change.

**LLR-250** (CLARITY; 782 to 851). Gains "The bridging rule runs whether or not
the frame declares a crossing." Its first sentence, the bridging and coincident
cells and the template's example row, had no test its case names; a new one
drives it. Clause to test (TC-244 module-tags `tests/test_trace_interfaces.py`):

| Clause | Test |
|---|---|
| a bridging cell, a list of assumption ids under the column BridgedBy, among the carrier converter's reference columns; the coincident cell shared with the requirement tier; the template's example interface row ships both | `test_the_interface_tier_ships_its_bridging_and_coincident_cells` (new) |
| the rule reads only boundary interfaces | `test_an_internal_interface_is_not_judged` |
| an entry naming an undeclared assumption fails in the interface class | `test_an_undeclared_bridging_assumption_fails_the_strict_run_naming_the_interface` |
| one with neither cell is an advisory naming it | `test_a_boundary_interface_with_neither_is_one_advisory_naming_it`; `test_a_bridged_and_a_coincident_boundary_interface_pass_silently` |
| vacuous until a real assumption row, the requirement side's adoption predicate | `test_no_boundary_interface_is_judged_until_the_tier_is_adopted` (blank form and no registry) |
| no requirement reference on the interface | `test_a_requirement_reference_on_an_interface_is_still_refused` |
| runs whether or not the frame declares a crossing (new) | `tests/test_assumption_rules.py::test_declaration_bridging_and_obstacle_rules_run_with_or_without_a_crossing` (new, tagged TC-244) |

**LLR-252** (CLARITY; 526 to 492). Gains "The rule runs whether or not the frame
declares a crossing." Cut as CLARITY: "because Hat-Refs records attribution
while this records which perspective raised the obstacle" (a rationale); "a list
kept distinct from its Hat-Refs" stays and is now driven. Clause to test
(TC-246 module-tags `tests/test_assumption_rules.py`, names two nodes):

| Clause | Test |
|---|---|
| reads each assumption's ObstacleHats, kept distinct from its Hat-Refs | `test_the_obstacle_rule_reads_its_own_cell_and_never_the_attribution_cell` (new) |
| the check passes it the roster's names as it read them | `tests/test_trace_hats.py::test_the_checker_passes_an_obstacle_perspective_the_roster_declares` |
| or no name when there is no roster | `tests/test_trace_interfaces.py::test_an_obstacle_perspective_with_no_roster_fails_and_is_counted` |
| a name absent from the roster, every name with none, fails in the dangling-hat class naming the assumption and the name | `test_an_undeclared_perspective_fails_naming_the_assumption_and_the_name`; `test_with_no_roster_every_named_perspective_is_undeclared`; the no-roster node above (counted as a hat finding) |
| an empty cell is valid and produces nothing | `test_an_empty_cell_reads_as_not_recorded_and_produces_nothing`; `test_with_no_roster_an_empty_cell_still_produces_nothing` |
| runs whether or not the frame declares a crossing (new) | `test_declaration_bridging_and_obstacle_rules_run_with_or_without_a_crossing` (new) |

**LLR-205** (MEANING; 1,177 to 1,120). Gains "Where a class declares both
patterns, the redactor's matches whatever the floor's does: it may be looser,
never tighter." One clause is corrected to the code: "its threshold is
deliberately looser than the floor's on three classes" becomes "on four classes,
the github token, the github fine-grained token, the aws access key id and the
api secret key, matching the floor's on the other classes both sides declare":
the table makes the redactor looser on those four and redact-only on the bearer
token; "three" counted the decision table's three asymmetries, one of which is
the redact-only class. Cut as CLARITY: "so the rows stating the floor (LLR-017)
and the redactor (LLR-177) read unchanged" (a statement about other rows), "as
its own contract says" (a pointer), and "the table recording beside each class
which side leaves it alone or matches it more loosely, and why, because a
false-positive redaction costs a reader nothing while a false-positive commit
refusal costs a contributor a lot" (a convention of the table's source and a
rationale). Its parents SR-017 and SR-176 state no count; no SR change. Clause
to test (TC-201 module-tags `tests/test_kitlib_secret_classes.py`):

| Clause | Test |
|---|---|
| one entry per credential class, the seven named | `test_every_class_has_a_driven_sample` |
| each a name, the floor's pattern and the redactor's | `test_each_side_catches_the_class_it_claims` |
| either pattern may be absent, a per-class decision | `test_pre_wi520_redact_behavior_is_preserved_or_is_the_declared_addition`; `test_wi508_driven_table_matches_the_recorded_decision` (the bearer token unscanned) |
| both sides derive their patterns from the table, each side's from every class declaring one, no literal of their own, each list a view built from it | `test_each_side_catches_the_class_it_claims` |
| no exhaustiveness claim: an unknown shape passes through | `test_a_token_of_an_unknown_shape_passes_both_sides` |
| looser on four classes, the floor's match on the others both declare (corrected) | `test_the_redactor_is_looser_on_four_classes_and_equal_on_the_rest` (new); `test_wi508_driven_table_matches_the_recorded_decision` |
| never tighter where a class declares both (new) | `test_where_both_sides_declare_a_class_the_redactor_matches_whatever_the_floor_does` (new) |

**Cases amended** (text only): TC-217's method and expected state the reach
check and the falsifier rule silent with no crossing and the example rows never
judged; TC-228's, which named three functions, a record key, a path and the
parent-directory token, are scrubbed and state the automated cell read alone,
the frame-independence and the example case; TC-233's (a function name
scrubbed) state the worklist silent with no crossing; TC-231's (a record key
scrubbed) state the misnamed record, the no-lifetime record, the integrity
class and the frame-independence; TC-244's (a function name scrubbed) state the
two cells shipped and the frame-independence; TC-246's (a function name
scrubbed) state the attribution cell unread and the frame-independence; TC-201's
method, which named two scripts, a class, a function, the table and four
pattern lists, is rewritten in contract words and gains its fourth way (never
tighter, looser on exactly four); TC-234's state the unbound status and
accepted risk, the needs served at the act staying bound (their need cell
included), and the report only beside a declared crossing (TC-234 named no
code). TC-500 is unchanged: its three nodes drive no new clause. No case states a clause another row owns.
Sizes (method and expected): TC-217 599 to 1,046 and 181 to 292; TC-228 1,097
to 1,321 and 282 to 380; TC-233 503 to 639 and 181 to 234; TC-231 473 to 684
and 108 to 187; TC-244 642 to 1,022 and 278 to 358; TC-246 297 to 583 and 154
to 248; TC-201 1,083 to 1,346 and 226 to 331; TC-234 800 to 1,178 and 255 to 420.

**Tags.** One existing test gains a case's tag:
`tests/test_assumption_rules.py::test_the_reach_check_is_silent_with_no_crossing_declared`
(TC-217). Twelve new tests (one parametrized over the six classes both sides
declare), in five modules; the worklist test carries TC-234's function tag
beside its module's TC-233.

### 8.3 Group 7's new tests, red first

Each new test passed against the tree, then failed against a one-line breakage of the code it
drives (one byte-exact replace, the module's bytecode cleared, one test by node id, the source
restored in the same process):

| Breakage | Test | Failing assertion | Result |
|---|---|---|---|
| the tier answers the falsifier advisories with no crossing declared | `test_with_no_crossing_declared_an_assumption_with_no_falsifier_reports_nothing` | `AssertionError: assert ([], [], ['as...t be tested']) == ([], [], [])` | 1 failed in 0.34s |
| the row reader keeps the template's example rows | `test_no_rule_of_the_tier_judges_a_template_example_row` | `AssertionError: ["assumption DA-000 Status='Bananas' is outside the spine's closed vocabulary (Accepted / Drafted / Founded)", 'assump...interface', "` | 1 failed in 0.33s |
| the level marks an inspection case as an observation | `test_only_the_automated_cell_marks_an_observation_case` | `AssertionError: assert not True` | 1 failed in 0.33s |
| the obstacle rule reads the attribution cell too | `test_the_obstacle_rule_reads_its_own_cell_and_never_the_attribution_cell` | `AssertionError: assert ['assumption ...ter declares'] == []` | 1 failed in 0.33s |
| the checker composes the declaration rule only beside a crossing | `test_declaration_bridging_and_obstacle_rules_run_with_or_without_a_crossing` | `AssertionError: ([], [])` | 1 failed in 0.40s |
| the checker composes the bridging rule only beside a crossing | `test_declaration_bridging_and_obstacle_rules_run_with_or_without_a_crossing` | `AssertionError: ([], ['interface coverage: IF-001 reaches no test case through a row constraining it or a case naming it', 'interface coverage: IF-002` | 1 failed in 0.41s |
| the checker composes the obstacle rule only beside a crossing | `test_declaration_bridging_and_obstacle_rules_run_with_or_without_a_crossing` | `AssertionError: ([], [])` | 1 failed in 0.42s |
| the composer returns the worklist with no crossing declared | `test_worklist_and_unproven_risk_report_only_where_a_crossing_is_declared` | `AssertionError: assert ([], ['assump...o test case']) == ([], [])` | 1 failed in 0.35s |
| the composer returns the risk advisories with no crossing declared | `test_worklist_and_unproven_risk_report_only_where_a_crossing_is_declared` | `assert ([], ['assump...ce was read']) == ([], [])` | 1 failed in 0.34s |
| the bridging cell is dropped from the converter's reference columns | `test_the_interface_tier_ships_its_bridging_and_coincident_cells` | `AssertionError: assert 'BridgedBy' in {'Assumption-Refs', 'Boundary-Refs', 'Constrains', 'Consumers', 'DA-Refs', 'Delivered-With', ...}` | 1 failed in 0.29s |
| the github token's redact pattern made tighter than its scan pattern | `test_where_both_sides_declare_a_class_the_redactor_matches_whatever_the_floor_does` | `AssertionError: ('github token', <the sample token>)` | 1 failed, 5 passed in 0.30s |
| the aws redact pattern bounded as the floor's is | `test_the_redactor_is_looser_on_four_classes_and_equal_on_the_rest` | `AssertionError: ['api secret key', 'github fine-grained token', 'github token']` | 1 failed in 0.31s |
| the record failures join the warn pipe instead of the integrity class | `test_no_lifetime_record_fails_the_integrity_floor_with_or_without_a_frame` | `AssertionError: (False, 'WARNING (advisory): TC TC-003 is an observation test case declaring no Inputs (the inputs its judgment reads)...nized=1 verif` | 1 failed in 9.41s |
| a case declaring no lifetime allows any expiry | `test_no_lifetime_record_fails_the_integrity_floor_with_or_without_a_frame` | `AssertionError: (False, 'WARNING (advisory): TC TC-003 is an observation test case declaring no Inputs (the inputs its judgment reads)...nized=1 verif` | 1 failed in 9.14s |
| the record check runs only with no crossing declared | `test_no_lifetime_record_fails_the_integrity_floor_with_or_without_a_frame` | `AssertionError: (True, 'WARNING (advisory): SR->boundary coverage: 1 of 1 requirement(s) name no crossing in Boundary-Refs (SN-037; th...nized=1 verif` | 1 failed in 10.46s |
| the accepted risk is bound to every cell of the assumption | `test_the_status_and_accepted_risk_cells_bind_nothing` | `AssertionError: assert ('unproven', ...ng its risk']) == ('covered', [])` | 1 failed in 3.04s |
| a served need's need cell is not bound | `test_a_need_served_at_the_act_stays_bound_by_its_need_and_acceptance_cells` | `AssertionError: assert 'covered' == 'unproven'` | 1 failed in 3.77s |
| the served needs are read through today's requirements, not the act's | `test_a_need_served_at_the_act_stays_bound_by_its_need_and_acceptance_cells` | `AssertionError: assert 'covered' == 'unproven'` | 1 failed in 3.76s |
<!-- fig: cmd="brk.py (a scratch runner outside the repository): one byte-exact replace per row, one pytest node, restore" rev="the worktree ahead of the group 7 commit" -->

### 8.4 Group 7's items for the coordinator

1. **Cross-group: group 7 carries LLR-239.** LLR-239 constrains IF-217, group 8's body,
   but IF-216's body reaches it (an unproven accepted risk is reported only
   where the frame declares a crossing). Group 7 commits before group 8, and group 8 amends no
   LLR-239 text, so this group amends it whole (above), with TC-234, and
   settles its clause-to-test table: two new tests, one CLARITY cut, nothing
   brought back. Group 8's quotes from LLR-239 are read against the amended text.
2. **An E row touched: LLR-236** (above), rewritten whole and scrubbed. It
   constrains no interface; it is the only row that states the record check.
3. **D7 proposals** (kept as docstring prose, "pending the coordinator's
   ruling"):
   - purity, the kind granted for slice 2's IF-199: IF-190 "no I/O, no git, no
     filesystem, no argv"; IF-200 "with no I/O"; IF-201 "Pure"; IF-216 "with no
     I/O, no git" (its "no clock" is E, LLR-239: "Time is never read."); IF-226
     "reads no file"; IF-231 "with no I/O"; IF-180 "no I/O, no git, no
     filesystem, no argv" and "no function writes to a row it is handed" (the
     placement's no-write-back is LLR-213's); IF-252 "no I/O, no git, no
     filesystem, no argv"; IF-314 "Importing the module reads no file";
   - IF-216 "(the writer's refusal and the checker's finding, one statement)":
     a design note (one function shared); each side's conditions are LLR-235's
     and LLR-236's;
   - IF-231 "A `-000` row is never judged": the gate's one caller, its step,
     hands the rules the checker's working sets, which already leave every
     example row out, so no consumer relies on the rules' own skip and no test
     drives it (stating it would touch LLR-243 and LLR-244, and the boundary
     half is LLR-242's);
   - IF-314 "read-only" (the lookup's immutability, which no consumer writes to
     and no test drives);
   - IF-196 "naming the tree, the row, its rung and the dial": a line's wording,
     the kind granted for slice 2's IF-169.
4. **Brought back** (kept as docstring prose pending the ruling; no row states
   them): four IF-196 clauses of the held-status refusal (SR-208). Their row,
   LLR-246, constrains no interface (WI-1024's population left IF-196 to
   LLR-249, the history check's row, though TC-241, LLR-246's case, verifies
   IF-196), lies outside slice 3 and is a 3,378-character row full of code
   names: "A delta git cannot read is `[]`" (a fail-open the coordinator may
   want stated or changed; the history check's committed moves read it too);
   "a list git cannot produce and a search git cannot run are lines naming
   them"; "a base side that fails counts every accepting row as a claim"; and
   the marked arm's refusal "with no exception". Proposed: give IF-196 to
   LLR-246 as a constraining link and state the four there in its own slice
   (slice 4, beside CMP-008's held-status readers), or grant them as D7.
5. **Found, not fixed.** LLR-246 grants the CLARITY exception to every held
   claim ("A held claim is refused unless it is a copy claim ... binding its
   equal accepted-text digest"), while the narrowed marker arm grants none (the
   code and IF-196's body agree: "with no exception"). Not this slice's row.
6. **LLR-205 corrected (MEANING)**: "three classes" was false of the table (four
   looser, one redact-only).
7. **LLR-238's and LLR-239's frame clauses and their parents.** SR-201 and
   SR-202 do not mention the frame; the narrowing is SR-191's applies-when for
   the whole tier ("a project declaring no frame is vacuous"). The sitting may
   want them to say so; not amended here.
8. **Pins.** No test pins these twelve bodies' prose or a line of these six
   files (`tests/test_generated_newlines.py` names none of them; none builds a
   `--help` from its docstring; the size ratchet reads code lines, not
   docstrings). No template twin. The new tests lengthen
   `tests/test_assumption_rules.py`, `tests/test_trace_interfaces.py`,
   `tests/test_kitlib_secret_classes.py`, `tests/test_observation_writer.py`
   and `tests/test_accepted_risk.py` (the interface, writer and accepted-risk
   modules are in `SLOW_MODULES`).

## 9. Group 8: the acceptance record and the baseline snapshot

### 9.1 The bodies

#### IF-091 (call, CMP-006; LLR-158) in `project-trajectory/scripts/acceptance_record.py`

Old body:

    the staged spine-amendment set, offered as a call.
    `staged_spine_amendments(root, base, head)` returns one record per
    accepted-text spine row amended between the two trees WITHOUT its status
    moving — `{"registry", "id", "accepted": {cell: (before, after)},
    "traced": {...}}` — and `AMENDMENT_CSVS` names the registries and id
    columns that walk covers: the requirement, design and test tiers, the need
    tier and the assumption registry's two tiers (OI-100, WI-791). Which two trees is a parameter, so the same call answers
    the index-against-HEAD question and the commit-against-commit one. It
    classifies and stops: which traced cells oblige an act is the caller's
    ruling, not this module's. A new row is not an amendment, a row whose
    status moved is a deliberate call this does not second-guess, and any
    missing git context degrades to `[]` rather than raising.
    THE SAME WALK ANSWERS THE ACCEPTANCE-ACT QUESTIONS (operator ruling 2026-09-01).
    `staged_acceptance_acts(root, base, head)` returns the rows that CROSSED into
    an acceptance claim or arrived already making one — precisely the set the
    amendment reader exempts, over the WIDER `ACCEPTANCE_ACT_CSVS` universe that
    adds the SN tier — and `staged_drafted_rows` returns the rows a lane
    added, amended, or moved into `Drafted`. `lane_acceptance_refusal(root, base, head)`
    words the refusal of a delta writing the acceptance record with no act a
    verdict could back, or None. It fails CLOSED on an unreadable
    snapshot delta, the opposite pole from its readers' silent degrade, because
    a refusal is where the conservative direction belongs. All four share
    `_spine_row_sides`, so no reader can be the only one that sees a row.
    `merge_acceptance_refusal(root, base, head, metas, *, trunk)`
    is the merge slot's one call: every lane's acts through
    `backed_act_refusal` - each backed by a recorded verdict over its own rows
    (operator ruling 6, 2026-10-07) - a record written with no act through
    `lane_acceptance_refusal`, and, when any claimed row in `metas` records a
    scope, the flips through its first-acceptance scope besides, and its
    re-acceptances — read from the act ledger entries the delta added — through
    `reaccept_scope_refusal`, which refuses by name every re-accepted row
    outside the `Adjudicates` scope of the amendment rows the lane claims. A
    held rung is the lane rule's (`held_status`, IF-196), not this call's.
    THE RECORD AS THE LANDING RULES READ IT (WI-1045). `landing_rules`
    reads the record through these, and through IF-129's two, and nothing
    else of this module: `_spine_rows_at(root, prefix, registry, id_col)`,
    a tier's live rows at a tree, `{}` where the tree lists no carrier;
    `_tier_reads(root, prefix, registry, id_col, under="")`, each carrier of
    a tier the tree lists, as `(path, rows, failure)`;
    `_snapshot_copy_rows(root, rev, registry, id_col)` -> `(rows, failure)`,
    the record's copy of that tier, `(None, None)` when the tree lists none
    and a failure naming the copy, the revision and whether it cannot be read
    or does not parse; `_reaccepted_added(root, base, head)` ->
    `(entries, failure)`, the act-ledger entries `head` adds over `base` in
    file order, or the failure naming the ledger, the revision and which;
    `_tier_of(row id)` -> `(registry, id column)` or `(None, None)`;
    `PARENT_FIRST_CSVS`, the need, requirement, design and test tiers;
    `_commit_parents(root, rev, question, first=False)` -> `(parents,
    lines)`, a commit's parents read off its object, an unreadable one a
    line; `_empty_tree(root)`, the empty tree's id, or None off git. Each
    reads git and writes nothing.

New form (the generated cell, joined): request: a repository root and two of its trees, each the index or a commit, with, for the merge slot, the lane's claimed rows and the commit it lands on, and, for a landing rule's read, one tree with a tier's registry and id column, two trees, a row id or one commit; answer: one record per row amended with its status standing at Accepted, holding its registry, its id and its moved accepted and traced cells, each with its before and after; one record per drafted row the delta added or amended, holding its registry, its id, whether it was added or amended and its changed cells; the merge slot's refusal text, or none when the lane may merge; and, for the landing rules, a tier's rows at a tree, read from the first of its carriers that reads, example rows left out, none where none does; each listed carrier of a tier with its rows or why it failed; the record's copy of a tier, none where the tree lists no copy, or a failure naming the copy, the revision and whether it cannot be read or does not parse; the act-ledger entries one tree adds over another, in file order, or a failure naming the ledger, the revision and which; the registry and id column a row id's prefix names, or none; the need, requirement, design and test tiers; a commit's parents, or a line naming the commit or parent that cannot be read; and the empty tree's id, or none off git

| Clause | Class | Disposition |
|---|---|---|
| "the staged spine-amendment set, offered as a call." | C | leaves the body; what the seam is |
| "`staged_spine_amendments(root, base, head)`" | S | a binding name: docstring prose outside the body; the call's name and signature |
| "returns one record per accepted-text spine row amended between the two trees" | F | stays: the form; the answer's first kind: one record per amended row |
| "WITHOUT its status moving" | B | M, LLR-158: "A row is an amendment only when both its sides read the one status whose row text is accepted" |
| "— `{"registry", "id", "accepted": {cell: (before, after)}, "traced": {...}}` —" | F | stays: the form; the record's shape, in words |
| "and `AMENDMENT_CSVS` names the registries and id columns that walk covers:" | S | a binding name: docstring prose outside the body; a constant's name |
| "the requirement, design and test tiers, the need tier and the assumption registry's two tiers" | B | M, LLR-158: "The amendment reader walks the acceptance-act set itself rather than a second list" |
| "(OI-100, WI-791)." | C | leaves the body; open-item and work-item citations |
| "Which two trees is a parameter, so the same call answers the index-against-HEAD question and the commit-against-commit one." | B | M, LLR-158: "between two trees its caller names, so the same walk answers the index against the checked-out commit and one commit against another" |
| "It classifies and stops: which traced cells oblige an act is the caller's ruling, not this module's." | C | leaves the body; who decides what a traced change owes; the record's traced half is in the form |
| "A new row is not an amendment," | B | M, LLR-158: "the amendment reader (the rows whose accepted text moved, a new row never among them)" |
| "a row whose status moved is a deliberate call this does not second-guess," | B | M, LLR-158: "a row whose status moved is a deliberate call the walk does not second-guess" |
| "and any missing git context degrades to `[]` rather than raising." | B | M, LLR-158: "Where git cannot answer, the walk yields nothing, so the three row readers return no rows rather than raising" |
| "THE SAME WALK ANSWERS THE ACCEPTANCE-ACT QUESTIONS (operator ruling 2026-09-01)." | C | leaves the body; a heading and a ruling citation |
| "`staged_acceptance_acts(root, base, head)`" | S | a binding name: docstring prose outside the body; the call's name; it is read inside the record, never across the seam |
| "returns the rows that CROSSED into an acceptance claim or arrived already making one" | B | M, LLR-158: "the acceptance-act reader (the rows that crossed into an acceptance claim, or arrived already making one)" |
| "— precisely the set the amendment reader exempts," | B | M, LLR-158: "The set one reader exempts is the set another reports, minus the de-acceptances" |
| "over the WIDER `ACCEPTANCE_ACT_CSVS` universe that adds the SN tier" | B | M, LLR-158: "The acceptance-act set is those three plus the needs registry's need tier and the assumptions registry's two tiers (assumptions and surrogates), and the acceptance-act reader walks it" |
| "— and `staged_drafted_rows` returns the rows a lane added, amended, or moved into `Drafted`." | B | M, LLR-158: "the drafted-row reader (the rows a lane authored below acceptance, which the first-acceptance mint is raised over)" |
| "`lane_acceptance_refusal(root, base, head)`" | S | a binding name: docstring prose outside the body; the call's name; read inside the merge slot's call |
| "words the refusal of a delta writing the acceptance record with no act a verdict could back, or None." | B | A-T, LLR-158 gains "the lane's acceptance refusal instead refuses when the record's delta cannot be read, so an unread delta never reads as one that wrote nothing, and it refuses a lane that writes the record with no acceptance act behind it, naming each file the lane wrote."; driven by `tests/test_integrate_admission.py::test_a_lane_that_writes_the_acceptance_snapshot_is_refused`; the lane writing the record with no act; tagged TC-153 (TAGS) |
| "It fails CLOSED on an unreadable snapshot delta, the opposite pole from its readers' silent degrade," | B | A-N, LLR-158 (the clause added for the record written with no act, its first half); driven by `tests/test_trajectory_staged.py::test_an_unread_record_delta_refuses_the_lane_while_the_readers_return_no_rows`; breakage: an unreadable delta read as a delta that wrote nothing |
| "because a refusal is where the conservative direction belongs." | C | leaves the body; rationale |
| "All four share `_spine_row_sides`, so no reader can be the only one that sees a row." | B | M, LLR-158: "One two-tree walk feeds every reader that asks what a spine delta did" |
| "`merge_acceptance_refusal(root, base, head, metas, *, trunk)` is the merge slot's one call:" | S | a binding name: docstring prose outside the body; the call's name and signature; who calls it is the row's requestors cell |
| "every lane's acts through `backed_act_refusal` - each backed by a recorded verdict over its own rows" | B | M, LLR-158: "so the merge slot requires each acceptance act, including one on a need, to have a recorded verdict that judges its own rows" |
| "(operator ruling 6, 2026-10-07)" | C | leaves the body; a ruling citation |
| "- a record written with no act through `lane_acceptance_refusal`," | B | A-T, LLR-158 (the clause added for the record written with no act, its second half); driven by `tests/test_integrate_admission.py::test_a_lane_that_writes_the_acceptance_snapshot_is_refused`; tagged TC-153 (TAGS) |
| "and, when any claimed row in `metas` records a scope, the flips through its first-acceptance scope besides," | B | E, LLR-278: "applies the additional adjudication bounds whenever any claimed row records a scope, including a mixed lane" |
| "and its re-acceptances — read from the act ledger entries the delta added — through `reaccept_scope_refusal`, which refuses by name every re-accepted row outside the `Adjudicates` scope of the amendment rows the lane claims." | B | E, LLR-278: "is refused by name before the first-acceptance judgement runs" |
| "A held rung is the lane rule's (`held_status`, IF-196), not this call's." | C | leaves the body; which other seam judges a held rung |
| "THE RECORD AS THE LANDING RULES READ IT (WI-1045). `landing_rules` reads the record through these, and through IF-129's two, and nothing else of this module:" | C | leaves the body; a heading, a citation and which caller reads what |
| "`_spine_rows_at(root, prefix, registry, id_col)`, a tier's live rows at a tree, `{}` where the tree lists no carrier;" | F | stays: the form; an answer kind; its name kept as docstring prose (S) |
| "`_tier_reads(root, prefix, registry, id_col, under="")`, each carrier of a tier the tree lists, as `(path, rows, failure)`;" | F | stays: the form; an answer kind; its name kept as docstring prose (S) |
| "`_snapshot_copy_rows(root, rev, registry, id_col)` -> `(rows, failure)`, the record's copy of that tier, `(None, None)` when the tree lists none and a failure naming the copy, the revision and whether it cannot be read or does not parse;" | F | stays: the form; an answer kind with its refusal; its name kept as prose (S) |
| "`_reaccepted_added(root, base, head)` -> `(entries, failure)`, the act-ledger entries `head` adds over `base` in file order, or the failure naming the ledger, the revision and which;" | F | stays: the form; an answer kind with its refusal; its name kept as prose (S) |
| "`_tier_of(row id)` -> `(registry, id column)` or `(None, None)`;" | F | stays: the form; an answer kind; its name kept as prose (S) |
| "`PARENT_FIRST_CSVS`, the need, requirement, design and test tiers;" | F | stays: the form; an answer kind (a constant's value); its name kept as prose (S) |
| "`_commit_parents(root, rev, question, first=False)` -> `(parents, lines)`, a commit's parents read off its object, an unreadable one a line;" | F | stays: the form; an answer kind with its refusal; its name kept as prose (S) |
| "`_empty_tree(root)`, the empty tree's id, or None off git." | F | stays: the form; an answer kind; its name kept as prose (S) |
| "Each reads git and writes nothing." | B | D7 proposed (docstring prose outside the body, pending the coordinator): purity: the readers write nothing where nothing could be written; no consumer relies on it and no test drives it (slice 2's IF-199 and IF-017 kinds); two of the eight read no git at all (the tier lookup and the constant), so the clause is kept as plain prose, worded for what each does |

#### IF-129 (call, CMP-006; LLR-158, LLR-359) in `project-trajectory/scripts/acceptance_record.py`

Old body:

    the ONE cell-comparison basis.
    `split_changed_cells(registry_path, id_col, before_row, live_row)` returns
    `{"accepted": {cell: (before, after)}, "traced": {cell: (before, after)}}`
    for a single row, excluding the id column (a join key, not content) and
    `Status` (the flip the caller is asking about) structurally, at the callee.
    Every reader of "what changed on this row" joins here, so the staged
    amendment guard and a snapshot comparison cannot disagree about which cells
    are content or which half of the remainder arms an act. The dependency runs
    one way only: nothing in this module imports the readers that call it.
    `accepted_text_digest(registry_path, id_col, row)` is the row's
    judged-text identity on the same basis: `sha256:` and 16 lowercase hex
    over the row's nonempty cells `spine_cell_class` classes accepted and its
    nonempty routed traced cells (`record_rows.routed_cells`), the id column
    and `Status` excluded, serialized as sorted JSON. So a carrier change, an
    empty cell against an absent one, a status move or a move of a traced cell
    no adjudicator judges leaves it unchanged, and any accepted cell's or
    routed link's move changes it.
    WHAT LEFT, AND WHERE (WI-1045). The rules the coordinator's landing runs on
    top of this comparison live in `landing_rules.py` (CMP-008, IF-308's home):
    the ruling sync (WI-790), the parent-first commit judgement and the trunk
    mint's settled-amendment filter and held-act arms. They read this module
    through IF-091's readers and IF-129's two, and the import runs one way. What
    stays here is the spine's: the two-tree comparison, the mirror rules, the
    merge slot's acceptance-act refusal and the judged-text identity its readers
    share.

New form (the generated cell, joined): request: a registry, its id column and one row's two sides, or a registry, its id column and one row; answer: the row's changed cells split into an accepted half and a traced half, each cell with its before and after, the id and the status never among them; or the row's judged-text identity, the sha256 prefix and sixteen lowercase hex characters

| Clause | Class | Disposition |
|---|---|---|
| "the ONE cell-comparison basis." | C | leaves the body; what the seam is |
| "`split_changed_cells(registry_path, id_col, before_row, live_row)`" | S | a binding name: docstring prose outside the body; the call's name and signature |
| "returns `{"accepted": {cell: (before, after)}, "traced": {cell: (before, after)}}` for a single row," | F | stays: the form; the answer's shape, in words |
| "excluding the id column" | B | M, LLR-158: "The id column and the status cell are excluded structurally" |
| "(a join key, not content)" | C | leaves the body; rationale |
| "and `Status`" | B | M, LLR-158: "The id column and the status cell are excluded structurally" |
| "(the flip the caller is asking about) structurally, at the callee." | C | leaves the body; rationale |
| "Every reader of "what changed on this row" joins here," | B | M, LLR-158: "every other reader of what changed on a row apply the one rule the staged-amendment guard applies" |
| "so the staged amendment guard and a snapshot comparison cannot disagree about which cells are content or which half of the remainder arms an act." | C | leaves the body; rationale |
| "The dependency runs one way only: nothing in this module imports the readers that call it." | C | leaves the body; a fact about the module's imports, not about what crosses |
| "`accepted_text_digest(registry_path, id_col, row)`" | S | a binding name: docstring prose outside the body; the call's name and signature |
| "is the row's judged-text identity on the same basis:" | B | M, LLR-359: "A row's accepted-text digest is the identity of the text a sitting judges on it" |
| "`sha256:` and 16 lowercase hex" | F | stays: the form; the answer's format |
| "over the row's nonempty cells `spine_cell_class` classes accepted and its nonempty routed traced cells (`record_rows.routed_cells`), the id column and `Status` excluded," | B | M, LLR-359: "formed from its nonempty accepted cells and its nonempty adjudicated links (LLR-484), excluding its id and Status" |
| "serialized as sorted JSON." | B | D7 proposed (docstring prose outside the body, pending the coordinator): how the identity's input is serialized: no consumer recomputes it (each reads it through this one call) and no test pins a value; the plan's design-note kind |
| "So a carrier change, an empty cell against an absent one, a status move or a move of a traced cell no adjudicator judges leaves it unchanged, and any accepted cell's or routed link's move changes it." | B | M, LLR-359: "carrier representation and an absent versus empty cell give the same identity, a moved accepted cell or adjudicated link changes it, and a moved trace cell no adjudicator judges does not" |
| "WHAT LEFT, AND WHERE (WI-1045). The rules the coordinator's landing runs on top of this comparison live in `landing_rules.py` (CMP-008, IF-308's home): the ruling sync (WI-790), the parent-first commit judgement and the trunk mint's settled-amendment filter and held-act arms." | C | leaves the body; history: where the landing rules moved; kept as docstring prose |
| "They read this module through IF-091's readers and IF-129's two, and the import runs one way." | C | leaves the body; which caller reads what; kept as docstring prose |
| "What stays here is the spine's: the two-tree comparison, the mirror rules, the merge slot's acceptance-act refusal and the judged-text identity its readers share." | C | leaves the body; what the module holds; kept as docstring prose |

#### IF-123 (call, CMP-006; LLR-173, LLR-245, LLR-271) in `project-trajectory/scripts/baseline_snapshot.py`

Old body:

    the `last_accepted` baseline, write side and whole read side.
    `copy_live(root, seed=False, accepts=None, reaccepts=None, verdict=None)`
    writes into `docs/archive/last_accepted/` ONLY the registries an act
    authorises — the seed copies the whole tree once, a refresh writes the
    registry a `Status` move happened in, every registry `accepts` names and
    every registry holding a row `reaccepts` names, and leaves the rest
    byte-identical to what they were (WI-571). It writes each ROW BY ROW
    (WI-1060, `record_rows`): the rows the act names (its acceptances and the
    rows `reaccepts` names, a named row gone from live retired) and the rows
    that follow live are taken byte for byte from live, and every other row
    keeps its recorded bytes and is reported as owed in the act's summary and
    its ledger entry (`kept`), so an act never carries a row it does not name
    and a drifted row beside it no longer refuses it. It composes and re-reads
    every copy before writing any, and writes nothing unless each reads as the
    rule requires. It deletes any other-carrier copy of the same stem for a
    registry it copies, and returns the sorted repo-relative paths written.
    It REFUSES to create the directory without `seed=True`, and refuses an act
    whose write set is empty while accepted text stands drifted, listing every
    such row and cell, uncapped, rather than exiting 0 in silence.
    `accepts` is `{registry rel: ref}`
    (`parse_accepts` builds it from a `REGISTRY=REF` CLI value) and `reaccepts`
    a set of row ids (`parse_reaccepts`, from comma-joined ids of the
    `SNAPSHOT_TIERS` tiers); `verdict` is the repo path of the verdict file
    that ruled the re-accepted rows, refused without `reaccepts` or when no
    such file is in the tree. Before every copy, a seed included, an id naming
    neither a live row nor a recorded one is refused, and so is any id at all
    on a first signing, which copies the whole tree and writes no stamp. The
    refs and re-accepted ids land in the snapshot's prose stamp, every act that
    copied a registry appends its entry to the act ledger (IF-220), and
    `act_summary` is the one line the CLI prints for the act. `load_all(root)`
    parses the snapshot into
    `{(stem, id column): {id: row}}`, returns None — never `{}` — when there is
    no snapshot, and RAISES on a file that exists and will not parse;
    `rows_for` is the ONE place that None collapses to `{}`. `exists`, `stamp`,
    `is_drifted`/`drifted_cells` over accepted cells only, and
    `unanchored_findings` complete the read side. Nothing may wire `copy_live`
    into a freshness step: the snapshot is deliberately behind live while an
    amendment is pending, and that lag IS the signal.

New form (the generated cell, joined): request: a repository root and, for an act, whether it seeds, the registries it accepts each paired with a reference, the row ids it re-accepts and the verdict file that ruled them; or a command line's accepts or re-accepts value; or, for a read, a repository root, the record read, given tiers, or a live row with its tier's recorded rows; answer: the sorted repository-relative paths of the copies the act wrote and the one summary line that counts them and names the act's accepted references, re-accepted rows, verdict and kept rows, or a refusal naming why nothing was written; the registry-reference pairs or the row ids, or a refusal naming the malformed value; each compared tier's recorded rows by id, none when there is no record, or a refusal naming a copy that does not parse; each owing row of the given tiers with its id, why, its moved cells and the row; whether the live row's accepted text drifted from its copy, and the cells that did; and the unanchored findings

| Clause | Class | Disposition |
|---|---|---|
| "the `last_accepted` baseline, write side and whole read side." | C | leaves the body; what the seam is |
| "`copy_live(root, seed=False, accepts=None, reaccepts=None, verdict=None)`" | S | a binding name: docstring prose outside the body; the call's name and signature |
| "writes into `docs/archive/last_accepted/` ONLY the registries an act authorises —" | B | M, LLR-245: "every registry outside the scope keeps its copy's bytes" |
| "the seed copies the whole tree once," | B | M, LLR-173: "The first record, the seed, copies every registry whole, byte for byte" |
| "a refresh writes the registry a `Status` move happened in, every registry `accepts` names and every registry holding a row `reaccepts` names," | B | M, LLR-245: "Its scope is each registry its accepts option names, each registry holding a row its re-accept option names, and each registry in which a row moved into an acceptance claim or arrived already claiming one" |
| "and leaves the rest byte-identical to what they were" | B | M, LLR-245: "every registry outside the scope keeps its copy's bytes" |
| "(WI-571)." | C | leaves the body; a work-item citation |
| "It writes each ROW BY ROW" | B | M, LLR-245: "An act writes the copy of each registry in its scope from the previous copy and the live registry, row by row" |
| "(WI-1060, `record_rows`):" | C | leaves the body; a citation and the helper module's name |
| "the rows the act names (its acceptances and the rows `reaccepts` names, a named row gone from live retired)" | B | M, LLR-245: "The rows it names are those whose status it moves into acceptance, those that arrive already accepted, and those its re-accept option names; a named row the live registry no longer carries is retired" |
| "and the rows that follow live are taken byte for byte from live," | B | M, LLR-245: "A named row takes its live bytes whole" |
| "and every other row keeps its recorded bytes" | B | M, LLR-245: "Every other row the act does not name keeps its recorded bytes" |
| "and is reported as owed in the act's summary and its ledger entry (`kept`)," | B | M, LLR-245: "the act's summary names each row it kept, its act-ledger entry lists them (LLR-361)" |
| "so an act never carries a row it does not name" | C | leaves the body; a consequence the row rule above states |
| "and a drifted row beside it no longer refuses it." | B | M, LLR-245: "A kept row does not refuse an act that writes a copy" |
| "It composes and re-reads every copy before writing any, and writes nothing unless each reads as the rule requires." | B | M, LLR-245: "The act composes every copy before it writes any, re-reads each composed copy through the registry reader, and writes nothing - no copy, stamp or ledger entry - unless each reads as" |
| "It deletes any other-carrier copy of the same stem for a registry it copies," | B | M, LLR-173: "an act writing a registry's copy deletes that registry's copy under its other carrier in the same act" |
| "and returns the sorted repo-relative paths written." | B | M, LLR-245: "and returns the paths of the copies it wrote" |
| "It REFUSES to create the directory without `seed=True`," | B | M, LLR-173: "the record is created only by the explicit seed" |
| "and refuses an act whose write set is empty while accepted text stands drifted, listing every such row and cell, uncapped, rather than exiting 0 in silence." | B | M, LLR-245: "An act that would write no copy while some row's accepted text stands drifted is refused, naming every such row and cell with no cap" |
| "`accepts` is `{registry rel: ref}`" | F | stays: the form; the request's accepts: registries each paired with a reference |
| "(`parse_accepts` builds it from a `REGISTRY=REF` CLI value)" | B | M, LLR-245: "The accepts option names one or more registries, each paired with the reference the act's stamp records for it" |
| "and `reaccepts` a set of row ids" | F | stays: the form; the request's re-accepted row ids |
| "(`parse_reaccepts`, from comma-joined ids of the `SNAPSHOT_TIERS` tiers);" | B | M, LLR-245: "The re-accept option takes comma-separated row ids of the compared tiers" |
| "`verdict` is the repo path of the verdict file that ruled the re-accepted rows," | F | stays: the form; the request's verdict file |
| "refused without `reaccepts` or when no such file is in the tree." | B | M, LLR-245: "a verdict named without re-accepted rows, a path outside the repository and a path naming no file in the tree are each refused" |
| "Before every copy, a seed included, an id naming neither a live row nor a recorded one is refused," | B | M, LLR-245: "before any copy an id that no live row of a compared tier carries and the record does not hold is refused, naming it" |
| "and so is any id at all on a first signing," | B | M, LLR-245: "and so is any re-accepted id on the seed, a re-seed or a repair" |
| "which copies the whole tree and writes no stamp." | C | leaves the body; the refusal's reason; the prose stamp is parsed by nothing |
| "The refs and re-accepted ids land in the snapshot's prose stamp," | B | M, LLR-245: "The act's stamp names the re-accepted ids beside the acceptances" |
| "every act that copied a registry appends its entry to the act ledger (IF-220)," | B | E, LLR-534: "the act ledger holds one entry for each act that copied a registry, the seed included" |
| "and `act_summary` is the one line the CLI prints for the act." | C | leaves the body; which caller prints the summary line; the line is in the form |
| "`load_all(root)` parses the snapshot into `{(stem, id column): {id: row}}`," | F | stays: the form; the read answer's shape, in words; its name kept as prose (S) |
| "returns None — never `{}` — when there is no snapshot," | B | M, LLR-173: "an absent record reads as no record" |
| "and RAISES on a file that exists and will not parse;" | B | M, LLR-173: "a copy that exists but does not parse is refused rather than read as empty" |
| "`rows_for` is the ONE place that None collapses to `{}`." | B | M, LLR-173: "one reader alone turns no record into no rows" |
| "`exists`, `stamp`," | S | a binding name: docstring prose outside the body; names of the read side |
| "`is_drifted`/`drifted_cells` over accepted cells only," | B | M, LLR-173: "Drift is read through LLR-158's comparison basis, on its accepted half only" |
| "and `unanchored_findings` complete the read side." | S | a binding name: docstring prose outside the body; a name of the read side |
| "Nothing may wire `copy_live` into a freshness step:" | B | M, LLR-173: "No generated view writes the record" |
| "the snapshot is deliberately behind live while an amendment is pending, and that lag IS the signal." | C | leaves the body; rationale |

#### IF-124 (call, CMP-006; LLR-173) in `project-trajectory/scripts/baseline_snapshot.py`

Old body:

    the anchor read a composed brief takes — `exists`, `stamp` and
    `SNAPSHOT_DIR` — so an amendment is measured against text that is not the
    text under judgement. `exists` answers the vacuous case truthfully rather
    than conveniently: before the first signing there is no anchor at all, and
    the honest response is a held first-acceptance question, never a before/after
    rendered with an empty before. `stamp` is ADVISORY and derived from git; off
    a checkout it returns empty strings rather than raising, so a missing date
    costs a reader one line and nothing more. Named a registry, it answers for
    that registry's copy alone, because a refresh copies only what its act
    authorises and the directory's newest write is one copy's provenance, not
    every copy's; named a row of it too, it answers for the act that accepted
    that row, whose author is the row's acting reviewer (SR-140).

New form (the generated cell, joined): request: a repository root, optionally a registry, and a row of it; answer: whether the record exists; the short id and date of the commit that last wrote the record, that registry's copy, or the act that accepted that row, both empty when there is none or no checkout; the record's directory; the compared tiers; and a command line's accepts value composed from registry-reference pairs

| Clause | Class | Disposition |
|---|---|---|
| "the anchor read a composed brief takes — `exists`, `stamp` and `SNAPSHOT_DIR` —" | S | a binding name: docstring prose outside the body; the names; who takes them is the row's requestors cell |
| "so an amendment is measured against text that is not the text under judgement." | C | leaves the body; rationale |
| "`exists` answers the vacuous case truthfully rather than conveniently: before the first signing there is no anchor at all," | B | M, LLR-173: "an absent record reads as no record" |
| "and the honest response is a held first-acceptance question, never a before/after rendered with an empty before." | B | E, LLR-565: "With no record at all nothing is compared, so only a chain holding a row that owes its first acceptance is listed" |
| "`stamp` is ADVISORY and derived from git; off a checkout it returns empty strings rather than raising," | B | M, LLR-173: "The commit that last wrote a registry's copy is read from git and is advisory: off a checkout it reads as empty rather than failing" |
| "so a missing date costs a reader one line and nothing more." | C | leaves the body; rationale |
| "Named a registry, it answers for that registry's copy alone," | B | M, LLR-173: "The commit that last wrote a registry's copy is read from git" |
| "because a refresh copies only what its act authorises and the directory's newest write is one copy's provenance, not every copy's;" | C | leaves the body; rationale |
| "named a row of it too, it answers for the act that accepted that row, whose author is the row's acting reviewer (SR-140)." | B | M, LLR-173: "a row's acting reviewer is the author of the act that accepted it, read from git: the latest commit adding an act-ledger entry that names the row as accepted or re-accepted" |

#### IF-125 (call, CMP-006; LLR-173) in `project-trajectory/scripts/baseline_snapshot.py`

Old body:

    the drift read — `load_all`, `rows_for`, `is_drifted` and
    `SNAPSHOT_DIR`, and never `copy_live`. Drift is asked only of a row that
    CLAIMS acceptance-or-above and is present in the snapshot; a row below
    acceptance answers False because it has made no claim to fall from, and a
    claiming row absent from the snapshot answers False because that is the
    harder unanchored finding, owned elsewhere. With no snapshot `load_all`
    returns None and `rows_for` collapses it to `{}`, so a reader reports
    nothing accepted rather than everything drifted.

New form (the generated cell, joined): request: a repository root; or the record read with a tier's registry and id column; or a tier's registry and id column, a live row and that tier's recorded rows; answer: each compared tier's recorded rows by id, or none when there is no record; one tier's recorded rows, empty when there is no record; whether the live row's accepted text drifted from its recorded copy; and the record's directory

| Clause | Class | Disposition |
|---|---|---|
| "the drift read — `load_all`, `rows_for`, `is_drifted` and `SNAPSHOT_DIR`," | S | a binding name: docstring prose outside the body; the names |
| "and never `copy_live`." | B | M, LLR-173: "No generated view writes the record" |
| "Drift is asked only of a row that CLAIMS acceptance-or-above and is present in the snapshot;" | B | A-T, LLR-173 gains "Drift is asked only of a row that claims acceptance and that the record holds: a row below acceptance never drifts, and a claiming row the record does not hold is unanchored rather than drifted."; driven by `tests/test_baseline_snapshot.py::test_an_ACCEPTANCE_cell_tier_is_drift_compared_like_the_spine`; `tests/test_baseline_snapshot.py::test_a_claiming_row_the_record_does_not_hold_is_unanchored_never_drifted`; the below-acceptance side driven by the existing test (module-tagged by TC-167), the absent side by a new test |
| "a row below acceptance answers False because it has made no claim to fall from," | B | A-T, LLR-173 (the clause added for the drift guards, its first side); driven by `tests/test_baseline_snapshot.py::test_an_ACCEPTANCE_cell_tier_is_drift_compared_like_the_spine`; the rationale (no claim to fall from) leaves as commentary |
| "and a claiming row absent from the snapshot answers False" | B | A-N, LLR-173 (the clause added for the drift guards, its second side); driven by `tests/test_baseline_snapshot.py::test_a_claiming_row_the_record_does_not_hold_is_unanchored_never_drifted`; breakage: a claiming row the record does not hold read as drifted |
| "because that is the harder unanchored finding, owned elsewhere." | B | M, LLR-173: "a live row claiming acceptance that its copy does not hold, or holds below acceptance, is an acceptance that never rode a copy, and it is reported" |
| "With no snapshot `load_all` returns None" | B | M, LLR-173: "an absent record reads as no record" |
| "and `rows_for` collapses it to `{}`," | B | M, LLR-173: "one reader alone turns no record into no rows" |
| "so a reader reports nothing accepted rather than everything drifted." | C | leaves the body; rationale |

#### IF-126 (call, CMP-006; LLR-271, LLR-273) in `project-trajectory/scripts/baseline_snapshot.py`

Old body:

    the stamp read — `registry_stamps(root)` and `SNAPSHOT_DIR` —
    and the needs read, `needs_owing(root)`: one `(id, why, cells, row)` per
    stakeholder need or stakeholder owing an act, the rows the operator page's
    acceptance and re-acceptance section lists. The stamp lets a generated
    surface name WHICH baseline the reader is being shown and where it lives:
    each registry the record holds a committed copy of, with the commit that
    last wrote THAT copy, since a refresh copies only what its act authorises
    and the copies were written at different commits. Advisory and read-only in
    both directions: the stamp is derived from git and degrades to empty
    strings off a checkout, and this side never calls `copy_live`, because a
    generator that refreshed the baseline would erase the very lag it exists to
    report.

New form (the generated cell, joined): request: a repository root; answer: each registry the record holds a committed copy of, with the short id and date of the commit that last wrote that copy; each need or stakeholder owing an act, with its id, why, its moved cells and the row; and the record's directory

| Clause | Class | Disposition |
|---|---|---|
| "the stamp read — `registry_stamps(root)` and `SNAPSHOT_DIR` —" | S | a binding name: docstring prose outside the body; the names |
| "and the needs read, `needs_owing(root)`:" | S | a binding name: docstring prose outside the body; the name |
| "one `(id, why, cells, row)` per stakeholder need or stakeholder owing an act," | B | M, LLR-271: "The one owing rule returns, for each row of a tier owing an act, its id, why, its moved cells and the row" |
| "the rows the operator page's acceptance and re-acceptance section lists." | B | M, LLR-271: "The operator's open-items page lists the same owing need and stakeholder rows as the re-acceptance brief" |
| "The stamp lets a generated surface name WHICH baseline the reader is being shown and where it lives:" | C | leaves the body; purpose |
| "each registry the record holds a committed copy of, with the commit that last wrote THAT copy," | B | M, LLR-273: "The record's stamp read gives, for each registry the record holds a committed copy of, the registry, the short id of the commit that last wrote that copy and its date" |
| "since a refresh copies only what its act authorises and the copies were written at different commits." | C | leaves the body; rationale |
| "Advisory and read-only in both directions:" | B | E, LLR-173: "The commit that last wrote a registry's copy is read from git and is advisory" |
| "the stamp is derived from git" | B | E, LLR-173: "The commit that last wrote a registry's copy is read from git" |
| "and degrades to empty strings off a checkout," | B | dropped as false of the code: the stamp read gives no entry, not empty strings, for a registry whose copy no commit answers for, so off a checkout it returns an empty list (a registry with no committed copy is left out rather than given another's commit); LLR-273's 'for each registry the record holds a committed copy of' already says which registries it names |
| "and this side never calls `copy_live`," | B | E, LLR-173: "No generated view writes the record: the views read it" |
| "because a generator that refreshed the baseline would erase the very lag it exists to report." | C | leaves the body; rationale |

#### IF-217 (call, CMP-006; LLR-239) in `project-trajectory/scripts/baseline_snapshot.py`

Old body:

    the accepted risk's anchor, read from history.
    `risk_acceptance_act(root, da_id)` returns `(commit, reason)`: the latest
    commit whose acceptance act names the assumption — an act ledger entry that
    commit added listing it accepted or re-accepted (IF-220) — while the
    record's copy of the row there carries a non-empty `accepted_risk`.
    `(None, reason)` when no anchor can be read: history too shallow
    (the repository is a shallow clone and the window holds no such act), acts
    naming the row with no risk recorded, no act naming the row at all (the
    risk is unanchored: the reason names the assumption and the act it owes,
    and no history of the live registry is walked), or no git.
    `risk_acceptance_view(root, da_id)` adds what the pure rule
    (`assumption_rules.accepted_risk_state`) compares, as a dict: `act`,
    `reason`, and at that commit the `assumption` row, the requirement rows
    `srs`, the `needs` keyed by id and the `known` observation record names;
    with no anchor, `act`, `reason` and `unaccepted`, true only when the whole
    history and every act ledger on it were read and no act there accepted the
    risk (acts naming the row with no risk recorded, or no act naming it).
    Read-only; no clock is read, and ancestry, not a timestamp, orders a record.

New form (the generated cell, joined): request: a repository root and an assumption's id; answer: the commit whose acceptance act anchors the assumption's accepted risk, and a reason, the commit none when no anchor can be read; or, as a view, that commit, the reason and, at that commit, the assumption row, the requirement rows, the needs by id and the observation record names the tree held, or, with no anchor, the commit, the reason and whether the history and every act ledger on it were read whole with no act accepting the risk

| Clause | Class | Disposition |
|---|---|---|
| "the accepted risk's anchor, read from history." | C | leaves the body; what the seam is |
| "`risk_acceptance_act(root, da_id)` returns `(commit, reason)`:" | S | a binding name: docstring prose outside the body; the call's name; the answer's two parts are in the form |
| "the latest commit whose acceptance act names the assumption — an act ledger entry that commit added listing it accepted or re-accepted (IF-220) — while the record's copy of the row there carries a non-empty `accepted_risk`." | B | M, LLR-239: "An assumption's acceptance anchor is the latest commit whose acceptance-act record names the assumption, as accepted or re-accepted, while its accepted-risk cell is non-empty" |
| "`(None, reason)` when no anchor can be read:" | F | stays: the form; the answer with no anchor |
| "history too shallow (the repository is a shallow clone and the window holds no such act)," | B | M, LLR-239: "History too shallow to find the act, or no git history to read at all, reads unproven with the reason stated" |
| "acts naming the row with no risk recorded," | B | M, LLR-239: "whether no act names the row or none that does recorded a risk" |
| "no act naming the row at all (the risk is unanchored: the reason names the assumption and the act it owes, and no history of the live registry is walked)," | B | M, LLR-239: "Where no act names the row, nobody accepted the risk and there is no anchor: the anchor's reader walks no history of the live registry for a commit to stand in for the act, and reports the risk unanchored, with a reason naming the assumption and telling the operator to accept the risk in an acceptance act" |
| "or no git." | B | M, LLR-239: "or no git history to read at all" |
| "`risk_acceptance_view(root, da_id)` adds what the pure rule (`assumption_rules.accepted_risk_state`) compares, as a dict:" | S | a binding name: docstring prose outside the body; the call's name and the rule's |
| "`act`, `reason`, and at that commit the `assumption` row, the requirement rows `srs`, the `needs` keyed by id and the `known` observation record names;" | F | stays: the form; the view's parts |
| "with no anchor, `act`, `reason` and `unaccepted`," | F | stays: the form; the view's parts with no anchor |
| "true only when the whole history and every act ledger on it were read and no act there accepted the risk (acts naming the row with no risk recorded, or no act naming it)." | B | M, LLR-239: "for a risk no act accepted, the history and the act records on it read whole, whether no act names the row or none that does recorded a risk" |
| "Read-only;" | B | D7 proposed (docstring prose outside the body, pending the coordinator): purity: a reader of git writes nothing where nothing could be written; no consumer relies on it and no test drives it (slice 2's IF-199 kind) |
| "no clock is read," | B | M, LLR-239: "Time is never read." |
| "and ancestry, not a timestamp, orders a record." | B | M, LLR-239: "ordered by commit ancestry rather than by clock" |

#### IF-220 (file, CMP-006; LLR-361, LLR-534) in `project-trajectory/scripts/baseline_snapshot.py`

Old body:

    the act ledger, `ACTS` under `SNAPSHOT_DIR`. A TOML file of
    `[[act]]` entries, one appended by each `copy_live` that copied a registry
    (the seed included) and none by an act that copied nothing: `seq`, an
    integer one above the highest already present, so identical acts stay
    distinct; `date`, the ISO day; `accepted`, the sorted ids of the compared
    tiers' rows the act carried into acceptance (a live row claiming acceptance
    whose prior recorded copy did not, or that the record did not hold), the
    needs file's need and stakeholder tiers among them (`NEED_TIERS`); and
    `reaccepted`, the sorted ids its `reaccepts` named; and, only when the act
    named one, `verdict`, the verdict file that ruled those rows — the record a
    held rung's CLARITY re-acceptance carries (OI-100, WI-791); and `copied`,
    the sorted canonical `SNAPSHOTTED` paths of the registries the act
    actually wrote, so a traced re-anchor naming no row, a mixed act and a
    re-seed each name every file they copied. A copied file is no evidence
    that its rows were judged. `kept`, the sorted ids of the rows of those
    files the act left at a recorded text differing from live (or that live no
    longer carries), `[]` when none: the rows it left owed (WI-1060). An entry
    written before `copied` existed is a legacy entry: it parses unchanged,
    with no `copied` key, and its copy set is unknown, never empty, never
    inferred or backfilled; an entry without `kept` was written before acts
    wrote row by row, and the first entry carrying it is where the record's
    mirror rules start judging every later write at the row. FAILS CLOSED:
    `acts_problems(text)` lists every fault (text that does not parse, a field
    missing or mistyped, an id not of the kit's syntax, a `verdict` that is
    not a non-empty string, a `copied` that is not a non-empty sorted list of
    distinct paths, a `kept` that is not a sorted list of distinct ids, an
    entry omitting `copied` or `kept` after one that carries it, `seq` values
    not unique and increasing in file order), and `parse_acts(text)` returns the
    entries as dicts in file order, `[]` for no text, or raises
    `ActLedgerError` — it never returns the entries it could read.
    The commit is the boundary for the rest: `added_acts_problems(text,
    parent_texts)` judges only the entries a commit adds (their `seq` in no
    parent's ledger, against HEAD and MERGE_HEAD during a merge, as
    `added_acts_findings(root)` reads the index), which must carry `copied`
    naming only `SNAPSHOTTED` files, and `kept`. A malformed parent and a hand-edited
    ledger are outside the coverage bound (PROCESS.md §6): no supported route
    produces either.
    `read_acts(root)` reads the working tree's; `acts_findings(root)` reports
    its faults as integrity findings, which `record_findings(root)` joins to
    the unanchored ones and the added-entry ones for
    `trace.py --strict-integrity`; a
    snapshot act on a malformed ledger is refused before it moves any byte of
    the record, `risk_acceptance_act` reads no anchor through one, and the
    test-first order reads what its commit carries as unread. The README
    beside it stays prose; nothing parses it.

New form (the generated cell, joined): the act ledger, TOML: an array of act tables in file order, one per act that copied a registry, each holding seq, an integer; date, an ISO day; accepted and reaccepted, sorted lists of row ids; verdict, a path, only when the act named one; copied, a non-empty sorted list of distinct registry paths, absent on a legacy entry; and kept, a sorted list of row ids, absent on an entry written before acts wrote row by row

| Clause | Class | Disposition |
|---|---|---|
| "the act ledger, `ACTS` under `SNAPSHOT_DIR`." | F | stays: the form; the artifact's class; its names kept as docstring prose (S) |
| "A TOML file of `[[act]]` entries," | F | stays: the form; the format |
| "one appended by each `copy_live` that copied a registry (the seed included) and none by an act that copied nothing:" | B | M, LLR-534: "the act ledger holds one entry for each act that copied a registry, the seed included, and none for an act that copied nothing" |
| "`seq`, an integer" | F | stays: the form; a key and its type |
| "one above the highest already present, so identical acts stay distinct;" | B | M, LLR-534: "An entry carries a sequence number one above the highest already present, so two acts naming the same rows on the same day stay two entries" |
| "`date`, the ISO day;" | F | stays: the form; a key and its type; that it is the act's day is M, LLR-534's 'the act's ISO day' |
| "`accepted`, the sorted ids of the compared tiers' rows the act carried into acceptance" | B | M, LLR-534: "the ids of the compared tiers' rows the act carried into acceptance, the needs file's needs and stakeholders among them" |
| "(a live row claiming acceptance whose prior recorded copy did not, or that the record did not hold)," | B | E, LLR-245: "The rows it names are those whose status it moves into acceptance, those that arrive already accepted" |
| "the needs file's need and stakeholder tiers among them (`NEED_TIERS`);" | B | M, LLR-534: "the needs file's needs and stakeholders among them" |
| "and `reaccepted`, the sorted ids its `reaccepts` named;" | B | M, LLR-534: "the ids its re-accept option named" |
| "and, only when the act named one, `verdict`, the verdict file that ruled those rows —" | B | M, LLR-534: "and, only when the act named one, the verdict file that ruled those rows" |
| "the record a held rung's CLARITY re-acceptance carries (OI-100, WI-791);" | C | leaves the body; purpose and citations (the ledger records the verdict for audit; no rule reads it) |
| "and `copied`, the sorted canonical `SNAPSHOTTED` paths of the registries the act actually wrote," | B | M, LLR-361: "the non-empty sorted distinct canonical paths of the snapshot registry files that act wrote" |
| "so a traced re-anchor naming no row, a mixed act and a re-seed each name every file they copied." | B | M, LLR-361: "the non-empty sorted distinct canonical paths of the snapshot registry files that act wrote" |
| "A copied file is no evidence that its rows were judged." | B | M, LLR-361: "A copied file does not establish that its rows were judged." |
| "`kept`, the sorted ids of the rows of those files the act left at a recorded text differing from live (or that live no longer carries), `[]` when none:" | B | M, LLR-361: "the sorted ids of the rows of those files that it left at a recorded text that differs from live or that live no longer carries, empty when it kept none" |
| "the rows it left owed (WI-1060)." | C | leaves the body; a gloss and a citation |
| "An entry written before `copied` existed is a legacy entry: it parses unchanged, with no `copied` key, and its copy set is unknown, never empty, never inferred or backfilled;" | B | M, LLR-361: "A legacy entry has no copy set, which reads as unknown rather than empty and is not inferred" |
| "an entry without `kept` was written before acts wrote row by row," | B | M, LLR-361: "was written before acts wrote row by row" |
| "and the first entry carrying it is where the record's mirror rules start judging every later write at the row." | B | E, LLR-178: "A copy written in a record whose act ledger held no entry listing kept rows (LLR-361), by a commit that added none, was written whole, and is judged as it was written" |
| "FAILS CLOSED: `acts_problems(text)` lists every fault" | S | a binding name: docstring prose outside the body; the call's name; what it refuses follows |
| "(text that does not parse, a field missing or mistyped, an id not of the kit's syntax," | B | M, LLR-534: "A ledger whose text does not parse, whose entry misses or mistypes a field or holds an id not of the kit's id syntax" |
| "a `verdict` that is not a non-empty string," | B | M, LLR-534: "whose verdict is not a non-empty path" |
| "a `copied` that is not a non-empty sorted list of distinct paths," | B | A-T, LLR-361 gains "A whole ledger refuses a copy set that is not a non-empty sorted list of distinct paths"; driven by `tests/test_baseline_snapshot.py::test_a_malformed_act_ledger_is_refused_whole`; its copy-set cases: not a list, empty, a number, unsorted, a repeated path; the test carries TC-400's tag |
| "a `kept` that is not a sorted list of distinct ids," | B | dropped as false of the code: the whole-ledger rule refuses a kept list holding a value that is not a row id (LLR-361's clause, M), but not an unsorted or repeating one: only the copied list is held to sorted and distinct |
| "an entry omitting `copied` or `kept` after one that carries it," | B | M, LLR-361: "an entry that omits the copy set after an entry that carries it, and an entry that omits the kept-rows field after an entry that carries it" |
| "`seq` values not unique and increasing in file order)," | B | M, LLR-534: "whose sequence numbers are not unique and increasing in file order" |
| "and `parse_acts(text)` returns the entries as dicts in file order, `[]` for no text," | B | A-T, LLR-534 gains "A well-formed ledger reads as its entries in file order, and no ledger as no entries."; driven by `tests/test_baseline_snapshot.py::test_a_well_formed_act_ledger_parses_in_file_order`; already stated by TC-633's expected ('parses in file order'), which the row did not state |
| "or raises `ActLedgerError` — it never returns the entries it could read." | B | M, LLR-534: "no reader takes the entries it could read" |
| "The commit is the boundary for the rest: `added_acts_problems(text, parent_texts)` judges only the entries a commit adds (their `seq` in no parent's ledger, against HEAD and MERGE_HEAD during a merge, as `added_acts_findings(root)` reads the index)," | B | M, LLR-361: "An entry a commit adds relative to each parent" |
| "which must carry `copied` naming only `SNAPSHOTTED` files, and `kept`." | B | M, LLR-361: "An entry a commit adds relative to each parent without a copy set, or with a copy set naming a file outside the snapshot's registry files, is refused, and so is one without a kept-rows field." |
| "A malformed parent and a hand-edited ledger are outside the coverage bound" | B | M, LLR-361: "A malformed parent or hand-edited ledger lies outside this commit-bound reading." |
| "(PROCESS.md §6): no supported route produces either." | C | leaves the body; a citation and its rationale |
| "`read_acts(root)` reads the working tree's;" | S | a binding name: docstring prose outside the body; the call's name |
| "`acts_findings(root)` reports its faults as integrity findings, which `record_findings(root)` joins to the unanchored ones and the added-entry ones for `trace.py --strict-integrity`;" | B | M, LLR-534: "the always-on integrity check reports it" |
| "a snapshot act on a malformed ledger is refused before it moves any byte of the record," | B | M, LLR-534: "A snapshot act over such a ledger is refused, naming the ledger, before it moves any byte of the record" |
| "`risk_acceptance_act` reads no anchor through one," | B | M, LLR-534: "the accepted-risk reading finds no anchor through it" |
| "and the test-first order reads what its commit carries as unread." | B | E, LLR-257: "or whose ledger or its parent's is malformed, is a gap: what it carries is unread" |
| "The README beside it stays prose; nothing parses it." | B | M, LLR-534: "The record's prose stamp beside the ledger is prose that nothing parses." |

### 9.2 Group 8's rows and cases

Four constraining rows are amended; LLR-359, LLR-245, LLR-271 and LLR-273 are not (every
clause of their bodies is M, E, F, S, C, X or D7, or A in another row). LLR-239, which
constrains IF-217, is amended in group 7's commit (it states a clause of IF-216, a group 7
body, and its whole clause-to-test table is in section 8.2); this group's quotes from it
are read against that text. Each amended row is `Accepted`, amended in its `detail`, text
only, and drifts.

**LLR-158** (CLARITY; detail 5,175 to 4,259 characters; over 2,000; 4,584 once the
coordinator's ruling narrowed one clause, section 22). Gains, from IF-091's
lane refusal: "the lane's acceptance refusal instead refuses when the record's delta cannot
be read, so an unread delta never reads as one that wrote nothing, and it refuses a lane
that writes the record with no acceptance act behind it, naming each file the lane wrote"
(joined to the sentence on the row readers' degrade, whose other side it is). "The intake
amendment mint" becomes "the amendment mint" (a script's name scrubbed). Cut as CLARITY,
each for the coordinator: the opening rationale ("An acceptance that records what it
blessed by copying the registries needs no canonical text to hash, no separator that
cannot occur in a cell and no second exclusion list, so no digest engine sits behind the
comparison basis"); the id's and the status's reasons ("the id is the join key rather than
content, and folding the status in would make every flip read as an amendment and every
amendment invisible behind its own flip") and "so the two can never disagree about what
normative means"; "It is shared so that ... rather than two rules that agree until they do
not" (the purpose framing; the obligation stays: the drift read and every other reader
apply the one rule); the status fold's history ("into which the status fold collapsed
Verified and Planned"); "It returns the before and after pairs a brief has to render
anyway, which is why it replaced a hash rather than being wrapped by one" (the pairs are
the first sentence's; the rest is history); "The walk is shared rather than copied so that"
(a purpose); "The per-row judgement is stated once, so the flip arm and the born arm are
read side by side rather than as two branches of the walk that could drift apart" (how the
code is arranged); "Unrepresentable within a declared bound, and the bound is named rather
than left as an absence" (a framing; the parameter over two declared sets stays); "The need
tier is inside because it carries the same status vocabulary and every acceptance act
requires the same independent verdict" (a reason); "because it runs before any act" (a
reason). One clause is brought back unchanged (below): "a row that no reader saw is
unrepresentable". Clause to test (TC-153, whose tests are tagged one by one; TC-331, which
verifies the row too):

| Clause | Test |
|---|---|
| one comparison of a row's two sides, taking a registry, its id column and the before and after, returning the accepted and traced cells that differ with their before and after | `tests/test_trajectory_staged.py::test_the_comparison_basis_compares_neither_the_id_nor_the_status` (new); `tests/test_trajectory_staged.py::test_staged_spine_amendments_expose_the_traced_half_for_adjudication`; `tests/test_trajectory_staged.py::test_an_accepted_needs_amendment_is_recorded_and_warned` |
| the id column and the status cell excluded structurally | `tests/test_trajectory_staged.py::test_the_comparison_basis_compares_neither_the_id_nor_the_status` (new: the id side was undriven); `tests/test_baseline_drift.py::test_status_itself_is_never_the_amendment` |
| the remainder split by the one cell classifier the guard reads | `tests/test_acceptance_record.py::test_the_checker_re_exports_the_same_objects_not_copies` (the classifier and the comparison the checker's guard calls are the record's own objects); `tests/test_acceptance_record.py::test_the_cell_split_tables_still_cover_both_halves` |
| the drift read and every other reader of what changed apply the one rule | `tests/test_acceptance_record.py::test_the_checker_re_exports_the_same_objects_not_copies` (the drift read calls the comparison through the checker's name, which is the record's object); `tests/test_baseline_drift.py::test_a_accepted_cell_moving_under_an_accepted_row_is_DRIFT`; `tests/test_baseline_drift.py::test_a_TRACED_cell_moving_is_NOT_drift` |
| an amendment only when both sides read Accepted, the same | `tests/test_trajectory_staged.py::test_only_a_row_accepted_on_both_sides_is_an_amendment` (new: the drafted-on-both-sides side was undriven); `tests/test_trajectory_staged.py::test_staged_spine_amend_without_flip_warns` |
| so prose rewritten under an Accepted row is never invisible | `tests/test_trajectory_staged.py::test_staged_spine_amend_without_flip_warns` |
| a row whose status moved is not second-guessed | `tests/test_trajectory_staged.py::test_staged_spine_amend_with_a_status_move_is_silent`; `tests/test_trajectory_staged.py::test_staged_spine_new_row_and_status_only_flip_are_silent` |
| needs compared row by row through the same basis | `tests/test_trajectory_staged.py::test_an_accepted_needs_amendment_is_recorded_and_warned` |
| one two-tree walk, between two trees its caller names: the index against the checked-out commit and a commit against another | `tests/test_trajectory_staged.py::test_staged_spine_amendments_read_a_commit_range_not_only_the_index` |
| the amendment reader: never a new row | `tests/test_trajectory_staged.py::test_staged_spine_new_row_and_status_only_flip_are_silent` |
| the acceptance-act reader: crossed into a claim, or born making one | `tests/test_trajectory_staged.py::test_a_status_flip_into_accepted_is_read_as_an_acceptance_act`; `tests/test_trajectory_staged.py::test_a_row_born_accepted_is_read_as_an_acceptance_act` |
| the drafted-row reader: rows authored below acceptance | `tests/test_trajectory_staged.py::test_born_and_withdrawn_drafted_rows_reach_first_acceptance_not_refusal` |
| the lane's acceptance refusal words the merge slot's refusals | `tests/test_trajectory_staged.py::test_the_lane_refusal_names_every_act_and_the_snapshot_write`; `tests/test_integrate_admission.py::test_an_in_lane_act_with_no_verdict_is_refused` |
| where git cannot answer the three row readers return no rows | `tests/test_trajectory_staged.py::test_the_walks_readers_return_no_rows_where_git_cannot_answer`; `tests/test_trajectory_staged.py::test_an_unread_record_delta_refuses_the_lane_while_the_readers_return_no_rows` (new) |
| the refusal refuses where the record's delta cannot be read (new) | `tests/test_trajectory_staged.py::test_an_unread_record_delta_refuses_the_lane_while_the_readers_return_no_rows` (new; the lane refusal and the merge slot's call) |
| a lane writing the record with no act is refused, naming each file (new) | `tests/test_integrate_admission.py::test_a_lane_that_writes_the_acceptance_snapshot_is_refused` (gains TC-153's tag) |
| the set one reader exempts is the set another reports, minus the de-acceptances; the withdrawal exempted, not an act, raised by the drafted-row reader | `tests/test_trajectory_staged.py::test_a_status_flip_into_accepted_is_read_as_an_acceptance_act`; `tests/test_trajectory_staged.py::test_staged_spine_amend_with_a_status_move_is_silent`; `tests/test_trajectory_staged.py::test_born_and_withdrawn_drafted_rows_reach_first_acceptance_not_refusal` |
| an acceptance act invisible to the amendment reader | `tests/test_trajectory_staged.py::test_a_status_flip_into_accepted_is_read_as_an_acceptance_act` |
| "a row that no reader saw is unrepresentable" | **brought back** (items, below): false for an amended `Founded` row |
| the walk's universe a parameter over two declared sets | `tests/test_acceptance_record.py::test_the_amendment_walk_covers_every_tier_an_acceptance_act_blesses`; `tests/test_trajectory_staged.py::test_the_drafted_row_reader_walks_the_spine_three_alone` (new) |
| the spine set the three registries, the walk's default, read exactly by the drafted-row reader | `tests/test_acceptance_record.py::test_the_amendment_walk_covers_every_tier_an_acceptance_act_blesses`; `tests/test_trajectory_staged.py::test_the_drafted_row_reader_walks_the_spine_three_alone` (new: no test showed the reader's universe) |
| the acceptance-act set the three plus the need tier and the two assumption tiers, which the acceptance-act reader walks | `tests/test_acceptance_record.py::test_the_amendment_walk_covers_every_tier_an_acceptance_act_blesses`; `tests/test_intake.py::test_a_lane_flipping_a_STAKEHOLDER_NEED_is_refused_and_mints_nothing` (gains TC-153's tag: the reader reports the need's act) |
| the merge slot requires each act, one on a need included, to have a recorded verdict judging its own rows | `tests/test_integrate_admission.py::test_an_in_lane_act_backed_by_a_recorded_verdict_merges_at_the_slot`; `::test_an_in_lane_act_with_no_verdict_is_refused`; `::test_an_in_lane_act_whose_verdict_failed_is_refused`; `::test_an_in_lane_act_whose_verdict_judged_other_rows_is_refused` (TC-331); the need: `tests/test_intake.py::test_a_lane_flipping_a_STAKEHOLDER_NEED_is_refused_and_mints_nothing` |
| an unreadable claimed frontmatter refused by name at the merge slot and at partial close | `tests/test_integrate_admission.py::test_unreadable_claimed_frontmatter_is_refused_at_the_acceptance_rung`; `tests/test_handback.py::test_an_unreadable_claim_is_never_closed_early` (TC-331) |
| a lane recording no scope judged only by its acted rows and copies, with no scope wording | `tests/test_trajectory_staged.py::test_a_lane_recording_no_scope_is_judged_by_its_acts_and_copies_alone` (new: no test read the scope-less wording) |
| the amendment reader walks the acceptance-act set itself | `tests/test_acceptance_record.py::test_the_amendment_walk_covers_every_tier_an_acceptance_act_blesses` |
| so the warning and the amendment mint cover the need, assumption and surrogate tiers | `tests/test_trajectory_staged.py::test_an_accepted_needs_amendment_is_recorded_and_warned` (the warning); `tests/test_intake.py::test_an_amended_accepted_need_mints_one_amendment_row`; `tests/test_intake.py::test_amended_accepted_assumption_and_surrogate_mint_one_row` (each gains TC-153's tag) |
| the Hat-Refs arm silent on those tiers | `tests/test_trajectory_staged.py::test_an_accepted_needs_amendment_is_recorded_and_warned`; `tests/test_trajectory_staged.py::test_hat_refs_arm_is_silent_on_a_tier_that_carries_no_such_column` |
| the mint drops records settled under LLR-364 | a pointer to LLR-364's clause, not a clause |
| the pre-commit warning reads the unfiltered walk | `tests/test_trajectory_staged.py::test_an_accepted_needs_amendment_is_recorded_and_warned` (the warning names the record the walk returns) |
| the three off-spine registries outside the acceptance act, governed by their own rung | `tests/test_acceptance_record.py::test_no_snapshotted_tier_can_go_unseen_by_the_acceptance_rung`; `tests/test_acceptance_record.py::test_an_off_spine_status_flip_is_not_the_act_this_rung_refuses` |
| the two lists one exhaustive, disjoint statement against the record's eight registries; a new tier lands on one side | `tests/test_acceptance_record.py::test_no_snapshotted_tier_can_go_unseen_by_the_acceptance_rung` |

**LLR-173** (CLARITY; detail 3,150 to 2,719; over 2,000). Gains, from IF-125's drift read:
"Drift is asked only of a row that claims acceptance and that the record holds: a row below
acceptance never drifts, and a claiming row the record does not hold is unanchored rather
than drifted." Cut as CLARITY, each for the coordinator: "whose rows carry operator-only
acceptance and state cells" (why the off-spine registries are recorded); "or the next read
would find the registry under both" (a reason); "which is what makes the unanchored rule
decidable" (a reason); "because the first copy blesses whatever text is in the tree and
must ride the operator's reviewed signing commit" (a reason); "because no record and an
empty record are opposite claims and the empty one reads as re-bless everything with no
diff shown" (a reason); "so no caller invents its own" (a purpose); "so a regeneration
never erases the lag between the record and live that they exist to show" (a purpose);
"since until then each act wrote its copy whole" (history); "This is why the copy must ride
the acceptance commit." (a reason). Clause to test (TC-167; `tests/test_baseline_snapshot.py`
module-tagged, and `tests/test_record_rows.py`):

| Clause | Test |
|---|---|
| "The acceptance record SR-140 requires, read through ... and guarded by ..." | a pointer, not a clause |
| a copy of each recorded registry at its repository-relative path under the record's directory | `test_the_SEED_still_copies_the_WHOLE_tree`; `test_the_copy_is_byte_for_byte_and_preserves_repo_relative_paths` |
| a registry reader reads a copy as it reads the live file, under either carrier | `test_the_copy_is_byte_for_byte_and_preserves_repo_relative_paths`; `test_a_needs_copy_on_the_markdown_carrier_reads_as_present` (new) |
| an act writing a copy deletes the other-carrier copy in the same act | `test_a_stale_other_carrier_file_is_DELETED_in_the_same_act` |
| the seed copies every registry whole, byte for byte | `test_the_SEED_still_copies_the_WHOLE_tree`; `test_the_copy_is_byte_for_byte_and_preserves_repo_relative_paths` |
| a later act row by row; equal to live when it keeps no row | `test_an_act_with_NO_drift_outside_it_refreshes_as_before` |
| each copy keeps every row's own status | `test_an_acceptance_whose_snapshot_copy_reads_BELOW_acceptance_is_unanchored` |
| a claiming row its copy does not hold, or holds below acceptance, is reported | `test_an_accepted_row_ABSENT_from_the_snapshot_is_unanchored`; `test_an_acceptance_whose_snapshot_copy_reads_BELOW_acceptance_is_unanchored` |
| for every compared tier, the needs and stakeholders included | `test_an_accepted_NEED_or_STAKEHOLDER_without_its_anchor_is_unanchored`; `test_an_assumption_tier_row_is_accepted_only_inside_the_acceptance_act` |
| a needs copy on the legacy markdown carrier read as present | `test_a_needs_copy_on_the_markdown_carrier_reads_as_present` (new: no test drove it) |
| the record created only by the explicit seed, which no loop, hook or check step passes | `test_copy_live_REFUSES_to_create_the_snapshot_without_seed`; `test_seed_is_unreachable_from_every_loop_module_and_hook` |
| an absent record reads as no record | `test_with_no_snapshot_every_reader_is_vacuous_by_ABSENCE_not_by_silence` |
| a copy that exists and does not parse is refused | `test_an_unparseable_snapshot_REFUSES_rather_than_reading_as_empty` |
| one reader alone turns no record into no rows | `test_with_no_snapshot_every_reader_is_vacuous_by_ABSENCE_not_by_silence` (the row reader over no record is empty) |
| no generated view writes the record | `test_regenerating_every_view_leaves_the_record_byte_for_byte` |
| drift through the comparison basis, on its accepted half only | `test_an_ACCEPTANCE_cell_tier_is_drift_compared_like_the_spine`; `test_a_TRACED_only_refresh_needs_no_authority_at_all` |
| drift asked only of a claiming row the record holds: below acceptance never (new) | `test_an_ACCEPTANCE_cell_tier_is_drift_compared_like_the_spine` |
| a claiming row the record does not hold is unanchored, not drifted (new) | `test_a_claiming_row_the_record_does_not_hold_is_unanchored_never_drifted` (new) |
| the copy's last writing commit from git, advisory, empty off a checkout | `test_the_commit_that_wrote_a_copy_is_read_from_git_with_its_author` |
| the transition is the copy's status read against live's | `test_a_FLIP_authorises_ITS_OWN_row_and_no_other`; `test_a_DEACCEPTANCE_cannot_authorise_an_unrelated_accepted_amendment`; `test_each_act_is_a_typed_ledger_entry_naming_what_it_accepted_and_re_accepted` |
| the acting reviewer: the latest commit adding an entry naming the row | `test_each_row_reads_the_reviewer_whose_act_named_it` |
| entries judged against every parent: a merge carrying another's entry is not that act | `test_a_merge_carrying_an_act_is_not_that_acts_reviewer` |
| a row keeps its reviewer when a later act leaves it at its recorded text | `test_each_row_reads_the_reviewer_whose_act_named_it` |
| a row no entry names reads the last write of its copy before the first act recording kept rows, or the latest while none has | `test_a_row_no_act_names_reads_the_last_write_of_its_copy` |
| the unanchored findings join the integrity floor | `test_the_snapshot_rules_are_ARMED_on_traces_INTEGRITY_floor`; `test_a_HOLE_in_the_snapshot_REDS_A_REAL_STRICT_INTEGRITY_RUN` |
| vacuous until the record holds a registry | `test_a_SCAFFOLDED_but_unsigned_snapshot_is_VACUOUS_TOO` |

**LLR-361** (CLARITY; detail 1,139 to 1,247). Gains, from IF-220's whole-ledger rule: "A
whole ledger refuses a copy set that is not a non-empty sorted list of distinct paths". The
two ledger keys, written as code, become prose ("its copy set", "its kept rows", "a
kept-rows field"). Cut as CLARITY: "and its act copied whole files" (a fact about the
earlier writer; how the mirror reads such a record is LLR-178's). Clause to test (TC-400,
whose tests are tagged one by one):

| Clause | Test |
|---|---|
| the copy set: the non-empty sorted distinct canonical paths of the registry files the act wrote | `tests/test_baseline_snapshot.py::test_an_acceptance_act_records_the_registry_it_copied`; `::test_a_reaccepting_act_records_the_registry_it_copied`; `::test_a_mixed_accepts_and_reaccepts_act_records_both_registries` (sorted, two); `::test_a_reseed_records_every_registry_it_copied`; `::test_the_needs_file_is_recorded_by_its_canonical_path` (canonical) |
| the kept rows: sorted ids of rows left at a recorded text differing from live | `tests/test_baseline_snapshot.py::test_SEVEN_kept_rows_are_ALL_named_with_none_cut_off` (gains TC-400's tag) |
| or that live no longer carries | `tests/test_baseline_snapshot.py::test_an_act_lists_a_recorded_row_live_no_longer_carries_among_its_kept_rows` (new: the ledger's side was undriven; the act's summary line alone named the row) |
| empty when it kept none | `tests/test_baseline_snapshot.py::test_a_commit_adding_an_entry_without_kept_is_refused` (the writer's entry carries an empty list) |
| a legacy entry: no copy set, unknown rather than empty, not inferred | `tests/test_baseline_snapshot.py::test_a_legacy_entry_parses_unchanged_and_names_no_copy_set`; `::test_readers_carry_copied_without_loss` |
| an entry with no kept-rows field was written before acts wrote row by row | `tests/test_baseline_snapshot.py::test_a_legacy_entry_parses_unchanged_and_names_no_copy_set` (such an entry parses with no kept rows) |
| an added entry carries a copy set naming only registry files, and a kept-rows field, relative to each parent | `tests/test_baseline_snapshot.py::test_the_writers_own_entry_passes_both_rules`; `::test_a_merge_counts_no_entry_its_other_parent_holds_as_added` |
| an added entry without a copy set, with a foreign path, or without a kept-rows field is refused | `tests/test_baseline_snapshot.py::test_a_commit_adding_an_entry_without_copied_is_refused`; `::test_a_commit_adding_an_entry_naming_a_foreign_registry_is_refused`; `::test_a_commit_adding_an_entry_without_kept_is_refused`; legacy entries not added are never refused: `::test_legacy_entries_a_commit_does_not_add_are_never_refused` |
| the whole ledger refuses a copy set that is not a non-empty sorted list of distinct paths (new) | `tests/test_baseline_snapshot.py::test_a_malformed_act_ledger_is_refused_whole` (its copy-set cases; tagged TC-400) |
| a kept-rows field holding a non-id; an entry omitting the kept-rows field after one carrying it | `tests/test_baseline_snapshot.py::test_a_commit_adding_an_entry_without_kept_is_refused` |
| an entry omitting the copy set after one carrying it | `tests/test_baseline_snapshot.py::test_a_malformed_act_ledger_is_refused_whole` (that case) |
| a malformed parent lies outside the commit-bound reading | `tests/test_baseline_snapshot.py::test_the_added_entry_rule_judges_nothing_over_a_malformed_parent_ledger` (new); a hand-edited ledger is a coverage bound, promising nothing to drive |
| a copied file does not establish that its rows were judged | `tests/test_baseline_snapshot.py::test_a_traced_reanchor_naming_no_row_records_its_registry` (an entry copying a registry while it names no row) |

**LLR-534** (CLARITY; detail 1,169 to 1,255). Gains, from IF-220's reader: "A well-formed
ledger reads as its entries in file order, and no ledger as no entries." (TC-633 already
stated the first half, which the row did not.) Clause to test (TC-633, tagged one by one):

| Clause | Test |
|---|---|
| one entry per act that copied a registry, the seed included; none for an act that copied nothing | `tests/test_baseline_snapshot.py::test_each_act_is_a_typed_ledger_entry_naming_what_it_accepted_and_re_accepted`; `::test_an_act_that_copies_nothing_adds_no_ledger_entry` |
| a sequence number one above the highest present, so same-day acts naming the same rows stay two | `tests/test_accepted_risk.py::test_two_identical_re_acceptances_on_one_day_are_two_acts`; `tests/test_baseline_snapshot.py::test_each_act_is_a_typed_ledger_entry_naming_what_it_accepted_and_re_accepted` (numbered 1, 2, 3) |
| the act's ISO day | `tests/test_baseline_snapshot.py::test_each_ledger_entry_carries_the_day_its_act_was_taken` (new: no test read the writer's day; the clock is injected) |
| the ids carried into acceptance, needs and stakeholders among them | `tests/test_baseline_snapshot.py::test_each_act_is_a_typed_ledger_entry_naming_what_it_accepted_and_re_accepted`; `tests/test_snapshot_readers.py::test_an_accepted_stakeholder_is_recorded_by_the_act_that_accepts_it` |
| the ids the re-accept option named | `tests/test_baseline_snapshot.py::test_each_act_is_a_typed_ledger_entry_naming_what_it_accepted_and_re_accepted` |
| the verdict only when the act named one | `tests/test_baseline_snapshot.py::test_a_ledger_entry_may_name_the_verdict_that_ruled_it` |
| "the files it copied and the rows it kept are LLR-361's" | a pointer, not a clause |
| refused whole: no parse, a field missing or mistyped, a non-id, a verdict not a non-empty path, numbers not unique and increasing; no reader takes what it could read | `tests/test_baseline_snapshot.py::test_a_malformed_act_ledger_is_refused_whole`; `::test_a_ledger_entry_may_name_the_verdict_that_ruled_it` (the bad verdicts) |
| a snapshot act over such a ledger refused, naming it, before any byte moves | `tests/test_baseline_snapshot.py::test_a_malformed_ledger_refuses_the_act_before_the_record_moves` |
| the integrity check reports it | `tests/test_baseline_snapshot.py::test_a_malformed_ledger_REDS_A_REAL_STRICT_INTEGRITY_RUN` |
| the accepted-risk reading finds no anchor through it | `tests/test_accepted_risk.py::test_a_malformed_act_ledger_in_history_refuses_rather_than_guesses` |
| a well-formed ledger reads in file order, no ledger as none (new) | `tests/test_baseline_snapshot.py::test_a_well_formed_act_ledger_parses_in_file_order` |
| the prose stamp nothing parses | `tests/test_baseline_snapshot.py::test_each_act_is_a_typed_ledger_entry_naming_what_it_accepted_and_re_accepted` (the stamp says so) |

**Parents.** No LLR is corrected to the code, so no SR is amended. LLR-158's merge-slot
clauses (the verdict each act needs, and now the record written with no act and the unread
delta) sit under SR-178, whose letter is reporting text that moved; LLR-173's drift guards
sit under SR-140, with SR-178 stating the below-acceptance side ("a row below acceptance
has no claim to fall from and is not reported"). Each row already held clauses of that
kind before this slice; neither contradicts its parent.

**Cases amended** (text only). TC-153's `method` and `expected` are rewritten whole: the
method named fourteen tests and five code names, and the expected was the bare "Satisfies
SR-178 AcceptanceCriteria via the LLR-158 detail contract"; both now state, in contract
prose, each clause its tests drive, the new ones included (the comparison leaving out the
id and the status; the drafted-on-both-sides row no amendment; the drafted-row reader's
three registries; the unread delta's refusal; the lane writing the record with no act; the
scope-less lane's copies; the need's flip; the need, assumption and surrogate amendments
reaching the mint). TC-167's method no longer says it leaves drift to TC-153, and gains the
markdown needs copy read as present and "(g) DRIFT'S GUARDS". TC-400's `method` and
`expected` scrub the two ledger keys written as code and state the copy set's whole-ledger
refusal, the kept rows' drifted and removed rows, and the added-entry rule's silence over a
malformed parent. TC-633's state the act's day and no ledger reading as no entries. No case
states a clause another row owns: the scope wording a recorded scope carries is named only
as the contrast the scope-less refusal lacks.

### 9.3 Group 8's new tests, red first

Each new test passed against the tree, then failed against a one-line breakage of the code it
drives (one byte-exact replace, the module's bytecode cleared, one test by node id, the source
restored in the same process):

| Breakage | Test | Failing assertion | Result |
|---|---|---|---|
| the comparison basis compares the id column | `test_the_comparison_basis_compares_neither_the_id_nor_the_status` | `AssertionError: assert {'accepted': ...', 'SN-009')}} == {'accepted': ...', 'SN-009')}}` | 1 failed in 0.23s |
| the comparison basis compares the status cell | `test_the_comparison_basis_compares_neither_the_id_nor_the_status` | `AssertionError: assert {'accepted': ...', 'SN-009')}} == {'accepted': ...', 'SN-009')}}` | 1 failed in 0.22s |
| a row drafted on both sides is read as an amendment | `test_only_a_row_accepted_on_both_sides_is_an_amendment` | `AssertionError: assert [{'accepted':...d': 'SR-001'}] == []` | 1 failed in 2.66s |
| the drafted-row reader walks the acceptance-act set | `test_the_drafted_row_reader_walks_the_spine_three_alone` | `AssertionError: [{'registry': 'docs/requirements/system-requirements.csv', 'id': 'SR-002', 'act': 'added', 'changed': {}}, {'registry': 'docs/requirem` | 1 failed in 1.64s |
| an unreadable record delta is read as a delta that wrote nothing | `test_an_unread_record_delta_refuses_the_lane_while_the_readers_return_no_rows` | `AssertionError: None` | 1 failed in 0.88s |
| a scope-less lane's copy refusal carries scope wording | `test_a_lane_recording_no_scope_is_judged_by_its_acts_and_copies_alone` | `AssertionError: the acceptance act's copies do not match its `Adjudicates` acts: the merge admits exactly their registry snapshots; nothing was merged` | 1 failed in 0.22s |
| a claiming row the record does not hold is read as drifted | `test_a_claiming_row_the_record_does_not_hold_is_unanchored_never_drifted` | `AssertionError: assert not True` | 1 failed in 3.70s |
| the unanchored rule reads a markdown needs copy as missing | `test_a_needs_copy_on_the_markdown_carrier_reads_as_present` | `AssertionError: ['docs/requirements/stakeholder-needs.toml is missing from the docs/archive/last_accepted snapshot — the snapshot exis...xists, so a` | 1 failed in 3.06s |
| a recorded row live no longer carries is left out of the kept rows | `test_an_act_lists_a_recorded_row_live_no_longer_carries_among_its_kept_rows` | `AssertionError: {'seq': 2, 'date': '2026-11-29', 'accepted': ['SR-9001'], 'reaccepted': [], ...}` | 1 failed in 7.05s |
| a malformed parent ledger is read as an empty one | `test_the_added_entry_rule_judges_nothing_over_a_malformed_parent_ledger` | `AssertionError: assert ['act entry s...ecorded text'] == []` | 1 failed in 0.31s |
| the ledger entry records a fixed day, not the act's | `test_each_ledger_entry_carries_the_day_its_act_was_taken` | `AssertionError: assert '2000-01-01' == '2031-02-03'` | 1 failed in 2.19s |
<!-- fig: cmd="brk.py (a scratch runner outside the repository): one byte-exact replace per row, one pytest node, restore" rev="the worktree ahead of the group 8 commit" -->

### 9.4 Group 8's items for the coordinator

- **D7 proposals** (kept as docstring prose outside the bodies, worded "pending the
  coordinator's ruling"): IF-091 "Each reads git and writes nothing" (purity; two of the
  eight read no git at all, so the prose says what each does); IF-129 "serialized as sorted
  JSON" (how the identity's input is serialized; no consumer recomputes it, no test pins a
  value); IF-217 "Read-only" (purity).
- **X (false of the code; dropped)**: IF-126 "the stamp ... degrades to empty strings off a
  checkout": the stamp read gives no entry for a registry no commit answers for, so off a
  checkout it returns an empty list (confirmed in process: a seeded tree off git gives an
  empty list, while the single stamp gives empty strings); IF-220 "a `kept` that is not a
  sorted list of distinct ids" is refused: only a kept value that is not a row id is (as
  LLR-361 says); an unsorted or repeating kept list is not a fault, only the copy set is
  held to sorted and distinct.
- **CLARITY cuts made** (listed in the rows above): LLR-158 eleven, LLR-173 nine, LLR-361 one.
  Each is a reason, a purpose, history or how the code is arranged; no obligation is cut.
- **Brought back unchanged**: LLR-158's "a row that no reader saw is unrepresentable" is false
  of the code. `Founded` is in the spine's status vocabulary; a `Founded` row whose text is
  amended with its status standing is reported by none of the walk's readers: the amendment
  reader takes only rows reading `Accepted` on both sides (its accepted-text set leaves out
  `Founded` on purpose, as a computed rung), the acceptance-act reader sees no crossing into
  a claim, and the drafted-row reader only drafted rows. Likewise a row moved between
  `Accepted` and `Founded` with its text moved. The proposal: narrow the clause ("a row
  reading Drafted or Accepted that no reader saw is unrepresentable"), or have the amendment
  reader take `Founded` rows too (a code change). Found-not-fixed until ruled.
- **No E row is touched**: the E clauses quote LLR-278, LLR-534, LLR-565, LLR-245, LLR-178,
  LLR-257 and LLR-173 as they stand.
- **Found, not fixed**: `staged_acceptance_acts`' docstring says the reader "does not itself
  cross the IF-091 seam, and the seam does not declare that it does", while IF-091's old body
  listed it; the new form leaves it out (it is read only inside the merge slot's call), so
  the docstring becomes true. LLR-278, which the E quotes read, names code (four functions);
  it is not touched here.
- **Pins**: none. No test pins these bodies' prose or a line of either script, neither script
  builds its help from its docstring, and the bodies have no twin. The tests reading the two
  modules' docstrings read only their `Contracts:` lines, which do not move. The tags on
  four existing tests (two in `tests/test_intake.py`, one in
  `tests/test_integrate_admission.py`, one in `tests/test_baseline_snapshot.py`) regenerate
  TC-153's and TC-400's generated evidence cells.

## 10. Group 9: observations and retirement

### 10.1 The bodies

#### IF-214 (file, CMP-006; LLR-234) in `project-trajectory/scripts/kitlib/observation.py`

Old body:

    the observation record, as a file and as a call.
    One TOML file per result under `OBSERVATIONS_DIR`, named
    `record_name(tc, observed_at)`, holding exactly the `FIELDS` as strings:
    `tc`, `outcome` (one of `OUTCOMES`), `observed_at` and `expires` (the
    canonical `YYYY-MM-DDTHH:MM:SSZ`, `expires` not earlier, which
    `parse_utc(text)` reads to an aware datetime or None), `provenance`
    (non-blank) and `judged` (the inputs digest, `""` for a case declaring no
    inputs). `render(record)` writes one and `write_atomic(path, text)` puts
    it in place; `problem(text, name=None)` names why a text is not a record,
    judging the file `name` against `record_name` when one is given, and
    `parse(text, name=None)` returns the record or None. `read_files(root)` returns
    `{name: text}` for every `*.toml` file in the directory whose name does not
    start with a dot, `read_records(root, files=None)` the parsed records of
    those files whose names are their own, each carrying its `file` name, and `latest(records, tc)` the
    newest by `observed_at`. No reader raises on a bad file; an absent
    directory reads as no records.

New form (the generated cell, joined): the observation records: one TOML file per result, named by its test case's id and its observation instant in UTC with the colons removed, holding exactly six text keys: tc, outcome (pass or fail), observed_at and expires (each the canonical UTC instant YYYY-MM-DDTHH:MM:SSZ), provenance and judged (an inputs digest)

| Clause | Class | Disposition |
|---|---|---|
| "the observation record, as a file and as a call." | C | leaves the body; what the seam is |
| "One TOML file per result" | F | stays: the form |
| "under `OBSERVATIONS_DIR`," | B | M, LLR-234: "One TOML file per record in the observations directory beside the test-case registry" |
| "named `record_name(tc, observed_at)`," | F | stays: the form; the name's scheme stays in the form, in words (its case's id and its instant, colon-free); the call that builds it is named in the docstring prose |
| "holding exactly the `FIELDS` as strings: `tc`, `outcome` (one of `OUTCOMES`), `observed_at` and `expires` (the canonical `YYYY-MM-DDTHH:MM:SSZ`," | F | stays: the form |
| "`expires` not earlier," | B | M, LLR-234: "the expiry is not earlier than the observation" |
| "which `parse_utc(text)` reads to an aware datetime or None)," | S | a binding name: docstring prose outside the body; the instant parser's name and answer |
| "`provenance`" | F | stays: the form |
| "(non-blank)" | B | M, LLR-234: "the provenance is non-empty after trimming" |
| "and `judged`" | F | stays: the form |
| "(the inputs digest, `""` for a case declaring no inputs)." | B | M, LLR-234: "the judged digest is the inputs digest, the empty string for a test case declaring no inputs" |
| "`render(record)` writes one and `write_atomic(path, text)` puts it in place;" | S | a binding name: docstring prose outside the body; the renderer's and the atomic write's names (the write is IF-315's form) |
| "`problem(text, name=None)` names why a text is not a record," | B | M, LLR-234: "The reason a text is not a record, a wrong name included, is stated" |
| "judging the file `name` against `record_name` when one is given," | B | M, LLR-234: "a file read from the directory is a record only under the name its own test case and instant give it" |
| "and `parse(text, name=None)` returns the record or None." | B | M, LLR-234: "A text is a record only when every field is present" |
| "`read_files(root)` returns `{name: text}` for every `*.toml` file in the directory" | B | A-N, LLR-234 gains "The directory reader reads only the directory's TOML files"; driven by `tests/test_observation_record.py::test_the_directory_reader_reads_only_its_toml_files`; the reader globs every file, not only the TOML ones |
| "whose name does not start with a dot," | B | M, LLR-234: "never one whose name starts with a dot" |
| "`read_records(root, files=None)` the parsed records of those files whose names are their own," | B | M, LLR-234: "a file read from the directory is a record only under the name its own test case and instant give it" |
| "each carrying its `file` name," | B | M, LLR-234: "each record read carries the name of its file" |
| "and `latest(records, tc)` the newest by `observed_at`." | B | M, LLR-234: "The latest record of a test case is its newest by observation instant" |
| "No reader raises on a bad file;" | B | M, LLR-234: "no reader raises on a file that is not a record" |
| "an absent directory reads as no records." | B | M, LLR-234: "an absent directory reads as no records" |

#### IF-315 (call, CMP-006; LLR-234) in `project-trajectory/scripts/kitlib/observation.py`

Old body:

    the atomic write, as a call any writer may make whose file
    another process can read at any moment. `write_atomic(path, text)` writes
    `text` as UTF-8 with LF line ends to a leading-dot name beside `path`,
    flushes it to disk and moves it into place with one replace, so a reader
    sees the old file or the new one and never part of either. A replace
    refused with PermissionError (Windows, while another process holds the
    target) is retried a bounded number of times and then raised. The
    temporary file is removed whenever the write fails. The caller's file
    need not be an observation record.

New form (the generated cell, joined): request: a target file's path and the text to put there; answer: nothing once the text stands under that path, or the error that stopped the write, a refused replace's permission error raised only after its bounded retries

| Clause | Class | Disposition |
|---|---|---|
| "the atomic write, as a call any writer may make whose file another process can read at any moment." | C | leaves the body; what the seam is and who calls it |
| "`write_atomic(path, text)`" | S | a binding name: docstring prose outside the body; the call's name and parameters |
| "writes `text` as UTF-8 with LF line ends" | B | M, LLR-234: "it writes the text as UTF-8 with LF line ends" |
| "to a leading-dot name beside `path`," | B | M, LLR-234: "to that temporary name beside the target" |
| "flushes it to disk" | B | A-N, LLR-234 gains "flushes it to disk and only then puts it in place with one replace"; driven by `tests/test_observation_record.py::test_the_write_flushes_the_text_under_a_leading_dot_name_before_its_one_replace`; the flush to disk removed; and the temporary name written without its leading dot |
| "and moves it into place with one replace," | B | M, LLR-234: "puts it in place with one replace" |
| "so a reader sees the old file or the new one and never part of either." | B | M, LLR-234: "so a reader sees the old file or the new one" |
| "A replace refused with PermissionError (Windows, while another process holds the target) is retried a bounded number of times and then raised." | B | M, LLR-234: "a replace refused with a permission error, as Windows refuses one while another process holds the target, is retried a bounded number of times and then raised" |
| "The temporary file is removed whenever the write fails." | B | M, LLR-234: "the temporary file is removed whenever the write fails" |
| "The caller's file need not be an observation record." | B | M, LLR-234: "The atomic write judges nothing about the text it is given" |

#### IF-215 (cli, CMP-006; LLR-235) in `project-trajectory/scripts/record_observation.py`

Old body:

    the observation writer, as a command and as a call.
    `record_observation.py --tc <id> --outcome pass|fail --by <provenance>
    [--expires <canonical UTC>] [--root <dir>]` writes one record under
    `docs/test/observations/` through `kitlib.observation.write_atomic` and
    exits 0, or prints a line starting `record_observation: REFUSED` to stderr,
    writes nothing and exits nonzero. It reads the test-case registry through
    the carrier and never writes it. `inputs_digest(root, inputs, links=None)`
    is the digest a record's `judged` is compared with to decide whether it is
    current (`links`: the paths git records as links, read from the index when
    not given):
    `""` for no inputs, else `sha256:<hex>` over each input in declared order
    as its name, NUL, the SHA-256 of its LF-normalized bytes (a directory as
    the fold of its files, a missing path or a link as `(absent)`, a link inside
    a directory contributing nothing (`is_link`, the one link predicate), a
    path outside the repository as `(outside the repository)`, never read),
    and newline, with a
    registry row id (`<PREFIX>-<digits>` of any tier a registry holds: the
    carrier's tiers, the needs, the work items and the registry CSVs) digested
    as that row's cells as its reader reads them, `(absent)` when the tier
    holds no such row. And
    `evidence_inputs(root, das, bifs, framed=None)` is the checker's read of
    everything judging the records needs, returned as the keyword arguments of
    `assumption_rules.observation_evidence_findings`: `records`, `raw_files`
    and `views`.

New form (the generated cell, joined): --tc <test case id> --outcome pass|fail --by <provenance> [--expires <canonical UTC instant>] [--root <repository root>] · 0 written · 1 refused; and two calls: the inputs digest (request: a repository root, a case's declared inputs and optionally the paths git records as links; answer: the empty text, or sha256: and a hex digest) and the evidence read (request: a repository root, the assumptions, the frame's boundary crossings and optionally whether a crossing counts as declared; answer: the record files' texts by name, the records they parse to, and an acceptance view per assumption carrying an accepted risk where a crossing is declared)

| Clause | Class | Disposition |
|---|---|---|
| "the observation writer, as a command and as a call." | C | leaves the body; what the seam is |
| "`record_observation.py --tc <id> --outcome pass\|fail --by <provenance> [--expires <canonical UTC>] [--root <dir>]`" | F | stays: the form; the argument grammar; the script's file name leaves the form |
| "writes one record" | B | M, LLR-235: "The writer puts the record in place" |
| "under `docs/test/observations/`" | B | E, LLR-234: "One TOML file per record in the observations directory beside the test-case registry" |
| "through `kitlib.observation.write_atomic`" | B | M, LLR-235: "through the record's atomic write" |
| "and exits 0," | B | M, LLR-235: "exits 0" |
| "or prints a line starting `record_observation: REFUSED` to stderr," | B | M, LLR-235: "Each refusal prints one line on standard error that opens with the writer's name and the word REFUSED" |
| "writes nothing and exits nonzero." | B | M, LLR-235: "writes nothing and exits 1" |
| "It reads the test-case registry" | B | M, LLR-235: "It resolves the test case from the registry" |
| "through the carrier" | C | leaves the body; the reader it reads through; a mechanism |
| "and never writes it." | B | M, LLR-235: "never opens the test-case registry for writing" |
| "`inputs_digest(root, inputs, links=None)`" | S | a binding name: docstring prose outside the body; the digest call's name and parameters |
| "is the digest a record's `judged` is compared with to decide whether it is current" | C | leaves the body; what its callers do with it; the currency judgement is theirs |
| "(`links`: the paths git records as links," | F | stays: the form; the optional link set, in the digest call's request |
| "read from the index when not given):" | B | A-N, LLR-235 gains "a link, which is a path git records as one whatever the checkout wrote in its place"; driven by `tests/test_rejudge.py::test_a_path_git_records_as_a_link_is_a_link_whatever_the_checkout_wrote`; the default link set taken as empty instead of read from the index |
| "`""` for no inputs," | B | M, LLR-235: "the empty string for a case declaring none" |
| "else `sha256:<hex>`" | F | stays: the form; the digest's text, in the digest call's answer |
| "over each input in declared order as its name, NUL, the SHA-256 of its LF-normalized bytes" | B | M, LLR-235: "a fold of each declared input in declared order as its name, a NUL, the SHA-256 of its LF-normalized bytes" |
| "(a directory as the fold of its files," | B | M, LLR-235: "a declared directory folding each file under it by its relative name" |
| "a missing path" | B | A-N, LLR-235 gains "a fixed token standing for a row the tier does not hold and for a declared path that names nothing"; driven by `tests/test_observation_writer.py::test_a_declared_path_naming_nothing_digests_as_the_fixed_token_until_it_exists`; a path naming nothing digests as another token than a row no registry holds |
| "or a link as `(absent)`," | B | M, LLR-235: "are never read, so a change to a link's target or to that path moves nothing" |
| "a link inside a directory contributing nothing" | B | M, LLR-235: "or anything reached through one" |
| "(`is_link`, the one link predicate)," | S | a binding name: docstring prose outside the body; the link predicate's name |
| "a path outside the repository as `(outside the repository)`, never read)," | B | M, LLR-235: "and a path outside the repository are never read" |
| "and newline," | B | A-T, LLR-235 gains "the SHA-256 of its LF-normalized bytes and a newline"; driven by `tests/test_observation_writer.py::test_every_registry_tiers_row_id_is_digested_from_that_rows_cells`; the test recomputes the fold of one entry, its name, a NUL, its value and a newline, byte for byte |
| "with a registry row id (`<PREFIX>-<digits>` of any tier a registry holds: the carrier's tiers, the needs, the work items and the registry CSVs) digested as that row's cells as its reader reads them," | B | M, LLR-235: "a registry row id of any tier a registry holds, the needs and the work items included, is digested as that row's cells as its reader reads them" |
| "`(absent)` when the tier holds no such row." | B | M, LLR-235: "a fixed token standing for a row the tier does not hold" |
| "And `evidence_inputs(root, das, bifs, framed=None)`" | S | a binding name: docstring prose outside the body; the evidence read's name and parameters |
| "is the checker's read of everything judging the records needs," | C | leaves the body; who calls it and why |
| "returned as the keyword arguments of `assumption_rules.observation_evidence_findings`:" | S | a binding name: docstring prose outside the body; the rule its answer is handed to |
| "`records`, `raw_files` and `views`." | F | stays: the form; the evidence read's answer, in words |

#### IF-257 (file, CMP-006; LLR-286) in `project-trajectory/scripts/retire.py`

Old body:

    the retirement records, as files. `docs/log.d/retired/<ID>.md`,
    one per retired SN, SR, LLR or TC row: a `+++` TOML front matter holding
    exactly `id` (the file's own name), `date` (a real YYYY-MM-DD date),
    `successor` (a spine id, or empty) and `reason` (non-blank), and nothing
    after the closing fence; a record is never rewritten.
    `docs/log.d/retired/before-the-record.toml`: one optional key per tier, its
    value the ids spent before the record began as comma-separated numbers and
    `a-b` ranges. `retirement_findings(root)` and `records(root)` are the
    readers' calls: advisory lines for the checker, and `{id, date, successor,
    reason, commit}` per readable record, in tier then number order, for the
    dashboard, `commit` being `unknown` where git cannot name a landing commit
    with a parent; `recorded_at(root, rev)` the ids a git tree holds a record
    file for, `{(space, number): relpath}`, for the landing check.

New form (the generated cell, joined): the retirement records: one Markdown file per retired stakeholder-need, system-requirement, design or test-case row, named by its id, holding a +++ TOML front matter of exactly four text keys, id, date, successor and reason, and nothing after its closing fence; and the census beside them: TOML, one optional text key per spine tier, its value comma-separated numbers and low-high ranges

| Clause | Class | Disposition |
|---|---|---|
| "the retirement records, as files." | C | leaves the body; what the seam is |
| "`docs/log.d/retired/<ID>.md`, one per retired SN, SR, LLR or TC row:" | F | stays: the form; the artifact by its class and its name's scheme; the directory's path leaves the form |
| "a `+++` TOML front matter holding exactly `id`" | F | stays: the form |
| "(the file's own name)," | B | M, LLR-286: "whose id is not its file name" |
| "`date`" | F | stays: the form |
| "(a real YYYY-MM-DD date)," | B | M, LLR-286: "whose date is not a real YYYY-MM-DD date" |
| "`successor`" | F | stays: the form |
| "(a spine id, or empty)" | B | M, LLR-286: "whose successor is not a spine id" |
| "and `reason`" | F | stays: the form |
| "(non-blank)," | B | M, LLR-286: "whose reason is blank" |
| "and nothing after the closing fence;" | F | stays: the form |
| "a record is never rewritten." | B | M, LLR-286: "the id has no record file in the retirement-record directory yet" |
| "`docs/log.d/retired/before-the-record.toml`: one optional key per tier, its value" | F | stays: the form; the census by its class; its path leaves the form |
| "the ids spent before the record began" | B | M, LLR-286: "holding per tier the ids at or below the tier's watermark mark that are neither live nor recorded" |
| "as comma-separated numbers and `a-b` ranges." | F | stays: the form |
| "`retirement_findings(root)` and `records(root)` are the readers' calls:" | S | a binding name: docstring prose outside the body; the readers' names |
| "advisory lines for the checker," | B | M, LLR-286: "which the traceability check prints as advisories and counts in no exit code" |
| "and `{id, date, successor, reason, commit}` per readable record, in tier then number order," | B | M, LLR-286: "The record listing gives each readable record in tier then number order with its landing commit's short hash as the deleting commit" |
| "for the dashboard," | C | leaves the body; who calls it |
| "`commit` being `unknown` where git cannot name a landing commit with a parent;" | B | M, LLR-286: "or unknown when the record has not landed or its landing commit has no parent" |
| "`recorded_at(root, rev)`" | S | a binding name: docstring prose outside the body; the tree reader's name |
| "the ids a git tree holds a record file for, `{(space, number): relpath}`, for the landing check." | B | E, LLR-363: "An added identity that a retirement record in the landing tree or its parent names is refused, naming the identity and the record" |

#### IF-258 (cli, CMP-006; LLR-286) in `project-trajectory/scripts/retire.py`

Old body:

    the retirement command's arm and its exit protocol.
    `retire.py <ID> --reason <text> [--successor <ID>] [--date <YYYY-MM-DD>]
    [--root <dir>]` deletes the row's table from its registry and writes its
    record; `retire.py --seed [--exclude ID[,ID...]] [--replace] [--root <dir>]`
    writes the census, an excluded id (`ID` or `ID..N`) never declared, and
    refuses an existing census unless `--replace` is given and it has not
    landed. Exit 0 with one `retire:` line on stdout, or exit 1 with one line
    starting `retire: REFUSED` on stderr and nothing written; argparse's own
    usage errors exit 2.

New form (the generated cell, joined): <id> --reason <text> [--successor <id>] [--date <YYYY-MM-DD>] [--root <directory>], or --seed [--exclude <id or id..N>[,<id or id..N>...]] [--replace] [--root <directory>] · 0 done · 1 refused · 2 usage

| Clause | Class | Disposition |
|---|---|---|
| "the retirement command's arm and its exit protocol." | C | leaves the body; what the seam is |
| "`retire.py <ID> --reason <text> [--successor <ID>] [--date <YYYY-MM-DD>] [--root <dir>]`" | F | stays: the form; the argument grammar; the script's file name leaves the form |
| "deletes the row's table from its registry" | B | M, LLR-286: "The row is cut from its registry's text, its table from its header line to the next table header" |
| "and writes its record;" | B | M, LLR-286: "The record is then created exclusively and the registry rewritten" |
| "`retire.py --seed [--exclude ID[,ID...]] [--replace] [--root <dir>]`" | F | stays: the form |
| "writes the census," | B | M, LLR-286: "The census seed writes the census file in the retirement-record directory" |
| "an excluded id" | B | M, LLR-286: "never naming an id its exclusion list names (an id, or an id with a run to a later number, comma-separated; a malformed or backwards entry refused)" |
| "(`ID` or `ID..N`)" | F | stays: the form; the exclusion's grammar |
| "never declared," | B | M, LLR-286: "never naming an id its exclusion list names" |
| "and refuses an existing census unless `--replace` is given and it has not landed." | B | M, LLR-286: "refuses when the census exists unless a replacement is asked for, refusing the replacement too once the census has landed in the checkout's history" |
| "Exit 0 with one `retire:` line on stdout," | B | M, LLR-286: "otherwise it prints one line starting retire: on standard output and exits 0" |
| "or exit 1 with one line starting `retire: REFUSED` on stderr and nothing written;" | B | M, LLR-286: "it prints one line starting retire: REFUSED on standard error, writes nothing and exits 1" |
| "argparse's own usage errors exit 2." | B | M, LLR-286: "a command line it cannot parse is a usage error and exits 2" |

### 10.2 Group 9's rows and cases

**LLR-234** (CLARITY; detail 2,189 to 2,199 characters: over 2,000). Gains two
clauses from IF-214's and IF-315's bodies: "The directory reader reads only the
directory's TOML files" (the existing dot-file sentence now reads "and never
one whose name starts with a dot"), and the atomic write "flushes it to disk
and only then puts it in place with one replace". One clause is cut as
CLARITY: "so records written on different lanes never collide", a statement of
purpose (the naming it explains stays, and is driven). Clause to test (TC-229;
`tests/test_observation_record.py` module-tagged):

| Clause | Test |
|---|---|
| the format, the strict reader and the atomic write live in one module of the shared helper package | every test of `tests/test_observation_record.py` reads all three from that one module (`import kitlib.observation`) |
| which imports no sibling script, only the standard library and the package's own modules | `test_the_record_module_imports_only_the_standard_library_and_its_package` |
| one TOML file per record in the observations directory beside the test-case registry | `test_the_record_declares_its_six_fields_and_two_outcomes` (the directory) |
| named by its case's id and its UTC instant, colons removed | `test_the_record_name_carries_the_case_and_a_colon_free_utc_instant` |
| six fields, each written as text | `test_the_record_declares_its_six_fields_and_two_outcomes`; `test_a_record_with_every_field_round_trips`; `test_a_bare_toml_datetime_is_not_the_canonical_form` (a field not written as text) |
| the outcome is pass or fail | `test_an_outcome_outside_pass_and_fail_parses_to_nothing`; `test_both_outcomes_parse` |
| the judged digest is the inputs digest, the empty string for a case declaring none | `tests/test_observation_writer.py::test_the_record_carries_the_digest_of_the_declared_inputs` (gains TC-229's tag); `test_an_empty_judged_digest_is_valid` |
| both instants read only in the canonical UTC form | `test_parse_utc_accepts_only_the_canonical_form`; `test_an_observed_at_not_in_the_canonical_utc_form_parses_to_nothing`; `test_an_expires_not_in_the_canonical_utc_form_parses_to_nothing` |
| a record only when every field is present | `test_a_record_missing_any_one_field_parses_to_nothing` |
| the expiry not earlier than the observation | `test_an_expiry_earlier_than_the_observation_parses_to_nothing`; `test_an_expiry_at_the_observation_itself_is_valid` |
| the provenance non-empty after trimming | `test_an_empty_or_whitespace_provenance_parses_to_nothing` |
| a truncated or hand-mangled file is never a result | `test_a_record_cut_off_mid_file_parses_to_nothing` |
| a record only under its own name; a whole record under another name is read but evidences nothing | `test_a_whole_record_under_any_other_name_is_never_a_result` |
| the reason a text is not a record is stated, a wrong name included | `test_the_reason_a_text_is_not_a_record_is_stated`; `test_the_name_a_record_must_carry_is_the_stated_reason` |
| each record read carries its file's name | `test_a_file_that_does_not_parse_is_read_but_is_never_a_result` |
| the directory reader reads only the directory's TOML files (new) | `test_the_directory_reader_reads_only_its_toml_files` (new) |
| and never a leading-dot file, the atomic write's temporary name | `test_a_leading_dot_file_is_never_read`; `test_the_write_flushes_the_text_under_a_leading_dot_name_before_its_one_replace` (new: the temporary name) |
| no reader raises on a file that is not a record | `test_a_file_that_does_not_parse_is_read_but_is_never_a_result` |
| an absent directory reads as no records | `test_no_directory_reads_as_no_records` |
| the atomic write judges nothing about its text, so any writer takes it | `test_the_write_takes_any_text_as_utf8_with_lf_line_ends` (a lease file's text, not a record) |
| UTF-8 with LF line ends, to that temporary name beside the target | `test_the_write_takes_any_text_as_utf8_with_lf_line_ends`; `test_the_write_flushes_the_text_under_a_leading_dot_name_before_its_one_replace` (new) |
| flushed to disk and only then put in place with one replace (new) | `test_the_write_flushes_the_text_under_a_leading_dot_name_before_its_one_replace` (new); `test_the_write_retries_a_refused_replace_and_then_succeeds` |
| a reader sees the old file or the new one | `test_the_write_flushes_the_text_under_a_leading_dot_name_before_its_one_replace` (new: the target holds its old text up to the replace, the new text after) |
| a replace refused with a permission error is retried a bounded number of times, then raised | `test_the_write_retries_a_refused_replace_and_then_succeeds`; `test_the_write_raises_after_its_bounded_retries_and_leaves_no_readable_record` |
| the temporary file removed whenever the write fails | `test_the_write_raises_after_its_bounded_retries_and_leaves_no_readable_record` |
| the latest record is the newest by observation instant | `test_latest_returns_the_newest_record_by_observation_time` |

Complete. No code name in the row (it had none).

**LLR-235** (CLARITY; detail 1,902 to 1,996). Gains three clauses from IF-215's
body: each fold entry ends in a newline ("the SHA-256 of its LF-normalized
bytes and a newline"); the fixed token also stands "for a declared path that
names nothing"; and a link "is a path git records as one whatever the checkout
wrote in its place" (the digest reads git's index for the links when no link
set is handed in). One appositive is cut as CLARITY: "the fold the stage
fingerprint uses", a statement about another component's fold; read literally
it is not exact either, since the stage fingerprint's fold also folds each
resolved file's name (the shared part, the SHA-256 of LF-normalized bytes, stays
stated and driven). Clause to test (TC-230; `tests/test_observation_writer.py`
module-tagged, and the five `tests/test_rejudge.py` nodes its evidence names,
each tagged):

| Clause | Test |
|---|---|
| one command: the case, the outcome (pass or fail), the provenance, an optional expiry and an optional repository root | `test_with_no_expiry_given_the_record_expires_after_the_cases_lifetime`; `test_an_expiry_within_the_lifetime_is_written_as_given`; `test_given_a_root_the_writer_records_there_through_the_atomic_write` (new: the root) |
| resolves the case from the registry; refuses an undeclared case or one that is not an observation case | `test_the_writer_refuses_and_writes_nothing[undeclared]`, `[the-template-example]`, `[automated]` |
| an outcome outside the pair | `test_the_writer_refuses_and_writes_nothing[outcome]` |
| a missing provenance | `test_the_writer_refuses_and_writes_nothing[no-provenance]`, `[blank-provenance]` |
| a case declaring no usable lifetime | `test_the_writer_refuses_and_writes_nothing[no-lifetime]` |
| an expiry later than the observation plus the lifetime | `test_an_expiry_later_than_the_lifetime_allows_is_refused` |
| judged by the record's own reader: a non-canonical expiry refused | `test_an_expiry_in_a_form_other_than_canonical_utc_is_refused` |
| a case declaring an input outside the repository refused, naming the input | `tests/test_rejudge.py::test_an_input_outside_the_repository_is_never_hashed` |
| each refusal: one standard-error line opening with the writer's name and REFUSED, nothing written, exit 1 | `test_the_writer_refuses_and_writes_nothing` |
| no expiry given: the observation plus the lifetime | `test_with_no_expiry_given_the_record_expires_after_the_cases_lifetime` |
| a written record carries the digest of the declared inputs | `test_the_record_carries_the_digest_of_the_declared_inputs` |
| the empty string for a case declaring none | `test_a_case_declaring_no_inputs_judges_the_empty_digest` |
| a fold in declared order: name, NUL, SHA-256 of LF-normalized bytes, and a newline (new) | `test_the_inputs_digest_ignores_line_endings_and_follows_content`; `test_the_order_of_the_declared_inputs_is_part_of_the_digest`; `test_every_registry_tiers_row_id_is_digested_from_that_rows_cells` (recomputes an entry's fold, newline included, byte for byte) |
| a declared directory folds each file under it by its relative name | `test_a_declared_directory_folds_each_file_under_it_by_its_relative_name` (new) |
| a registry row id of any tier, the needs and the work items included, digested as that row's cells | `test_every_registry_tiers_row_id_is_digested_from_that_rows_cells`; `test_a_registry_row_id_is_digested_from_that_rows_cells`; `test_the_probes_are_exactly_the_tiers_the_writer_resolves` |
| a fixed token for a row the tier does not hold | `test_every_registry_tiers_row_id_is_digested_from_that_rows_cells` (before each probe is planted) |
| and for a declared path that names nothing (new) | `test_a_declared_path_naming_nothing_digests_as_the_fixed_token_until_it_exists` (new) |
| a link, a path git records as one whatever the checkout wrote (new), or anything through one, never read | `tests/test_rejudge.py::test_a_committed_link_is_not_content`; `tests/test_rejudge.py::test_a_directory_link_to_itself_is_harmless`; `tests/test_rejudge.py::test_a_committed_symlink_leaving_the_repository_is_never_read`; `tests/test_rejudge.py::test_a_checked_out_symlink_leaving_the_repository_is_never_read`; `tests/test_rejudge.py::test_a_path_git_records_as_a_link_is_a_link_whatever_the_checkout_wrote` (new, tagged TC-230) |
| a path outside the repository never read; a change to it moves nothing | `tests/test_rejudge.py::test_an_input_outside_the_repository_is_never_hashed` |
| the record put in place through the record's atomic write, exit 0 | `test_given_a_root_the_writer_records_there_through_the_atomic_write` (new); `test_with_no_expiry_given_the_record_expires_after_the_cases_lifetime` (exit 0) |
| never opens the test-case registry for writing | every writer run through the module's runner asserts the registry's bytes unchanged (e.g. `test_the_writer_refuses_and_writes_nothing`, `test_with_no_expiry_given_the_record_expires_after_the_cases_lifetime`) |
| the scaffold ships the writer and the record's module | `test_a_fresh_scaffold_receives_the_writer_and_the_record_module` |
| the records' directory is no stage input: a sample never stales the fingerprint or the release evidence | `test_recording_a_sample_leaves_the_fingerprint_and_the_binding_unchanged` |

Complete. No code name in the row (it had none).

**LLR-286** (not amended; 3,511 characters). Every clause of IF-257's and
IF-258's bodies is form, a binding name, commentary, or M in it, but for the
tree reader's use, which is E in LLR-363 (the landing check).

**Cases amended** (text only, `method`): TC-229's, which named the instant
fields, the latest-record call and the atomic write by their code names
(`observed_at`, `expires`, `latest`, `write_atomic`), now states, in contract
words, every LLR-234 clause its tests drive: the round trip, each refusal
(missing field, cut text, outcome, non-canonical or non-text instant, early
expiry, empty provenance), the stated reason and the wrong name, the record's
name, the reads (another name, an unparseable file, the file name carried, the
leading-dot and non-TOML files never read, an absent directory), the latest
record, the empty and the writer's digest, the import rule, and the atomic
write's retries, failure, any text as UTF-8 with LF, and its leading-dot
temporary name flushed to disk before the one replace. TC-230's, which named
the lifetime cell (`max_age`), now states each refusal (the blank provenance,
the missing lifetime, the non-canonical expiry and the input outside the
repository among them) with its line and exit 1, the root and the atomic write,
the empty digest, the fold's entry and order, the directory, the path naming
nothing, the fixed token for an absent row, and the link as git records it.
TC-229's and TC-230's `expected` cells are unchanged. Neither states a clause
another row owns (TC-229's "a record the writer writes carries its case's
inputs digest" is LLR-234's "the judged digest is the inputs digest").

### 10.3 Group 9's new tests, red first

Each new test passed against the tree, then failed against a one-line breakage of the code it
drives (one byte-exact replace, the module's bytecode cleared, one test by node id, the source
restored in the same process):

| Breakage | Test | Failing assertion | Result |
|---|---|---|---|
| the atomic write no longer flushes the text to disk before its replace | `test_the_write_flushes_the_text_under_a_leading_dot_name_before_its_one_replace` | `assert [('replaced',...ld record\n')] == ['flushed', (...ld record\n')]` | 1 failed in 0.30s |
| the atomic write's temporary name loses its leading dot | `test_the_write_flushes_the_text_under_a_leading_dot_name_before_its_one_replace` | `assert ['flushed', (...ld record\n')] == ['flushed', (...ld record\n')]` | 1 failed in 0.35s |
| the directory reader reads every file, not only the TOML ones | `test_the_directory_reader_reads_only_its_toml_files` | `AssertionError: assert ['notes.md', ...T101500Z.txt'] == ['TC-001.2026...101500Z.toml']` | 1 failed in 0.28s |
| the writer ignores the repository root it is given | `test_given_a_root_the_writer_records_there_through_the_atomic_write` | `SystemExit: record_observation: REFUSED — TC-002 is not a declared test case. Nothing was written.` | 1 failed in 9.02s |
| the writer writes the record directly, not through the atomic write | `test_given_a_root_the_writer_records_there_through_the_atomic_write` | `AssertionError: assert [] == [WindowsPath(...32636Z.toml')]` | 1 failed in 8.61s |
| a directory input folds its files' contents without their relative names | `test_a_declared_directory_folds_each_file_under_it_by_its_relative_name` | `AssertionError: assert 'sha256:cc3184c81b040cf497810faf86b2a97333315f879781c8ec27e7b47963902b3c' != 'sha256:cc3184c81b040cf497810faf86b2a97333315f8797` | 1 failed in 8.62s |
| a declared path naming nothing digests as another token | `test_a_declared_path_naming_nothing_digests_as_the_fixed_token_until_it_exists` | `AssertionError: assert 'sha256:375b5...e6aac3ae08b54' == 'sha256:b9f96...c956e7b0bed05'` | 1 failed in 8.72s |
| with no link set handed in, the digest takes none instead of reading git's index | `test_a_path_git_records_as_a_link_is_a_link_whatever_the_checkout_wrote` | `AssertionError: assert 'sha256:6d9c9...84108cd02419e' == 'sha256:7372e...8aa4be06f7542'` | 1 failed in 2.81s |
<!-- fig: cmd="brk.py (a scratch runner outside the repository): one byte-exact replace per row, one pytest node, restore" rev="the worktree ahead of the group 9 commit" -->

### 10.4 Group 9's items for the coordinator

- **D7 proposals**: none.
- **X clauses**: none.
- **CLARITY cuts made**: LLR-234 "so records written on different lanes never
  collide" (a purpose); LLR-235 "the fold the stage fingerprint uses" (a
  statement about another component's fold, not exact read literally: the stage
  fingerprint also folds each resolved file's name).
- **Obligations brought back unchanged**: none.
- **E rows**: IF-215's "under the observations directory" is E in LLR-234 (the
  same group); IF-257's tree reader "for the landing check" is E in LLR-363
  (group 3's row; quoted, not amended).
- **A tag on an existing test**: `tests/test_observation_writer.py::test_the_record_carries_the_digest_of_the_declared_inputs`
  gains TC-229's tag (it drives LLR-234's "the judged digest is the inputs
  digest"; its module is tagged TC-230 and TC-231, and levels union).
- **Pins**: none found. No test pins these bodies' prose (searched `tests/` for
  each body's phrases and the `Contract IF-...` openers); the line-number pin
  (`tests/test_generated_newlines.py`) pins `gen_open_items.py` alone. Both
  `record_observation.py` and `retire.py` build `--help` from their module
  docstring, so their help text changes with the bodies; the one test reading
  the writer's help (`test_a_fresh_scaffold_receives_the_writer_and_the_record_module`)
  reads the usage line's flags only. No body here has a template or
  dogfood-synced twin.
- **Found, not fixed**: none.

## 11. The counts

| What | Count |
|---|---:|
| bodies migrated | 96 |
| clauses classed | 1240 |
| F (form, stays) | 218 |
| S (a binding name, docstring prose) | 146 |
| C (commentary, leaves) | 218 |
| B (behaviour) | 658 |
| B: M (the constraining row states it) | 451 |
| B: E (another row states it) | 117 |
| B: A-T (added; an existing test drives it) | 22 |
| B: A-N (added; a new test, red first) | 26 |
| B: X (false of the code; dropped, sections 19 and 22) | 15 |
| B: D7 (docstring exceptions granted, sections 17 and 22) | 23 |
| B: brought back, kept as docstring prose pending slice 4 (sections 18.1 and 22) | 4 |
| design rows amended (all `Accepted`, text only) | 22 |
| system requirements amended | 0 |
| test cases with text amended (all `Accepted`) | 22 |
| test cases whose generated evidence alone moved | 0 |
| new tests | 49 |
| existing tests gaining a case's tag | 39 |
| test fixtures re-pinned to the generated cells (section 4.4) | 4 modules, 9 tests |
<!-- fig: derived="stats3.py and closing3.py (scratch drivers) over the nine data modules this record's tables are rendered from, and git diff 57a7cbd72 over tests/ and the registries" -->

Slice 3's behavioural clauses fall 69% M, 18% E, 7% A (3% A-T, 4% A-N), 2%
X and 4% D7 or brought back, against slice 2's 49% M, 18% E, 28% A, 2% X and
3% D7 and the plan's sample (60% M, 16% E, 24% A). The M share is high
because WI-1024 stated CMP-006's rows closely (LLR-166 alone matches 58 of
group 1's 72 behavioural clauses) and because many of the bodies describe a
requestor's use of a seam, which is commentary or another row's (E). Of the
55 constraining rows, 21 gain text (LLR-239 among them, which also states a
group 7 clause), and one E row, LLR-236, beside them: 22 rows to a sitting,
against the plan's estimate of about 48 for slice 3.

## 12. The mechanical checks (plan 3.6)

Run over each group's package before its commit, and over the whole slice at
its tip (`check3.py`, a scratch driver outside the repository, reading the
tree through `contract_home.effective_contracts`,
`contract_home.call_form_findings`, `gen_arch_map.defined_names` and
`tomllib`):

| Check | Result at the tip |
|---|---|
| no file path and no requirement, design, test, interface, work-item or open-item id or date in any of the 96 forms | 0 findings |
| every crossing `call` form (54) passes the grammar and names no defined name written as code; the 8 internal `call` forms take the same shape (D10) | 0 findings |
| every slice 3 cell is the generated form (byte-equal to the reader's form) | 96 of 96 current |
| every touched row's and case's text (22 design rows, 22 cases) passes the code-name scan | 0 findings |
| every M and E quote is a substring of its row's current text | 569 quotes, 0 missing |
| every A clause's text is in its row | 39 texts, 0 missing (the other A clauses point to a sentence another clause added) |
| every A clause's test exists and is named by a case verifying its row (module tag, function tag or evidence) | 0 missing |
| every touched row's clause-to-test table | complete in its group's section but for the clauses section 18.1 brings back (LLR-058's "protected", LLR-158's "unrepresentable") |
| the interface advisories over the whole registry, filtered to slice 3's 96 interfaces | 0 of 191 call-form advisories, 0 of 67 stale cells |
| the requirement-form rules (vague and open-ended words) over every design row and case | 0 findings after the closing commit's fix to TC-001 and TC-002 (section 19, item 13) |
<!-- fig: cmd="check3.py G1 G2 G3 G4 G5 G6 G9 G7 G8 --applied, and contract_home.interface_form_advisories filtered to the 96 (scratch drivers outside the repository)" rev="the worktree at the slice's tip" -->

## 13. Rows amended

Each is `Accepted`, amended in its `detail`, text only; each drifts and is owed to a sitting. MEANING marks a row whose existing text was corrected to the code as well as extended; CLARITY a row extended with clauses its tests already held or now hold, or cut of a purpose, rationale, history or fact about this repository (section 18.3). Sizes are the `detail` cell's characters, base to tip.

| Row | Bodies (group) | Kind | Size |
|---|---|---|---:|
| LLR-001 | IF-001, IF-089, IF-145, IF-146, IF-166 (3) | CLARITY; MEANING by review round 1 (section 22.8) | 1,966 to 2,577 |
| LLR-002 | IF-042, IF-145 (3) | CLARITY | 648 to 795 |
| LLR-023 | IF-010, IF-025, IF-150 (6) | CLARITY | 1,714 to 1,648 |
| LLR-034 | IF-009 (5) | CLARITY | 771 to 1,032 |
| LLR-058 | IF-054, IF-071, IF-085, IF-171, IF-172, IF-176 (4) | CLARITY; MEANING by the coordinator's ruling (section 22) | 1,857 to 2,207 |
| LLR-069 | IF-057, IF-060, IF-152, IF-153 (6) | CLARITY | 2,424 to 2,452 |
| LLR-158 | IF-091, IF-129 (8) | CLARITY; MEANING by the coordinator's ruling (section 22) | 5,175 to 4,584 |
| LLR-173 | IF-123, IF-124, IF-125 (8) | CLARITY | 3,150 to 2,719 |
| LLR-205 | IF-314 (7) | MEANING (looser on four classes, not three) | 1,177 to 1,120 |
| LLR-219 | IF-190 (7) | CLARITY | 1,058 to 1,122 |
| LLR-233 | IF-200 (7) | CLARITY | 1,743 to 1,744 |
| LLR-234 | IF-214, IF-315 (9) | CLARITY | 2,189 to 2,199 |
| LLR-235 | IF-215 (9) | CLARITY | 1,902 to 1,996 |
| LLR-236 | IF-216's record clause (7, an E row) | CLARITY | 506 to 615 |
| LLR-238 | IF-216 (7) | CLARITY | 618 to 723 |
| LLR-239 | IF-217 (8); IF-216's risk clause (7) | CLARITY | 2,081 to 2,119 |
| LLR-250 | IF-208 (7) | CLARITY | 782 to 851 |
| LLR-252 | IF-208 (7) | CLARITY | 526 to 492 |
| LLR-361 | IF-220 (8) | CLARITY | 1,139 to 1,247 |
| LLR-362 | IF-101 (3) | CLARITY | 1,055 to 1,608 |
| LLR-534 | IF-220 (8) | CLARITY | 1,169 to 1,255 |
| LLR-565 | IF-075 (3) | CLARITY | 2,035 to 2,067 |

**Over 2,000 characters**: LLR-158 (4,584), LLR-173 (2,719), LLR-001 (2,577), LLR-069 (2,452), LLR-058 (2,207), LLR-234 (2,199), LLR-239 (2,119), LLR-565 (2,067).
The constraining rows the slice did **not** amend (every clause of their bodies M, E, F, S, C, X or D7, or A in another row): LLR-035, LLR-071, LLR-078, LLR-136, LLR-160, LLR-165, LLR-166, LLR-183, LLR-186, LLR-213, LLR-223, LLR-240, LLR-243, LLR-244, LLR-245, LLR-249, LLR-263, LLR-271, LLR-273, LLR-274, LLR-286, LLR-288, LLR-299, LLR-359, LLR-363, LLR-365, LLR-367, LLR-369, LLR-388, LLR-393, LLR-397, LLR-407, LLR-526, LLR-531. No system requirement is amended: no row the slice corrected to the code had a parent stating the old behaviour (LLR-205's parents, SR-017 and SR-176, state no count).

**Hat-Refs.** The trajectory check warns, for each amended row, that its `detail` moved while its `Hat-Refs` stayed put. Each is left deliberately, as in slice 2: every amendment states behaviour of a surface the row already constrained (or, for LLR-236 and LLR-239, a check the row already owned), so no perspective is gained or lost; the sitting reads the hats with the row.

## 14. Test cases amended

All `Accepted`, text only (`method`, `expected`), each owed to the sitting with its rows: TC-001, TC-002, TC-023, TC-037, TC-058, TC-069, TC-153, TC-167, TC-201, TC-217, TC-228, TC-229, TC-230, TC-231, TC-233, TC-234, TC-244, TC-246, TC-400, TC-401, TC-633, TC-664. Each now states every clause its row gained that its tests drive; where a case named code (a file, a flag, a function, a test name, a record key), the name is scrubbed. No case states a clause another row owns. Their generated `evidence` cells follow the test tags (no act owed for a generated cell).

## 15. Acts owed

For automated adjudication, each amended accepted row, by id and cell:

- **design rows, `detail`**: LLR-001, LLR-002, LLR-023, LLR-034, LLR-058, LLR-069, LLR-158, LLR-173, LLR-205, LLR-219, LLR-233, LLR-234, LLR-235, LLR-236, LLR-238, LLR-239, LLR-250, LLR-252, LLR-361, LLR-362, LLR-534, LLR-565 (22 rows).
- **system requirements**: none.
- **test cases, `method` and `expected`**: the 22 of section 14.
- **interface rows, `data`**: IF-312, the one `Accepted` interface row, whose cell is now its body's generated form (group 2), owed to the acceptance record like any amendment; the other 95 slice 3 rows are `Drafted`.

No status was moved, no id minted, no snapshot taken.

## 16. The tests run

Per group, before its commit, the modules importing a changed module (by import, by the suite's script loader or by file name), the modules holding the tests tagged with each touched case, and the line-pin, prose-pin, layer, size, complexity, sync, contract and interface modules (builder rule 5), `-n 6`, `--basetemp` outside the repository:

- group 1: 45 modules: `1947 passed, 2 skipped, 16 warnings in 1280.29s (0:21:20)`
- group 2: 48 modules: `1841 passed, 1 skipped in 853.67s (0:14:13)`
- group 3: 105 modules: `9 failed, 3857 passed, 3 skipped, 16 warnings in 3438.10s (0:57:18)`; the nine (IF-001 cell fixtures) re-pinned: `9 passed in 22.15s`; the four edited modules whole: `303 passed in 851.73s (0:14:11)`
- group 4: 143 modules: `4888 passed, 3 skipped, 15 warnings in 4470.01s (1:14:30)`
- group 5: 63 modules: `2585 passed, 1 skipped in 1640.09s (0:27:20)`
- group 6: 29 modules: `1179 passed, 1 skipped, 15 warnings in 470.87s (0:07:50)`
- group 7: 29 modules: `1243 passed, 2 skipped, 15 warnings in 1422.14s (0:23:42)`
- group 8: 46 modules: `2066 passed, 1 skipped in 2533.70s (0:42:13)`
- group 9: 24 modules: `1155 passed, 1 skipped in 964.55s (0:16:04)`
<!-- fig: cmd="python -m pytest -q -n 6 <each group's modules, listed by imp3.py>" rev="the worktree ahead of each group's commit" -->

**The closing run** (builder rule 5's set over the whole slice, with the
closing commit's changes in the tree): 177 modules, the union of the nine
groups' sets and the RESYNC pack's tests, `-n 6`: `1 failed, 5843 passed, 4 skipped, 15 warnings in 5286.37s (1:28:06)`. The one failure, `tests/test_derive_stage.py::test_this_repo_s_committed_stage_is_current`, read the derived stage record's fingerprint against the tree: the closing commit's rewording of TC-001 and TC-002 (section 19, item 13) had moved the registries after the last regeneration. The trunk step's regeneration (builder rule 6), which the closing commit carries, rewrote the record; the module then `32 passed in 39.83s`.

**The traceability and trajectory checks at the tip**, with the closing
commit's changes in the tree:

- `trace.py --root . --strict`: exit 0. The coverage line: `interface
  coverage: 239 interface(s): 239 through a constraining design row, 0
  through a constraining requirement, 0 through a naming test case, 0 by
  observation alone, 0 unreached`. The two cut lines: `... +181 more
  call-form advisory(ies) in the report (191 in all)` (502 at the base, slice
  2's tip: 311 fewer, every advisory on a slice 3 interface gone) and `...
  +57 more stale form cell(s) in the report (67 in all)` (163 at the base: 96
  fewer, one per slice 3 body). Of the 191 and the 67, none is on a slice 3
  interface (section 12). `Traceability: SN=31 SR=141 LLR=382 TC=459
  orphans=0 integrity=0 verified-mechanized=134 verified-demonstrated=7
  verified-vouched=0 drafts=8 budgets=4 budget-findings=0 components=4
  component-findings=0 interfaces=239 interface-findings=0 ac-advisories=1
  paraphrase-advisories=1.` Before the closing commit's fix to TC-001's and
  TC-002's wording it exited 1 on two requirement-form findings (section 19,
  item 13).
- `check_trajectory.py --root . --strict`: exit 0, `check_trajectory: clean
  (1092 work item(s), 968 done (89%), 37 cancelled, graph acyclic).`; its
  stale line now `check_trajectory: WARN - 67 interface data cell(s) are not
  the form the body one file states for each; ...` (163 at the base). At each
  group's commit the hook's run of the same check warned once for each
  amended accepted row and case (the amendment owes a fresh read, section 15)
  and again for each amended row (`Hat-Refs`, section 13).
- `scripts/check_resync.py --root .`: exit 0, `check_resync: OK, 24 shipped
  path(s) changed; entry anchored at
  57a7cbd7226dab2145818c1df564973f9e4eee63`.

**The smoke run**: `run_menu.py smoke`, once, at the tip with the closing
commit's changes in the tree: exit 0. Both strict checks printed the lines above, then `check_docs: OK - 3805 doc(s), 3883 intra-repo link(s), 0 broken.`, then `check_resync: OK, 24 shipped path(s) changed; entry anchored at 57a7cbd7226dab2145818c1df564973f9e4eee63`, and the tier: `4206 passed, 3 skipped, 15 warnings in 138.93s (0:02:18)` (membership 4209, under `max-tests = 4235`, so no re-stamp; 26 places are left for slice 4's new tests). The report-only line: `smoke budget: CPU 841.0 s vs 540 s cpu-seconds; wall 139.9 s vs 600 s wall-seconds; meter windows-job; 24 logical CPUs -> OVER` (slice 2 measured 698.6 s).
<!-- fig: cmd="python -m pytest -q -n 6 <the closing set>; trace.py --root . --strict; check_trajectory.py --root . --strict; scripts/check_resync.py --root .; run_menu.py smoke" rev="the worktree at a68398fe0 with the closing commit's changes, before that commit" -->

## 17. D7 proposals, ruled

The coordinator granted 23 and refused one, IF-089's, as false of the code (section 22). Each clause below was kept as plain docstring prose outside its body, worded "pending the coordinator's ruling", claimed by no row; each granted one now reads as ordinary prose. None was decided by this builder. Most are the kinds slice 2's section 15 shows granted (purity, a line's wording, a design note no consumer observes); the reason is the sub-pass's, checked by this builder.

| Group | Interface | Clause | Why it is proposed |
|---|---|---|---|
| 3 | IF-089 | "does no I/O," | REFUSED, X (section 22): purity: the judging call's result is stated as the findings from what was loaded (LLR-001), and no consumer observes whether it reads a file; slice 2's IF-199 "The function is pure" was granted |
| 5 | IF-056 | "The loaders are importable without side effects" | an import-hygiene note, the module's purity at import (slice 2's IF-199 "The function is pure" was granted); no test drives it, and importing the module from an empty directory was seen to print and write nothing |
| 5 | IF-177 | "Pure and warn-only: no I/O," | purity (slice 2's IF-199 "The function is pure" was granted); LLR-160 already states the answer is "computed from the rows it passes", and no test drives the absence of I/O |
| 6 | IF-131 | "(the inventory, contract-grammar and scan-surface entry points) Every entry point is optional at the call site: an absent or older copy of this module degrades those rules to silence" | a mixed-version copy of the kit's own scripts, which ship and resync together, is outside the supported workflows; no consumer relies on the degradation and no test drives it (the import resolution's half is LLR-374's, above) |
| 6 | IF-131 | "and its caller keeps no guard for an older copy, so a stale module fails loudly and never reads as a tree with no tags." | the same mixed-version copy, outside the supported workflows; no consumer relies on the loud failure and no test drives it |
| 6 | IF-316 | "or `gen_arch_map` is not beside this script;" | the kit ships the generator beside this module, so a copy without it is outside the supported workflows; no consumer relies on the empty inventory there and no test drives it |
| 6 | IF-316 | "and none writes." | purity, the kind slice 2's ruling 3 granted (IF-199): no consumer relies on it and no test drives it |
| 7 | IF-190 | "and nothing else: no I/O, no git, no filesystem, no argv." | purity, the kind the coordinator granted for slice 2's IF-199 ("The function is pure"); no consumer observes it and no test drives it |
| 7 | IF-200 | "with no I/O." | purity, the kind the coordinator granted for slice 2's IF-199 ("The function is pure"); no consumer observes it and no test drives it |
| 7 | IF-201 | "Pure" | purity, the kind the coordinator granted for slice 2's IF-199 ("The function is pure"); no consumer observes it and no test drives it |
| 7 | IF-216 | "with no I/O, no git" | purity, the kind the coordinator granted for slice 2's IF-199 ("The function is pure"); no consumer observes it and no test drives it |
| 7 | IF-216 | "(the writer's refusal and the checker's finding, one statement)," | a design note no consumer observes (one function shared by the writer and the checker); what each side refuses is LLR-235's and LLR-236's, and LLR-236 now states the one condition it lacked (a case declaring no usable lifetime) |
| 7 | IF-226 | "and reads no file:" | purity, the kind the coordinator granted for slice 2's IF-199 ("The function is pure"); no consumer observes it and no test drives it |
| 7 | IF-231 | "with no I/O;" | purity, the kind the coordinator granted for slice 2's IF-199 ("The function is pure"); no consumer observes it and no test drives it |
| 7 | IF-231 | "A `-000` row is never judged." | no consumer relies on the rules' own skip: their one caller, the gate's step, hands them the checker's working sets, which already leave every template example row out, and no test drives the skip; stating it would touch LLR-243 and LLR-244 for a defence the step never reaches (and the boundary half's skip is LLR-242's, slice 2's row) |
| 7 | IF-180 | "and nothing else: no I/O, no git, no filesystem, no argv." | purity, the kind the coordinator granted for slice 2's IF-199 ("The function is pure"); no consumer observes it and no test drives it |
| 7 | IF-180 | "and no function writes to a row it is handed." | purity, the kind the coordinator granted for slice 2's IF-199 ("The function is pure"); no consumer observes it and no test drives it; the placement's own no-write-back is LLR-213's ("Nothing is written back to a requirement cell") |
| 7 | IF-196 | "naming the tree, the row, its rung and the dial," | a line's wording, the kind the coordinator granted for slice 2's IF-169 (a reason "naming the dial and the value it read"); the refusal it joins is LLR-246's |
| 7 | IF-314 | "read-only" | a design note no consumer observes (the lookup's immutability; no consumer writes to it) and no test drives |
| 7 | IF-314 | "Importing the module reads no file" | purity, the kind the coordinator granted for slice 2's IF-199 ("The function is pure"); no consumer observes it and no test drives it |
| 7 | IF-252 | "and nothing else: no I/O, no git, no filesystem, no argv." | purity, the kind the coordinator granted for slice 2's IF-199 ("The function is pure"); no consumer observes it and no test drives it |
| 8 | IF-091 | "Each reads git and writes nothing." | purity: the readers write nothing where nothing could be written; no consumer relies on it and no test drives it (slice 2's IF-199 and IF-017 kinds); two of the eight read no git at all (the tier lookup and the constant), so the clause is kept as plain prose, worded for what each does |
| 8 | IF-129 | "serialized as sorted JSON." | how the identity's input is serialized: no consumer recomputes it (each reads it through this one call) and no test pins a value; the plan's design-note kind |
| 8 | IF-217 | "Read-only;" | purity: a reader of git writes nothing where nothing could be written; no consumer relies on it and no test drives it (slice 2's IF-199 kind) |

24 proposals: 23 granted, one refused. The four IF-196 clauses classed D7 with "brought back" are section 18.1's item 3, ruled to slice 4.

## 18. Clauses brought back, judgements to confirm, and the CLARITY cuts

### 18.1 Brought back, the row text unchanged

Each is an obligation a touched row (or a body) states that the code does
not meet, or a clause with no row to land in that this slice could not
settle without reaching outside its scope. None is cut, corrected or stated
by this builder; each waited for the coordinator's ruling, given in section
22.

1. **LLR-058's "protected" exclusion** (group 4). The row says the frontier
   excludes "terminally closed, deferred, reserved, protected and
   exclusive-conflicting work". A protected work item is an exclusive kind at
   rank 3 and is on the frontier once its edges are met
   (`tests/test_schedule.py::test_the_frontier_orders_one_concurrency_group_by_rank`).
   The word is a remnant of the pre-carrier wording
   ("protected-/exclusive-conflicting"). Proposed: cut "protected" (MEANING);
   the dispatcher's exclusive barrier, not the frontier, runs a protected item
   alone. TC-058 does not state it.
2. **LLR-158's "a row that no reader saw is unrepresentable"** (group 8). A
   `Founded` row whose text is amended while its status stands reaches none of
   the walk's three readers (the amendment reader takes only rows reading
   `Accepted` on both sides), nor does a row moved between `Accepted` and
   `Founded` with its text moved. Proposed: narrow it to rows reading Drafted
   or Accepted, or have the amendment reader take `Founded` rows (a code
   change).
3. **Four clauses of IF-196's held-status refusal** (group 7), kept as
   docstring prose "pending the coordinator's ruling" (classed D7 in the
   counts, brought back here): "A delta git cannot read is `[]`" (the refusal
   fails open there); "a list git cannot produce and a search git cannot run
   are lines naming them"; "a base side that fails counts every accepting row
   as a claim"; and the marked arm's refusal "with no exception". No row states
   them: their natural row, LLR-246 (SR-208), constrains no interface (WI-1024's
   population gave IF-196 to LLR-249, the history check's row, though TC-241,
   LLR-246's case, verifies IF-196), lies outside slice 3, and is a
   3,378-character row whose text names code. Proposed: give IF-196 a
   `constrains` link from LLR-246 and state the four there in slice 4 beside
   CMP-008's held-status readers, or grant them as docstring exceptions. The
   fourth also differs from LLR-246, which grants the CLARITY exception to every
   held claim while the marked arm grants none (the code agrees with the body).

### 18.2 Judgements for the coordinator to confirm

All six confirmed as classed (section 22).

1. **IF-145's acceptance-brief freshness check is A-T in LLR-001**, not E in
   LLR-565 as plan 3.3 (entry 1) expected: no row stated the check's exit
   contract, and LLR-565's parents (SR-146, SR-203) are about the prompts and
   the assumption section, while SR-157's inventory names "the strict flag
   families and their stated exit contracts" (group 3).
2. **IF-165's "1 only under `--strict`" is E to LLR-209** ("findings print as
   WARN and exit 0, and `--strict` alone promotes them to FAIL"): the row says
   FAIL, its case TC-207 says exit 1, and
   `tests/test_phase_rule.py::test_the_CLI_is_WARN_FIRST_and_STRICT_promotes`
   drives it. The alternatives were A in LLR-209 (a long row whose text names
   code, so a full scrub and table) or A in LLR-186, whose parents do not cover
   the phase rule (group 4).
3. **A requestor's own behaviour, described in an owner's body, is classed C**
   ("the requestor's own behaviour; no promise of this seam"), not written into
   the owner's row: group 1's six (IF-104's absent-tier skip, IF-119's header
   check and error, IF-120's inapplicable step, IF-133's VACUOUS print, IF-178's
   digest of an absent registry, IF-109's prose lifted verbatim) and group 5's
   two (IF-078's planner filing its rows queued, IF-092's mint restoring what it
   wrote), each a CMP-007, CMP-008 or CMP-009 behaviour no row states; group 5's
   two are left for slice 4 (CMP-008). Plan 3.3's IF-104 sample read the
   absent-tier skip as E to LLR-038, which does not state it.
4. **Authoring instructions in IF-054's and IF-073's bodies are kept as
   docstring prose** (C): a citing row's Done-when gaining the decided criteria,
   the cells that move with a ruling, a claimed citer's ticked step and a
   follow-up item naming its predecessor. No reader checks them; LLR-298
   enforces only that each citing row's Done-when changes or the row closes
   (E there). Plan 3.3's IF-054 sample read the ruling clause as "E twice"
   (group 4).
5. **IF-021's "a `-000` example row is inert" is M** on LLR-166's "with every
   example row unless the caller asks for them left out", as plan 3.3's worked
   sample (entry 6) has it; **IF-118's "[] only when the registry is genuinely
   absent" is M** on "it returns no rows when the registry is absent", its
   "only" read against the unreadable registry's refusal in the same sentence
   (group 1).
6. **LLR-238's frame clause** narrows SR-201, which does not mention the
   frame; the narrowing is SR-191's applies-when for the whole tier ("a project
   declaring no frame is vacuous"), and LLR-239's new clause rests on the same.
   The sitting may want SR-201 and SR-202 to say so; neither is amended
   (group 7).

### 18.3 The CLARITY cuts made

Each cut removes a purpose, a rationale, a convention, history, a statement
about another row, or a fact about this repository, and no obligation; each
is made in the row's text and listed here so the coordinator can restore one.
Thirty-five in thirteen rows, all confirmed (section 22):

| Row (group) | Cut |
|---|---|
| LLR-023 (6) | "The architecture-map target surface is ruled to retire; the obligation moves with the flows/dashboard rendering." (a ruling and this repository's history) |
| LLR-034 (5) | "since the comma-separated registry home retired" (history); "while the declared migration window stays open" (a policy no code reads: the legacy opt-out file is read whenever the dial is not declared) |
| LLR-219 (7) | "which reaches only DevStg-Impl" (a fact about another check); "the live watermark and" (a fact about this repository; the template's line stays, driven) |
| LLR-233 (7) | the marker's rationale ("the one marker covering every judgment the harness cannot rerun, ...") |
| LLR-252 (7) | "because Hat-Refs records attribution while this records which perspective raised the obstacle" (a rationale; "kept distinct from its Hat-Refs" stays, driven) |
| LLR-205 (7) | "so the rows stating the floor (LLR-017) and the redactor (LLR-177) read unchanged" (a statement about other rows); "as its own contract says" (a pointer); the table's source convention and its rationale ("the table recording beside each class which side leaves it alone ..., because a false-positive redaction costs a reader nothing ...") |
| LLR-236 (7) | "trace.main reads the records once after analyze, which stays free of file reads" (how and when the check reads; it named code) |
| LLR-239 (7) | "because the comparison is with the acceptance act, not the latest recorded copy" (a rationale; the comparison with the act is stated earlier in the row) |
| LLR-158 (8) | eleven: the opening rationale (no canonical text to hash, no separator, no second exclusion list, no digest engine); the id's and the status's reasons; "so the two can never disagree about what normative means"; the shared rule's purpose framing (the obligation, one rule for every reader, stays); the status fold's history; why the comparison replaced a hash; "The walk is shared rather than copied so that"; how the per-row judgement is arranged in the code; "Unrepresentable within a declared bound, and the bound is named rather than left as an absence" (a framing; the parameter over two declared sets stays); why the need tier is inside; "because it runs before any act" |
| LLR-173 (8) | nine: "whose rows carry operator-only acceptance and state cells"; "or the next read would find the registry under both"; "which is what makes the unanchored rule decidable"; "because the first copy blesses whatever text is in the tree and must ride the operator's reviewed signing commit"; "because no record and an empty record are opposite claims ..."; "so no caller invents its own"; "so a regeneration never erases the lag between the record and live that they exist to show"; "since until then each act wrote its copy whole"; "This is why the copy must ride the acceptance commit." |
| LLR-361 (8) | "and its act copied whole files" (a fact about the earlier writer; how the mirror reads such a record is LLR-178's) |
| LLR-234 (9) | "so records written on different lanes never collide" (a purpose; the naming it explains stays, driven) |
| LLR-235 (9) | "the fold the stage fingerprint uses" (an appositive, and not exact: the stage fingerprint also folds each resolved file's name; the shared part stays, driven) |

## 19. Found, not fixed

1. **Body clauses dropped as false of the code (X)**, fifteen: the thirteen
   the coordinator confirmed and IF-089's two after the ruling (section 22),
   each stated beside its clause in its group's table and none given to a
   row:

   | Group | Interface | Clause | The code |
   |---|---|---|---|
   | 1 | IF-133 | "so each need arrives under today's column names" | each need comes back keyed by the need tier's own field names (its id, need, why, priority, acceptance and status among them) under either need carrier, not under today's column names, which are the row loader's |
   | 1 | IF-161 | "and is skipped by every reader." | the carrier's live loader returns the example row unless its caller asks for it left out, and its text readers keep it (LLR-166: "with every example row unless the caller asks for them left out"); each consumer leaves it out itself |
   | 2 | IF-023 | "rather than being skipped" | the one parse refuses such a spec, and the registry's row reader then reports it to its caller's error sink, where one is given, and skips it (silently with none), as LLR-388 states: "reports a spec the parse refuses to the error sink its caller gives, if any, and skips it"; tests/test_wi_folder_loaders.py::test_an_unknown_status_directory_is_refused_not_bucketed asserts the report and the empty row list |
   | 3 | IF-145 | "having still printed every finding," | without a strict flag no finding line prints on standard output: the gating printer prints nothing, only the advisories and the three always-printed classes print as warning lines, and the report lists every finding |
   | 3 | IF-089 | "`analyze` is pure over the loaded bag," | `analyze` reads files beyond the loaded bag (section 22.3); classed M before the ruling, X by its extension, which the coordinator confirmed (2026-11-30) |
   | 3 | IF-089 | "does no I/O," | `analyze` reads the interface registry's columns, the knowledge packs' presence, the source surface and more (section 22.3); the coordinator refused it as a docstring exception |
   | 4 | IF-165 | "alone." | a malformed command line is the argument parser's usage error, exit 2, which the form now lists |
   | 5 | IF-009 | "or environment." | no environment condition exits 2: the check's only exit 2 is the argument parser's refusal of a command line it does not accept; a missing or unreadable input reads vacuous or is a finding (the Usage line's "2 usage/environment", docstring prose outside the body, says the same and is left: found, not fixed) |
   | 5 | IF-056 | "and `TOP_VIEW_MAX` from it," | the dashboard's main module names the bound only in a comment and takes no bound through this surface; the software view takes it through IF-083's |
   | 5 | IF-082 | "`read_rows`," | the dashboard's source layer does not call the CSV row reader: it reads the spine tiers through the carrier (its own comment says so), and names the reader only in prose |
   | 5 | IF-083 | "`read_rows`," | the renderer does not call the CSV row reader: it reads the requirement tier through the carrier (its own comment says so) |
   | 5 | IF-177 | "and a shared anchor-stripped `SpecRef`," | references are not compared anchor-stripped: two references share a spec when their files match and either their anchors are equal or one has none, so two sections of one document are two specs (LLR-160 states the code's rule) |
   | 6 | IF-316 | "Every reader is lenient," | the interface and component rows are read through the registry carrier, which refuses a registry that exists and does not parse (it exits naming the file), so the interface-row reader and the component census are not lenient there; only the row loaders' skip of a malformed id, the inventory's dropping of a module it cannot read and the scan profile's defaults are |
   | 8 | IF-126 | "and degrades to empty strings off a checkout," | the stamp read gives no entry, not empty strings, for a registry whose copy no commit answers for, so off a checkout it returns an empty list (a registry with no committed copy is left out rather than given another's commit); LLR-273's 'for each registry the record holds a committed copy of' already says which registries it names |
   | 8 | IF-220 | "a `kept` that is not a sorted list of distinct ids," | the whole-ledger rule refuses a kept list holding a value that is not a row id (LLR-361's clause, M), but not an unsorted or repeating one: only the copied list is held to sorted and distinct |

2. **An orphan paragraph in the carrier's module docstring** (group 1): between
   IF-122's and IF-133's bodies a paragraph with no `Contract IF-###:` opener
   describes the baseline snapshot's reads of the carrier. No reader takes it
   as a body; either its opener was lost or it belongs to a baseline-snapshot
   interface. Left as it is.
3. **The trajectory check's Usage line** (group 5), docstring prose outside
   IF-009's body, said "2 usage/environment"; IF-009's "or environment" was
   dropped as false (item 1). Corrected by the coordinator's ruling: it now
   says "2 a command line the parser refuses" (section 22).
4. **TC-158 verifies SR-174 and IF-101 but no design row** (group 3); nine of
   its tests now also carry TC-401's tag (two TC-002's), since they held the
   only drivers of three LLR-362 clauses.
5. **LLR-001 says three classes are cut at ten lines** (group 3); the gating
   printer cuts every failing class the same way. True as written; not widened.
6. **Nothing hands the scheduler's frontier structural evidence** (group 4):
   the classifier's structural arm runs only on a direct call, so LLR-058's
   structural clause holds only as the composition of its two driven halves.
7. **Rows quoted as E that name code, untouched**: LLR-204, LLR-374, LLR-067
   (group 6), LLR-278 (group 8), LLR-153 (group 3); a slice that amends one
   must scrub it.
8. **IF-028's slice 2 form says "public function rows"** where the record's
   rows include a class's (group 6); not this slice's interface.
9. **The walk's acceptance-act reader's docstring** (group 8) said the reader
   "does not itself cross the IF-091 seam", while IF-091's old body listed it;
   the new form leaves it out, so the docstring is now true.
10. **IF-103's "consuming no other kit module"** (group 2) was a design note,
    and not so (the converter imports the kit's shared spine package); it left
    with the commentary.
11. **Four test fixtures keyed on IF-001's old one-line cell** (group 3) broke
    when the cell became the multi-line generated form, and were re-pinned in
    group 3's commit (section 4.4). The group's run found them; the plan's pin
    search (bodies, line numbers, help text) did not look for tests that copy
    the live registry and edit a cell by its text or shape.
12. **A sample credential in a breakage line** (group 7): the red-first table
    first quoted the failing assertion's sample token whole, and the commit
    floor's secrets scan refused the commit; the record now writes "the sample
    token" in its place.
13. **"minimal" in TC-001's and TC-002's new method text** (group 3) is a
    word the requirement-form rules refuse ("no test can settle it"), so the
    strict traceability check failed on the two cases from group 3's commit
    (`8fe905d70`) to group 9's (`a68398fe0`); each commit's hook passed, since
    it runs the integrity floor rather than the strict check, and no group's
    test run reads the live registries under the strict check. The closing
    commit rewords both ("Over a scaffolded project holding one linked
    chain"), and the strict check passes (section 16). Every amended row and
    case was then scanned for the rules' vague and open-ended words: none.

## 20. The sitting's size

Not estimated from the plan's per-row measure, as the brief asks. What a
sitting would read: **22 accepted design rows** (section 13; their `title`
and `detail` about 38,000 characters), **22 accepted test cases** (section
14; their `method` and `expected` about 39,000 characters), the **IF-312
data cell**, and, once per interface the amended rows constrain, its old
body and new form: **37 interfaces** (IF-001, IF-009, IF-010, IF-025,
IF-042, IF-054, IF-057, IF-060, IF-071, IF-075, IF-085, IF-089, IF-091,
IF-101, IF-123, IF-124, IF-125, IF-129, IF-145, IF-146, IF-150, IF-152,
IF-153, IF-166, IF-171, IF-172, IF-176, IF-190, IF-200, IF-208, IF-214,
IF-215, IF-216, IF-217, IF-220, IF-314, IF-315). No system requirement is
owed. The touched rows over 2,000 characters: **LLR-158 (4,584), LLR-173
(2,719), LLR-001 (2,577), LLR-069 (2,452), LLR-058 (2,207), LLR-234 (2,199),
LLR-239 (2,119) and LLR-565 (2,067)**. The untouched long rows of the slice
(LLR-369 at 8,172, LLR-245 at 4,191, LLR-165 at 3,953, LLR-286 at 3,511,
LLR-166 at 3,149) owe nothing. The coordinator dry-composes the brief and
decides the split; the groups are independent (no row spans two), so any
split along group lines keeps each row with every body it constrains, and
LLR-239 sits with group 7's IF-216 and group 8's IF-217 alike. The clauses
section 18 brings back should be ruled before the sitting, since a sitting
that reads LLR-058 and LLR-158 whole would return them otherwise.
<!-- fig: derived="closing3.py over the registries at the tip: the amended rows' title and detail, the amended cases' method and expected, and the slice 3 interfaces each amended row constrains" -->

## 21. The RESYNC entry

The entry "The kit's spine readers', traceability check's and acceptance
machinery's contract bodies are their forms [since 57a7cbd72]" is added to
the kit's RESYNC pack, in slice 2's shape, since the RESYNC check counts
changed shipped paths, not behaviour, and refuses a slice that changes a
shipped script without one (slice 2's section 17, item 8, and its ruling 1).
What it claims was checked against the scripts the slice changes:

- **No exit code, output form or command line changed.** Each of the 24
  changed Python modules under the kit's scripts has the same syntax tree at the base and at
  the tip once its docstrings are set aside (`astsame.py`, a scratch driver,
  run before each group's commit and over the slice); the one other shipped
  path, `scripts/README.md`, changed only in its contract header comment.
- **The help text.** Eight changed scripts build `--help` from their
  docstring: the traceability check, the trajectory check, the stage
  producer, the architecture-map generator, the scheduler, the work-item
  converter, the observation writer and the retirement command. Each one's
  help output differs between the base and the tip (run from a copy of the
  base's scripts, `git archive 57a7cbd72`), and each difference is a contract
  paragraph stating its form and the short prose paragraph the body rewrite
  placed after it; the rest of the docstring is unchanged by construction
  (the rewrite replaces only each body's lines). The vocabulary migrator
  builds its help from its first paragraph, unchanged; the carrier converter
  and the plan-coverage gate print fixed help, unchanged; the other changed
  modules have no command line.
- `scripts/check_resync.py --root .`: section 16.

The entry was amended with the coordinator's rulings (section 22.4).

## 22. The coordinator's rulings (2026-11-29)

The coordinator ruled on sections 17 to 19, and this builder applied the
rulings in the commit that carries this section, on top of `14587e254`. The
changes are to docstrings, comments, two rows' text, the RESYNC entry and
this record. No status moved, no id was minted and no snapshot was taken. The
spec stays in `docs/work/queued/` until slice 5 (D8).

### 22.1 The rulings

| # | Ruling | Applied |
|---|---|---|
| 1 | D7 (section 17): 23 granted, one refused. IF-089's "does no I/O" is false: `analyze` calls `interface_findings(..., docs.parent)`, which reads the interface registry through `spine_carrier.resolve` and `columns`, and `knowledge_pack_advisories` checks pack files. Class it X and count it so; correct `analyze`'s own docstring and the comment before the watermark rules, which state it too, to say what it reads without inventing a new promise; remove trace.py's sentence "`analyze` does no I/O". The other 23 stay as plain prose with "pending the coordinator's ruling" removed, on one condition: each purity or read-only clause is first checked true of the code it describes, and a false one is X | IF-089's clause is X (sections 4.1, 4.4, 17 and 19, item 1; the counts in section 11). The sentence is gone from trace.py's IF-089 paragraph. `analyze`'s docstring now lists what it reads, and the watermark comment says those rules run outside `analyze`, whose own reads its docstring lists (22.3). Seven more places said `analyze` is pure or reads no file, and each is corrected the same way (22.3). The 23 granted clauses read as ordinary prose in ten modules. The fifteen purity and read-only clauses were each checked against their functions and everything those call, and each is true (22.2), so none is X. One more clause is reclassed by extension of this ruling, which the coordinator confirmed as a ruling on 2026-11-30: IF-089's "`analyze` is pure over the loaded bag", M on LLR-001 before the ruling, is X (22.3) |
| 2 | LLR-058: cut "protected" (MEANING), as proposed; check that TC-058 stays true | Cut: the frontier now "excludes terminally closed, deferred, reserved and exclusive-conflicting work with reason codes". TC-058 stays true: its exclusions are the terminally closed, deferred, reserved and exclusive-key-conflicting work items, and it never named a protected one. Its tests in `tests/test_schedule.py` pass in the run below (22.5) |
| 3 | LLR-158: narrow "a row that no reader saw is unrepresentable" to the statuses the readers do take, stated to the code (MEANING). No code change in this slice; the coordinator records the Founded-amendment gap as a finding outside the slice | The clause now reads: "A row the walk pairs reaches a row reader only in one of three states: claiming acceptance on its after side, having claimed none before or being new there, for the acceptance-act reader; reading Accepted on both sides with a cell moved, for the amendment reader; or, in the spine set, reading Drafted on its after side and new there or changed, for the drafted-row reader." Each state is the code's. `_acceptance_act`: `claims_acceptance` on the after side, with the before side absent or claiming nothing. `_amended_cells`: the same accepted-text status (`_ACCEPTED_TEXT`, `accepted`) on both sides, with an accepted or traced cell moved. `staged_drafted_rows`: `is_drafted` on the after side, added, or with a cell changed or the status newly Drafted, over the default `SPINE_CSVS`. The walk leaves the `-000` rows out (`_spine_rows_at`). No case states the old clause |
| 4 | IF-196's four clauses go to slice 4, which gives IF-196 a `constrains` link from LLR-246, states the four there and corrects LLR-246's CLARITY-exception clause to the marked arm's code. Until then they stay docstring prose worded "pending slice 4 (LLR-246)" | `held_status.py`'s paragraph now reads "Pending slice 4 (LLR-246): a delta git cannot read is `[]`; a list git cannot produce and a search git cannot run are lines naming them; a base side that fails counts every accepting row as a claim; and the marked arm's refusal has no exception." The granted line-wording clause that sat among them, "Each held claim's line names the tree, the row, its rung and the dial", moved into the paragraph above as ordinary prose |
| 5 | The six judgements of section 18.2 confirmed as classed. Item 6: no SR is amended; the coordinator mentions SR-201 and SR-202 in the sitting's preface | none needed |
| 6 | The 35 CLARITY cuts of section 18.3 confirmed | none needed |
| 7 | The 13 X drops of section 19, item 1, confirmed | none needed |
| 8 | Section 19, item 3: correct the trajectory check's Usage line to what the code does. Item 2, the orphan paragraph: leave it | The line now reads "Exit codes: 0 clean / vacuous / opted-out, 1 a hard error, 2 a command line the parser refuses." `main` returns 0 or 1, and 2 comes only from `argparse` refusing a command line. Item 2's paragraph is left as it was |

### 22.2 The purity and read-only clauses, checked

Each clause's functions, and everything those call, were checked two ways:

- **Statically.** A call-closure walk (`purity_static.py`, a scratch driver
  outside the repository) through the kit's own modules. It follows calls by
  name, module-qualified calls and module-level aliases, and flags any file,
  filesystem, git, subprocess, environment, argv, print or write call on the
  way. Two clauses also promise that no argument is written to: for those,
  every function in the module was searched for an item or attribute
  assignment, a deletion or a mutating method call on a parameter.
- **Dynamically.** A tracer loaded at interpreter start (a scratch
  `sitecustomize.py` on `PYTHONPATH`, so pytest's workers and the scripts
  that tests start as subprocesses carry it too). While a clause's function
  is on the stack, it records every audit event for a file open, a directory
  listing, a glob, a subprocess, a removal, a rename, a directory creation or
  an environment change, and every `os.stat`, `os.lstat`,
  `os.path.realpath` and `nt._getfinalpathname` call. For IF-180 it also
  deep-copies each call's arguments on entry and compares them on return. It
  ran over `trace.py --root . --strict`, the assumption gate's four steps and
  `check_trajectory.py --root . --strict` on this tree, and over 22 test
  modules that exercise the functions: `1153 passed, 15 warnings in 1944.04s (0:32:24)`, 677 traced processes, no write-mode open and no argument changed.
- The two import clauses were checked by importing the module in a fresh
  interpreter, from an empty directory and from the repository root, under
  the same hook with stat and realpath wrapped, and comparing `sys.path`,
  the environment, the working directory, the console streams and atexit's
  callbacks before and after.

| Interface | Clause, as kept | What was checked | Result |
|---|---|---|---|
| IF-056 | "Importing this module has no side effects." (`check_trajectory`) | The fresh-interpreter import opened no file but Python sources, printed nothing and changed none of `sys.path`, the environment, the working directory, the console streams or atexit; the only events were the import system's own directory listings. Statically, its module-level statements are imports, constants and compiled patterns; the `sys.path` inserts sit in `ImportError` fallbacks a kit import does not reach (the unguarded `from kitlib.config import ...` above them needs the scripts directory already on the path) | true |
| IF-177 | "It does no I/O." (`queue_conflict_pairs`) | Closure `_clip_title`, `_title_tokens`, `kitlib.spine.clip_line`, `kitlib.registry.shared_spec`: no flagged call. Traced: 57 calls, no event | true |
| IF-316 | "no reader writes" (`arch_inputs`' nine readers) | Closures through `spine_carrier`, `gen_arch_map`'s scanners and `kitlib.config`: reads only (`read_text`, `is_file`, `exists`, `rglob`, `resolve`); no write, rename, directory creation, removal or subprocess. Traced: 8,497 calls, only read-mode opens, stats, directory scans, globs and path resolution | true |
| IF-190 | "Rows in, findings out, and nothing else: no I/O, no git, no filesystem, no argv." (`assumption_tier_findings`, its six rules, `da_citing_srs`, `classify_srs`, the two reach reports and `reaching_parties`) | Closures through `kitlib.spine`: no flagged call, no `sys.argv`. Traced: 1,532 calls, no event | true |
| IF-200 | "No I/O." (`observation_tc_findings`, `is_observation_tc`, `sampling_model_declared`, `input_escape`, `input_path`) | `input_path` normalizes with `posixpath.normpath` and resolves no link; no flagged call. Traced: 1,902 calls, no event | true |
| IF-201 | "Pure." (`da_citing_srs`) | No flagged call; it builds a new mapping and assigns into, deletes from or mutates no argument. Traced: 387 calls, no event | true |
| IF-216 | "With no I/O and no git." (`observation_evidence_findings`, `record_policy_problem`, `observation_record_findings`, `falsification_worklist`, `accepted_risk_state`) | Closures through `kitlib.observation`'s pure helpers (`parse_utc`, `format_utc`, `latest`, `problem`, `record_name`) and `kitlib.spine`, none of that module's readers or its writer; the records, record files and views arrive already read. Traced in `trace.py`'s run, the gate's evidence step and the tests: 602 calls, no event | true |
| IF-226 | "It reads no file." (`assumption_chain`) | Closure (`_surrogate_chain`, `_named`, `_citing_cas`, `da_citing_srs`, `kitlib.spine`): no flagged call. Traced: 7 calls, no event | true |
| IF-231 | "With no I/O." (`boundary_gate_findings`, `reach_gaps`, `crossing_gate_findings`, `interface_form_gate_findings`, `if_reached_srs`, `module_srs`, `release_gate_findings`, `held_until_agreed`) | Each interface's body file arrives as a name and is compared as text (`kitlib.spine.norm_module`), never opened; closures through `kitlib.spine`'s tree and seam readers: no flagged call. Traced in the gate's four steps and the tests: 563 calls, no event | true |
| IF-180 | "no I/O, no git, no filesystem, no argv" (the seven frame rules) | `need_source_findings` takes the anchors its caller read (`trace.need_source_anchors`); closures through `kitlib.spine`: no flagged call. Traced: 1,618 calls, no event | true |
| IF-180 | "no function writes to a row it is handed" | No function in `frame_rules.py` assigns into, deletes from or mutates a parameter (its one `setdefault` is on a local mapping). Traced: on each of the 1,618 calls the arguments equalled their entry copy on return | true |
| IF-314 | "importing the module reads no file" (`kitlib.secret_classes`) | The fresh-interpreter import opened no file but Python sources, printed nothing and changed no state; its module-level code builds the tuple and the `MappingProxyType` | true |
| IF-252 | "Rows in, advisories out, and nothing else: no I/O, no git, no filesystem, no argv." (`absolute_advisories`, `absolute_summary`, `absolute_report_lines`, `absolutes`) | Closures: no flagged call. Traced: 1,990 calls, no event | true |
| IF-091 | "The readers read git and write nothing, and the tier lookup and the constant read nothing at all." | The readers' closures (through `kitlib.git`, `kitlib.sitting` and `spine_carrier`) call git as `cat-file`, `hash-object -t tree --stdin` (no `-w`: no object is written), `diff`, `show`, `ls-files` and `ls-tree`, and read no file outside git; `_tier_of` calls nothing and `PARENT_FIRST_CSVS` is a tuple. Traced: 5,650 reader calls ran `show`, `ls-tree`, `ls-files`, `cat-file` and `diff` only, with their pipes; `_tier_of`'s 78 calls, no event (`_snapshot_copy_rows` and `_empty_tree` ran in no traced test: static only) | true |
| IF-217 | "Both are read-only." (`risk_acceptance_act`, `risk_acceptance_view`) | Closures: git `show`, `log`, `ls-tree` and `rev-parse --git-path shallow`, and a read of the shallow file that last names; no write. Traced: 46 calls ran `show`, `log`, `ls-tree` and `rev-parse` only | true |

The granted clauses outside the condition were read against the code too:
IF-129's input "serialized as sorted JSON" (`json.dumps(cells,
sort_keys=True, ...)`), IF-314's read-only lookup (`SECRET_CLASSES_BY_NAME`
is a `MappingProxyType`) and IF-231's "A `-000` row is never judged" (each
gate rule reads its rows through `_real`, `held_until_agreed` through
`_agreed_parties`). Each holds.

### 22.3 IF-089: what `analyze` reads, and where its purity was stated

Both ways of 22.2, over `trace.py --root . --strict` on this tree, agree:
`analyze` opened files 122 times there, all for reading, and started no
process. Beyond the loaded rows and the flags, it reads:

- each registry CSV under the documentation directory's `requirements/` and
  `test/` folders, for row structure (`integrity_sweep`);
- the interface registry's columns (`_retired_cell_findings`, through
  `spine_carrier.resolve` and `columns`) and its rows again
  (`contract_home.effective_contracts`);
- whether each `docs/knowledge/` pack a component cites exists
  (`coherence.knowledge_pack_advisories`);
- for the interface data advisories (`if_data_advisories`): the stack profile
  and the process settings, the declared absences, the source tree's names
  and modules, the contract bodies of each scanned file (hooks, templates and
  Markdown among them), and whether each path a data cell names exists.

Besides trace.py's IF-089 paragraph, these places stated the purity, and
each now says only what holds, with no new promise:

1. `analyze`'s docstring: "Pure — reads reg + flags, returns a Findings bag.
   No I/O." now lists the reads above. The function's span, docstring
   included, is held at 240 lines by
   `tests/test_trace_coherence.py::test_analyze_is_a_composer_and_stays_one`
   (TC-197), and the list first took it to 246 (22.5). The budget is not
   moved. Instead the list is one line tighter, and a stale comment inside
   `analyze` is gone: two comments on the hats-roster resolution stood one
   above the other. The first said the resolution rides the frame bundle;
   the second said it is its own class, which the code bears out
   (`hat_dangling` is never added to the frame findings). The first went.
2. The comment in `main` before the watermark rules (the ruling's "~7096"):
   the rules "read the filesystem and git, and run here rather than in
   analyze(), whose own reads its docstring lists".
3. The comment on `Findings.watermark_advisories`: "which analyze()'s pure
   contract forbids" dropped.
4. and 5. The two comments in `load_registries` on the provenance allow file
   and the hats roster: "analyze is the pure pass over loaded rows" dropped;
   the reason that stays is that each is an input to load.
6. The comment before the need-source rule in `main`: "because analyze()
   reads no file" now reads "and handed to the rule, which reads no file" (the
   frame rules read none, 22.2), and the next comment's "for the same reason"
   reads "and handed over too".
7. `coherence.py`'s module docstring ("`analyze`'s docstring has always said
   "no I/O" and this call has always been inside it") and
   `knowledge_pack_advisories`' docstring ("It is `analyze`'s single
   I/O-shaped rule and it was already inside the function whose docstring
   says "no I/O""): each now says that `analyze`'s docstring lists the read
   among its own, or drops the sentence. Both became false the moment
   `analyze`'s docstring changed. `coherence.py` thus joins the slice's
   changed modules, 25 in all.
8. A history comment in `tests/test_module_size_ratchet.py`: "that
   function's contract is "Pure … No I/O" and it stays true" dropped.

**"`analyze` is pure over the loaded bag"**, the clause beside "does no I/O"
in IF-089's old body, was classed M on LLR-001's "judging returns the
findings from what was loaded". Read as the findings over the loaded rows,
which is how this builder reads it, LLR-001's clause is true (each finding
names a loaded row) and states no purity, so the body clause was not M. Read
as computed from the loaded rows alone, LLR-001's clause would be false in
the same way as IF-089's. This builder reclassed the body clause X by
extension of ruling 1, and the coordinator confirmed it as a ruling on
2026-11-30: the clause is X. Review round 1 has since amended LLR-001's
clause to name the repository files and settings the checks read (22.8).

### 22.4 The RESYNC entry

Amended so it holds after the rulings:
- The help paragraphs carry "the statements the kit's coordinator granted as
  docstring exceptions", not proposals.
- The help prose around them is unchanged "but for the trajectory check's
  usage line, which now gives its exit 2 as what it always was, a command
  line the parser refuses".
- The granted statements stay as plain prose, and four held-status
  statements stay as prose until the kit's next slice states them.
- The kit-owned files are overwritten for "their docstrings and comments
  only".

Each of the three docstring-built scripts this commit touches was run with
`--help`, from a copy of the closing commit's scripts (`git archive
14587e254`) and from the tree. The traceability check's help differs only by
the removed IF-089 sentence. The trajectory check's differs by the usage line
and its two reworded docstring-exception sentences. The architecture-map
generator's differs by the reworded IF-131 paragraph.

### 22.5 The checks

With this commit's changes in the tree, the generated views regenerated
(`trunk_step.py --regen`):

- `astsame.py 57a7cbd72`: `same with docstrings removed: 25`, `DIFFERENT:
  []`; the non-Python shipped paths changed are `RESYNC_PACK.md` and
  `scripts/README.md`.
- `trace.py --root . --strict`: exit 0. `interface coverage: 239
  interface(s): 239 through a constraining design row, 0 through a
  constraining requirement, 0 through a naming test case, 0 by observation
  alone, 0 unreached`; `Traceability: SN=31 SR=141 LLR=382 TC=459 orphans=0
  integrity=0 verified-mechanized=134 verified-demonstrated=7
  verified-vouched=0 drafts=8 budgets=4 budget-findings=0 components=4
  component-findings=0 interfaces=239 interface-findings=0 ac-advisories=1
  paraphrase-advisories=1.` The cut lines are unchanged: 191 call-form
  advisories and 67 stale form cells, none on a slice 3 interface.
- `check_trajectory.py --root . --strict`: exit 0, `check_trajectory: clean
  (1092 work item(s), 968 done (89%), 37 cancelled, graph acyclic).`
- `scripts/check_resync.py --root .`: exit 0, `check_resync: OK, 25 shipped
  path(s) changed; entry anchored at
  57a7cbd7226dab2145818c1df564973f9e4eee63` (24 before `coherence.py`
  joined).
- The tests: builder rule 5's set for the changed modules (trace,
  check_trajectory, gen_arch_map, coherence, held_status, absolute_terms,
  acceptance_record, arch_inputs, assumption_rules, baseline_snapshot,
  frame_rules and secret_classes), the modules holding the tests tagged with
  TC-001, TC-058, TC-153, TC-241, TC-253 and TC-331 (the cases of LLR-058,
  LLR-158, IF-089 and IF-196), the always-run set, the stage producer's
  module and the RESYNC pack's. 145 modules, `-n 6`: `1 failed, 4958 passed, 4 skipped, 15 warnings in 3960.25s (1:06:00)`.
  The one failure, `tests/test_trace_coherence.py::test_analyze_is_a_composer_and_stays_one`,
  measured `analyze` at 246 lines against the composer budget of 240; the
  fix is 22.3, item 1. Then the modules that read trace.py's text or shape
  (`test_trace_coherence`, `test_complexity_ratchet`,
  `test_module_size_ratchet`, `test_language_neutral_scheme`,
  `test_import_layers`, `test_contract_home`, `test_generated_newlines`)
  and the RESYNC pack's two: `137 passed in 13.04s`; and `astsame.py`
  again: 25 same, none different.
<!-- fig: cmd="astsame.py 57a7cbd72; trace.py --root . --strict; check_trajectory.py --root . --strict; scripts/check_resync.py --root .; python -m pytest -q -n 6 <the 145 modules>" rev="the worktree at 14587e254 with this commit's changes, before that commit" -->

### 22.6 Found, not fixed

1. **A row the delta removes reaches none of the three row readers** either:
   each walks the after side's rows. The narrowed LLR-158 says so by
   omission. It is in the class of the Founded-amendment gap the coordinator
   records outside the slice.

### 22.7 The counts as they stand

| What | Count |
|---|---:|
| B: D7 granted | 23 |
| B: D7 refused (IF-089's "does no I/O", now X) | 1 |
| B: X | 15 |
| of which: confirmed in section 19, item 1 | 13 |
| of which: IF-089's "does no I/O", by ruling 1 | 1 |
| of which: IF-089's "is pure over the loaded bag", by its extension, confirmed 2026-11-30 | 1 |
| B: M | 451 |
| B: brought back, to slice 4 (IF-196) | 4 |
| design rows amended (LLR-058's and LLR-158's new text is in the same amendment, section 15) | 22 |
| test cases amended | 22 |

The extension is the coordinator's ruling (2026-11-30), so X stands at 15
and M at 451.

### 22.8 Review round 1 (2026-11-29)

The round covered the slice through `688e9a495`. Three reviewers: Sol on the
code half, Sol on the registry and document half, and Neon (low) on the
prose. Each returned the same one MINOR finding and nothing else.
LLR-001's "judging returns the findings from what was loaded", and IF-089's
form ("then the findings judged from them"), still read as though judging
reads nothing beyond the loaded rows, which 22.3 shows to be false. The
coordinator adopted the finding. The fix is the commit that carries this
subsection:

- **LLR-001** (MEANING): the clause now reads "judging returns the findings
  over the loaded rows and the repository files and settings its checks
  read, the orphans and the status findings among them, so a tree holding no
  registry has no finding". The last part was kept because it is still true
  once judging's own reads are counted. Trees holding no registry were judged
  through the two library calls, under the default switches and with every
  switch on (`noreg_check.py`, a scratch driver). The trees were an empty
  documentation directory; one with the kit's settings files (the stack
  profile, the process settings, the declared absences); one with those and
  the kit's whole scripts and hooks tree (source, `Implements:` tags,
  component headers and contract bodies); and one with those plus a
  knowledge pack and notes in the requirements and test folders. Every field
  of the findings bag came back empty in all eight runs. Detail 2,523 to
  2,577 characters (section 13). The comment in
  `tests/test_trace.py::test_the_engine_is_a_load_call_then_a_judging_call`
  that paraphrased the old clause now paraphrases the new one; no test
  asserts the row's text.
- **IF-089's form**: its answer now ends "then the findings judged from the
  loaded registries and the tree they were loaded from, the orphans and the
  status findings among them". The cell was regenerated through the kit's
  one cell writer, for IF-089 alone (`regen3.py IF-089`), leaving the 67
  stale cells outside the slice as they are. The row is `Drafted`, so its
  cell owes no act.
- The extension in 22.3 is the coordinator's ruling (2026-11-30). The
  amended LLR-001 now names the files judging reads, so the body clause
  "`analyze` is pure over the loaded bag" plainly has no row stating it.

The checks, with the fix's changes in the tree and the generated views
regenerated (`trunk_step.py --regen`; the interface reference moved with
IF-089's cell):

- `astsame.py 57a7cbd72`: `same with docstrings removed: 25`, `DIFFERENT:
  []`.
- `trace.py --root . --strict`: exit 0, `interface coverage: 239
  interface(s): 239 through a constraining design row, 0 through a
  constraining requirement, 0 through a naming test case, 0 by observation
  alone, 0 unreached`; `Traceability: SN=31 SR=141 LLR=382 TC=459 orphans=0
  integrity=0 verified-mechanized=134 verified-demonstrated=7
  verified-vouched=0 drafts=8 budgets=4 budget-findings=0 components=4
  component-findings=0 interfaces=239 interface-findings=0 ac-advisories=1
  paraphrase-advisories=1.` The cut lines are unchanged (191 call-form
  advisories, 67 stale form cells), none on a slice 3 interface.
- `check_trajectory.py --root . --strict`: exit 0, `check_trajectory: clean
  (1092 work item(s), 968 done (89%), 37 cancelled, graph acyclic).`
- `scripts/check_resync.py --root .`: exit 0, `check_resync: OK, 25 shipped
  path(s) changed; entry anchored at
  57a7cbd7226dab2145818c1df564973f9e4eee63`.
- The traceability check's `--help`, from a copy of `688e9a495`'s scripts
  and from the tree, compared with all whitespace removed (the help text is
  refilled): the one difference is IF-089's answer, so the RESYNC entry
  holds as written.
- The tests: the modules that read trace.py's docstrings or the interface
  registry's cells, the modules holding TC-001's tests (LLR-001's case),
  the modules that read the live registries' text, and the always-run set.
  25 modules, `-n 6`: `1009 passed, 2 skipped, 15 warnings in 314.64s
  (0:05:14)`.
<!-- fig: cmd="astsame.py 57a7cbd72; trace.py --root . --strict; check_trajectory.py --root . --strict; scripts/check_resync.py --root .; python -m pytest -q -n 6 <the 25 modules>" rev="the worktree at 688e9a495 with the round 1 fix, before its commit" -->
