"""The BOUNDARY of the acceptance-record split (WI-521 slice 1).

`acceptance_record.py` came out of `check_trajectory.py` verbatim, so the
amendment and mirror RULES themselves are already covered where they always
were — `tests/test_trajectory_staged.py` drives them through the CLI and
`tests/test_baseline_snapshot.py` through the API. Re-asserting them here would
be duplication, and the thing a verbatim move can silently lose is not a rule
but the LINE: the seam that made the cut honest, and the shims that make it
invisible to callers.

So every test here pins the boundary rather than a finding:

  * the module's dependency surface, which is the whole argument for the cut —
    two names and no filesystem;
  * that it never reaches back up into the checker (the extracted module must
    stay BELOW every module that reads it, `WI-483`'s rule);
  * that `check_trajectory` re-exports the same OBJECTS rather than
    re-implementing anything, so a second opinion cannot grow;
  * that `_git` resolves to the one declared home in both modules.
"""

import ast

from conftest import SCRIPTS, load_script

acceptance_record = load_script("acceptance_record")
baseline_snapshot = load_script("baseline_snapshot")
check_trajectory = load_script("check_trajectory")

SOURCE = (SCRIPTS / "acceptance_record.py").read_text(encoding="utf-8")
TREE = ast.parse(SOURCE)

# Every name the module defines at module scope and re-exports through the
# checker. The list is EXPLICIT rather than derived from `dir()`: the point of
# the shim is that a caller written against the old spelling still resolves, and
# a derived list would silently shrink with the thing it is meant to hold.
MOVED = (
    "SPINE_CSVS",
    "SPINE_TABLE",
    "SPINE_COLUMN",
    "SPINE_TRACED_CELLS",
    "SPINE_ACCEPTED_CELLS",
    "HAT_REFS_CELL",
    "SNAPSHOT_DIR",
    "SNAPSHOT_README",
    "_ACCEPTED_TEXT",
    "_spine_stem",
    "_spine_carriers",
    "_spine_rows_at",
    "_spine_revs",
    "_snapshot_survives",
    "_snapshot_write_revs",
    "spine_cell_class",
    "traced_cells",
    "split_changed_cells",
    "staged_spine_amendments",
    "staged_spine_findings",
    "staged_hat_refs_findings",
    "staged_snapshot_findings",
    "committed_snapshot_findings",
)


def _imported_roots():
    """Top-level module names this file imports, anywhere — function bodies
    included, so a deferred import cannot hide from the census."""
    roots = set()
    for node in ast.walk(TREE):
        if isinstance(node, ast.Import):
            roots.update(alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module and node.level == 0:
            roots.add(node.module.split(".")[0])
    return roots


def test_the_dependency_surface_is_the_argument_for_the_split():
    """Two names, and that is the whole import list.

    This is the measurement that made the cut defensible rather than a line
    count: the 677 moved lines referenced exactly `spine_carrier` and one git
    primitive out of everything `check_trajectory.py` had in scope — no
    `argparse`, `csv`, `re`, `difflib`, `configparser` or `pathlib`. A seam that
    narrow is found, not carved. If a future edit widens it, the split's premise
    has changed and that should be argued, not absorbed.
    """
    # `tomllib` joined with the merge's re-acceptance scope check (LLR-273): the
    # act ledger (IF-220, whose declared consumer this module is) is the one
    # record of which rows an act re-accepted, and reading it at two revisions
    # is a TOML parse. Its owner's parser cannot be imported here — the owner
    # imports the checker that imports this module — so the widening is one
    # stdlib parser, not a sibling. `hashlib` and `json` joined with the
    # row-text identity (`accepted_text_digest`, IF-129): a digest over the
    # row's accepted cells serialized as sorted JSON, beside the comparison
    # basis it shares, so it is two stdlib modules, not a sibling either.
    # `record_rows` joins at WI-1060: the one statement of what an act writes
    # into the record, row by row, which the writer composes with and these
    # mirror rules re-derive. It imports neither module (the cell comparison
    # is passed in), so the edge runs one way and no cycle grows.
    assert _imported_roots() == {
        "record_rows",
        "spine_carrier",
        "kitlib",
        "sys",
        "pathlib",
        "tomllib",
        "hashlib",
        "json",
    }, sorted(_imported_roots())
    # `sys`/`pathlib` are the sanctioned-sibling fallback only — they must not
    # be reachable as module attributes for a rule to use.
    assert not hasattr(acceptance_record, "csv")
    assert not hasattr(acceptance_record, "re")


def test_it_never_reads_the_working_tree():
    """Every read goes through git, which is what "compares two trees" MEANS.

    `check_trajectory.py`'s other half is a working-tree validator; this half
    asks what a revision held. If a rule here ever calls `open()` or builds a
    `Path`, the two halves have started answering the same question again and
    the boundary sentence in the module docstring has stopped being true.
    """
    calls = {
        node.func.id
        for top in TREE.body
        if isinstance(top, ast.FunctionDef)
        for node in ast.walk(top)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
    }
    # Scoped to the RULES, not the file: the sanctioned-sibling import guard at
    # module scope builds one `Path(__file__)` to find its own directory, which
    # is the house idiom every extracted sibling carries and reads no repository
    # content at all.
    assert "open" not in calls
    assert "Path" not in calls


def test_it_does_not_import_the_module_it_came_out_of():
    """The extracted module sits BELOW its reader (WI-483's layering rule).

    `check_trajectory` imports this one unguarded; the reverse edge would be a
    cycle, and `tests/test_import_layers.py` would fail on it. Pinned here too
    because that file measures the whole graph while this states the one edge
    the split created, so a reader of either learns the direction.
    """
    assert "check_trajectory" not in _imported_roots()
    assert not hasattr(acceptance_record, "check_trajectory")


def test_held_status_owns_IF_196():
    """The held-status readers moved out whole, so IF-196 has one home.

    The new module declares the seam and carries its contract body, and this
    one declares neither: a contract left behind in both docstrings would be
    two owners of one interface row. The import runs one way, `held_status`
    reading this module and never the reverse, so the move cannot have built a
    cycle. A move that copied the section instead of cutting it is caught by the
    names: none of them may still be defined here.
    """
    held = (SCRIPTS / "held_status.py").read_text(encoding="utf-8")
    held_tree = ast.parse(held)
    held_doc = ast.get_docstring(held_tree)
    own_doc = ast.get_docstring(TREE)
    assert "Contracts: IF-196 " in held_doc
    assert "Contract IF-196:" in held_doc
    declared = next(ln for ln in own_doc.splitlines() if ln.startswith("Contracts:"))
    assert "IF-196" not in declared
    assert "Contract IF-196:" not in own_doc
    assert "held_status" not in _imported_roots()
    moved = {
        "NEEDS_REGISTRY",
        "HELD_STATUS_REGISTRIES",
        "STATUS_TABLES",
        "_status_cells",
        "_status_delta",
        "_offspine_status_moves",
        "staged_status_moves",
        "merge_status_moves",
        "pending_status_moves",
        "held_status_lines",
        "held_status_refusal",
        "committed_status_moves",
    }
    held_names = {
        getattr(node, "name", None) or getattr(node.targets[0], "id", None)
        for node in held_tree.body
        if isinstance(node, (ast.FunctionDef, ast.Assign))
    }
    assert moved <= held_names, sorted(moved - held_names)
    assert not moved & {
        getattr(node, "name", None) or getattr(node.targets[0], "id", None)
        for node in TREE.body
        if isinstance(node, (ast.FunctionDef, ast.Assign))
    }


# The definitions WI-1045 moved, verbatim, to `landing_rules`: the ruling sync,
# the parent-first judgement and the trunk mint's acceptance arms. EXPLICIT for
# the reason `MOVED` is: a derived list would shrink with what it guards.
LANDING_RULES = (
    "OPEN_ITEMS_REGISTRY",
    "WORK_DIR",
    "ARCHIVE_WORK_DIR",
    "_PENDING",
    "_git_paths",
    "_show",
    "_tree_specs",
    "_registry_states",
    "_ruled_items",
    "_citing_rows",
    "_sync_gap",
    "_raw_done_when",
    "ruling_sync_lines",
    "_judged_lines",
    "_sync_lines",
    "staged_ruling_sync_lines",
    "commit_ruling_sync_lines",
    "parent_first_tiers",
    "_parent_first_names",
    "_status_moved",
    "_parent_statuses",
    "parent_first_lines",
    "staged_parent_first_lines",
    "commit_parent_first_lines",
    "_latest_reaccept",
    "_no_later_writer",
    "_row_settled",
    "_routed_unmoved",
    "_tier_sides",
    "_settled_row",
    "settled_amendments",
    "unanchored_rows",
    "text_as_bound",
)


def _defined(tree):
    """The names a module defines at module scope: functions and assignments."""
    return {
        getattr(node, "name", None) or getattr(node.targets[0], "id", None)
        for node in tree.body
        if isinstance(node, (ast.FunctionDef, ast.Assign))
    }


def _imported_from(tree, module):
    """The names a module imports from `module`, anywhere in it."""
    return {
        alias.name
        for node in ast.walk(tree)
        if isinstance(node, ast.ImportFrom) and node.module == module
        for alias in node.names
    }


def _rule_calls(tree):
    """The bare names a module's functions call."""
    return {
        node.func.id
        for top in tree.body
        if isinstance(top, ast.FunctionDef)
        for node in ast.walk(top)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
    }


def test_landing_rules_own_IF_308_and_the_rules_that_moved():
    """The landing rules moved out whole (WI-1045), so IF-308 has one home.

    `landing_rules` declares CMP-008 and the seam, and carries its contract
    body; this module declares neither, since a body left in both docstrings
    would be two owners of one row. Every moved name is defined there and none
    here, so the move was a cut, not a copy, and left no second name behind.
    The import runs one way. The judged-text identity stays one function: the
    rules import it from here and define none. And the rules, like this
    module's, read two git trees and never the working tree.
    """
    tree = ast.parse((SCRIPTS / "landing_rules.py").read_text(encoding="utf-8"))
    doc = ast.get_docstring(tree)
    own_doc = ast.get_docstring(TREE)
    assert "Component: CMP-008" in doc.splitlines()
    assert "Contracts: IF-308 " in doc
    assert "Contract IF-308:" in doc
    declared = next(ln for ln in own_doc.splitlines() if ln.startswith("Contracts:"))
    assert "IF-308" not in declared
    assert "Contract IF-308:" not in own_doc
    assert "landing_rules" not in _imported_roots()
    moved = set(LANDING_RULES)
    assert moved <= _defined(tree), sorted(moved - _defined(tree))
    assert not moved & _defined(TREE), sorted(moved & _defined(TREE))
    assert "accepted_text_digest" not in _defined(tree)
    assert "accepted_text_digest" in _imported_from(tree, "acceptance_record")
    assert not {"open", "Path"} & _rule_calls(tree)


def test_the_checker_re_exports_the_same_objects_not_copies():
    """Identity, not equality — a copy is how a second opinion starts.

    Every former spelling still resolves on `check_trajectory` (no caller
    moved), and each one IS the object the new module defines. Asserting
    equality would pass for a re-implementation that happened to agree today.

    The reference is `check_trajectory.acceptance_record` — the module object
    the checker itself imported — and NOT this file's `load_script` copy:
    `load_script` execs a fresh module that never enters `sys.modules`, so the
    two are legitimately different objects and comparing across them would
    measure the test harness rather than the shim.

    Implements: TC-153
    """
    source = check_trajectory.acceptance_record
    for name in MOVED:
        assert hasattr(acceptance_record, name), "moved name missing: " + name
        assert hasattr(check_trajectory, name), "shim missing: " + name
        assert getattr(check_trajectory, name) is getattr(source, name), (
            "check_trajectory.{} is not the acceptance_record object — a "
            "re-implementation, not a re-export".format(name)
        )


def test_the_moved_block_left_no_definition_behind():
    """The move was verbatim, so the old home defines none of it any more.

    Parses `check_trajectory.py`'s SOURCE rather than reading its namespace,
    because the re-export assignments above put every name back on the module
    object — the only place the difference is visible is the file itself.
    """
    old = ast.parse((SCRIPTS / "check_trajectory.py").read_text(encoding="utf-8"))
    defined = {
        node.name
        for node in old.body
        if isinstance(node, (ast.FunctionDef, ast.ClassDef))
    }
    assert not defined & set(MOVED), sorted(defined & set(MOVED))


def test_the_git_degrade_has_one_home_in_both_modules():
    """`kitlib.git.git_out` is the declared home for "git, or None".

    `check_trajectory._git` was a fourth copy of it that the D-8/`OI-16`
    consolidation missed — the same body plus an optional `stdin`, which is why
    it read as a different function. Both spellings are now that one object; a
    future edit that re-opens a local body fails here rather than drifting.
    """
    from kitlib import git as kitgit

    assert acceptance_record._git is kitgit.git_out
    assert check_trajectory._git is kitgit.git_out


def test_git_out_passes_batch_input_through():
    """The `stdin` parameter is load-bearing, not decorative.

    `committed_snapshot_findings` asks git about many blobs in ONE
    `cat-file --batch-check` call because that scan rides the always-on floor.
    Folding the fourth copy into `kitlib.git` had to carry that, so it is driven
    rather than assumed — and the default (no input) is driven beside it, since
    that is the behaviour every other caller of `git_out` already had.
    """
    from conftest import ROOT
    from kitlib import git as kitgit

    out = kitgit.git_out(ROOT, ["cat-file", "--batch-check"], stdin="HEAD\n")
    assert out is not None and " commit " in out
    assert kitgit.git_out(ROOT, ["rev-parse", "--verify", "HEAD"]) is not None


def test_the_cell_split_tables_still_cover_both_halves():
    """The one INVARIANT worth restating at the new home, because it is the
    reason the tables are here at all: a column in neither set falls through to
    ACCEPTED (fail-safe loud, never silently un-accepted), and the two halves
    must not disagree about a column they both name.

    Implements: TC-153
    """
    for rel, _ in acceptance_record.SPINE_CSVS:
        traced = acceptance_record.SPINE_TRACED_CELLS[rel]
        accepted = acceptance_record.SPINE_ACCEPTED_CELLS[rel]
        assert not traced & accepted, (rel, sorted(traced & accepted))
        assert acceptance_record.spine_cell_class(rel, "NoSuchColumn") == "accepted"


def test_the_amendment_walk_covers_every_tier_an_acceptance_act_blesses():
    """OI-100 gap 1 (WI-791): the amendment walk's universe is a SIBLING
    constant, equal to the acceptance act's — text an act can bless is text an
    amendment can move away from its blessing. `SPINE_CSVS` stays the three
    tiers its other readers (the first-acceptance mint, the test-first walk, the
    retired flip) were written for, so widening the walk changed none of them.

    Implements: TC-153
    """
    assert acceptance_record.AMENDMENT_CSVS == acceptance_record.ACCEPTANCE_ACT_CSVS
    walked = {col for _rel, col in acceptance_record.AMENDMENT_CSVS}
    assert {"SN-ID", "DA-ID", "SUR-ID"} <= walked
    assert [col for _rel, col in acceptance_record.SPINE_CSVS] == [
        "SR-ID",
        "LLR-ID",
        "TC-ID",
    ]


def test_no_snapshotted_tier_can_go_unseen_by_the_acceptance_rung():
    """The acceptance-act reader's registry set and the snapshot's are ONE closed
    statement (WI-572 REVIEW-A round 7, MAJOR 1).

    `lane_acceptance_refusal` walks `ACCEPTANCE_ACT_CSVS` — the four SPINE tiers,
    SN/SR/LLR/TC — while `baseline_snapshot.SNAPSHOTTED` names SEVEN registries
    whose `Status` a snapshot anchors. Both are hand-written literals, in
    different modules, hundreds of lines apart, and NOTHING joined them: a tier
    could be added to the snapshot and reach no acceptance reader at all,
    silently. The remaining narrowness is RULED — the operator's 2026-09-01 ruling
    scopes the act to SPINE rows, and the off-spine three carry acceptance cells
    governed by OI-30 D3 — so this pin does not decide the rung's width. It
    makes the boundary a statement someone must edit ON PURPOSE.

    ROUND 028 MOVED ONE TIER ACROSS IT, which is the pin working as intended:
    `stakeholder-needs.toml` left `OUTSIDE_THE_ACCEPTANCE_ACT` for the covered
    set, because SN is a spine tier and the half of DevStg-Reqs the dial holds
    for the operator — a lane flipping it is the worst case, not an exempt one.

    A new tier therefore fails HERE, naming itself, and its author has to put it
    on one side or the other.

    Implements: TC-153
    """
    snapshotted = set(baseline_snapshot.SNAPSHOTTED)
    refused = {rel for rel, _ in acceptance_record.ACCEPTANCE_ACT_CSVS}
    declared_out = set(acceptance_record.OUTSIDE_THE_ACCEPTANCE_ACT)

    # Neither side may name a registry the snapshot does not anchor...
    assert refused <= snapshotted, sorted(refused - snapshotted)
    assert declared_out <= snapshotted, sorted(declared_out - snapshotted)
    # ...the two sides are disjoint (a tier cannot be both refused and exempt)...
    assert not refused & declared_out, sorted(refused & declared_out)
    # ...and TOGETHER they are exhaustive, which is the property that makes
    # "a snapshotted tier no acceptance reader sees" unconstructible rather than
    # merely absent.
    assert refused | declared_out == snapshotted, sorted(
        snapshotted - (refused | declared_out)
    )


def test_an_off_spine_status_flip_is_not_the_act_this_rung_refuses(tmp_path):
    """The DELIBERATE half of the boundary above, driven rather than declared.

    The review found no test asserting either that the off-spine tiers are
    refused or that they are out of scope, so the omission read as an
    oversight from the outside. It is the ruling: a lane may move an interface
    row's `status`, and that is not the acceptance act on a spine row. (The SN
    tier was in this exempt set until round 028 and is now covered — see
    `tests/test_intake.py::test_a_lane_flipping_a_STAKEHOLDER_NEED_is_refused_and_mints_nothing`.) Driven
    against a real git tree so this pins the READER's behaviour, not a re-reading
    of the constant the test above already pins.

    Implements: TC-153
    """
    import subprocess

    def git(*args):
        subprocess.run(
            ["git", "-C", str(tmp_path)] + list(args),
            check=True,
            capture_output=True,
            stdin=subprocess.DEVNULL,
        )

    git("init")
    git("config", "user.email", "loop@example.com")
    git("config", "user.name", "Loop Test")
    req = tmp_path / "docs" / "requirements"
    req.mkdir(parents=True)
    interfaces = req / "interfaces.toml"
    interfaces.write_text(
        '[interface.IF-001]\nowner = "scripts/demo"\nstatus = "Drafted"\n',
        encoding="utf-8",
    )
    git("add", "-A")
    git("commit", "-q", "-m", "seed")

    # The flip an off-spine tier CAN carry: Drafted -> Accepted on its own cell.
    interfaces.write_text(
        '[interface.IF-001]\nowner = "scripts/demo"\nstatus = "Accepted"\n',
        encoding="utf-8",
    )
    git("add", "-A")
    git("commit", "-q", "-m", "accept the seam")

    assert acceptance_record.staged_acceptance_acts(tmp_path, "HEAD~1", "HEAD") == []
    assert (
        acceptance_record.lane_acceptance_refusal(tmp_path, "HEAD~1", "HEAD") is None
    ), "an off-spine flip is outside the ruled scope of this rung"


def test_the_snapshot_files_that_mirror_no_registry_widen_no_acceptance():
    """An adjudicated first acceptance may write the snapshot's prose stamp and
    its act ledger beside the copies of the registries it accepts in: neither
    is a registry, so neither widens the act past its scope."""
    sr = "docs/requirements/system-requirements.toml"
    snap = acceptance_record.SNAPSHOT_DIR + "/"
    delta = (
        [{"id": "SR-001", "registry": sr}],
        [
            "rewrote " + snap + sr,
            "rewrote " + snap + acceptance_record.SNAPSHOT_README,
            "rewrote " + snap + acceptance_record.SNAPSHOT_ACTS,
        ],
        None,
    )
    acted = {"accept": {"SR-001": sr}, "reaccept": {}}
    assert (
        acceptance_record.adjudication_acceptance_refusal({"SR-001"}, acted, delta)
        is None
    )


def test_the_text_digest_takes_its_width_from_the_done_when_digest(monkeypatch):
    """IF-326: a verdict or a ruling binds the text it judged by the digest's
    exact string, so every text digest is cut to one width, which the
    Done-when blessing's digest owns. The record's digest reads it from there
    rather than repeating the number: changed at the owner, it follows.

    Implements: TC-461"""
    from kitlib import done_when

    sr = "docs/requirements/system-requirements.toml"
    row = {"SR-ID": "SR-001", "Title": "a requirement", "Status": "Accepted"}
    width = len("sha256:") + done_when._DIGEST_CHARS
    record = acceptance_record.accepted_text_digest(sr, "SR-ID", row)
    blessing = done_when.digest("WI-001", "", "")
    assert record.startswith("sha256:") and len(record) == width
    assert blessing.startswith("sha256:") and len(blessing) == width
    monkeypatch.setattr(done_when, "_DIGEST_CHARS", 9)
    assert (
        len(acceptance_record.accepted_text_digest(sr, "SR-ID", row))
        == len("sha256:") + 9
    )


def test_the_walks_readers_return_no_rows_where_git_cannot_answer(tmp_path):
    """Off a git repository the two-tree walk yields nothing, so the amendment,
    acceptance-act and drafted-row readers each return no rows rather than
    raising (LLR-158).

    Implements: TC-153"""
    assert acceptance_record.staged_spine_amendments(tmp_path) == []
    assert acceptance_record.staged_acceptance_acts(tmp_path, "HEAD", None) == []
    assert acceptance_record.staged_drafted_rows(tmp_path) == []
