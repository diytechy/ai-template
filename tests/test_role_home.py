"""A file consuming or requesting an interface cites it with a role tag, and
each local endpoint hands over from the row to code on its own (WI-1026,
variant F's sixth row).

The tag is a line `Consumes: IF-NNN[, ...]` or `Requests: IF-NNN[, ...]` in the
carrier the file's `Component:` declaration is read from
(`gen_arch_map.file_role_tags`, `role_home.role_tags`, LLR-585). A malformed
tag, a tag in a file with no valid component, a dead id, a self-citation and a
citation the row's side does not name are strict findings (LLR-586). Over
(parent, commit) a generated endpoint's last citation lost while its row
keeps naming it, and a cited endpoint the row does not name, are refused
(`role_home.judge_roles`, LLR-587). A local endpoint no file has taken is a
warning (LLR-588). The real-repository cases of the hand-over live in
`test_role_handover_git.py` (full tier); this module is their in-process pin.
"""

import sys

import pytest
from conftest import load_script

pytestmark = pytest.mark.smoke

gen_arch_map = load_script("gen_arch_map")
role_home = load_script("role_home")
trace = load_script("trace")
check_trajectory = load_script("check_trajectory")

PARTIES = "# External party: git\n"
OPTED_OUT = "[checks]\ninterfaces_check = false\n"
CMPS = ("CMP-001", "CMP-002", "CMP-003")


def _write(root, rel, text):
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(text.encode("utf-8") if isinstance(text, str) else text)
    return path


def _repo(root, files, ifs, stack="[paths]\nsrc = scripts\n"):
    """A repository with the profile `stack`, three components, the interface
    rows `ifs` (TOML text, None: no registry) and `files` ({path: text})."""
    _write(root, "docs/stack.ini", stack)
    _write(
        root,
        "docs/requirements/components.toml",
        "".join(
            '[component.{0}]\nname = "{0}"\ncategory = "software"\n'
            'status = "Accepted"\n\n'.format(cid)
            for cid in CMPS
        ),
    )
    if ifs is not None:
        _write(root, "docs/requirements/interfaces.toml", PARTIES + "\n" + ifs)
    for rel, text in files.items():
        _write(root, rel, text)


def _mod(component, *lines, body="X = 1\n"):
    """A Python module whose docstring declares `component` (none when None),
    each of `lines` below it."""
    doc = "A module.\n" + ("\nComponent: {}\n".format(component) if component else "")
    return '"""{}{}"""\n{}'.format(doc, "".join(ln + "\n" for ln in lines), body)


def _row(iid, owner, far, key="requestors", channel="call"):
    return '[interface.{}]\nowner = "{}"\n{} = [{}]\nchannel = "{}"\n\n'.format(
        iid, owner, key, ", ".join('"{}"'.format(e) for e in far), channel
    )


# --- the grammar and its one reader (LLR-585) -----------------------------------

TAGS = ("Consumes: IF-001, IF-002", "Requests: IF-003", "Requests: IF-004,IF-005")
WANT = {
    "consumers": frozenset({"IF-001", "IF-002"}),
    "requestors": frozenset({"IF-003", "IF-004", "IF-005"}),
}


def _carriers():
    """One file per carrier type, each declaring CMP-002 and the three tag
    lines of `TAGS` in its own comment syntax."""
    hashed = "".join("# {}\n".format(t) for t in TAGS)
    return [
        (
            "mod.py",
            '"""Summary.\n\nComponent: CMP-002\n{}\nMore prose.\n"""\n'.format(
                "".join(t + "\n" for t in TAGS)
            ),
        ),
        ("run.sh", "#!/bin/sh\n# Component: CMP-002\n" + hashed + "echo hi\n"),
        ("run.command", "#!/bin/sh\n# Component: CMP-002\n" + hashed + "exit 0\n"),
        ("run.ps1", "# Component: CMP-002\n" + hashed + "Write-Host hi\n"),
        ("conf.toml", "# A table.\n# Component: CMP-002\n" + hashed + "[a]\nb = 1\n"),
        ("conf.ini", "# Component: CMP-002\n" + hashed + "[a]\nb = 1\n"),
        ("rows.csv", "# Component: CMP-002\n" + hashed + "A,B\n"),
        ("pre-commit", "#!/bin/sh\n# Component: CMP-002\n" + hashed + "exit 0\n"),
        (
            "run.cmd",
            "@echo off\r\nREM Component: CMP-002\r\n"
            + "".join("REM {}\r\n".format(t) for t in TAGS)
            + "setlocal\r\n",
        ),
        (
            "doc.md",
            "<!--\nComponent: CMP-002\n{}-->\n\n# Doc\n".format(
                "".join(t + "\n" for t in TAGS)
            ),
        ),
    ]


def test_each_carrier_reads_its_role_tags_and_the_lines_union_per_role(tmp_path):
    """Implements: TC-695"""
    for name, text in _carriers():
        path = _write(tmp_path, name, text)
        assert gen_arch_map.file_role_tags(path) == (WANT, []), name
        # The tags sit in the carrier the component declaration is read from.
        assert gen_arch_map.file_component(path) == ("CMP-002", None), name


OUTSIDE = [
    ("comment.py", '"""A module."""\n# Requests: IF-001\n'),
    ("late.py", '"""A module."""\nX = """\nRequests: IF-001\n"""\n'),
    ("below.sh", "#!/bin/sh\necho hi\n# Requests: IF-001\n"),
    ("body.md", "<!-- A header. -->\n\nRequests: IF-001\n"),
    ("prose.toml", "# It Requests: IF-001, mid-line.\n"),
    ("help.ps1", "<#\n.SYNOPSIS\n    Help.\nRequests: IF-001\n#>\nWrite-Host\n"),
    ("colon.cmd", "@echo off\r\n:: Requests: IF-001\r\nsetlocal\r\n"),
    ("others.py", '"""A module.\n\nContracts: IF-001\nProvides: IF-001\n"""\n'),
]


def test_a_line_outside_the_carrier_or_of_another_keyword_cites_nothing(tmp_path):
    """A comment below a module's docstring, a later string, a line below the
    top-of-file comment block, Markdown outside the opening comment, a tag
    mid-line, a PowerShell help block and a batch file's `::` line are not the
    carrier; a `Contracts:` marker and another word's colon line are not tags.

    Implements: TC-695"""
    empty = {"consumers": frozenset(), "requestors": frozenset()}
    for name, text in OUTSIDE:
        path = _write(tmp_path, name, text)
        assert gen_arch_map.file_role_tags(path) == (empty, []), name


MALFORMED = [
    "consumes: IF-001",
    "REQUESTS: IF-001",
    "Requests:IF-001",
    "Requests:",
    "Requests: IF-001; IF-002",
    "Requests: IF-001 IF-002",
    "Requests: IF-001,",
    "Requests: SR-001",
    "Consumes : IF-001",
    "Consumes: IF-001 (the rows)",
]


def test_a_malformed_tag_line_is_named_and_its_valid_siblings_still_read(tmp_path):
    """Implements: TC-695"""
    empty = {"consumers": frozenset(), "requestors": frozenset()}
    sibling = {"consumers": frozenset(), "requestors": frozenset({"IF-007"})}
    for i, line in enumerate(MALFORMED):
        alone = _write(tmp_path, "a{}.py".format(i), _mod("CMP-001", line))
        assert gen_arch_map.file_role_tags(alone) == (empty, [line]), line
        beside = _write(
            tmp_path, "b{}.sh".format(i), "# Requests: IF-007\n# {}\n".format(line)
        )
        assert gen_arch_map.file_role_tags(beside) == (sibling, [line]), line


def test_an_unreadable_or_undecodable_file_cites_nothing(tmp_path):
    """A directory standing at the path and a file whose bytes are not UTF-8,
    each holding an exact tag, read as citing nothing and raise nothing.

    Implements: TC-695"""
    empty = {"consumers": frozenset(), "requestors": frozenset()}
    for name in ("unreadable.py", "unreadable.sh"):
        (tmp_path / name).mkdir()
    _write(tmp_path, "undecodable.py", b'"""M.\n\nRequests: IF-001\n\xff\xfe\n"""\n')
    _write(tmp_path, "undecodable.sh", b"# Requests: IF-001\n# \xff\xfe\n")
    for name in ("unreadable.py", "unreadable.sh", "undecodable.py", "undecodable.sh"):
        assert gen_arch_map.file_role_tags(tmp_path / name) == (empty, []), name


def test_the_surface_reader_walks_the_scan_surface_and_is_none_without_one(tmp_path):
    """Implements: TC-695"""
    files = {
        "scripts/a.py": _mod("CMP-001", "Requests: IF-001", "requests: IF-002"),
        "scripts/sub/b.sh": "# Component: CMP-002\n# Consumes: IF-003\n",
        "scripts/README.md": "<!--\nComponent: CMP-002\nConsumes: IF-009\n-->\n",
        "docs/hook": "# Component: CMP-003\n# Requests: IF-004\n",
        "docs/off.md": "<!--\nComponent: CMP-003\nRequests: IF-005\n-->\n",
    }
    stack = "[paths]\nsrc = scripts\n[arch-map]\nheaders = docs/hook\n"
    _repo(tmp_path, files, "", stack)
    scan = role_home.role_tags(tmp_path)
    assert sorted(scan.tags) == ["docs/hook", "scripts/a.py", "scripts/sub/b.sh"]
    assert scan.tags["scripts/a.py"]["requestors"] == {"IF-001"}
    assert scan.tags["scripts/sub/b.sh"]["consumers"] == {"IF-003"}
    assert scan.problems == [("scripts/a.py", "requests: IF-002")]
    assert scan.components["docs/hook"] == "CMP-003"
    # The reader reads no process setting: the interfaces-check opt-out is each
    # rule's own to apply.
    _write(tmp_path, "docs/process.toml", OPTED_OUT)
    assert role_home.role_tags(tmp_path) == scan
    # Files mode reads no source header; an absent source root is no surface.
    _write(tmp_path, "docs/stack.ini", stack + "mode = files\n")
    assert role_home.role_tags(tmp_path) is None
    _write(tmp_path, "docs/stack.ini", "[paths]\nsrc = lib\n")
    assert role_home.role_tags(tmp_path) is None


# --- the five findings (LLR-586) -------------------------------------------------

ROWS = (
    _row("IF-001", "CMP-002", ["CMP-001"])
    + _row("IF-002", "CMP-001", ["CMP-002"], "consumers", "file")
    + _row("IF-003", "external:git", ["CMP-001"], "consumers", "git")
    + _row("IF-004", "CMP-002", ["CMP-002"])
)


def _faulty(root, stack="[paths]\nsrc = scripts\n", ifs=ROWS):
    """A project whose `scripts/a.py` (CMP-001) cites IF-001 and IF-003 as its
    rows name it, beside one file per fault."""
    files = {
        "scripts/a.py": _mod("CMP-001", "Requests: IF-001", "Consumes: IF-003"),
        "scripts/bad.py": _mod("CMP-001", "requests: IF-001"),
        "scripts/none.py": _mod(None, "Requests: IF-001"),
        "scripts/gone.py": _mod("CMP-009", "Requests: IF-001"),
        "scripts/dead.py": _mod("CMP-001", "Requests: IF-099, IF-000"),
        "scripts/self.py": _mod("CMP-001", "Consumes: IF-002"),
        "scripts/role.py": _mod("CMP-001", "Consumes: IF-001"),
        "scripts/side.py": _mod("CMP-001", "Requests: IF-004"),
    }
    _repo(root, files, ifs, stack)


def test_each_role_tag_fault_is_a_finding_naming_its_file(tmp_path):
    """A malformed line; tags in a file with no declaration and in one naming
    no live component; an unknown and an example id; a citation of an
    interface the file's own component owns; and a citation on the side a row
    does not name it on (IF-001 names CMP-001 a requestor), and of a row whose
    side does not name it at all. The far-side file citing an interface an
    external party owns is no finding.

    Implements: TC-696"""
    _faulty(tmp_path)
    findings, _warnings = role_home.role_findings(tmp_path)
    assert findings == [
        "scripts/bad.py: `requests: IF-001` is not a role tag; a role tag reads "
        "`Consumes: IF-NNN[, IF-NNN ...]` or `Requests: IF-NNN[, IF-NNN ...]`",
        "scripts/dead.py Requests (CMP-001): IF-000 names no live row of "
        "docs/requirements/interfaces.toml",
        "scripts/dead.py Requests (CMP-001): IF-099 names no live row of "
        "docs/requirements/interfaces.toml",
        "scripts/gone.py: cites IF-001 with role tags but declares no valid "
        "component; a file taking an interface declares `Component: CMP-NNN` in "
        "its header",
        "scripts/none.py: cites IF-001 with role tags but declares no valid "
        "component; a file taking an interface declares `Component: CMP-NNN` in "
        "its header",
        "scripts/role.py Consumes (CMP-001): IF-001's consumers do not name "
        "CMP-001; add it to the row's consumers first, or drop the tag",
        "scripts/self.py Consumes (CMP-001): IF-002 is owned by CMP-001, the "
        "file's own component; a file does not role-cite an interface its "
        "component owns",
        "scripts/side.py Requests (CMP-001): IF-004's requestors do not name "
        "CMP-001; add it to the row's requestors first, or drop the tag",
    ], findings


def _strict_project(root, *tags):
    """A project the strict checks pass but for its role tags: one
    requirement, a design row constraining IF-001 and a case verifying both,
    IF-001 a crossing call row CMP-002 owns, its body in `scripts/b.py`, and
    `scripts/a.py` (CMP-001) carrying `tags`."""
    for rel in ("docs/test/report.md", "docs/id-watermark"):
        (root / rel).unlink(missing_ok=True)
    form = "request: a path; answer: its rows"
    body = ("", "Contracts: IF-001 — a seam.", "", "Contract IF-001: " + form)
    _repo(
        root,
        {
            "scripts/a.py": _mod("CMP-001", *tags),
            "scripts/b.py": _mod("CMP-002", *body),
        },
        _row("IF-001", "CMP-002", ["CMP-001"]).rstrip("\n")
        + '\ndata = "{}"\nversion = "v1"\nstatus = "Drafted"\n'.format(form),
    )
    _write(root, "docs/process.toml", "[checks]\ncomponents_check = false\n")
    _write(
        root,
        "docs/requirements/system-requirements.toml",
        '[requirement.SR-001]\ntitle = "t"\nrequirement = "The system shall add."\n'
        'acceptance_criteria = "adds"\nverification_method = "Test"\n'
        'status = "Accepted"\nphase = 1\n',
    )
    _write(
        root,
        "docs/requirements/low-level-requirements.toml",
        '[design.LLR-001]\nsr_refs = ["SR-001"]\ntitle = "t"\ndetail = "d."\n'
        'status = "Accepted"\nphase = 1\nconstrains = ["IF-001"]\n',
    )
    _write(
        root,
        "docs/test/test-cases.toml",
        '[test.TC-001]\nverifies = ["SR-001", "LLR-001"]\nlevel = "Unit"\n'
        'method = "m"\ntier = "Smoke"\nexpected = "e"\nautomated = "Yes"\n'
        'status = "Accepted"\nevidence = "tests/test_a.py"\nphase = 1\n',
    )
    trace.bump_watermark(root)


def _trace(monkeypatch, capsys, root):
    """`trace.py --strict` over `root`: (exit, the FINDING lines, the
    advisory lines)."""
    monkeypatch.setattr(sys, "argv", ["trace.py", "--root", str(root), "--strict"])
    try:
        trace.main()
        code = 0
    except SystemExit as exc:
        code = exc.code
    out = capsys.readouterr().out.splitlines()
    return (
        code,
        [ln for ln in out if ln.startswith("FINDING")],
        [ln for ln in out if ln.startswith("WARNING (advisory): IF ")],
    )


def _trajectory(monkeypatch, capsys, root, *extra):
    """`check_trajectory.py` over `root`: (exit, its stderr lines)."""
    argv = ["check_trajectory.py", "--root", str(root), *extra]
    monkeypatch.setattr(sys, "argv", argv)
    code = check_trajectory.main()
    return code, capsys.readouterr().err.splitlines()


def test_a_role_tag_fault_fails_both_strict_checks_and_warns_a_plain_run(
    tmp_path, monkeypatch, capsys
):
    """Implements: TC-696"""
    _strict_project(tmp_path, "Requests: IF-001")
    assert _trace(monkeypatch, capsys, tmp_path) == (0, [], [])
    for extra in ([], ["--strict"]):
        code, err = _trajectory(monkeypatch, capsys, tmp_path, *extra)
        assert code == 0 and not [ln for ln in err if "role tag" in ln], err
    _strict_project(tmp_path, "Requests: IF-001", "Requests: IF-099")
    line = (
        "scripts/a.py Requests (CMP-001): IF-099 names no live row of "
        "docs/requirements/interfaces.toml"
    )
    code, found, _advisories = _trace(monkeypatch, capsys, tmp_path)
    assert (code, found) == (1, ["FINDING (interface): " + line]), found
    code, err = _trajectory(monkeypatch, capsys, tmp_path)
    assert code == 0 and "check_trajectory: WARN - " + line in err, err
    code, err = _trajectory(monkeypatch, capsys, tmp_path, "--strict")
    assert code == 1 and "check_trajectory: ERROR - " + line in err, err


def test_the_findings_stand_down_on_the_opt_out_no_surface_and_no_registry(tmp_path):
    """Implements: TC-696"""
    _faulty(tmp_path)
    assert len(role_home.role_findings(tmp_path)[0]) == 8
    for rel, text in (
        ("docs/process.toml", OPTED_OUT),
        ("docs/interfaces-check", "off\n"),
    ):
        _write(tmp_path, rel, text)
        assert role_home.role_findings(tmp_path) == ([], []), rel
        (tmp_path / rel).unlink()
    # Files mode, an absent source root, and no interface registry.
    _faulty(tmp_path, stack="[paths]\nsrc = scripts\n[arch-map]\nmode = files\n")
    assert role_home.role_findings(tmp_path) == ([], [])
    _faulty(tmp_path, stack="[paths]\nsrc = lib\n")
    assert role_home.role_findings(tmp_path) == ([], [])
    _faulty(tmp_path)
    (tmp_path / "docs/requirements/interfaces.toml").unlink()
    assert role_home.role_findings(tmp_path) == ([], [])


# --- the hand-over over two trees (LLR-587) --------------------------------------


def _ifrow(iid, owner, requestors=(), consumers=()):
    row = {"IF-ID": iid, "Owner": owner}
    if requestors:
        row["Requestors"] = "; ".join(requestors)
    if consumers:
        row["Consumers"] = "; ".join(consumers)
    return row


MIXED = _ifrow("IF-001", "CMP-002", ["CMP-001", "CMP-003", "external:git", "CMP-002"])


def _tree(rows, texts):
    """A `RoleTree` over `rows` and `texts` ({path: text}), three components."""
    return role_home.role_tree({r["IF-ID"]: r for r in rows}, set(CMPS), texts)


def _states(base, head):
    return [
        (iid, cid, state)
        for iid, _r, cid, state, _f in role_home.judge_roles(base, head)
    ]


A_TAGGED = {"s/a.py": _mod("CMP-001", "Requests: IF-001")}


def test_a_mixed_side_hands_over_each_local_endpoint_on_its_own():
    """Implements: TC-697"""
    base = _tree([MIXED], A_TAGGED)
    sides = role_home.effective_sides(MIXED, base.cited)
    assert sides["requestors"] == [
        role_home.Endpoint("CMP-001", ("s/a.py",), True),
        role_home.Endpoint("CMP-003", (), True),
        role_home.Endpoint("external:git", (), True),
        role_home.Endpoint("CMP-002", (), True),
    ]
    assert sides["consumers"] == []
    # The untaken local endpoint leaves the row freely; the generated one not.
    untaken_gone = _ifrow("IF-001", "CMP-002", ["CMP-001", "external:git", "CMP-002"])
    assert _states(base, _tree([untaken_gone], A_TAGGED)) == []
    taken_gone = _ifrow("IF-001", "CMP-002", ["CMP-003", "external:git", "CMP-002"])
    assert _states(base, _tree([taken_gone], A_TAGGED)) == [
        ("IF-001", "CMP-001", "role-stale")
    ]


def test_each_role_transition_is_judged_over_two_trees():
    """Implements: TC-697"""
    base = _tree([MIXED], A_TAGGED)
    lost = [("IF-001", "CMP-001", "role-lost-citation")]
    untagged = {"s/a.py": _mod("CMP-001")}
    moved = {"s/a.py": _mod("CMP-003")}
    # The last citation lost three ways, each while the row still names CMP-001.
    for texts, why in (
        (untagged, "tag deleted"),
        ({}, "file removed"),
        (moved, "component changed"),
    ):
        found = role_home.judge_roles(base, _tree([MIXED], texts))
        assert [(i, c, s) for i, _r, c, s, _f in found] == lost, why
        assert found[0][4] == ("s/a.py ({})".format(why),), found
    # Each passing twin: the tag given to another file of CMP-001; the endpoint
    # removed with its last citation; the row retired with it; one of two
    # citations dropped.
    given = {"s/a.py": _mod("CMP-001"), "s/a2.py": _mod("CMP-001", "Requests: IF-001")}
    assert _states(base, _tree([MIXED], given)) == []
    dropped = _ifrow("IF-001", "CMP-002", ["CMP-003", "external:git", "CMP-002"])
    assert _states(base, _tree([dropped], untagged)) == []
    assert _states(base, _tree([], untagged)) == []
    two = _tree([MIXED], {**A_TAGGED, "s/a2.py": _mod("CMP-001", "Requests: IF-001")})
    assert _states(two, _tree([MIXED], A_TAGGED)) == []
    # A file moved to a component the row also names hands that endpoint over
    # and still loses CMP-001's last citation.
    moved_tagged = {"s/a.py": _mod("CMP-003", "Requests: IF-001")}
    assert _states(base, _tree([MIXED], moved_tagged)) == lost
    # The row retired while the tag stays drops a generated endpoint.
    assert _states(base, _tree([], A_TAGGED)) == [("IF-001", "CMP-001", "role-stale")]
    # A tag the commit's row does not name, on its own or on the other side.
    consumes = {"s/a.py": _mod("CMP-001", "Requests: IF-001", "Consumes: IF-001")}
    assert _states(base, _tree([MIXED], consumes)) == [
        ("IF-001", "CMP-001", "role-unnamed")
    ]
    other = _ifrow("IF-002", "CMP-002", ["CMP-003"])
    tagged = {"s/a.py": _mod("CMP-001", "Requests: IF-002")}
    assert _states(_tree([other], {}), _tree([other], tagged)) == [
        ("IF-002", "CMP-001", "role-unnamed")
    ]
    # A design adding the endpoint and a file taking it in one commit, and the
    # first file of a named component taking its tag, both pass.
    named = _ifrow("IF-002", "CMP-002", ["CMP-003", "CMP-001"])
    assert _states(_tree([other], {}), _tree([named], tagged)) == []
    assert _states(_tree([named], {}), _tree([named], tagged)) == []


def test_an_unchanged_interface_is_not_judged():
    """Implements: TC-697"""
    # The parent already cites an endpoint its row does not name: the strict
    # check's finding, and not the hand-over's while the commit changes
    # neither the row nor its citations.
    other = _ifrow("IF-002", "CMP-002", ["CMP-003"])
    tagged = {"s/a.py": _mod("CMP-001", "Requests: IF-002")}
    assert _states(_tree([other], tagged), _tree([other], dict(tagged))) == []


def test_each_role_line_names_its_tree_interface_side_component_state_and_remedy():
    """Implements: TC-697"""
    for state, files, remedy in (
        ("role-lost-citation", ("s/a.py (tag deleted)",), "give the tag to another"),
        ("role-stale", ("s/a.py",), "remove the tag in this commit"),
        ("role-unnamed", ("s/a.py",), "add CMP-001 to them"),
    ):
        line = role_home.role_line(
            "the index", "IF-9", "requestors", "CMP-001", state, files
        )
        assert line.startswith(
            "the index: IF-9 (requestors CMP-001, {}): ".format(state)
        ), line
        assert files[0] in line and remedy in line, line


# --- the untaken endpoint (LLR-588) ----------------------------------------------


def _endpoints(root):
    """IF-001's requestors: CMP-001 taken by `scripts/a.py`, CMP-003 untaken,
    an external party, and CMP-002, the owner's own; IF-002's consumers name
    CMP-003 untaken."""
    rows = _row(
        "IF-001", "CMP-002", ["CMP-001", "CMP-003", "external:git", "CMP-002"]
    ) + _row("IF-002", "CMP-001", ["CMP-003"], "consumers", "file")
    _repo(root, {"scripts/a.py": _mod("CMP-001", "Requests: IF-001")}, rows)


UNTAKEN = [
    "IF IF-001 requestors names CMP-003, which no file of CMP-003 has taken with "
    "a `Requests` tag yet; it stays authored on the row until one does",
    "IF IF-002 consumers names CMP-003, which no file of CMP-003 has taken with "
    "a `Consumes` tag yet; it stays authored on the row until one does",
]


def test_only_an_untaken_local_endpoint_warns(tmp_path):
    """Implements: TC-698"""
    _endpoints(tmp_path)
    assert role_home.role_findings(tmp_path) == ([], UNTAKEN)


def test_an_untaken_endpoint_warns_both_checks_and_fails_neither(
    tmp_path, monkeypatch, capsys
):
    """Implements: TC-698"""
    # The strict project's one row names CMP-001 a requestor, and no file of
    # CMP-001 has taken it.
    _strict_project(tmp_path)
    line = (
        "IF IF-001 requestors names CMP-001, which no file of CMP-001 has taken "
        "with a `Requests` tag yet; it stays authored on the row until one does"
    )
    assert _trace(monkeypatch, capsys, tmp_path) == (
        0,
        [],
        ["WARNING (advisory): " + line],
    )
    for extra in ([], ["--strict"]):
        code, err = _trajectory(monkeypatch, capsys, tmp_path, *extra)
        assert code == 0 and "check_trajectory: WARN - " + line in err, (extra, err)


def test_the_untaken_warnings_stand_down_on_the_opt_out_no_surface_and_no_registry(
    tmp_path,
):
    """Implements: TC-698"""
    _endpoints(tmp_path)
    assert role_home.role_findings(tmp_path)[1] == UNTAKEN
    for rel, text in (
        ("docs/process.toml", OPTED_OUT),
        ("docs/interfaces-check", "off\n"),
    ):
        _write(tmp_path, rel, text)
        assert role_home.role_findings(tmp_path) == ([], []), rel
        (tmp_path / rel).unlink()
    for stack in (
        "[paths]\nsrc = scripts\n[arch-map]\nmode = files\n",
        "[paths]\nsrc = lib\n",
    ):
        _write(tmp_path, "docs/stack.ini", stack)
        assert role_home.role_findings(tmp_path) == ([], []), stack
    _endpoints(tmp_path)
    (tmp_path / "docs/requirements/interfaces.toml").unlink()
    assert role_home.role_findings(tmp_path) == ([], [])


def test_a_byte_order_mark_opening_a_text_is_not_part_of_its_carrier():
    """Implements: TC-695"""
    # The text a git blob gives keeps a module's byte-order mark; the reader
    # drops it, as the disk read does.
    text = "\ufeff" + _mod("CMP-002", "Consumes: IF-001")
    want = {"consumers": frozenset({"IF-001"}), "requestors": frozenset()}
    assert gen_arch_map.text_role_tags(text, ".py") == (want, [])
    assert gen_arch_map.text_component(text, ".py") == ("CMP-002", None)
