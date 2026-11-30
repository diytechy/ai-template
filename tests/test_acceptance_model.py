"""The acceptance model read directly: what owes an act, measured against the
recorded copies (LLR-565).

The spine half is read over `routed_link_fixtures`' four accepted chains,
each recorded whole; the assumption half over the brief tests' assumption
fixture. In process, with no git and no subprocess.

Implements: TC-664
"""

import routed_link_fixtures as fx
from conftest import load_script
from test_trace_briefs import _ASSUMPTIONS, _assumption_tree

TRACE = load_script("trace")
SNAP = load_script("baseline_snapshot")


def test_an_entry_with_no_row_owing_a_first_acceptance_is_a_re_acceptance(tmp_path):
    """A chain whose only owing row moved from its copy is a re-acceptance;
    a chain holding a row that owes its first acceptance is a first one."""
    root = tmp_path / "repo"
    rows = fx.seed(root)
    rows[fx.LLR_REL]["LLR-001"]["detail"] = fx.DETAIL_MOVED.format(1)
    rows[fx.TC_REL]["TC-002"]["status"] = "Drafted"
    fx.write(root, rows)
    kinds = {entry["id"]: entry["kind"] for entry in fx.model(root)}
    assert kinds == {"SR-001": "reaccept", "SR-002": "accept"}


def test_a_drafted_row_unchanged_since_its_record_is_listed_as_drafted(tmp_path):
    """A Drafted row identical to its recorded copy still owes its first
    acceptance, listed with no cell moved, and its chain's rows that neither
    moved nor owe are left out."""
    root = tmp_path / "repo"
    rows = fx.base_rows()
    rows[fx.TC_REL]["TC-002"]["status"] = "Drafted"
    fx.seed(root, rows=rows)  # recorded as it stands
    (entry,) = fx.model(root)
    assert (entry["id"], entry["kind"]) == ("SR-002", "accept")
    listed = [(row["id"], row["state"], row["cells"]) for row in entry["rows"]]
    assert listed == [("TC-002", "drafted", [])]


def test_a_requirement_the_record_lacks_awaits_its_first_acceptance_with_every_row(
    tmp_path,
):
    """A listed requirement the existing record lacks is stated as awaiting
    its first acceptance, and every row of its chain is listed, owing or not."""
    root = tmp_path / "repo"
    rows = fx.seed(root)
    rows[fx.SR_REL]["SR-005"] = {**fx._sr(5), "status": "Drafted"}
    rows[fx.LLR_REL]["LLR-005"] = fx._llr(5)
    rows[fx.TC_REL]["TC-005"] = fx._tc(5)
    fx.write(root, rows)
    (entry,) = fx.model(root)
    assert (entry["id"], entry["kind"]) == ("SR-005", "accept")
    assert "awaiting its first acceptance" in entry["no_baseline_reason"], entry
    listed = [(row["kind"], row["id"], row["state"]) for row in entry["rows"]]
    assert listed == [
        ("SR", "SR-005", "current"),
        ("LLR", "LLR-005", "current"),
        ("TC", "TC-005", "current"),
    ]


def test_with_no_record_only_a_chain_owing_a_first_acceptance_is_listed_whole(
    tmp_path,
):
    """With no record at all nothing is compared: only the chain holding a row
    that owes its first acceptance is listed, its entry stating that the
    repository has accepted nothing and listing every row of the chain, and an
    accepted chain is not listed."""
    root = tmp_path / "repo"
    rows = fx.base_rows()
    rows[fx.LLR_REL]["LLR-002"]["status"] = "Drafted"
    fx.write(root, rows)
    entries = fx.model(root)
    assert [entry["id"] for entry in entries] == ["SR-002"], entries
    (entry,) = entries
    assert entry["kind"] == "accept"
    assert "has accepted nothing" in entry["no_baseline_reason"], entry
    listed = [(row["kind"], row["id"], row["state"]) for row in entry["rows"]]
    assert listed == [
        ("SR", "SR-002", "current"),
        ("LLR", "LLR-002", "current"),
        ("TC", "TC-002", "current"),
    ]


def _assumption_model(root):
    reg = TRACE.load_registries(root / "docs")
    return TRACE.assumption_owing_model(root, reg.srs, reg.tcs)


def test_the_assumption_model_gives_each_owing_row_its_chain_and_nothing_when_none_owes(
    tmp_path,
):
    """Each assumption and surrogate owing an act comes with its identity, why
    it owes, its moved cells and its chain; with none owing the model is an
    empty list, an answer rather than a failure."""
    drafted = tmp_path / "drafted"
    _assumption_tree(drafted)
    model = {
        rid: (why, cells, chain)
        for rid, why, cells, chain in _assumption_model(drafted)
    }
    assert list(model) == ["DA-001", "DA-002", "SUR-001", "SUR-002"]
    why, cells, chain = model["DA-001"]
    assert (why, cells, chain["id"], chain["kind"]) == (
        "Drafted, never accepted",
        [],
        "DA-001",
        "assumption",
    )
    assert [sid for sid, _title, _text in chain["citing"]] == ["SR-001"]
    assert model["DA-002"][2]["surrogate"]["id"] == "SUR-001"
    assert model["SUR-002"][2]["kind"] == "surrogate"

    moved = tmp_path / "moved"
    _assumption_tree(moved)
    SNAP.copy_live(moved, seed=True)
    path = moved / "docs" / "requirements" / "assumptions.toml"
    path.write_text(
        path.read_text(encoding="utf-8").replace(
            "prints as the operator's terminal does.",
            "prints as the operator's own terminal does.",
        ),
        encoding="utf-8",
        newline="\n",
    )
    model = {rid: (why, cells) for rid, why, cells, _chain in _assumption_model(moved)}
    why, cells = model["DA-003"]
    assert why == "DRIFTED"
    assert [(b, a) for _name, b, a in cells if "own terminal" in a], cells

    settled = tmp_path / "settled"
    _assumption_tree(settled, _ASSUMPTIONS.replace('"Drafted"', '"Accepted"'))
    assert _assumption_model(settled) == []
