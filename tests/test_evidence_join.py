"""The evidence join — a test case's `Evidence` cell, read two ways: which
tests the spine links to a module (`trace.py --tests-for`, over
`kitlib.spine.module_tests` and the Implements index the code's tags make,
since a design row names no file), and whether an accepted case's `Tier`
agrees with the tier its evidence runs in (`kitlib.spine.tier_findings`).

In-process throughout: synthetic registries under `tmp_path` and the live
registries read as data, with no scaffold, subprocess or git, so the module
carries the smoke mark. That placement is the point of its last case: the tier
check over the live registry, bound to this repository's opt-in smoke marks,
runs in the smoke tier itself, so an accepted Smoke case whose evidence lost
its smoke mark (or moved to an unmarked module) fails the next smoke-tier run
and every full-suite run, rather than waiting for a sitting to notice.
"""

import sys
import warnings
from pathlib import Path

import pytest
from conftest import ROOT, load_script, smoke_tier_for
from kitlib import spine

pytestmark = pytest.mark.smoke

spine_carrier = load_script("spine_carrier")
arch_inputs = load_script("arch_inputs")
trace = load_script("trace")

LLR_REL = "docs/requirements/low-level-requirements.toml"
TC_REL = "docs/test/test-cases.toml"


def _case(tier, evidence, status="Accepted", cid="TC-001"):
    return {
        "TC-ID": cid,
        "Verifies": "LLR-001",
        "Tier": tier,
        "Evidence": evidence,
        "Status": status,
    }


def _tiers(table):
    """A `tier_of` over a literal {path: tier} table; anything else is not a
    test the harness runs."""
    return lambda path: table.get(path)


# --- the evidence cell, as the registry actually spells it --------------------


def test_evidence_items_read_every_spelling_the_registry_uses():
    """Implements: TC-255"""
    # Separators seen in the live cells: `;`, `; `, and a bare space between
    # node ids. A parenthetical note and a `#anchor` are not paths.
    cell = (
        "tests/test_a.py; tests/test_b.py::test_x tests/test_c.py::test_y[live];"
        "tests/test_d.py (to be extended at implementation);"
        "docs/test/inspection-procedures.md#some-anchor"
    )
    assert spine.evidence_items(cell) == [
        ("tests/test_a.py", ""),
        ("tests/test_b.py", "test_x"),
        ("tests/test_c.py", "test_y[live]"),
        ("tests/test_d.py", ""),
        ("docs/test/inspection-procedures.md", ""),
    ]
    assert spine.evidence_items("") == []
    assert spine.evidence_items(None) == []


def test_a_spaced_parametrization_stays_one_node():
    """Implements: TC-255"""
    # A separator inside a node's brackets belongs to the node: pytest ids may
    # carry spaces and `;`, and splitting there would invent two paths.
    cell = "tests/test_a.py::test_x[param one]; tests/test_b.py::test_y[a;b c]"
    assert spine.evidence_items(cell) == [
        ("tests/test_a.py", "test_x[param one]"),
        ("tests/test_b.py", "test_y[a;b c]"),
    ]


# --- the tier rule --------------------------------------------------------------


def test_a_smoke_case_with_slow_only_evidence_is_reported():
    """Implements: TC-255"""
    tier_of = _tiers({"tests/test_heavy.py": "full", "tests/test_other.py": "full"})
    case = _case("Smoke", "tests/test_heavy.py::test_a; tests/test_other.py")
    errors, advisories = spine.tier_findings([case], tier_of)
    assert len(errors) == 1 and advisories == []
    assert "TC-001" in errors[0] and "tests/test_heavy.py" in errors[0]


def test_a_smoke_case_with_fast_evidence_is_not_reported():
    """Implements: TC-255"""
    # One evidence item in the smoke tier is enough: the case's in-memory
    # clauses keep fast evidence while its driven clauses run in the full tier.
    tier_of = _tiers({"tests/test_heavy.py": "full", "tests/test_fast.py": "smoke"})
    case = _case("Smoke", "tests/test_heavy.py; tests/test_fast.py::test_b")
    assert spine.tier_findings([case], tier_of) == ([], [])


def test_a_smoke_case_whose_evidence_is_no_test_is_reported():
    """Implements: TC-255"""
    # A document runs in no tier, so it cannot be what puts a case in smoke.
    errors, _advisories = spine.tier_findings(
        [_case("Smoke", "docs/review.md")], _tiers({})
    )
    assert len(errors) == 1 and "TC-001" in errors[0]


def test_a_full_case_none_of_whose_evidence_is_slow_is_an_advisory():
    """Implements: TC-255"""
    # Advisory, never a failure: the full tier runs everything, so a Full case
    # whose evidence all runs in the smoke tier, or names no test at all,
    # understates where its evidence runs and is never false about it.
    tier_of = _tiers({"tests/test_fast.py": "smoke"})
    cases = [
        _case("Full", "tests/test_fast.py", cid="TC-001"),
        _case("Full", ".github/workflows/test.yml", cid="TC-002"),
    ]
    errors, advisories = spine.tier_findings(cases, tier_of)
    assert errors == [] and len(advisories) == 2
    assert "TC-001" in advisories[0] and "TC-002" in advisories[1]


def test_a_full_case_with_slow_evidence_or_a_release_case_is_silent():
    """Implements: TC-255"""
    tier_of = _tiers({"tests/test_fast.py": "smoke", "tests/test_heavy.py": "full"})
    cases = [
        _case("Full", "tests/test_fast.py; tests/test_heavy.py", cid="TC-001"),
        _case("Release", "tests/test_fast.py", cid="TC-003"),
    ]
    assert spine.tier_findings(cases, tier_of) == ([], [])


def test_a_case_below_acceptance_is_not_judged():
    """Implements: TC-255"""
    # A Drafted row's tier is a proposal still in work; the tier cell the rule
    # holds true is the one an operator accepted.
    case = _case("Smoke", "tests/test_heavy.py", status="Drafted")
    assert spine.tier_findings([case], _tiers({"tests/test_heavy.py": "full"})) == (
        [],
        [],
    )


# --- the module map -------------------------------------------------------------

LLRS = """[design.LLR-001]
sr_refs = ["SR-001"]
status = "Accepted"

[design.LLR-002]
sr_refs = ["SR-001"]
status = "Accepted"

[design.LLR-003]
sr_refs = ["SR-001"]
status = "Drafted"
"""

# The files realizing each design row, as their own `Implements:` tags say.
SOURCES = {
    "src/pay.py": "# Implements: LLR-001\n",
    "src/ledger.py": "# Implements: LLR-001\n",
    "src/other.py": "# Implements: LLR-002\n",
    "src/lib/pay.py": "# Implements: LLR-003\n",
}

TCS = """[test.TC-001]
verifies = ["SR-001", "LLR-001"]
tier = "Smoke"
evidence = "tests/test_checkout.py::test_total; tests/test_ledger.py"
status = "Accepted"

[test.TC-002]
verifies = ["SR-001"]
tier = "Smoke"
evidence = "tests/test_sr_only.py"
status = "Accepted"

[test.TC-003]
verifies = ["LLR-002"]
tier = "Full"
evidence = "tests/test_other.py"
status = "Accepted"

[test.TC-004]
verifies = ["LLR-001"]
tier = "Full"
evidence = "docs/review.md; tests/test_checkout.py::test_refund"
status = "Drafted"

[test.TC-005]
verifies = ["LLR-003"]
tier = "Smoke"
evidence = "tests/test_lib.py"
status = "Drafted"
"""


def _docs(docs, stack=None):
    """The synthetic registries (and optionally a `stack.ini`) in a docs dir,
    and the tagged sources under `src/` of the repository holding it."""
    (docs / "requirements").mkdir(parents=True)
    (docs / "test").mkdir(parents=True)
    for rel, text in SOURCES.items():
        path = docs.parent / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    (docs / "requirements" / "low-level-requirements.toml").write_text(
        LLRS, encoding="utf-8"
    )
    (docs / "test" / "test-cases.toml").write_text(TCS, encoding="utf-8")
    if stack is not None:
        (docs / "stack.ini").write_text(stack, encoding="utf-8")
    return docs


def _spine(root, stack=None):
    _docs(root / "docs", stack)
    return root


def _rows(root):
    index = arch_inputs.implements_index(root)
    tcs = spine_carrier.load(root / TC_REL, "TC-ID", keep_examples=False)
    return index, tcs


def test_the_module_map_follows_design_rows_not_file_names(tmp_path):
    """Implements: TC-258"""
    # src/pay.py's tests are named for checkout and the ledger, not for `pay`:
    # the map reaches them through LLR-001, whose tag the file carries, and the
    # cases that verify it, a Drafted case included (a builder iterating runs
    # the case being written). A case that verifies only the SR, another
    # module's case, and a document among the evidence all stay out.
    index, tcs = _rows(_spine(tmp_path))
    assert spine.module_tests(index, tcs, "src/pay.py") == [
        "tests/test_checkout.py",
        "tests/test_ledger.py",
    ]
    assert spine.module_tests(index, tcs, "src/other.py") == ["tests/test_other.py"]
    assert spine.module_tests(index, tcs, "src/pay.py", test_root="spec") == []


def test_a_module_resolves_by_path_suffix_or_stem(tmp_path):
    """Implements: TC-258"""
    index, _tcs = _rows(_spine(tmp_path))
    assert spine.resolve_modules(index, "src/ledger.py") == ["src/ledger.py"]
    assert spine.resolve_modules(index, "ledger.py") == ["src/ledger.py"]
    assert spine.resolve_modules(index, "src/ledger") == ["src/ledger.py"]
    assert spine.resolve_modules(index, "ledger") == ["src/ledger.py"]
    # `pay` names two indexed files; the caller is told both, never one picked
    # for it.
    assert spine.resolve_modules(index, "pay") == ["src/lib/pay.py", "src/pay.py"]
    assert spine.resolve_modules(index, "nothing") == []
    assert spine.resolve_modules(index, "") == []


def _tests_for(monkeypatch, root, module, *extra):
    monkeypatch.setattr(
        sys, "argv", ["trace.py", "--root", str(root), *extra, "--tests-for", module]
    )
    with pytest.raises(SystemExit) as exc:
        trace.main()
    return exc.value.code


def test_the_command_prints_one_test_file_per_line(tmp_path, capsys, monkeypatch):
    """Implements: TC-258"""
    root = _spine(tmp_path)
    assert _tests_for(monkeypatch, root, "src/pay") == 0
    assert capsys.readouterr().out.splitlines() == [
        "tests/test_checkout.py",
        "tests/test_ledger.py",
    ]


def test_the_command_reads_the_declared_test_root(tmp_path, capsys, monkeypatch):
    """Implements: TC-258"""
    root = _spine(tmp_path, stack="[paths]\nsrc = src\ntests = spec\n")
    assert _tests_for(monkeypatch, root, "src/pay.py") == 0
    assert capsys.readouterr().out == ""


def test_the_command_reads_the_docs_directory_it_is_pointed_at(
    tmp_path, capsys, monkeypatch
):
    """Implements: TC-258"""
    # `--docs` names the registries and `stack.ini` wherever they are; the
    # unrelated `--root` holds nothing, so a listing can only come from them.
    docs = _docs(
        tmp_path / "elsewhere" / "spine-docs", stack="[paths]\ntests = tests\n"
    )
    root = tmp_path / "unrelated"
    root.mkdir()
    assert _tests_for(monkeypatch, root, "src/pay.py", "--docs", str(docs)) == 0
    assert capsys.readouterr().out.splitlines() == [
        "tests/test_checkout.py",
        "tests/test_ledger.py",
    ]
    (docs / "stack.ini").write_text("[paths]\ntests = spec\n", encoding="utf-8")
    assert _tests_for(monkeypatch, root, "src/pay.py", "--docs", str(docs)) == 0
    assert capsys.readouterr().out == ""


def test_the_command_refuses_an_unknown_or_ambiguous_module(
    tmp_path, capsys, monkeypatch
):
    """Implements: TC-258"""
    root = _spine(tmp_path)
    assert _tests_for(monkeypatch, root, "nothing") == 1
    assert "no file an Implements: tag names" in capsys.readouterr().err
    assert _tests_for(monkeypatch, root, "pay") == 2
    err = capsys.readouterr().err
    assert "src/lib/pay.py" in err and "src/pay.py" in err


def test_the_live_map_reaches_tests_not_named_for_their_module():
    """Implements: TC-258"""
    # coherence.py's design rows are verified by `test_trace_coherence.py`, and
    # no test file is named `test_coherence*`: a file-name match finds nothing
    # for this module, while the spine reaches its suite. frame_rules.py shows
    # the other half, a driven scaffold suite beside its own unit module.
    index, tcs = _rows(ROOT)
    files = spine.module_tests(index, tcs, "project-trajectory/scripts/coherence.py")
    assert "tests/test_trace_coherence.py" in files
    assert not any(Path(f).stem.startswith("test_coherence") for f in files)
    frame = spine.module_tests(index, tcs, "project-trajectory/scripts/frame_rules.py")
    assert {"tests/test_frame_rules.py", "tests/test_frame_system.py"} <= set(frame)


# --- the check, over this repository's own registry ----------------------------


def _live_tier_of(path):
    """This repository's tier for an evidence path: a test module under
    `tests/` runs in the smoke tier when it carries the module-level smoke mark
    and in the full tier otherwise; anything else (a missing file, a document,
    a workflow) runs in no tier."""
    p = Path(path)
    if p.parts[:1] != ("tests",) or p.suffix != ".py" or not (ROOT / p).is_file():
        return None
    return smoke_tier_for(p.stem, (ROOT / p).parent)


def test_every_accepted_smoke_case_has_evidence_in_the_smoke_tier():
    """Implements: TC-255"""
    _llrs, tcs = _rows(ROOT)
    errors, advisories = spine.tier_findings(tcs, _live_tier_of)
    for advisory in advisories:
        warnings.warn(advisory, stacklevel=1)
    if errors:
        pytest.fail(
            "{} accepted Smoke test case(s) have no evidence in the smoke tier. "
            "Mark a light evidence module smoke (pytest.ini states the rule), "
            "or move the case's in-memory clauses into one, or amend `tier` to "
            "Full in its own row:\n  {}".format(len(errors), "\n  ".join(errors))
        )
