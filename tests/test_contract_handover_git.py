"""The contract hand-over over real repositories (WI-1025, LLR-583): the commit
hook's step judges the index against its parents, the merge slot's rider each
lane commit against its own, and both read two git trees through the contract
grammar (`contract_home.handover_lines`). The generated cell's command and the
stale report are driven here too (LLR-582), since both need a repository on
disk. Slow tier: every case builds and commits a repository; the in-process
pin is `test_contract_home.py`.
"""

import argparse

import pytest
from conftest import SCRIPTS, fixture_commit, fixture_git, load_script, run_py
from kitlib.git import lane_commit_walk

contract_home = load_script("contract_home")
text_then_act = load_script("text_then_act")
check = load_script("check")

REG = "docs/requirements/interfaces.toml"
STACK = "[paths]\nsrc = scripts\n"
COMPONENTS = "".join(
    '[component.{0}]\nname = "{0}"\ncategory = "software"\nstatus = "Accepted"\n\n'.format(
        c
    )
    for c in ("CMP-001", "CMP-002")
)


def _row(iid, data=None):
    text = '[interface.{}]\nowner = "CMP-001"\nrequestors = ["CMP-002"]\nchannel = "call"\n'.format(
        iid
    )
    return text + ('data = "{}"\n'.format(data) if data is not None else "") + "\n"


def _mod(bodies):
    """A module of CMP-001 stating `bodies` ({IF id: text})."""
    if not bodies:
        return '"""A module.\n\nComponent: CMP-001\n"""\nX = 1\n'
    ids = ", ".join(sorted(bodies))
    text = "".join(
        "Contract {}: {}\n\n".format(i, b) for i, b in sorted(bodies.items())
    )
    return '"""A module.\n\nComponent: CMP-001\n\nContracts: {} — seams.\n\n{}"""\nX = 1\n'.format(
        ids, text
    )


def _write(root, files):
    for rel, text in files.items():
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(text.encode("utf-8"))


def _repo(tmp_path, rows, bodies):
    root = tmp_path / "repo"
    root.mkdir()
    fixture_git(root, "init", "-q", "-b", "main")
    fixture_git(root, "config", "core.autocrlf", "false")
    _write(
        root,
        {
            "docs/stack.ini": STACK,
            "docs/requirements/components.toml": COMPONENTS,
            REG: rows,
            "scripts/a.py": _mod(bodies),
        },
    )
    fixture_commit(root, "base")
    return root


def _stage(root, files):
    _write(root, files)
    fixture_git(root, "add", "-A")


def _states(lines):
    return [ln.split(": ", 1)[1].split(":", 1)[0] for ln in lines]


def test_each_state_is_judged_over_the_index(tmp_path):
    """Implements: TC-693"""
    root = _repo(
        tmp_path, _row("IF-001", "x y") + _row("IF-002", "the form"), {"IF-001": "x y"}
    )
    assert contract_home.staged_handover_lines(root) == []
    # A body edit leaving the cell stale, then the same edit regenerated.
    _stage(root, {"scripts/a.py": _mod({"IF-001": "x z"})})
    lines = contract_home.staged_handover_lines(root)
    assert _states(lines) == ["IF-001 (stale)"], lines
    assert lines[0].startswith("the index: ") and "regen-forms" in lines[0]
    _stage(root, {REG: _row("IF-001", "x z") + _row("IF-002", "the form")})
    assert contract_home.staged_handover_lines(root) == []
    fixture_git(root, "reset", "-q", "--hard")
    # An authored cell change with no body is not judged.
    _stage(root, {REG: _row("IF-001", "x y") + _row("IF-002", "a new form")})
    assert contract_home.staged_handover_lines(root) == []
    fixture_git(root, "reset", "-q", "--hard")
    # A body introduced: unlike the cell, beside a cell change, then as it.
    _stage(root, {"scripts/a.py": _mod({"IF-001": "x y", "IF-002": "another"})})
    assert _states(contract_home.staged_handover_lines(root)) == [
        "IF-002 (introduced-unlike-cell)"
    ]
    _stage(
        root,
        {
            "scripts/a.py": _mod({"IF-001": "x y", "IF-002": "the form"}),
            REG: _row("IF-001", "x y") + _row("IF-002", "the forms"),
        },
    )
    assert _states(contract_home.staged_handover_lines(root)) == [
        "IF-002 (introduced-with-cell-change)"
    ]
    _stage(root, {REG: _row("IF-001", "x y") + _row("IF-002", "the form")})
    assert contract_home.staged_handover_lines(root) == []
    fixture_git(root, "reset", "-q", "--hard")
    # A row added with its body: unlike its new cell, with no data cell, then
    # as its new cell states it.
    for cell, body, states in (
        ("new", "newer", ["IF-003 (introduced-unlike-cell)"]),
        (None, "new", ["IF-003 (introduced-unlike-cell)"]),
        ("new", "new", []),
    ):
        _stage(
            root,
            {
                "scripts/a.py": _mod({"IF-001": "x y", "IF-003": body}),
                REG: _BASE_ROWS + _row("IF-003", cell),
            },
        )
        lines = contract_home.staged_handover_lines(root)
        assert _states(lines) == states, (cell, body, lines)
        fixture_git(root, "reset", "-q", "--hard")
    # A body removed while its row stays, then with the row retired; a move.
    _stage(root, {"scripts/a.py": _mod({})})
    assert _states(contract_home.staged_handover_lines(root)) == [
        "IF-001 (removed-unmoved)"
    ]
    _stage(root, {REG: _row("IF-002", "the form")})
    assert contract_home.staged_handover_lines(root) == []
    fixture_git(root, "reset", "-q", "--hard")
    _stage(
        root, {"scripts/a.py": _mod({}), "scripts/b.py": _mod({"IF-001": "x\n    y"})}
    )
    assert contract_home.staged_handover_lines(root) == []


def test_each_lane_commit_is_judged_and_the_rider_refuses_the_lane(tmp_path):
    """Implements: TC-693"""
    root = _repo(tmp_path, _row("IF-001", "x y"), {"IF-001": "x y"})
    first = fixture_git(root, "rev-parse", "HEAD")
    assert contract_home.commit_lines(root, first) == []  # a root commit
    _write(root, {"scripts/a.py": _mod({"IF-001": "x z"})})
    fixture_commit(root, "a stale cell")
    sha = fixture_git(root, "rev-parse", "HEAD")
    lines = contract_home.commit_lines(root, sha)
    assert lines and lines[0].startswith(
        "commit {}: IF-001 (stale)".format(sha[:10])
    ), lines
    # On the merge slot's walk the rider judges the lane commit and returns its
    # lines, so the walk refuses the lane at that commit.
    riders = (text_then_act.commit_handover_lines,)
    assert list(lane_commit_walk(root, [sha], riders)) == [(sha, lines)]
    # A later commit regenerating the cell passes, and the stale commit is
    # still judged on its own trees, not on the checkout's.
    _write(root, {REG: _row("IF-001", "x z")})
    fixture_commit(root, "the cell regenerated")
    fresh = fixture_git(root, "rev-parse", "HEAD")
    assert contract_home.commit_lines(root, fresh) == []
    assert list(lane_commit_walk(root, [fresh], riders)) == []
    assert contract_home.commit_lines(root, sha) == lines


def test_a_merge_in_progress_is_judged_against_both_parents(tmp_path, monkeypatch):
    """Implements: TC-693"""
    root = _repo(tmp_path, _row("IF-001", "x y"), {"IF-001": "x y"})
    fixture_git(root, "checkout", "-q", "-b", "side")
    _write(root, {"scripts/b.py": _mod({})})
    fixture_commit(root, "side")
    fixture_git(root, "checkout", "-q", "main")
    _write(root, {"docs/other.md": "x\n"})
    fixture_commit(root, "main")
    fixture_git(root, "merge", "--no-commit", "--no-ff", "-q", "side")
    seen = []
    monkeypatch.setattr(
        contract_home,
        "handover_lines",
        lambda r, bases, head=None: seen.append(bases) or [],
    )
    contract_home.staged_handover_lines(root)
    assert len(seen) == 1 and len(seen[0]) == 2, seen
    # The merge commit, once made, is judged against both its parents too.
    fixture_commit(root, "the merge")
    contract_home.commit_lines(root, fixture_git(root, "rev-parse", "HEAD"))
    assert len(seen) == 2 and len(seen[1]) == 2, seen


def test_an_index_with_no_commit_yet_is_not_judged(tmp_path):
    """Implements: TC-693"""
    root = tmp_path / "repo"
    root.mkdir()
    fixture_git(root, "init", "-q", "-b", "main")
    fixture_git(root, "config", "core.autocrlf", "false")
    # A stale cell, staged with no parent to judge it against.
    _stage(
        root,
        {
            "docs/stack.ini": STACK,
            "docs/requirements/components.toml": COMPONENTS,
            REG: _row("IF-001", "x y"),
            "scripts/a.py": _mod({"IF-001": "x z"}),
        },
    )
    assert contract_home.staged_handover_lines(root) == []


def test_a_change_list_git_cannot_produce_is_a_refusal_naming_it(tmp_path, monkeypatch):
    """Implements: TC-693"""
    root = _repo(tmp_path, _row("IF-001", "x y"), {"IF-001": "x y"})
    monkeypatch.setattr(contract_home, "_changed_paths", lambda *a: None)
    (line,) = contract_home.staged_handover_lines(root)
    assert line.startswith("the index: ") and "cannot be listed" in line


def test_the_hook_step_fails_the_commit_on_each_line_and_passes_a_clean_one(tmp_path):
    """Implements: TC-693"""
    root = _repo(tmp_path, _row("IF-001", "x y"), {"IF-001": "x y"})
    _stage(root, {"scripts/a.py": _mod({"IF-001": "x z"})})
    proc = run_py([SCRIPTS / "check.py", "--contract-handover"], root)
    assert proc.returncode == 1, proc.stdout + proc.stderr
    assert "FAIL  contract-handover  the index: IF-001 (stale)" in proc.stdout
    _stage(root, {REG: _row("IF-001", "x z")})
    proc = run_py([SCRIPTS / "check.py", "--contract-handover"], root)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "ok    contract-handover  no interface's contract" in proc.stdout


# Each transition state's refusal, staged over the base below, and its passing
# twin: (state, the refusal's files, the twin's files).
_BASE_ROWS = _row("IF-001", "x y") + _row("IF-002", "the form")
_STATES = (
    (
        "stale",
        {"scripts/a.py": _mod({"IF-001": "x z"})},
        {"scripts/a.py": _mod({"IF-001": "x z"}), REG: _row("IF-001", "x z")},
    ),
    (
        "introduced-unlike-cell",
        {"scripts/a.py": _mod({"IF-001": "x y", "IF-002": "another"})},
        {"scripts/a.py": _mod({"IF-001": "x y", "IF-002": "the form"})},
    ),
    (
        "introduced-with-cell-change",
        {
            "scripts/a.py": _mod({"IF-001": "x y", "IF-002": "the forms"}),
            REG: _row("IF-001", "x y") + _row("IF-002", "the forms"),
        },
        {REG: _row("IF-001", "x y") + _row("IF-002", "the forms")},
    ),
    (
        "removed-unmoved",
        {"scripts/a.py": _mod({})},
        {"scripts/a.py": _mod({}), REG: _row("IF-002", "the form")},
    ),
)


def test_each_state_fails_the_commit_step_and_its_passing_twin_passes(
    tmp_path, monkeypatch, capsys
):
    """Implements: TC-693"""
    root = _repo(tmp_path, _BASE_ROWS, {"IF-001": "x y"})
    monkeypatch.chdir(root)

    def step():
        with pytest.raises(SystemExit) as exc:
            check._contract_handover_mode(argparse.Namespace(contract_handover=True))
        return exc.value.code, capsys.readouterr().out

    for state, refused, twin in _STATES:
        _stage(root, refused)
        code, out = step()
        assert code == 1, (state, out)
        assert out.startswith("  FAIL  contract-handover  the index: IF-00"), out
        assert "({})".format(state) in out and out.count("FAIL") == 1, out
        fixture_git(root, "reset", "-q", "--hard")
        _stage(root, twin)
        code, out = step()
        assert code == 0, (state, out)
        assert "ok    contract-handover" in out, out
        fixture_git(root, "reset", "-q", "--hard")


OPTED_OUT = "[checks]\ninterfaces_check = false\n"


def test_the_hand_over_stands_down_at_both_seams_under_the_opt_out(tmp_path):
    """Implements: TC-693"""
    root = _repo(tmp_path, _row("IF-001", "x y"), {"IF-001": "x y"})
    step = [SCRIPTS / "check.py", "--contract-handover"]
    riders = (text_then_act.commit_handover_lines,)
    _stage(root, {"scripts/a.py": _mod({"IF-001": "x z"})})
    proc = run_py(step, root)
    assert proc.returncode == 1, proc.stdout + proc.stderr
    assert "FAIL  contract-handover  the index: IF-001 (stale)" in proc.stdout
    # The checkout's process settings turn interface checks off: the commit
    # hook's step passes the same staged change with no failure line.
    _write(root, {"docs/process.toml": OPTED_OUT})
    assert contract_home.staged_handover_lines(root) == []
    proc = run_py(step, root)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "FAIL" not in proc.stdout, proc.stdout
    assert "ok    contract-handover" in proc.stdout, proc.stdout
    # The merge slot's rider admits a lane commit making that change, its own
    # tree leaving the checks on, while the checkout turns them off ...
    fixture_commit(root, "a stale cell", "scripts/a.py")
    stale = fixture_git(root, "rev-parse", "HEAD")
    assert text_then_act.commit_handover_lines(root, stale) == []
    assert list(lane_commit_walk(root, [stale], riders)) == []
    # ... and refuses it once the checkout leaves them on.
    (root / "docs" / "process.toml").unlink()
    (line,) = text_then_act.commit_handover_lines(root, stale)
    assert line.startswith("commit {}: IF-001 (stale)".format(stale[:10])), line
    # A lane commit turning the checks off inside itself, beside a refused
    # change, is still refused from a checkout that leaves them on.
    _write(
        root, {"scripts/a.py": _mod({"IF-001": "x w"}), "docs/process.toml": OPTED_OUT}
    )
    fixture_commit(root, "the checks off", "scripts/a.py", "docs/process.toml")
    off = fixture_git(root, "rev-parse", "HEAD")
    _write(root, {"docs/process.toml": "[checks]\ninterfaces_check = true\n"})
    (line,) = text_then_act.commit_handover_lines(root, off)
    assert line.startswith("commit {}: IF-001 (stale)".format(off[:10])), line
    assert list(lane_commit_walk(root, [off], riders)) == [(off, [line])]


def test_the_regeneration_command_and_the_trajectory_checks_stale_finding(tmp_path):
    """Implements: TC-692"""
    root = _repo(tmp_path, _row("IF-001", "x y"), {"IF-001": "x\n    z"})
    # The fixture's components carry no derivation record; that check is not
    # this one's, so it is opted out and the stale line stands alone.
    _write(root, {"docs/process.toml": "[checks]\ncomponents_check = false\n"})
    line = (
        "1 interface data cell(s) are not the form the body one file states for "
        "each; `trace.py --strict` lists every one in docs/test/report.md"
    )
    # A plain run warns and passes; the strict run fails on the same one line,
    # which counts the stale cells and names the report, not one a cell.
    trajectory = [SCRIPTS / "check_trajectory.py", "--root", str(root)]
    proc = run_py(trajectory, root)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "WARN - " + line in proc.stderr
    proc = run_py(trajectory + ["--strict"], root)
    assert proc.returncode == 1, proc.stdout + proc.stderr
    assert "ERROR - " + line in proc.stderr
    assert "IF IF-001's data cell" not in proc.stderr
    # Under the process settings' interfaces-check opt-out the same stale
    # cell gives neither run a stale-count line, and both pass.
    checks = "[checks]\ncomponents_check = false\n"
    _write(root, {"docs/process.toml": checks + "interfaces_check = false\n"})
    for args in ([], ["--strict"]):
        proc = run_py(trajectory + args, root)
        assert proc.returncode == 0, (args, proc.stdout + proc.stderr)
        assert "data cell(s) are not the form" not in proc.stdout + proc.stderr, args
    _write(root, {"docs/process.toml": checks})
    proc = run_py([SCRIPTS / "trace.py", "--root", str(root), "--regen-forms"], root)
    assert (
        proc.returncode == 0 and "trace: forms regenerated for IF-001" in proc.stdout
    ), proc.stdout
    assert 'data = """\nx\nz"""' in (root / REG).read_text(encoding="utf-8")
    proc = run_py(trajectory + ["--strict"], root)
    assert "data cell(s) are not the form" not in proc.stderr
    assert proc.returncode == 0, proc.stdout + proc.stderr


def test_a_byte_order_mark_neither_hides_nor_removes_a_body(tmp_path):
    """A regression pin from WI-1026's review: a module whose blob opens with a
    byte-order mark states its body as the disk read does, so adding the mark
    alone is no transition and a body edit under it is still judged. Untagged:
    the hand-over's case, TC-693, is WI-1102's row and is not edited here."""
    root = _repo(tmp_path, _row("IF-001", "x y"), {"IF-001": "x y"})
    _stage(root, {"scripts/a.py": "\ufeff" + _mod({"IF-001": "x y"})})
    assert contract_home.staged_handover_lines(root) == []
    _stage(root, {"scripts/a.py": "\ufeff" + _mod({"IF-001": "x z"})})
    assert _states(contract_home.staged_handover_lines(root)) == ["IF-001 (stale)"]
