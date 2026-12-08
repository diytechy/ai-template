"""Assumption-only cases remain visible at both adjudication checkpoints."""

import pytest
from conftest import load_script, set_process_key

pytestmark = pytest.mark.smoke

ab = load_script("adjudicate_brief")
carrier = load_script("spine_carrier")


def assumption_repo(tmp_path):
    requirements = tmp_path / "docs/requirements"
    requirements.mkdir(parents=True)
    (requirements / "assumptions.toml").write_text(
        '[assumption.DA-011]\nassumption = "A new reader understands the code."\n'
        'falsifier = "A reader cannot explain the code."\n'
        'status = "Accepted"\nstanding = "active"\n',
        encoding="utf-8",
    )
    tests = tmp_path / "docs/test"
    tests.mkdir()
    (tests / "test-cases.toml").write_text(
        '[test.TC-279]\nassumption_refs = ["DA-011"]\n'
        'method = "Ask a new reader."\nexpected = "The reader explains it."\n'
        'max_age = 90\nautomated = "No"\nstatus = "Drafted"\n'
        'evidence = "docs/test/inspection.md"\ntier = "Release"\n',
        encoding="utf-8",
    )
    set_process_key(tmp_path, "authority", "operator_accepts_through", "DevStg-Needs")
    return tmp_path


def assert_chain(text):
    assert "DA-011" in text
    assert "A new reader understands the code." in text
    assert "A reader cannot explain the code." in text
    assert "Standing**: active" in text
    assert "TC-279" in text
    assert "Ask a new reader." in text


def test_first_acceptance_shows_assumption_only_case(tmp_path):
    """Implements: TC-308"""
    root = assumption_repo(tmp_path)
    text, reason = ab.compose(
        root,
        {"WI-ID": "WI-001", "Brief": "first-acceptance", "Adjudicates": "TC-279"},
        "verdict.md",
    )
    assert reason is None, reason
    assert_chain(text)
    assert "TC TC-279 [AWAITING FIRST ACCEPTANCE]" in text
    # The act's `--accepts` argument is the act brief's, derived from the
    # committed verdict (WI-912): the judging brief names no registry token.
    assert "=WI-001" not in text


def _second_case(root):
    """A second Drafted assumption-only case beside TC-279, so a scope naming
    only it leaves TC-279 outside the act."""
    cases = root / "docs/test/test-cases.toml"
    cases.write_text(
        cases.read_text(encoding="utf-8")
        + '\n[test.TC-280]\nassumption_refs = ["DA-011"]\n'
        'method = "Ask a second reader."\nexpected = "They explain it."\n'
        'max_age = 90\nautomated = "No"\nstatus = "Drafted"\n'
        'evidence = "docs/test/inspection.md"\ntier = "Release"\n',
        encoding="utf-8",
    )


def _first(root, scope):
    return ab.compose(
        root,
        {"WI-ID": "WI-001", "Brief": "first-acceptance", "Adjudicates": scope},
        "verdict.md",
    )


def test_first_acceptance_takes_the_sr_chains_intersection_for_a_case(tmp_path):
    """Implements: TC-308"""
    root = assumption_repo(tmp_path)
    _second_case(root)
    # Outside the act's scope: TC-279 is not shown beside the in-scope case.
    text, reason = _first(root, "TC-280")
    assert reason is None, reason
    assert "TC TC-280 [AWAITING FIRST ACCEPTANCE]" in text
    assert "TC TC-279 [" not in text
    # The rung held for the operator: nothing is this session's to accept.
    set_process_key(root, "authority", "operator_accepts_through", "DevStg-Release")
    text, reason = _first(root, "TC-279")
    assert text is None and "operator_accepts_through" in reason, reason
    # Not Drafted: an accepted case awaits no first acceptance.
    set_process_key(root, "authority", "operator_accepts_through", "DevStg-Needs")
    cases = root / "docs/test/test-cases.toml"
    cases.write_text(
        cases.read_text(encoding="utf-8").replace(
            'status = "Drafted"', 'status = "Accepted"', 1
        ),
        encoding="utf-8",
    )
    text, reason = _first(root, "TC-279")
    assert text is None and "still awaiting a first acceptance" in reason, reason


def test_first_acceptance_derives_the_test_token_and_never_the_assumption(
    tmp_path,
):
    """Implements: TC-308"""
    import trace as tr

    root = assumption_repo(tmp_path)
    reg = tr.load_registries(root / "docs")
    registries = {}
    chain, _awaiting = ab._render_assumption_cases(root, reg, {"TC-279"}, registries)
    assert any("DA-011" in line for line in chain)
    assert registries == {"docs/test/test-cases.toml": {"TC-279": True}}


def test_rejudge_shows_assumption_only_case(tmp_path, monkeypatch):
    """Implements: TC-309"""
    root = assumption_repo(tmp_path)
    case = carrier.load(root / "docs/test/test-cases.toml", "TC-ID")[0]
    monkeypatch.setattr(ab.rejudge, "checkpoint_for", lambda *a: "release")
    monkeypatch.setattr(
        ab.rejudge, "due_cases", lambda *a, **kw: [{"tc": "TC-279", "row": case}]
    )
    monkeypatch.setattr(ab.rejudge, "explain", lambda d: "No result recorded.")
    text, reason = ab.compose(
        root,
        {"WI-ID": "WI-002", "Brief": "rejudge", "Adjudicates": "TC-279"},
        "verdict.md",
    )
    assert reason is None, reason
    assert_chain(text)
    assert "- TC-279 — observes DA-011" in text
    case_at = text.index("- TC-279 — observes DA-011")
    method_at = text.index("Method:")
    assert method_at > case_at
    for shown in (
        "DA-011",
        "A new reader understands the code.",
        "A reader cannot explain the code.",
        "Standing**: active",
    ):
        assert text.index(shown) < case_at


def test_rejudge_refuses_an_unresolved_assumption_or_a_missing_cell(
    tmp_path, monkeypatch
):
    """Implements: TC-309"""
    root = assumption_repo(tmp_path)
    case = carrier.load(root / "docs/test/test-cases.toml", "TC-ID")[0]
    monkeypatch.setattr(ab.rejudge, "checkpoint_for", lambda *a: "release")
    monkeypatch.setattr(ab.rejudge, "explain", lambda d: "No result recorded.")
    for row, cell in (
        ({**case, "Assumption-Refs": "DA-099"}, "DA-099"),
        ({key: value for key, value in case.items() if key != "Method"}, "Method"),
        ({key: value for key, value in case.items() if key != "Expected"}, "Expected"),
        ({key: value for key, value in case.items() if key != "MaxAge"}, "MaxAge"),
    ):
        monkeypatch.setattr(
            ab.rejudge, "due_cases", lambda *a, **kw: [{"tc": "TC-279", "row": row}]
        )
        text, reason = ab.compose(
            root,
            {"WI-ID": "WI-002", "Brief": "rejudge", "Adjudicates": "TC-279"},
            "verdict.md",
        )
        assert text is None
        assert cell in reason
