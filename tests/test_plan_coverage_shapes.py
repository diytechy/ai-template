"""plan_coverage.py — the command line's argument shapes, run as subprocesses.

The pre-pass's argument contract driven end to end: a run takes exactly one
goal or one item, a findings input only beside an item, and an input file that
exists; any other shape is malformed input (exit 2), and a malformed run writes
no report file. Each case launches the command, so the module runs in the
full tier; the coverage rules themselves are pinned in
tests/test_plan_coverage.py, which is in the full tier too since WI-1039, and
`plan_coverage`'s in-process
pin in the smoke tier is tests/test_rule_sync.py (`parse_plan`, `split_refs`).
"""

from conftest import run_py
from test_plan_coverage import GATED, ITEM, SCRIPT, run, write_inputs


def test_the_argument_shapes_an_absent_input_and_a_malformed_runs_report(tmp_path):
    """Implements: TC-069"""
    # A run takes exactly one goal or one item, and a findings input only beside
    # an item; any other shape, and an input file that does not exist, is
    # malformed (exit 2). A malformed run writes no report file.
    names = write_inputs(tmp_path, plans=GATED)
    (tmp_path / "item.md").write_text(ITEM, encoding="utf-8")
    goal, item, plan = tmp_path / "goal.md", tmp_path / "item.md", tmp_path / names[0]
    both = run_py([SCRIPT, "--goal", goal, "--item", item, plan], cwd=tmp_path)
    assert both.returncode == 2, both.stdout + both.stderr
    neither = run_py([SCRIPT, plan], cwd=tmp_path)
    assert neither.returncode == 2, neither.stdout + neither.stderr
    proc = run(tmp_path, names, extra=["--findings", goal])
    assert proc.returncode == 2, proc.stdout + proc.stderr
    assert "only valid with --item" in proc.stderr
    report = tmp_path / "coverage.md"
    proc = run(tmp_path, ["missing.md"], extra=["--out", report])
    assert proc.returncode == 2, proc.stdout + proc.stderr
    assert "does not exist" in proc.stdout
    assert not report.exists()
    (tmp_path / "plan-T.md").write_text("no table here\n", encoding="utf-8")
    proc = run(tmp_path, ["plan-T.md"], extra=["--out", report])
    assert proc.returncode == 2, proc.stdout + proc.stderr
    assert not report.exists()
