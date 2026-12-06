"""A `constrains` cell routes as traced text, over a real three-commit history
(WI-1024).

Split verbatim out of `test_constrains.py` (WI-1039): both cases here build a
git repository committed three times and walk the routed-amendment ranges
between its commits, so the module is in `tests/conftest.py` `SLOW_MODULES`
and runs at slice/phase close and in CI. Their in-process pin is
`test_constrains.py` (the cell's grammar, coverage and traced class, through
`trace.main` over synthetic registries), whose repository builder this module
imports.
"""

from test_constrains import _two_ranges, acceptance_record, intake


def test_a_constrains_only_change_routes_with_no_accepted_cell_moved(tmp_path):
    """Implements: TC-530"""
    root, (accepted, constrained, _companions) = _two_ranges(tmp_path)
    records = acceptance_record.staged_spine_amendments(root, accepted, constrained)
    by_id = {r["id"]: r for r in records}
    assert set(by_id) == {"SR-001", "LLR-001"}
    for rec in by_id.values():
        # The pointer moves no accepted text, on either tier.
        assert set(rec["traced"]) == {"Constrains"} and not rec["accepted"], rec
    routed, refusal = intake._routed_amendments(root, accepted, constrained)
    assert refusal is None
    assert {r["id"]: set(r["routed"]) for r in routed} == {
        "SR-001": {"Constrains"},
        "LLR-001": {"Constrains"},
    }
    drafts, refusal = intake._amendment_drafts(root, accepted, constrained)
    assert refusal is None
    (draft,) = drafts
    assert draft["kind"] == "adjudication"
    assert draft["adjudicates"] == ["LLR-001", "SR-001"]


def test_a_companion_cell_change_amends_accepted_text_alone(tmp_path):
    """Implements: TC-530"""
    root, (_accepted, constrained, companions) = _two_ranges(tmp_path)
    records = acceptance_record.staged_spine_amendments(root, constrained, companions)
    (rec,) = records
    assert rec["id"] == "LLR-002"
    assert set(rec["accepted"]) == {"Dimensions", "OutOfDomain"}
    assert not rec["traced"], rec
    routed, refusal = intake._routed_amendments(root, constrained, companions)
    assert refusal is None
    (minted,) = routed
    assert minted["id"] == "LLR-002" and not minted["routed"]
    drafts, refusal = intake._amendment_drafts(root, constrained, companions)
    assert refusal is None
    (draft,) = drafts
    assert draft["adjudicates"] == ["LLR-002"]
