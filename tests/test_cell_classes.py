"""Each new cell's class — traced or accepted — driven through the amendment
classifier over real git trees (TC-222, LLR-225).

The cells the assumption tier and its neighbours introduce, each on an
ACCEPTED row whose one change is that cell, compared across two committed
trees. A traced cell is a pointer at another row: moving it reports no drift
from the recorded copy. An accepted cell is a statement the row makes: moving
it is drift owed a re-acceptance.

Registered in `tests/conftest.py`'s `SLOW_MODULES`: its fixture builds and
commits a real git repository, which the per-commit tier does not run.

Implements: TC-222
"""

import subprocess

import pytest
from conftest import load_script, pin_autocrlf

acceptance_record = load_script("acceptance_record")
baseline_snapshot = load_script("baseline_snapshot")

# The TOML key is the carrier's (`migrate_carrier.KEY`) where the carrier maps
# the cell today, and the column name itself where the cell's carrier key lands
# with its own tier: the classifier is keyed by the column, which is what is
# under test.

MIGRATE = load_script("migrate_carrier")

_SR = ("docs/requirements/system-requirements.toml", "SR-ID")
_TC = ("docs/test/test-cases.toml", "TC-ID")
_SN = ("docs/requirements/stakeholder-needs.toml", "SN-ID")
_STK = ("docs/requirements/stakeholder-needs.toml", "STK-ID")
_IF = ("docs/requirements/interfaces.toml", "IF-ID")
_B = ("docs/requirements/external.toml", "B-ID")
_EXT = ("docs/requirements/external.toml", "EXT-ID")
_DA = ("docs/requirements/assumptions.toml", "DA-ID")

# (registry, id column, row id, column, class)
CELL_CLASSES = [
    (*_SR, "SR-001", "DA-Refs", "traced"),
    (*_SR, "SR-002", "Coincident", "accepted"),
    (*_SR, "SR-003", "Delivered-With", "accepted"),
    (*_SR, "SR-004", "Form", "accepted"),
    (*_TC, "TC-001", "Assumption-Refs", "traced"),
    (*_TC, "TC-002", "Inputs", "accepted"),
    (*_TC, "TC-003", "MaxAge", "accepted"),
    (*_TC, "TC-004", "Sampling", "accepted"),
    (*_TC, "TC-005", "SampleSize", "accepted"),
    (*_TC, "TC-006", "AcceptanceRule", "accepted"),
    (*_SN, "SN-001", "Stakeholder-Refs", "traced"),
    (*_SN, "SN-002", "Source", "traced"),
    (*_STK, "STK-01", "Name", "accepted"),
    (*_STK, "STK-02", "Description", "accepted"),
    (*_STK, "STK-03", "Party", "accepted"),
    (*_IF, "IF-001", "BridgedBy", "traced"),
    (*_IF, "IF-002", "Coincident", "accepted"),
    (*_B, "B-01", "System", "accepted"),
    (*_EXT, "EXT-001", "Mediates", "accepted"),
    (*_DA, "DA-001", "ObstacleHats", "traced"),
]


def test_delivered_with_has_a_carrier_key_and_is_accepted_content():
    assert MIGRATE.KEY["Delivered-With"] == "delivered_with"
    assert (
        acceptance_record.spine_cell_class(
            "docs/requirements/system-requirements.toml", "Delivered-With"
        )
        == "accepted"
    )


def _cell_rows(value):
    """Each registry's text: one ACCEPTED row per case, carrying its cell at
    `value`. Rows sharing a file (needs and stakeholders; the frame's tiers)
    land in that one file under their own tables."""
    carrier = load_script("spine_carrier")
    files = {}
    for rel, id_col, rid, column, _cls in CELL_CLASSES:
        files.setdefault(rel, []).append(
            '[{}.{}]\n{} = "{}"\nstatus = "Accepted"\n'.format(
                carrier.REGISTRY_TABLE[id_col],
                rid,
                MIGRATE.KEY.get(column, column),
                value,
            )
        )
    return {rel: "\n".join(blocks) for rel, blocks in files.items()}


@pytest.fixture(scope="module")
def amended_cells(tmp_path_factory):
    """A git repository whose second commit moves every case's one cell."""
    root = tmp_path_factory.mktemp("cell-classes")

    def git(*args):
        subprocess.run(
            ["git", "-C", str(root), *args],
            check=True,
            capture_output=True,
            stdin=subprocess.DEVNULL,
        )

    def write(value):
        for rel, text in _cell_rows(value).items():
            path = root / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(text.encode("utf-8"))

    git("init")
    pin_autocrlf(root)  # WI-461/WI-465; see conftest.pin_autocrlf
    git("config", "user.email", "loop@example.com")
    git("config", "user.name", "Loop Test")
    write("recorded")
    git("add", "-A")
    git("commit", "-q", "-m", "the recorded copy")
    write("moved")
    git("add", "-A")
    git("commit", "-q", "-m", "one cell moves on each row")
    return root


@pytest.mark.parametrize(
    "rel,id_col,rid,column,cls",
    [pytest.param(*case, id=case[3] + "@" + case[1]) for case in CELL_CLASSES],
)
def test_each_new_cell_is_classed_traced_or_accepted(
    amended_cells, rel, id_col, rid, column, cls
):
    before = acceptance_record._spine_rows_at(amended_cells, "HEAD~1:", rel, id_col)
    after = acceptance_record._spine_rows_at(amended_cells, "HEAD:", rel, id_col)
    split = acceptance_record.split_changed_cells(rel, id_col, before[rid], after[rid])
    assert split[cls] == {column: ("recorded", "moved")}, split
    other = "accepted" if cls == "traced" else "traced"
    assert split[other] == {}, split
    # The recorded copy is the first tree: a traced move is no drift, an
    # accepted one is drift owed a re-acceptance.
    drifted = baseline_snapshot.drifted_cells(rel, id_col, after[rid], before)
    assert drifted == ({column: ("recorded", "moved")} if cls == "accepted" else {})
    assert baseline_snapshot.is_drifted(rel, id_col, after[rid], before) is (
        cls == "accepted"
    )


def test_off_spine_registries_have_a_traced_half_now():
    """Before this table every off-spine cell counted as accepted: the residual
    rule reads a cell no table names as accepted, and no table named an
    off-spine registry. The traced half is two pointers, and every other cell
    stays the fail-safe accepted."""
    assert acceptance_record.OFFSPINE_TRACED_CELLS == {
        "docs/requirements/interfaces.toml": frozenset({"BridgedBy"}),
        "docs/requirements/assumptions.toml": frozenset({"ObstacleHats"}),
    }
    for rel, cells in acceptance_record.OFFSPINE_TRACED_CELLS.items():
        for column in cells:
            assert acceptance_record.spine_cell_class(rel, column) == "traced"
        assert acceptance_record.spine_cell_class(rel, "Notes") == "accepted"


def test_every_other_assumption_and_surrogate_cell_is_accepted_content():
    """Off the two pointers, every cell of the assumptions registry's two tiers
    is a statement the row makes, and moving it re-opens the row's acceptance."""
    from kitlib import spine

    carrier = load_script("spine_carrier")
    rel = "docs/requirements/assumptions.toml"
    for id_col in ("DA-ID", "SUR-ID"):
        for key in spine.OFFSPINE_KEYS[id_col]:
            column = carrier.REGISTRY_COLUMN[key]
            want = "traced" if column == "ObstacleHats" else "accepted"
            assert acceptance_record.spine_cell_class(rel, column) == want, column


def _split_row(text, tier):
    """`(traced names, accepted names)` of the reference's split-table row for
    `tier`, each the set of back-quoted names in its cell."""
    import re

    row = next(line for line in text.splitlines() if line.startswith("| " + tier))
    cells = row.split("|")
    return tuple(set(re.findall(r"`([^`]+)`", cells[i])) for i in (2, 3))


def test_the_reference_split_table_lists_each_new_cell_in_its_class():
    """The registry machinery reference's traced-versus-accepted table mirrors
    the classes: each new cell sits in its column, and the residual paragraph
    under it names the off-spine statements read as accepted."""
    from conftest import ROOT

    text = (ROOT / "docs" / "registry-machinery-reference.md").read_text(
        encoding="utf-8"
    )
    section = text.split("## 10. The traced-vs-accepted cell split", 1)[1]
    section = section.split("\n## ", 1)[0]
    want = {
        "SR |": ({"DA-Refs"}, {"Coincident", "Form"}),
        "TC |": (
            {"Assumption-Refs"},
            {"Inputs", "MaxAge", "Sampling", "SampleSize", "AcceptanceRule"},
        ),
        "SN |": ({"Stakeholder-Refs", "Source"}, set()),
        "IF (off-spine)": ({"BridgedBy"}, set()),
        "DA (off-spine)": ({"ObstacleHats"}, set()),
    }
    for tier, (traced, accepted) in want.items():
        got_traced, got_accepted = _split_row(section, tier)
        assert traced <= got_traced and accepted <= got_accepted, tier
        assert not (traced | accepted) & (got_traced & got_accepted), tier
    residual = section.split("Every\ncell neither table names", 1)[1].split("\n\n")[0]
    for name in ("`Name`", "`Description`", "`Party`", "`System`", "`Mediates`"):
        assert name in residual, name
