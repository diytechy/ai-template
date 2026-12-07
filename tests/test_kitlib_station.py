"""`kitlib.station` — the lane-close terminal-outcome read model (TC-177).

The half of `SR-144` that is a DECISION rather than an effect. `integrate`
reads the branch tree; what the read MEANS is this module, and the point of
extracting it is that the meaning is now assertable without building a git
repository, a branch and a claim first. Each test names the case it drives:
the outcome vocabulary's (TC-177) or the close report's (TC-184).
"""

import pytest
from kitlib import station

pytestmark = pytest.mark.smoke


def test_outcome_of_names_one_outcome_or_none():
    """One declared directory names its outcome; both failure shapes answer
    None, because the caller refuses on either.

    The two-directory case is the one with history: a spec left in TWO declared
    folders names two outcomes, and a dict keyed on the basename once let the
    last `ls-tree` line win — plain alphabetical precedence, which put a
    handback ahead of a merge. `None` is the fail-closed answer, not a pick.

    Implements: TC-177
    """
    for status_dir, outcome in station.OUTCOME_DIRS.items():
        assert station.outcome_of({status_dir}) == outcome
        # a repeat of the same directory is still ONE outcome
        assert station.outcome_of([status_dir, status_dir]) == outcome

    assert station.outcome_of(set()) is None
    assert station.outcome_of({"queued"}) is None, (
        "an OPEN folder declares no terminal outcome — that is the whole of "
        "SR-144's amendment and it must not resolve to one"
    )
    assert station.outcome_of({"complete", "queued"}) == station.Outcome.MERGED, (
        "an undeclared directory asserts nothing and must not spoil a declared one"
    )
    assert station.outcome_of({"complete", "partial"}) is None
    assert station.outcome_of({"complete", "cancelled", "partial"}) is None


def test_the_outcomes_are_strings_so_no_caller_had_to_move():
    """`Outcome` subclasses `str` on purpose.

    The outcome is written into handback records, merge audit lines and the
    dashboard, and every reader in and outside this repo compares it against a
    literal. Being an enum adds the closed set; being a `str` is what let the
    vocabulary move modules without a single caller changing.

    Implements: TC-177
    """
    assert station.Outcome.MERGED == "merged"
    assert "{}".format(station.Outcome.PARTIAL) == "partial"
    assert sorted(set(station.OUTCOME_DIRS.values())) == [
        "cancelled",
        "merged",
        "partial",
    ]


def test_the_table_is_immutable_and_holds_only_terminal_states():
    """No OPEN folder may appear, and no caller may add one at runtime.

    Before `SR-144` a close into `queued`/`draft`/`deferred` read as a handback
    and put the row straight back on the frontier. Their absence is the
    contract, so pin the absence rather than only the presence.

    Implements: TC-177
    """
    assert set(station.OUTCOME_DIRS) == {"complete", "cancelled", "partial"}
    try:
        station.OUTCOME_DIRS["queued"] = station.Outcome.MERGED
    except TypeError:
        pass
    else:  # pragma: no cover - only reached if the table stops being a proxy
        raise AssertionError("OUTCOME_DIRS must not be mutable")


def test_the_merge_coordinator_still_exports_the_former_names():
    """The re-export is a shipped compatibility promise, so it is pinned.

    An adopter's own tooling may read `integrate.OUTCOME_DIRS`; the re-sync
    entry tells them it still resolves, and this is what makes that true.

    Implements: TC-177
    """
    import integrate

    assert integrate.OUTCOME_DIRS is station.OUTCOME_DIRS
    assert integrate.CHECKS_PASSED == station.CHECKS_PASSED


def test_the_station_render_draws_the_passed_checks_label(tmp_path, monkeypatch):
    """The passed-checks label is the vocabulary's, and the station render
    draws that very label: with the vocabulary's label changed, the render
    follows it, so a literal copy in the render cannot pass.

    Implements: TC-177
    """
    from conftest import load_script

    gt = load_script("gen_trajectory")
    assert station.CHECKS_PASSED == "Checks-Passed:"
    assert "pass ⇒ Checks-Passed @ branch tip" in gt.traj_panels._station_svg(tmp_path)
    monkeypatch.setattr(gt.traj_panels.station, "CHECKS_PASSED", "Probe-Label:")
    svg = gt.traj_panels._station_svg(tmp_path)
    assert "pass ⇒ Probe-Label @ branch tip" in svg
    assert "Checks-Passed" not in svg


def test_the_module_imports_nothing_outside_the_standard_library_and_its_package():
    """The decision imports only the standard library and its own package:
    no script, no git, nothing that needs a repository.

    Implements: TC-177, TC-184
    """
    import ast
    import sys

    tree = ast.parse(open(station.__file__, encoding="utf-8").read())
    outside = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            names = [alias.name for alias in node.names]
        elif isinstance(node, ast.ImportFrom) and not node.level:
            names = [node.module]
        else:
            continue
        outside += [n for n in names if n.split(".")[0] not in sys.stdlib_module_names]
    assert outside == [], outside


def _component_of(path):
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("Component:"):
            return line.split(":", 1)[1].strip()
    return None


def test_the_vocabulary_has_one_cross_component_reader_through_its_seam():
    """The module's tag is the station component's alone, it is not on the
    declared shared-kernel surface, and the one reader outside that component
    is the station render, across the declared seam IF-093.

    Implements: TC-177
    """
    import tomllib

    from conftest import ROOT
    from test_import_layers import _internal_modules, import_graph

    paths = _internal_modules()
    graph = import_graph()
    assert _component_of(paths["kitlib.station"]) == "CMP-008"
    kernel = (ROOT / "docs" / "kernel-modules-allow").read_text(encoding="utf-8")
    listed = [ln.split(" ", 1)[0] for ln in kernel.splitlines() if ln and ln[0] != "#"]
    assert not any(entry.endswith("kitlib/station.py") for entry in listed)
    outside = sorted(
        name
        for name, edges in graph.items()
        if "kitlib.station" in edges and _component_of(paths[name]) != "CMP-008"
    )
    assert outside == ["rendering.traj_panels"], outside
    reg = tomllib.loads(
        (ROOT / "docs/requirements/interfaces.toml").read_text(encoding="utf-8")
    )
    seam = next(iter(reg.values()))["IF-093"]
    assert seam["owner"] == "CMP-008" and seam["requestors"] == ["CMP-009"]


def test_the_report_shape_lives_with_the_vocabulary_and_the_writer_re_exports_it():
    """The report's path, text, read and refusal are the vocabulary module's;
    the module that writes the report re-exports each, so no caller moved.
    The path is the event identity: the work item and the branch.

    Implements: TC-184
    """
    from conftest import load_script

    hb = load_script("handback")
    for name in ("report_path", "render_report", "read_report", "report_refusal"):
        assert getattr(hb, name) is getattr(station, name), name
    assert station.report_path("wi-401", "WI-401") == "docs/handbacks/WI-401-wi-401.md"
    assert station.report_path("wi-402", "WI-401") != station.report_path(
        "wi-401", "WI-401"
    )


def test_the_report_reader_answers_none_for_each_way_it_fails(tmp_path, monkeypatch):
    """No fence, a fence that does not parse, and a parse that is not a
    mapping each answer None; the parse is the package's own TOML reader.

    Implements: TC-184
    """
    path = tmp_path / "r.md"
    for text in ("no fence at all\n", "+++\nwi = \n+++\n"):
        path.write_text(text, encoding="utf-8")
        assert station.read_report(path) is None, text
    path.write_text('+++\nwi = "WI-1"\n+++\n', encoding="utf-8")
    assert station.read_report(path) == {"wi": "WI-1"}
    monkeypatch.setattr(station._kitconfig, "read_toml_text", lambda _t: {"via": "pkg"})
    assert station.read_report(path) == {"via": "pkg"}
    monkeypatch.setattr(station._kitconfig, "read_toml_text", lambda _t: ["wi"])
    assert station.read_report(path) is None


def test_a_report_claiming_an_outcome_outside_the_declared_set_is_refused():
    """Implements: TC-184"""
    refusal = station.report_refusal({"claimed_outcome": "merged", "reason": "x"})
    assert refusal and "complete/partial/cancelled" in refusal, refusal
    assert station.report_refusal({"claimed_outcome": "cancelled"}) is None
