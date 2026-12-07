"""The no-code row-text check over real repositories (WI-1028): the commit
hook's step judges the index against its parents, the merge slot's rider each
lane commit against its own, each reading the judged tree's universe (the files
under its source root, the names its Python sources define, the inventory's
boundary class) and failing closed on every git read. Full tier: every case
builds and commits a repository; the in-process pin is
`test_no_code_row_text.py`.
"""

import pytest
from conftest import SCRIPTS, fixture_commit, fixture_git, load_script, run_py
from kitlib.git import lane_commit_walk

row_text_gate = load_script("row_text_gate")
text_then_act = load_script("text_then_act")

LLR = "docs/requirements/low-level-requirements.toml"
SR = "docs/requirements/system-requirements.toml"
ENGINE = "def run_scan():\n    return 1\n"


def _design(detail):
    return '[design.LLR-001]\ntitle = "t"\ndetail = "{}"\n'.format(detail)


def _write(root, files):
    for rel, text in files.items():
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(text.encode("utf-8"))


def _repo(tmp_path, detail="the scan reads rows", extra=None):
    root = tmp_path / "repo"
    root.mkdir()
    fixture_git(root, "init", "-q", "-b", "main")
    fixture_git(root, "config", "core.autocrlf", "false")
    files = {
        "docs/stack.ini": "[paths]\nsrc = scripts\n",
        "scripts/engine.py": ENGINE,
        LLR: _design(detail),
    }
    files.update(extra or {})
    _write(root, files)
    fixture_commit(root, "base")
    return root


def _stage(root, files):
    _write(root, files)
    fixture_git(root, "add", "-A")


def test_the_index_is_judged_against_head_and_only_its_additions_refused(tmp_path):
    """Implements: TC-716"""
    root = _repo(tmp_path, "uses run_scan")
    # A row edited for another reason keeps its inherited token unjudged.
    _stage(root, {LLR: _design("uses run_scan, reworded")})
    assert row_text_gate.staged_lines(root) == []
    # A token the index adds is refused, naming the tree, the row and the cell.
    _stage(root, {LLR: _design("uses run_scan and engine.py")})
    lines = row_text_gate.staged_lines(root)
    assert len(lines) == 1, lines
    assert lines[0].startswith("the index: LLR LLR-001 Detail adds the code file")
    assert "'engine.py'" in lines[0]


def test_a_name_only_the_index_defines_is_code(tmp_path):
    """Implements: TC-716"""
    root = _repo(tmp_path)
    _stage(
        root,
        {
            "scripts/fresh.py": "def fresh_scan():\n    return 2\n",
            LLR: _design("uses fresh_scan"),
        },
    )
    lines = row_text_gate.staged_lines(root)
    assert len(lines) == 1 and "'fresh_scan'" in lines[0], lines


def test_a_merge_in_progress_is_judged_against_both_parents(tmp_path):
    """Implements: TC-716"""
    root = _repo(tmp_path)
    fixture_git(root, "checkout", "-q", "-b", "side")
    _stage(root, {LLR: _design("the scan reads rows; uses run_scan")})
    fixture_commit(root, "side adds a token")
    fixture_git(root, "checkout", "-q", "main")
    _stage(root, {SR: '[requirement.SR-001]\ntitle = "t"\n'})
    fixture_commit(root, "main moves on")
    fixture_git(root, "merge", "--no-commit", "--no-ff", "side")
    # The side's token is inherited from one parent: not judged.
    assert row_text_gate.staged_lines(root) == []
    _stage(root, {LLR: _design("the scan reads rows; uses run_scan and run_scan")})
    lines = row_text_gate.staged_lines(root)
    assert len(lines) == 1 and "'run_scan'" in lines[0], lines


def test_nothing_is_judged_before_the_first_commit_or_on_a_root_commit(tmp_path):
    """Implements: TC-716"""
    root = tmp_path / "repo"
    root.mkdir()
    fixture_git(root, "init", "-q", "-b", "main")
    _stage(root, {"scripts/engine.py": ENGINE, LLR: _design("uses run_scan")})
    assert row_text_gate.staged_lines(root) == []
    fixture_commit(root, "root")
    head = fixture_git(root, "rev-parse", "HEAD")
    assert row_text_gate.commit_lines(root, head) == []


def test_nothing_is_judged_off_git(tmp_path):
    """Implements: TC-716"""
    _write(tmp_path, {"scripts/engine.py": ENGINE, LLR: _design("uses run_scan")})
    assert row_text_gate.staged_lines(tmp_path) == []


def test_each_lane_commit_is_judged_and_the_rider_refuses_the_lane(tmp_path):
    """Implements: TC-716"""
    root = _repo(tmp_path)
    _stage(root, {LLR: _design("uses run_scan")})
    fixture_commit(root, "lane adds a token past the hook")
    _stage(root, {LLR: _design("the scan reads rows")})
    fixture_commit(root, "lane removes it")
    commits = fixture_git(root, "rev-list", "--reverse", "HEAD~2..HEAD").split()
    walk = list(lane_commit_walk(root, commits, text_then_act.LANE_COMMIT_RIDERS))
    assert [rev for rev, _lines in walk] == [commits[0]]
    assert walk[0][1][0].startswith("commit {}: LLR LLR-001".format(commits[0][:10]))


def test_a_merge_commit_inherits_each_parents_tokens(tmp_path):
    """Implements: TC-716"""
    root = _repo(tmp_path)
    fixture_git(root, "checkout", "-q", "-b", "side")
    _stage(root, {LLR: _design("uses run_scan")})
    fixture_commit(root, "side")
    fixture_git(root, "checkout", "-q", "main")
    _stage(root, {SR: '[requirement.SR-001]\ntitle = "t"\n'})
    fixture_commit(root, "main")
    fixture_git(root, "merge", "-q", "--no-ff", "-m", "merge", "side")
    merge = fixture_git(root, "rev-parse", "HEAD")
    assert row_text_gate.commit_lines(root, merge) == []


def test_a_change_list_git_cannot_produce_is_a_refusal_naming_it(tmp_path):
    """Implements: TC-716"""
    root = _repo(tmp_path)
    lines = row_text_gate.judge(root, ["0" * 40], None)
    assert len(lines) == 1, lines
    assert lines[0].startswith("the index: the paths it changes against 0000000000")


def test_a_blob_or_a_commit_git_cannot_read_is_a_refusal_naming_it(
    tmp_path, monkeypatch
):
    """Implements: TC-716"""
    root = _repo(tmp_path)
    _stage(root, {LLR: _design("uses the scan, reworded")})
    # The batch read of the judged tree's source files fails: a refusal.
    real = row_text_gate._kitgit.git_bytes

    def no_batch(root, args, stdin=None):
        return None if args[0] == "cat-file" else real(root, args, stdin=stdin)

    monkeypatch.setattr(row_text_gate._kitgit, "git_bytes", no_batch)
    assert row_text_gate.staged_lines(root) == [
        "the index: scripts/engine.py cannot be read; its row text was not judged"
    ]
    monkeypatch.undo()
    # One blob among several git cannot read: the refusal names that blob.
    _stage(root, {"scripts/a.py": "A = 1\n", "scripts/b.py": "B = 2\n"})

    def one_missing(root, args, stdin=None):
        if args[0] == "cat-file":
            stdin = stdin.replace(b":scripts/b.py", b":scripts/gone.py")
        return real(root, args, stdin=stdin)

    monkeypatch.setattr(row_text_gate._kitgit, "git_bytes", one_missing)
    assert row_text_gate.staged_lines(root) == [
        "the index: scripts/b.py cannot be read; its row text was not judged"
    ]
    monkeypatch.undo()
    # A commit whose object git cannot read is refused by name, never a root.
    lines = row_text_gate.commit_lines(root, "1" * 40)
    assert len(lines) == 1 and "cannot read commit" in lines[0], lines


def test_a_commit_side_registry_that_does_not_parse_is_a_refusal(tmp_path):
    """Implements: TC-716"""
    root = _repo(tmp_path)
    _stage(root, {LLR: "[design.LLR-001\ntitle = broken\n"})
    lines = row_text_gate.staged_lines(root)
    assert len(lines) == 1 and LLR in lines[0] and "does not parse" in lines[0], lines


def test_a_parent_side_registry_that_does_not_parse_holds_no_row(tmp_path):
    """Implements: TC-716"""
    root = _repo(tmp_path)
    _stage(root, {LLR: "[design.LLR-001\ntitle = broken\n"})
    fixture_commit(root, "a broken parent")
    _stage(root, {LLR: _design("uses run_scan")})
    lines = row_text_gate.staged_lines(root)
    assert len(lines) == 1 and "'run_scan'" in lines[0], lines


def test_the_trees_own_inventory_decides_the_boundary_class(tmp_path):
    """Implements: TC-716"""
    manifest = (
        "MAPPING = [\n"
        '    ("stack.ini.template", "docs/stack.ini", None, "boundary"),\n'
        "]\n"
    )
    root = _repo(tmp_path, extra={"scripts/kitlib/bootstrap_manifest.py": manifest})
    _stage(root, {SR: '[requirement.SR-001]\nrationale = "set in docs/stack.ini"\n'})
    lines = row_text_gate.staged_lines(root)
    assert len(lines) == 1 and "boundary file 'docs/stack.ini'" in lines[0], lines
    fixture_git(root, "reset", "-q", "--hard")
    # An entry carrying an unknown class: a finding, and not a boundary file.
    _stage(
        root,
        {
            "scripts/kitlib/bootstrap_manifest.py": manifest.replace(
                '"boundary"', '"Boundary"'
            ),
            SR: '[requirement.SR-001]\nrationale = "set in docs/stack.ini"\n',
        },
    )
    lines = row_text_gate.staged_lines(root)
    assert len(lines) == 1, lines
    assert "docs/stack.ini" in lines[0] and "file class 'Boundary'" in lines[0]


def test_an_entry_the_inventory_refuses_is_refused_when_the_commit_changes_it(
    tmp_path,
):
    """An inventory entry's refusal names the tree, the inventory, the entry
    (its destination, or its position when the reader cannot read it) and
    why; an entry a commit inherits unchanged is not refused.

    Implements: TC-716
    """
    good = '    ("stack.ini.template", "docs/stack.ini", None, "boundary"),\n'
    inventory = "scripts/kitlib/bootstrap_manifest.py"
    root = _repo(tmp_path, extra={inventory: "MAPPING = [\n" + good + "]\n"})
    bad = (
        "MAPPING = [\n" + good + '    ("a.txt", "docs/a.txt", None, "boundary", 5),\n'
        '    ("b.txt", "docs/b.txt", None, "code"),\n]\n'
    )
    _stage(root, {inventory: bad})
    assert row_text_gate.staged_lines(root) == [
        "the index: {} entry 2: has 5 elements; an entry is a source, a "
        "destination, an optional requirement reference and an optional file "
        "class".format(inventory),
        "the index: {} docs/b.txt: carries the file class 'code'; the one class "
        "is 'boundary'".format(inventory),
    ]
    fixture_commit(root, "the inventory refuses two entries")
    # A commit that changes a registry and not the inventory inherits them.
    _stage(root, {SR: '[requirement.SR-001]\nrationale = "the scan reads rows"\n'})
    assert row_text_gate.staged_lines(root) == []
    _stage(root, {SR: '[requirement.SR-001]\nrationale = "set in docs/stack.ini"\n'})
    lines = row_text_gate.staged_lines(root)
    assert len(lines) == 1 and "boundary file 'docs/stack.ini'" in lines[0], lines


def test_the_checkouts_opt_outs_stand_down_their_tiers(tmp_path):
    """Implements: TC-716"""
    ifs = "docs/requirements/interfaces.toml"
    root = _repo(tmp_path, extra={ifs: '[interface.IF-001]\nowner = "CMP-001"\n'})
    _stage(root, {ifs: '[interface.IF-001]\nowner = "CMP-001"\nnotes = "run_scan"\n'})
    assert len(row_text_gate.staged_lines(root)) == 1
    _write(root, {"docs/process.toml": "[checks]\ninterfaces_check = false\n"})
    assert row_text_gate.staged_lines(root) == []
    cmps = "docs/requirements/components.toml"
    _stage(root, {cmps: '[component.CMP-001]\nname = "n"\nnotes = "run_scan"\n'})
    assert len(row_text_gate.staged_lines(root)) == 1
    _write(root, {"docs/process.toml": "[checks]\ncomponents_check = false\n"})
    assert len(row_text_gate.staged_lines(root)) == 1  # the interface row again
    _write(
        root,
        {
            "docs/process.toml": (
                "[checks]\ninterfaces_check = false\ncomponents_check = false\n"
            )
        },
    )
    assert row_text_gate.staged_lines(root) == []


def test_an_absent_source_root_judges_the_boundary_class_alone(tmp_path):
    """Implements: TC-716"""
    root = _repo(tmp_path)
    _write(root, {"docs/stack.ini": "[paths]\nsrc = nowhere\n"})
    _stage(root, {SR: '[requirement.SR-001]\nrationale = "run_scan, engine.py"\n'})
    assert row_text_gate.staged_lines(root) == []
    _stage(root, {SR: '[requirement.SR-001]\nrationale = "set in docs/stack.ini"\n'})
    lines = row_text_gate.staged_lines(root)
    assert len(lines) == 1 and "'docs/stack.ini'" in lines[0], lines


@pytest.mark.parametrize("src", ["./scripts", "scripts/", "."])
def test_a_source_root_spelled_with_a_dot_or_a_slash_is_judged(tmp_path, src):
    """Implements: TC-716"""
    root = _repo(tmp_path)
    _write(root, {"docs/stack.ini": "[paths]\nsrc = {}\n".format(src)})
    _stage(root, {LLR: _design("uses run_scan in engine.py")})
    lines = row_text_gate.staged_lines(root)
    assert len(lines) == 2, lines
    assert "'run_scan'" in lines[0] + lines[1] and "'engine.py'" in lines[0] + lines[1]


def test_files_mode_reads_no_name_and_keeps_the_paths(tmp_path):
    """Implements: TC-716"""
    root = _repo(tmp_path)
    _write(
        root, {"docs/stack.ini": "[paths]\nsrc = scripts\n[arch-map]\nmode = files\n"}
    )
    _stage(root, {LLR: _design("uses run_scan in engine.py")})
    lines = row_text_gate.staged_lines(root)
    assert len(lines) == 1 and "'engine.py'" in lines[0], lines


@pytest.mark.parametrize("dirty", [True, False])
def test_the_hook_step_fails_the_commit_on_each_line_and_passes_a_clean_one(
    tmp_path, dirty
):
    """Implements: TC-716"""
    root = _repo(tmp_path)
    _stage(root, {LLR: _design("uses run_scan" if dirty else "reads the rows")})
    proc = run_py([SCRIPTS / "row_text_gate.py", "--staged"], root)
    if dirty:
        assert proc.returncode == 1, proc.stdout + proc.stderr
        assert "  FAIL  row-text-no-code  the index: LLR LLR-001 Detail adds" in (
            proc.stdout
        )
    else:
        assert proc.returncode == 0, proc.stdout + proc.stderr
        assert "  ok    row-text-no-code  " in proc.stdout
