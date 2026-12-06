"""The id watermark on real repositories: across `bootstrap --force`, and
against the reservation records a git history commits.

Split out of `test_id_watermark.py` so the rest of that suite, which calls the
watermark rules in-process, stays in the per-commit smoke tier while these
cases run at slice/phase close and in CI. The module is registered in
`tests/conftest.py`'s `SLOW_MODULES`: the `bootstrap --force` case runs two
full `bootstrap.py` subprocesses, and the reservation-record history cases
(moved here in WI-1039) each commit a real git baseline, one a conflicted
merge, before driving `trace.py --strict-integrity` in process. Their
in-process pin is `test_id_watermark.py`, whose fixture builders this module
imports.
"""

import subprocess

import pytest
from conftest import (
    KIT,
    fixture_commit,
    fixture_git,
    load_script,
    reserved_watermark,
    run_py,
)
from test_id_watermark import RECORDS, _committed, _strict_integrity, _write_wm

TRACE = load_script("trace")


def test_force_never_overwrites_a_live_repos_marks(tmp_path):
    """Implements: TC-011"""
    # `bootstrap --force` re-lays every scaffold file. For every OTHER target
    # that costs at most re-doing an edit — they are templates to fill, or are
    # regenerable from the tree. The watermark is the only one whose content is
    # HISTORY (which ids were allocated and then deleted), so forcing the
    # fresh-scaffold marks over a live repo frees every id above them and
    # nothing can rebuild what was lost.
    dest = tmp_path / "repo"
    dest.mkdir()
    run_py([KIT / "scripts" / "bootstrap.py", "--dest", str(dest)], cwd=tmp_path)
    mark = dest / TRACE.WATERMARK
    mark.write_text(
        mark.read_text(encoding="utf-8").replace("SR = 0", "SR = 146"),
        encoding="utf-8",
    )
    run_py(
        [KIT / "scripts" / "bootstrap.py", "--dest", str(dest), "--force"],
        cwd=tmp_path,
    )
    assert "SR = 146" in mark.read_text(encoding="utf-8")


def test_an_unchanged_committed_baseline_passes_the_floor(
    tmp_path, monkeypatch, capsys
):
    """Implements: TC-158"""
    # The control for the cases below: the fixture tree is clean on the floor,
    # so each case's exit code is its own rule's, not the tree's. Adequacy
    # witness: a fixture missing a file the floor requires would fail here
    # first, instead of passing or failing every case below for that reason.
    root = _committed(tmp_path, {"SR": 1})
    code, out = _strict_integrity(monkeypatch, capsys, root)
    assert code == 0, out


def test_a_rise_covered_by_a_reservation_record_passes(tmp_path, monkeypatch, capsys):
    """Implements: TC-158, TC-401"""
    root = _committed(tmp_path, {"SR": 1})
    _write_wm(root, reserved_watermark({"SR": 3, "TC": 1}, RECORDS))
    code, out = _strict_integrity(monkeypatch, capsys, root)
    assert code == 0, out


def test_a_rise_above_every_record_is_refused(tmp_path, monkeypatch, capsys):
    """Implements: TC-158, TC-002, TC-401"""
    # Adequacy witness: an implementation that lets any well-formed record
    # excuse any rise in its space (rather than only up to the record's high
    # end) would pass this mark of 9 on a record ending at 3.
    root = _committed(tmp_path, {"SR": 1})
    _write_wm(root, reserved_watermark({"SR": 9, "TC": 1}, RECORDS))
    code, out = _strict_integrity(monkeypatch, capsys, root)
    assert code == 1, out
    assert "id watermark for SR stands at 9" in out, out


def test_an_altered_committed_record_is_refused(tmp_path, monkeypatch, capsys):
    """Implements: TC-158, TC-401"""
    root = _committed(tmp_path, {"SR": 3, "TC": 1}, RECORDS)
    altered = [("SR", 2, 4, "WI-001"), RECORDS[1]]
    _write_wm(root, reserved_watermark({"SR": 3, "TC": 1}, altered))
    code, out = _strict_integrity(monkeypatch, capsys, root)
    assert code == 1, out
    assert "SR 2-3 (WI-001)" in out, out


def test_a_deleted_committed_record_is_refused(tmp_path, monkeypatch, capsys):
    """Implements: TC-158, TC-401"""
    root = _committed(tmp_path, {"SR": 3, "TC": 1}, RECORDS)
    _write_wm(root, reserved_watermark({"SR": 3, "TC": 1}, RECORDS[1:]))
    code, out = _strict_integrity(monkeypatch, capsys, root)
    assert code == 1, out
    assert "SR 2-3 (WI-001)" in out, out


def test_a_merge_dropping_one_parents_record_is_refused(tmp_path, monkeypatch, capsys):
    """Implements: TC-158, TC-401"""
    # Two branches each take their own record; the merge's resolution keeps
    # only one side's. A longest-wins read across parents would miss it: the
    # committed records are a UNION over every parent.
    root = _committed(tmp_path, {"SR": 1})
    ours, theirs = ("SR", 2, 3, "WI-001"), ("SR", 4, 5, "WI-002")
    fixture_git(root, "checkout", "-q", "-b", "other")
    _write_wm(root, reserved_watermark({"SR": 5}, [theirs]))
    fixture_commit(root, "other: its own reservation")
    fixture_git(root, "checkout", "-q", "main")
    _write_wm(root, reserved_watermark({"SR": 3}, [ours]))
    fixture_commit(root, "main: its own reservation")
    merge = subprocess.run(
        ["git", "-C", str(root), "merge", "-q", "--no-commit", "other"],
        capture_output=True,
        text=True,
    )
    assert merge.returncode != 0, "the fixture's merge was meant to conflict"
    _write_wm(root, reserved_watermark({"SR": 5}, [theirs]))
    fixture_git(root, "add", TRACE.WATERMARK)
    code, out = _strict_integrity(monkeypatch, capsys, root)
    assert code == 1, out
    assert "SR 2-3 (WI-001)" in out, out


@pytest.mark.parametrize(
    "line",
    [
        "# reservation: SR 3-2 (WI-001)",
        "# reservation: SR 2-3 WI-001",
        "# reservation: SR 2-3 (WI-001) extra",
    ],
    ids=["reversed", "no-parens", "trailing"],
)
def test_a_malformed_reservation_line_justifies_nothing(
    tmp_path, monkeypatch, capsys, line
):
    """Implements: TC-158"""
    # Adequacy witness: a record reader that searched rather than matched the
    # whole stripped line, or that did not hold low <= high, would read this
    # line as a record and let it justify the rise to 3.
    root = _committed(tmp_path, {"SR": 1})
    text = reserved_watermark({"SR": 3}).replace("SR = 3", line + "\nSR = 3")
    _write_wm(root, text)
    code, out = _strict_integrity(monkeypatch, capsys, root)
    assert code == 1, out
    assert "id watermark for SR stands at 3" in out, out
