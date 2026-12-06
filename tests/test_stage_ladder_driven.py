"""The retired-vocabulary enforcer driven as a process (OI-21, ruled 2026-08-13).

Split verbatim out of `test_stage_ladder.py` (WI-1039): every case here runs
`check_vocab.py` as a subprocess, over a planted tree or over this repository's
whole live tree, and reads its exit code and report. The module is in
`tests/conftest.py` `SLOW_MODULES` and runs at slice/phase close and in CI.
Its in-process pin is `test_stage_ladder.py` (the scan, the findings, the
suggestion table and the harness wiring, called in process), whose `planted`
fixture and process runner this module imports.

Implements: TC-163
"""

import pytest
from conftest import ROOT
from test_stage_ladder import _run_vocab

# The fixture, re-exported by name so pytest finds it in this module.
from test_stage_ladder import planted as planted


def test_a_retired_tag_in_a_live_surface_is_reported(planted):
    (planted / "docs" / "status.md").write_text(
        "Active gate: the repo is at G2.\n", encoding="utf-8"
    )
    warn = _run_vocab(planted)
    assert "docs/status.md:1" in warn.stdout
    assert "G2" in warn.stdout


def test_severity_is_WARN_FIRST_and_promotes_under_strict(planted):
    """The ruled posture. A repo mid-conversion must SEE every remaining site
    without being blocked by it; a repo past its requirements bar has no excuse.
    The harness wires `--strict` from DevStg-Tests on, exactly like
    check_trajectory."""
    (planted / "docs" / "status.md").write_text("at G2\n", encoding="utf-8")
    warn = _run_vocab(planted)
    assert warn.returncode == 0, warn.stdout + warn.stderr
    assert "WARN" in warn.stdout and "warn-first" in warn.stdout
    strict = _run_vocab(planted, "--strict")
    assert strict.returncode == 1
    assert "ERROR" in strict.stdout


@pytest.mark.parametrize(
    "rel",
    [
        "docs/archive/old.md",
        "docs/ratify/2026-01-01-reattest.md",
        "docs/work/complete/WI-001-x.md",
        "docs/okf/k.md",
        "docs/log.md",
        "OPERATOR_SCRATCHPAD.md",
    ],
)
def test_the_ruled_carve_outs_are_never_reported(planted, rel):
    """History is not rewritten and acceptances are not re-worded — the ruling's
    hardest condition, because the tempting fix (sweep everything) makes a signed
    record claim something was signed that was not. Each carve-out is planted with
    a real tag, so a glob that stopped matching shows up as a NEW finding here."""
    out = _run_vocab(planted, "--strict")
    assert rel not in out.stdout, out.stdout
    assert out.returncode == 0, out.stdout


def test_a_deep_path_under_a_carved_out_directory_is_still_exempt(planted):
    # `fnmatch` alone would let `docs/archive/specs/x.md` through — the subtree
    # rule is what makes the carve-out mean the directory rather than its
    # immediate children, and deep history is exactly where the tags live.
    deep = planted / "docs" / "archive" / "specs" / "model.md"
    deep.parent.mkdir(parents=True)
    deep.write_text("G3 was met\n", encoding="utf-8")
    assert _run_vocab(planted, "--strict").returncode == 0


def test_the_allow_markers_exempt_a_declaration_site(planted):
    """Translation tables must be able to NAME what they translate. The marker is
    explicit rather than heuristic ("the line also says 'retired'") because a
    heuristic that can be satisfied by accident is how the vocabulary grows back
    through the enforcer meant to stop it."""
    live = planted / "docs" / "status.md"
    live.write_text("at G2  # check_vocab: allow\nand G3 here\n", encoding="utf-8")
    out = _run_vocab(planted)
    assert "status.md:1" not in out.stdout
    assert "status.md:2" in out.stdout
    live.write_text("check_vocab: allow-file\nat G2\nand G3\n", encoding="utf-8")
    assert _run_vocab(planted, "--strict").returncode == 0


def test_the_WORD_gate_survives_wherever_it_means_a_check_that_can_fail(planted):
    """The load-bearing half of "tag-scoped". A blanket find-replace on the word
    would rename `docs/gate-policy`, `subagent_gate.py` and the `--gate` flag —
    paths and flags adopters invoke literally — and destroy working code for a
    cosmetic gain. (`docs/gate` and `derive_gate.py` DID retire, at WI-498
    slice 5; the word did not retire with them, which is what this pins.)"""
    (planted / "docs" / "status.md").write_text(
        "Run the gate: `check.py --gate` reads docs/gate-policy. The freshness "
        "gate is wired into subagent_gate and test_env_gates; check_perf's budget "
        "gates fail loudly.\n",
        encoding="utf-8",
    )
    out = _run_vocab(planted, "--strict")
    assert out.returncode == 0, out.stdout


def test_this_repo_is_clean_at_the_ERROR_severity():
    """Not a fixture test: the meta-repo's OWN tree must carry no retired tag in
    any live authored surface. Without this every assertion above could pass
    against planted files while the conversion this module exists to hold in place
    had quietly rotted."""
    out = _run_vocab(ROOT, "--strict")
    assert out.returncode == 0, out.stdout + out.stderr
    assert "clean" in out.stdout
