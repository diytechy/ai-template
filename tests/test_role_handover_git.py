"""The role hand-over over real repositories (WI-1026, LLR-587): the commit
hook's `contract-handover` step judges the index against its parents, and the
merge slot's rider each lane commit against its own, for each local endpoint
a file has taken with a role tag (`role_home.judge_roles`, riding
`contract_home.handover_lines`). Full tier: every case builds and commits a
repository; the in-process pin is `test_role_home.py`.
"""

import argparse

import pytest
from conftest import fixture_commit, fixture_git, load_script
from kitlib.git import lane_commit_walk

contract_home = load_script("contract_home")
text_then_act = load_script("text_then_act")
check = load_script("check")

REG = "docs/requirements/interfaces.toml"
CMP_REG = "docs/requirements/components.toml"
STACK = "[paths]\nsrc = scripts\n"
COMPONENTS = "".join(
    '[component.{0}]\nname = "{0}"\ncategory = "software"\nstatus = "Accepted"\n\n'.format(
        c
    )
    for c in ("CMP-001", "CMP-002", "CMP-003")
)
OPTED_OUT = "[checks]\ninterfaces_check = false\n"


def _rows(requestors=("CMP-001", "CMP-003")):
    """IF-001, a call row CMP-002 owns with no contract body, naming
    `requestors`."""
    return (
        '[interface.IF-001]\nowner = "CMP-002"\nrequestors = [{}]\n'
        'channel = "call"\n\n'.format(", ".join('"{}"'.format(r) for r in requestors))
    )


def _mod(component, *tags):
    return '"""A module.\n\nComponent: {}\n{}"""\nX = 1\n'.format(
        component, "".join(t + "\n" for t in tags)
    )


def _write(root, files):
    for rel, text in files.items():
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(text.encode("utf-8"))


TAGGED = {
    "scripts/a.py": _mod("CMP-001", "Requests: IF-001"),
    "scripts/c.py": _mod("CMP-003"),
}


def _repo(tmp_path, stack=STACK, files=TAGGED):
    """A repository whose `scripts/a.py` (CMP-001) has taken IF-001's
    requestor endpoint (or `files`), committed once."""
    root = tmp_path / "repo"
    root.mkdir(parents=True)
    fixture_git(root, "init", "-q", "-b", "main")
    fixture_git(root, "config", "core.autocrlf", "false")
    _write(root, {"docs/stack.ini": stack, CMP_REG: COMPONENTS, REG: _rows(), **files})
    fixture_commit(root, "base")
    return root


def _stage(root, files, removed=()):
    _write(root, files)
    for rel in removed:
        (root / rel).unlink()
    fixture_git(root, "add", "-A")


def _step(capsys):
    with pytest.raises(SystemExit) as exc:
        check._contract_handover_mode(argparse.Namespace(contract_handover=True))
    return exc.value.code, capsys.readouterr().out


# Each refused state, staged over the base, and its passing twin: (state,
# the refusal's change, the twin's change), each `(files, removed paths)`.
_STATES = (
    (
        "role-lost-citation",
        ({"scripts/a.py": _mod("CMP-001")}, ()),
        ({"scripts/a.py": _mod("CMP-001"), REG: _rows(["CMP-003"])}, ()),
    ),
    (
        "role-lost-citation",
        ({}, ("scripts/a.py",)),
        ({"scripts/a2.py": _mod("CMP-001", "Requests: IF-001")}, ("scripts/a.py",)),
    ),
    (
        "role-lost-citation",
        ({"scripts/a.py": _mod("CMP-003", "Requests: IF-001")}, ()),
        (
            {
                "scripts/a.py": _mod("CMP-003", "Requests: IF-001"),
                REG: _rows(["CMP-003"]),
            },
            (),
        ),
    ),
    (
        "role-stale",
        ({REG: _rows(["CMP-003"])}, ()),
        ({REG: _rows(["CMP-003", "CMP-001"])}, ()),
    ),
    (
        "role-unnamed",
        ({"scripts/a.py": _mod("CMP-001", "Requests: IF-001", "Consumes: IF-001")}, ()),
        ({"scripts/c.py": _mod("CMP-003", "Requests: IF-001")}, ()),
    ),
)


def test_each_role_state_fails_the_commit_step_and_its_passing_twin_passes(
    tmp_path, monkeypatch, capsys
):
    """Implements: TC-697"""
    root = _repo(tmp_path)
    monkeypatch.chdir(root)
    assert _step(capsys)[0] == 0
    for state, refused, twin in _STATES:
        _stage(root, *refused)
        code, out = _step(capsys)
        assert code == 1, (state, out)
        assert out.startswith("  FAIL  contract-handover  the index: IF-001 ("), out
        assert ", {}): ".format(state) in out and out.count("FAIL") == 1, out
        fixture_git(root, "reset", "-q", "--hard")
        _stage(root, *twin)
        code, out = _step(capsys)
        assert code == 0 and "ok    contract-handover" in out, (state, out)
        fixture_git(root, "reset", "-q", "--hard")
        fixture_git(root, "clean", "-q", "-fd")


def test_each_lane_commit_and_each_merge_parent_is_judged(tmp_path):
    """Implements: TC-697"""
    root = _repo(tmp_path)
    first = fixture_git(root, "rev-parse", "HEAD")
    assert contract_home.commit_lines(root, first) == []  # a root commit
    _write(root, {"scripts/a.py": _mod("CMP-001")})
    fixture_commit(root, "the tag deleted")
    sha = fixture_git(root, "rev-parse", "HEAD")
    (line,) = contract_home.commit_lines(root, sha)
    assert line.startswith(
        "commit {}: IF-001 (requestors CMP-001, role-lost-citation): ".format(sha[:10])
    ), line
    assert "scripts/a.py (tag deleted)" in line, line
    riders = (text_then_act.commit_handover_lines,)
    assert list(lane_commit_walk(root, [sha], riders)) == [(sha, [line])]
    # A merge in progress is judged against both parents: the side branch
    # keeps the tag, so the index dropping it is refused against each.
    fixture_git(root, "checkout", "-q", "-b", "side", first)
    _write(root, {"docs/other.md": "x\n"})
    fixture_commit(root, "side")
    fixture_git(root, "checkout", "-q", "main")
    fixture_git(root, "merge", "--no-commit", "--no-ff", "-q", "side")
    lines = contract_home.staged_handover_lines(root)
    assert len(lines) == 1 and "role-lost-citation" in lines[0], lines
    # Against `main` the tag was already gone; against `side` it is lost now.
    fixture_commit(root, "the merge")
    merge = fixture_git(root, "rev-parse", "HEAD")
    (line,) = contract_home.commit_lines(root, merge)
    assert "role-lost-citation" in line, line


def test_a_tree_the_role_hand_over_cannot_read_is_not_judged(tmp_path, monkeypatch):
    """Implements: TC-697"""
    # An index with no commit yet: nothing to judge it against.
    fresh = tmp_path / "fresh"
    fresh.mkdir()
    fixture_git(fresh, "init", "-q", "-b", "main")
    _stage(fresh, {"docs/stack.ini": STACK, CMP_REG: COMPONENTS, REG: _rows()})
    _stage(fresh, {"scripts/a.py": _mod("CMP-001", "Consumes: IF-001")})
    assert contract_home.staged_handover_lines(fresh) == []
    # The interfaces-check opt-out of the checkout: the lost citation passes.
    root = _repo(tmp_path / "opted")
    _stage(root, {"scripts/a.py": _mod("CMP-001")})
    assert len(contract_home.staged_handover_lines(root)) == 1
    _write(root, {"docs/process.toml": OPTED_OUT})
    assert contract_home.staged_handover_lines(root) == []
    # Files mode reads no source header, and an absent source root is no
    # surface: a tag dropped from a declared header file is not judged.
    files = _repo(tmp_path / "files", stack=STACK + "[arch-map]\nmode = files\n")
    _stage(files, {"scripts/a.py": _mod("CMP-001")})
    assert contract_home.staged_handover_lines(files) == []
    absent = "[paths]\nsrc = lib\n[arch-map]\nheaders = scripts/a.py\n"
    nosrc = _repo(tmp_path / "nosrc", stack=absent)
    _stage(nosrc, {"scripts/a.py": _mod("CMP-001")})
    assert contract_home.staged_handover_lines(nosrc) == []
    # ...while the same drop from a declared header file beside a source root
    # is refused.
    listed = STACK + "[arch-map]\nheaders = docs/hook.toml\n"
    hook = {
        "docs/hook.toml": "# Component: CMP-001\n# Requests: IF-001\n",
        "scripts/c.py": _mod("CMP-003"),
    }
    header = _repo(tmp_path / "header", stack=listed, files=hook)
    _stage(header, {"docs/hook.toml": "# Component: CMP-001\n"})
    (line,) = contract_home.staged_handover_lines(header)
    assert "docs/hook.toml (tag deleted)" in line, line


def test_a_component_registry_the_commit_cannot_parse_is_a_refusal(tmp_path):
    """Implements: TC-697"""
    root = _repo(tmp_path)
    _stage(root, {CMP_REG: COMPONENTS + "[component.CMP-004\n"})
    (line,) = contract_home.staged_handover_lines(root)
    assert line == (
        "the index: docs/requirements/components.toml does not parse; its role "
        "hand-over was not judged"
    )


BOM = "\ufeff"


def test_a_byte_order_mark_neither_hides_nor_loses_a_citation(tmp_path):
    """Implements: TC-697"""
    # A tagged module opening with a byte-order mark: its citation is read
    # from the git blob, so deleting the tag is refused, and adding or
    # removing the mark alone is no transition.
    marked = {
        "scripts/a.py": BOM + _mod("CMP-001", "Requests: IF-001"),
        "scripts/c.py": _mod("CMP-003"),
    }
    root = _repo(tmp_path / "marked", files=marked)
    _stage(root, {"scripts/a.py": BOM + _mod("CMP-001")})
    (line,) = contract_home.staged_handover_lines(root)
    assert "role-lost-citation" in line and "scripts/a.py (tag deleted)" in line
    fixture_git(root, "reset", "-q", "--hard")
    _stage(root, {"scripts/a.py": _mod("CMP-001", "Requests: IF-001")})
    assert contract_home.staged_handover_lines(root) == []
    plain = _repo(tmp_path / "plain")
    _stage(plain, {"scripts/a.py": BOM + _mod("CMP-001", "Requests: IF-001")})
    assert contract_home.staged_handover_lines(plain) == []


def _failing_reads(monkeypatch, failing):
    """`contract_home._blobs` answering None (git cannot read it) for the
    component registry on each tree `failing` names (None: the index)."""
    real = contract_home._blobs

    def blobs(root, ref, paths):
        paths = list(paths)
        if ref in failing and any(
            p.startswith("docs/requirements/components.") for p in paths
        ):
            return None
        return real(root, ref, paths)

    monkeypatch.setattr(contract_home, "_blobs", blobs)


def test_a_component_registry_the_commit_cannot_read_is_a_refusal(
    tmp_path, monkeypatch
):
    """Implements: TC-697"""
    root = _repo(tmp_path)
    _stage(root, {"scripts/a.py": _mod("CMP-001")})
    _failing_reads(monkeypatch, {None})
    (line,) = contract_home.staged_handover_lines(root)
    assert line == (
        "the index: docs/requirements/components.toml cannot be read; its role "
        "hand-over was not judged"
    )


def test_a_parent_component_registry_it_cannot_read_loses_no_refusal(
    tmp_path, monkeypatch
):
    """Implements: TC-697"""
    # The parent's registry cannot be read, then will not parse: its
    # citations are still counted, so a lost citation is refused, while a
    # commit that only repairs the registry, or that keeps every tag, passes.
    root = _repo(tmp_path)
    head = fixture_git(root, "rev-parse", "HEAD")
    _failing_reads(monkeypatch, {head})
    _stage(root, {"scripts/a.py": _mod("CMP-001")})
    (line,) = contract_home.staged_handover_lines(root)
    assert "role-lost-citation" in line, line
    fixture_git(root, "reset", "-q", "--hard")
    _stage(root, {"scripts/c.py": _mod("CMP-003", "Requests: IF-001")})
    assert contract_home.staged_handover_lines(root) == []
    monkeypatch.undo()
    fixture_git(root, "reset", "-q", "--hard")
    _write(root, {CMP_REG: COMPONENTS + "[component.CMP-004\n"})
    fixture_commit(root, "a broken component registry")
    _stage(root, {CMP_REG: COMPONENTS})
    assert contract_home.staged_handover_lines(root) == []
    _stage(root, {CMP_REG: COMPONENTS, "scripts/a.py": _mod("CMP-001")})
    (line,) = contract_home.staged_handover_lines(root)
    assert "role-lost-citation" in line, line
