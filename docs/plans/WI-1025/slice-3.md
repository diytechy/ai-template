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
| "`analyze` is pure over the loaded bag," | B | M, LLR-001: "judging returns the findings from what was loaded" |
| "does no I/O," | B | D7 proposed (docstring prose outside the body, pending the coordinator): purity: the judging call's result is stated as the findings from what was loaded (LLR-001), and no consumer observes whether it reads a file; slice 2's IF-199 "The function is pure" was granted |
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

**LLR-001** (CLARITY; detail 1,966 to 2,523 characters: over 2,000). Gains four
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

- **D7 proposed**: IF-089's "`analyze` ... does no I/O" (purity: the judging
  call's result is stated as the findings from what was loaded, LLR-001's
  words; no consumer observes a read; slice 2's IF-199 purity clause was
  granted). Kept as docstring prose pending the ruling.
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

## The rest of this record

The remaining groups' sections and the closing sections (the counts, the mechanical checks, the rows and cases amended, the acts owed, the tests run, the D7 proposals, the clauses brought back and found-not-fixed) follow in the slice's later commits.
