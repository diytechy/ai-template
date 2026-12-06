"""The commit checks' RESYNC entry check on a real repository
(scripts/check_resync.py).

Split verbatim out of `test_check_resync.py` (WI-1039): each case here builds
a small git repository whose stub `bootstrap.py` carries the inventory, and
the last two drive the check's command line as a subprocess, so the module is
in `tests/conftest.py` `SLOW_MODULES` and runs at slice/phase close and in CI.
Its in-process pin is `test_check_resync.py` (the pure verdict and the anchor
grammar, with no git), whose repository builder this module imports.
"""

import os
import subprocess
import sys

from test_check_resync import OLD, SCRIPT, _git, _pack, _repo, _write, check


def test_an_unreadable_base_is_refused(tmp_path):
    root, _ = _repo(tmp_path)
    for base in (None, "f" * 40):
        refusals, _summary = check.run(root, base)
        assert refusals and refusals[0][0] == "base", refusals


def test_an_absent_pack_is_refused(tmp_path):
    root, base = _repo(tmp_path)
    pack = root / "project-trajectory/RESYNC_PACK.md"
    pack.unlink()
    refusals, _ = check.run(root, base)
    assert [s for s, _ in refusals] == ["RESYNC_PACK.md"]
    _git(root, "rm", "-q", "project-trajectory/RESYNC_PACK.md")
    _git(root, "commit", "-qm", "pack gone")
    _pack(root, OLD)
    refusals, _ = check.run(root, _git(root, "rev-parse", "HEAD"))
    assert [s for s, _ in refusals] == ["RESYNC_PACK.md"]


def test_an_uncomputable_inventory_is_refused(tmp_path):
    root, base = _repo(tmp_path)
    _write(root, "project-trajectory/broken", "x\n")
    refusals, _ = check.run(root, base)
    assert [s for s, _ in refusals] == ["inventory"]
    assert "inventory broken" in refusals[0][1]


def test_an_untracked_shipped_file_counts(tmp_path):
    root, base = _repo(tmp_path)
    _write(root, "project-trajectory/new_tool.py", "NEW = 1\n")
    refusals, _ = check.run(root, base)
    assert refusals == [("project-trajectory/new_tool.py", check.NO_ENTRY)]
    _write(root, "project-trajectory/notes.md", "kit-side only\n")
    _git(root, "rm", "-q", "project-trajectory/tool.py")
    refusals, _ = check.run(root, base)
    assert [s for s, _ in refusals] == [
        "project-trajectory/new_tool.py",
        "project-trajectory/tool.py",
    ]


def test_the_cli_on_trunk_judges_against_head(tmp_path):
    root, base = _repo(tmp_path)
    _write(root, "project-trajectory/tool.py", "VALUE = 2\n")
    _git(root, "commit", "-qam", "a second commit")
    head = _git(root, "rev-parse", "HEAD")
    _write(root, "project-trajectory/tool.py", "VALUE = 3\n")

    def cli(anchor):
        _pack(root, OLD, "### Tool value [since {}]".format(anchor[:9]))
        _git(root, "add", ".")
        return subprocess.run(
            [sys.executable, str(SCRIPT), "--root", str(root)],
            capture_output=True,
            text=True,
        )

    passed = cli(head)
    assert passed.returncode == 0, passed.stdout + passed.stderr
    assert head in passed.stdout
    refused = cli(base)
    assert refused.returncode == 1, refused.stdout + refused.stderr
    assert "project-trajectory/tool.py" in refused.stdout


def test_a_refused_heading_a_legacy_console_cannot_encode_is_still_named(tmp_path):
    root, _base = _repo(tmp_path)
    _write(root, "project-trajectory/tool.py", "VALUE = 2\n")
    heading = "### Tool \u2192 value [since 1234567]"
    _pack(root, OLD, heading)
    env = {**os.environ, "PYTHONIOENCODING": "cp1252"}
    env.pop("PYTHONUTF8", None)
    proc = subprocess.run(
        [sys.executable, str(SCRIPT), "--root", str(root)],
        capture_output=True,
        env=env,
    )
    out = proc.stdout.decode("utf-8")
    assert proc.returncode == 1, out + proc.stderr.decode("utf-8", "replace")
    assert "REFUSED " + heading + ": anchored at 1234567" in out
    assert "REFUSED project-trajectory/tool.py: " + check.NO_ENTRY in out
