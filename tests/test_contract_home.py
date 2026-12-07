"""An interface's contract has one home at a time (WI-1025, variant F's fifth
row): the row's `Data` cell until exactly one file states its `Contract
IF-###:` body, then the body (`contract_home.effective_contracts`, LLR-581).
The cell is generated from the body (`trace.py --regen-forms`) and a stale one
is reported (LLR-582); a commit hands the contract between the two homes only
as the transition states allow (`contract_home.judge_handover`, LLR-583); a
crossing `call` row's form reads `request: ...; answer: ...` and names no name
the declared source defines written as code (LLR-584). Under the checkout's
interfaces-check opt-out none of them reports. The real-repository cases of
the hand-over live in
`test_contract_handover_git.py` (slow tier); this module is their in-process
pin.
"""

import argparse
import importlib
import sys
import types

import pytest
from conftest import KIT, load_script

pytestmark = pytest.mark.smoke

contract_home = load_script("contract_home")
gen_arch_map = load_script("gen_arch_map")
spine_carrier = load_script("spine_carrier")
amendment_brief = load_script("amendment_brief")
check = load_script("check")
text_then_act = load_script("text_then_act")
trace = load_script("trace")
spine = contract_home._kitspine
Contract = spine.Contract

PARTIES = "# External party: git\n"
# The process settings turning interface checks off.
OPTED_OUT = "[checks]\ninterfaces_check = false\n"


def _write(root, rel, text):
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(text.encode("utf-8"))
    return path


def _repo(root, files, ifs, mode=None):
    """A repository whose source root is `scripts`, with two components, the
    interface rows `ifs` (TOML text) and `files` ({path: text})."""
    stack = "[paths]\nsrc = scripts\n"
    if mode:
        stack += "[arch-map]\nmode = {}\n".format(mode)
    _write(root, "docs/stack.ini", stack)
    _write(
        root,
        "docs/requirements/components.toml",
        "".join(
            '[component.{0}]\nname = "{0}"\ncategory = "software"\n'
            'status = "Accepted"\n\n'.format(cid)
            for cid in ("CMP-001", "CMP-002")
        ),
    )
    _write(root, "docs/requirements/interfaces.toml", PARTIES + "\n" + ifs)
    for rel, text in files.items():
        _write(root, rel, text)


def _mod(component, contracts, body="X = 1\n"):
    return '"""A module.\n\nComponent: {}\n\n{}"""\n{}'.format(
        component, contracts, body
    )


def _row(iid, owner, far, data=None, channel="call", key="requestors"):
    text = '[interface.{}]\nowner = "{}"\n{} = [{}]\nchannel = "{}"\n'.format(
        iid, owner, key, ", ".join('"{}"'.format(e) for e in far), channel
    )
    if data is not None:
        text += "data = {}\n".format(spine.toml_text(data))
    return text + "\n"


A_PY = _mod(
    "CMP-001",
    "Contracts: IF-003, IF-005 — seams.\n\n"
    "Contract IF-003: request: a path;\n    answer: its rows,\n    or a refusal.\n\n"
    "Contract IF-005: one copy.\n",
)
B_PY = _mod(
    "CMP-002",
    "Contracts: IF-004, IF-005 — seams.\n\n"
    "Contract IF-004: our reading of git's staged diff.\n\n"
    "Contract IF-005: another copy.\n",
)
ROWS = (
    _row("IF-001", "CMP-001", ["CMP-002"], "the cell form")
    + _row("IF-002", "CMP-001", ["CMP-002"])
    + _row("IF-003", "CMP-001", ["CMP-002"], "old")
    + _row("IF-004", "external:git", ["CMP-002"], channel="git", key="consumers")
    + _row("IF-005", "CMP-001", ["CMP-002"], "five")
)
IF_003_FORM = "request: a path;\nanswer: its rows,\nor a refusal."


# --- the reader (LLR-581) -------------------------------------------------------


def test_the_reader_takes_the_row_until_one_file_states_the_body(tmp_path):
    """Implements: TC-691"""
    _repo(tmp_path, {"scripts/a.py": A_PY, "scripts/b.py": B_PY}, ROWS)
    found = contract_home.effective_contracts(tmp_path)
    assert found["IF-001"] == Contract("the cell form", None)
    assert found["IF-002"] == Contract(None, None)
    assert found["IF-003"] == Contract(IF_003_FORM, "scripts/a.py")
    assert found["IF-004"] == Contract(
        "our reading of git's staged diff.", "scripts/b.py"
    )
    assert found["IF-005"] == Contract(None, None)
    # A body runs to the next opener with no blank line between, or to the
    # end of its header, and holds its own lines alone.
    _repo(
        tmp_path / "extent",
        {
            "scripts/d.py": _mod(
                "CMP-001",
                "Contracts: IF-008, IF-009 — seams.\n\n"
                "Contract IF-008: one\n  two\nContract IF-009: three\n",
            )
        },
        _row("IF-008", "CMP-001", ["CMP-002"], "x")
        + _row("IF-009", "CMP-001", ["CMP-002"], "y"),
    )
    found = contract_home.effective_contracts(tmp_path / "extent")
    assert found["IF-008"] == Contract("one\ntwo", "scripts/d.py")
    assert found["IF-009"] == Contract("three", "scripts/d.py")
    # With no scan surface every interface's home is its row.
    _repo(tmp_path, {}, ROWS, mode="files")
    found = contract_home.effective_contracts(tmp_path)
    assert found["IF-003"] == Contract("old", None)
    assert found["IF-004"] == Contract(None, None)


def test_two_texts_are_one_form_when_only_their_layout_differs():
    """Implements: TC-691"""
    assert spine.same_form("a b\r\nc", "  a\n\n   b c  \n")
    assert spine.same_form("request: x;\n  answer: y", "request: x; answer: y")
    assert not spine.same_form("request: x; answer: y", "request: x; answer: z")
    assert spine.normal_form(" a \r\n\r\n b ") == "a b"


def test_the_reference_lists_each_body_and_each_cell_homed_interface(tmp_path):
    """Implements: TC-691"""
    _repo(tmp_path, {"scripts/a.py": A_PY, "scripts/b.py": B_PY}, ROWS)
    rows = spine_carrier.load(tmp_path / "docs/requirements/interfaces.toml", "IF-ID")
    block = gen_arch_map.build_contract_reference([str(tmp_path / "scripts")], (), rows)
    assert "**IF-003** — request: a path; answer: its rows, or a refusal." in block
    section = block.split("## Forms on the row", 1)[1]
    assert "- **IF-001** — the cell form" in section
    assert "IF-002" not in section and "IF-003" not in section
    # No row whose home is the row: no section.
    block = gen_arch_map.build_contract_reference([str(tmp_path / "scripts")])
    assert "Forms on the row" not in block


def test_the_brief_shows_a_linked_interface_form_as_read(tmp_path):
    """Implements: TC-691"""
    _repo(tmp_path, {"scripts/a.py": A_PY, "scripts/b.py": B_PY}, ROWS)
    shown = amendment_brief._stated_contracts(tmp_path, {"IF-001", "IF-003", "IF-005"})
    # The body's form where one file states it; the row's cell stands in for
    # the others at the caller, as before.
    assert shown == {"IF-003": IF_003_FORM}


# --- the generated cell and the stale report (LLR-582) --------------------------

STALE_ROWS = (
    "# a comment the regeneration keeps\n"
    + _row("IF-001", "CMP-001", ["CMP-002"], "no body here")
    + _row("IF-003", "CMP-001", ["CMP-002"], "old")
    + _row("IF-006", "CMP-001", ["CMP-002"], "already the form")
)
C_PY = _mod(
    "CMP-001", "Contracts: IF-006 — a seam.\n\nContract IF-006: already the form\n"
)


def test_the_regeneration_writes_only_the_stale_cells_with_their_line_breaks(tmp_path):
    """Implements: TC-692"""
    _repo(
        tmp_path,
        {"scripts/a.py": A_PY.replace("IF-005", "IF-007"), "scripts/c.py": C_PY},
        "",
    )
    reg = tmp_path / "docs/requirements/interfaces.toml"
    reg.write_bytes(("﻿" + PARTIES + "\n" + STALE_ROWS).encode("utf-8"))
    before = reg.read_bytes()
    assert contract_home.forms_regen(tmp_path) == {"IF-003": ("old", IF_003_FORM)}
    assert contract_home.forms_regen_report(tmp_path) == "forms regenerated for IF-003"
    after = reg.read_bytes()
    assert after.startswith("﻿".encode("utf-8"))
    assert b"# a comment the regeneration keeps" in after
    rows = {r["IF-ID"]: r for r in spine_carrier.load(reg, "IF-ID")}
    assert rows["IF-003"]["Data"] == IF_003_FORM
    assert rows["IF-001"]["Data"] == "no body here"
    assert rows["IF-006"]["Data"] == "already the form"
    # Only the stale cell's lines moved.
    assert before.replace(b'data = "old"', b"") == after.replace(
        b'data = """\nrequest: a path;\nanswer: its rows,\nor a refusal."""', b""
    )
    assert contract_home.forms_regen_report(tmp_path) == "every form cell is current"


def test_the_regeneration_refuses_the_legacy_carrier_and_a_rewrite_that_will_not_read_back(
    tmp_path, monkeypatch
):
    """Implements: TC-692"""
    _repo(tmp_path, {"scripts/a.py": A_PY.replace("IF-005", "IF-007")}, STALE_ROWS)
    reg = tmp_path / "docs/requirements/interfaces.toml"
    before = reg.read_bytes()
    # The one cell writer quotes through the kernel; a quoting that does not
    # read back as the form is refused before a byte is written.
    monkeypatch.setattr(spine, "toml_text", lambda v: '"tampered"')
    with pytest.raises(SystemExit, match="REFUSED"):
        contract_home.write_forms(tmp_path)
    assert reg.read_bytes() == before
    monkeypatch.undo()
    reg.unlink()
    _write(
        tmp_path,
        "docs/requirements/interfaces.csv",
        "IF-ID,Owner,Requestors,Channel,Data\nIF-003,CMP-001,CMP-002,call,old\n",
    )
    csv_before = (tmp_path / "docs/requirements/interfaces.csv").read_bytes()
    with pytest.raises(SystemExit, match="TOML carrier only"):
        contract_home.write_forms(tmp_path)
    assert (tmp_path / "docs/requirements/interfaces.csv").read_bytes() == csv_before


def test_a_stale_cell_is_reported_naming_the_interface_and_its_file(tmp_path):
    """Implements: TC-692"""
    _repo(
        tmp_path,
        {"scripts/a.py": A_PY.replace("IF-005", "IF-007"), "scripts/c.py": C_PY},
        STALE_ROWS,
    )
    lines = contract_home.stale_contract_rows(tmp_path)
    assert len(lines) == 1, lines
    assert "IF-003" in lines[0] and "scripts/a.py" in lines[0]
    assert "regen-forms" in lines[0]
    contract_home.write_forms(tmp_path)
    assert contract_home.stale_contract_rows(tmp_path) == []
    # A cell laid out differently from its body is the same form, not stale.
    reg = tmp_path / "docs/requirements/interfaces.toml"
    text = reg.read_text(encoding="utf-8").replace(
        'data = "already the form"', 'data = """\n  already the\n\n form"""'
    )
    reg.write_bytes(text.encode("utf-8"))
    assert contract_home.stale_contract_rows(tmp_path) == []
    # The interfaces-check opt-out silences the report.
    _write(tmp_path, "scripts/c.py", C_PY.replace("already the form", "a new form"))
    assert len(contract_home.stale_contract_rows(tmp_path)) == 1
    _write(tmp_path, "docs/process.toml", "[checks]\ninterfaces_check = false\n")
    assert contract_home.stale_contract_rows(tmp_path) == []


def test_the_trajectory_check_counts_the_stale_cells_and_names_the_report(tmp_path):
    """Implements: TC-692"""
    _repo(
        tmp_path,
        {"scripts/a.py": A_PY.replace("IF-005", "IF-007"), "scripts/c.py": C_PY},
        STALE_ROWS,
    )
    (line,) = contract_home.stale_summary(tmp_path)
    assert line.startswith("1 interface data cell(s) are not the form")
    assert "docs/test/report.md" in line and "regen-forms" in line
    # Under the process settings' interfaces-check opt-out the same stale
    # project gives the trajectory check no line.
    _write(tmp_path, "docs/process.toml", OPTED_OUT)
    assert contract_home.stale_summary(tmp_path) == []
    (tmp_path / "docs" / "process.toml").unlink()
    assert contract_home.stale_summary(tmp_path) == [line]
    contract_home.write_forms(tmp_path)
    assert contract_home.stale_summary(tmp_path) == []


def test_the_traceability_check_lists_each_stale_cell_and_call_form(tmp_path):
    """Implements: TC-692, TC-694"""
    _repo(
        tmp_path,
        {"scripts/a.py": A_PY.replace("IF-005", "IF-007"), "scripts/c.py": C_PY},
        STALE_ROWS,
    )
    rows = spine_carrier.load(tmp_path / "docs/requirements/interfaces.toml", "IF-ID")
    found = contract_home.interface_form_findings(rows, tmp_path)
    stale = [ln for ln in found if "data cell is not the form" in ln]
    calls = [ln for ln in found if " call form " in ln]
    assert len(stale) == 1 and "IF-003" in stale[0]
    # IF-001 and IF-006 are crossing call rows whose forms break the grammar;
    # IF-003's body is a typed request and answer.
    assert sorted(ln.split()[1] for ln in calls) == ["IF-001", "IF-006"]
    # They join the interface tier's failure set, not its advisories.
    findings, advisories = trace.interface_findings(
        rows, {"CMP-001", "CMP-002"}, {"git"}, tmp_path
    )
    assert set(found) <= set(findings)
    assert not [a for a in advisories if " call form " in a or "data cell is" in a]
    # Under the interfaces-check opt-out neither the stale cell nor either call
    # form is reported.
    _write(tmp_path, "docs/process.toml", "[checks]\ninterfaces_check = false\n")
    found = contract_home.interface_form_findings(rows, tmp_path)
    assert found == [], found


# --- the strict check over a project (slice 5) ----------------------------------

NAMES_MOD = (
    "LIMIT_MAX = 3\n\n\n"
    "def run_scan():\n    return 1\n\n\n"
    "class RowLoader:\n    def fetch(self):\n        return 2\n"
)
TYPED = "request: a path;\nanswer: its rows"


def _strict_project(root, form, cell=None):
    """A project whose strict check fails only on the rule under test: one
    requirement, a design row constraining IF-001 and a case verifying both,
    IF-001 a crossing call row whose body `scripts/a.py` (its owner's file,
    defining a constant, a function and a class with a method) states as
    `form`, its data cell `cell` (default: the form)."""
    for rel in ("docs/test/report.md", "docs/id-watermark"):
        (root / rel).unlink(missing_ok=True)
    body = form.replace("\n", "\n    ")
    _repo(
        root,
        {
            "scripts/a.py": _mod(
                "CMP-001",
                "Contracts: IF-001 — a seam.\n\nContract IF-001: {}\n".format(body),
                NAMES_MOD,
            )
        },
        _row("IF-001", "CMP-001", ["CMP-002"], form if cell is None else cell),
    )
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


def _strict(monkeypatch, capsys, root):
    """`trace.py --strict` over `root`: (exit, the FINDING lines)."""
    monkeypatch.setattr(sys, "argv", ["trace.py", "--root", str(root), "--strict"])
    try:
        trace.main()  # a clean run returns; a failing one exits nonzero
        code = 0
    except SystemExit as exc:
        code = exc.code
    out = capsys.readouterr().out
    return code, [ln for ln in out.splitlines() if ln.startswith("FINDING")]


def test_each_call_form_breach_fails_the_strict_check_and_a_typed_form_passes(
    tmp_path, monkeypatch, capsys
):
    """Implements: TC-694"""
    _strict_project(tmp_path, TYPED)
    assert _strict(monkeypatch, capsys, tmp_path) == (0, [])
    grammar = (
        "answer: its rows; request: a path",
        "request: a path",
        "request: ; answer: its rows",
    )
    for form in grammar:
        _strict_project(tmp_path, form)
        code, found = _strict(monkeypatch, capsys, tmp_path)
        assert code == 1, (form, found)
        assert found == [
            "FINDING (interface): IF IF-001 call form is not a typed request and "
            "answer: a crossing call row's form reads `request: <what is passed>; "
            "answer: <what returns>`, in that order"
        ], (form, found)
    for form, name, shape in (
        ("request: `run_scan`; answer: its rows", "run_scan", "backticked"),
        ("request: LIMIT_MAX paths; answer: rows", "LIMIT_MAX", "containing an"),
        ("request: a RowLoader; answer: its rows", "RowLoader", "with a capital"),
        ("request: a path; answer: what fetch( returns", "fetch", "followed by a"),
    ):
        _strict_project(tmp_path, form)
        code, found = _strict(monkeypatch, capsys, tmp_path)
        assert code == 1, (form, found)
        assert len(found) == 1, found
        assert found[0].startswith(
            "FINDING (interface): IF IF-001 call form names {!r}, a name the "
            "declared source defines, written as code ({}".format(name, shape)
        ), found


def test_the_interfaces_check_opt_out_silences_call_form_findings(
    tmp_path, monkeypatch, capsys
):
    """Implements: TC-694"""
    # A grammar breach, then a defined name written as code: each fails the
    # strict check with interface checks on, and neither is reported under
    # the process settings' opt-out.
    for form in ("request: a path", "request: `run_scan`; answer: its rows"):
        _strict_project(tmp_path, form)
        (tmp_path / "docs" / "process.toml").unlink(missing_ok=True)
        code, found = _strict(monkeypatch, capsys, tmp_path)
        assert code == 1 and len(found) == 1, (form, found)
        assert found[0].startswith("FINDING (interface): IF IF-001 call form "), found
        _write(tmp_path, "docs/process.toml", OPTED_OUT)
        assert _strict(monkeypatch, capsys, tmp_path) == (0, []), form


GRAMMAR_FINDING = (
    "FINDING (interface): IF IF-001 call form is not a typed request and "
    "answer: a crossing call row's form reads `request: <what is passed>; "
    "answer: <what returns>`, in that order"
)


def _formless_project(root, stating, cell):
    """`_strict_project` with IF-001's form taken away: each file of `stating`
    (none, or two of its owner's) states its body, and its row's data cell is
    `cell` (None: no data cell). The case names IF-001 and no design row
    constrains it, so neither the discharge rule nor interface coverage adds
    a finding of its own."""
    _strict_project(root, TYPED)
    contracts = "Contracts: IF-001 — a seam.\n\nContract IF-001: {}\n".format(
        TYPED.replace("\n", "\n    ")
    )
    for rel, body in (("scripts/a.py", NAMES_MOD), ("scripts/b.py", "Y = 2\n")):
        _write(root, rel, _mod("CMP-001", contracts if rel in stating else "", body))
    _write(
        root,
        "docs/requirements/interfaces.toml",
        PARTIES + "\n" + _row("IF-001", "CMP-001", ["CMP-002"], cell),
    )
    for rel, old, new in (
        (
            "docs/requirements/low-level-requirements.toml",
            'constrains = ["IF-001"]\n',
            "",
        ),
        ("docs/test/test-cases.toml", '"LLR-001"]', '"LLR-001", "IF-001"]'),
    ):
        text = (root / rel).read_text(encoding="utf-8")
        assert old in text, (rel, old)
        _write(root, rel, text.replace(old, new))
    trace.bump_watermark(root)


def test_a_form_less_crossing_call_row_is_a_grammar_breach(
    tmp_path, monkeypatch, capsys
):
    """Implements: TC-694"""
    # No data cell and no stated body: no form, so the grammar breaks.
    _formless_project(tmp_path / "none", (), None)
    assert _strict(monkeypatch, capsys, tmp_path / "none") == (1, [GRAMMAR_FINDING])
    # A body two files state beside a grammatical data cell: no form either.
    twice = tmp_path / "twice"
    _formless_project(twice, ("scripts/a.py", "scripts/b.py"), TYPED)
    assert _strict(monkeypatch, capsys, twice) == (1, [GRAMMAR_FINDING])
    # The definition gate's own uniqueness finding stays distinct from it.
    gate = contract_home.arch_interfaces.contract_body_findings(twice)
    assert [ln for ln in gate if ln.startswith("IF IF-001 is stated by 2 files")]
    assert not [ln for ln in gate if " call form " in ln], gate


def test_a_stale_cell_fails_the_strict_check_and_a_current_one_passes(
    tmp_path, monkeypatch, capsys
):
    """Implements: TC-692"""
    _strict_project(tmp_path, TYPED, cell="request: a path; answer: other rows")
    code, found = _strict(monkeypatch, capsys, tmp_path)
    assert code == 1, found
    assert found == [
        "FINDING (interface): IF IF-001's data cell is not the form its body in "
        "'scripts/a.py' states; the cell is generated from the body: run "
        "`trace.py --regen-forms`"
    ], found
    # The same form laid out otherwise is current.
    _strict_project(tmp_path, TYPED, cell="  request: a path;\n\n   answer: its rows ")
    assert _strict(monkeypatch, capsys, tmp_path) == (0, [])


def test_the_commit_step_and_the_lane_rider_refuse_on_each_hand_over_line(
    monkeypatch, capsys
):
    """Implements: TC-693"""
    live = importlib.import_module("contract_home")
    line = "the index: IF-9 (stale): data cell is not the form"
    monkeypatch.setattr(check, "_git_out", lambda *a, **k: "true")
    for lines, code, word in (([line], 1, "FAIL"), ([], 0, "ok")):
        monkeypatch.setattr(live, "staged_handover_lines", lambda root, got=lines: got)
        with pytest.raises(SystemExit) as exc:
            check._contract_handover_mode(argparse.Namespace(contract_handover=True))
        assert exc.value.code == code
        printed = capsys.readouterr().out
        assert "  {:5} contract-handover  ".format(word) in printed, printed
    # On the merge slot's walk the rider returns the lane commit's lines, so
    # the walk refuses the lane; a commit with none passes.
    for lines in (["commit 0123456789: IF-9 (stale): x"], []):
        monkeypatch.setattr(live, "commit_lines", lambda root, rev, got=lines: got)
        assert text_then_act.commit_handover_lines(".", "0123456789") == lines


def test_the_hand_over_stands_down_under_the_interfaces_check_opt_out(
    tmp_path, monkeypatch, capsys
):
    """Implements: TC-693"""
    live = importlib.import_module("contract_home")
    calls = []

    def git_out(_root, args, **_kw):
        # HEAD resolves; a lane commit's parents cannot be read.
        calls.append(args)
        head = args[0] == "rev-parse" and args[-1].startswith("HEAD")
        return "a" * 40 + "\n" if head else None

    def git_paths(_root, args, **_kw):
        # No change list can be produced.
        calls.append(args)
        return None

    monkeypatch.setattr(
        live, "_kitgit", types.SimpleNamespace(git_out=git_out, git_paths=git_paths)
    )
    monkeypatch.setattr(check, "_git_out", lambda *a, **k: "true")
    monkeypatch.chdir(tmp_path)

    def judged():
        """Each hand-over entry, the commit hook's step and the merge slot's
        rider over the checkout: (lines, the step's exit and output, the
        rider's lines)."""
        lines = [
            live.handover_lines(tmp_path, ["b" * 40]),
            live.staged_handover_lines(tmp_path),
            live.commit_lines(tmp_path, "0123456789"),
        ]
        with pytest.raises(SystemExit) as exc:
            check._contract_handover_mode(argparse.Namespace(contract_handover=True))
        step = (exc.value.code, capsys.readouterr().out)
        return lines, step, text_then_act.commit_handover_lines(tmp_path, "0123456789")

    # With interface checks on, each entry refuses: a list git cannot produce,
    # the parents git cannot read.
    lines, (code, out), rider = judged()
    assert all(len(found) == 1 for found in lines), lines
    assert code == 1 and "  FAIL  contract-handover  the index: " in out, out
    assert len(rider) == 1 and "parents cannot be read" in rider[0], rider
    # Under the process settings' opt-out, or the legacy one-word file, the
    # hand-over judges nothing: no line, no git asked, the step passes and
    # the rider admits the lane commit.
    for rel, text in (
        ("docs/process.toml", OPTED_OUT),
        ("docs/interfaces-check", "off\n"),
    ):
        (tmp_path / "docs" / "process.toml").unlink(missing_ok=True)
        _write(tmp_path, rel, text)
        calls.clear()
        lines, (code, out), rider = judged()
        assert lines == [[], [], []] and rider == [], (rel, lines, rider)
        assert code == 0 and "FAIL" not in out, (rel, out)
        assert "  ok    contract-handover  " in out, (rel, out)
        assert calls == [], (rel, calls)


# --- the hand-over over two trees (LLR-583) -------------------------------------


def _tree(cells, bodies):
    """A tree: `cells` {IF id: data cell or None for a row with none};
    `bodies` {IF id: [(path, text)]}."""
    rows = {
        iid: ({"IF-ID": iid} if cell is None else {"IF-ID": iid, "Data": cell})
        for iid, cell in cells.items()
    }
    return contract_home.Tree(rows, bodies)


def _judge(base, head, changed):
    return [
        (iid, state) for iid, state, _rel in contract_home.judge_handover(base, head)
    ]


def test_each_transition_state_is_judged_over_two_trees():
    """Implements: TC-693"""
    reg = "docs/requirements/interfaces.toml"
    # No body in either: the cell is authored and not judged.
    assert _judge(_tree({"IF-1": "a"}, {}), _tree({"IF-1": "b"}, {}), {reg}) == []
    # A body in both: the commit's cell must be its body's form.
    base = _tree({"IF-1": "x y"}, {"IF-1": [("s/a.py", "x y")]})
    stale = _tree({"IF-1": "x y"}, {"IF-1": [("s/a.py", "x z")]})
    assert _judge(base, stale, {"s/a.py"}) == [("IF-1", "stale")]
    fresh = _tree({"IF-1": "x\nz"}, {"IF-1": [("s/a.py", "x z")]})
    assert _judge(base, fresh, {"s/a.py", reg}) == []
    moved = _tree({"IF-1": "x y"}, {"IF-1": [("s/b.py", "x\n  y")]})
    assert _judge(base, moved, {"s/a.py", "s/b.py"}) == []
    # A body introduced: the parent's cell's form, the cell unchanged.
    cell = _tree({"IF-1": "the form"}, {})
    same = _tree({"IF-1": "the form"}, {"IF-1": [("s/a.py", "the\n  form")]})
    assert _judge(cell, same, {"s/a.py"}) == []
    unlike = _tree({"IF-1": "the form"}, {"IF-1": [("s/a.py", "another form")]})
    assert _judge(cell, unlike, {"s/a.py"}) == [("IF-1", "introduced-unlike-cell")]
    both = _tree({"IF-1": "changed"}, {"IF-1": [("s/a.py", "the form")]})
    assert _judge(cell, both, {"s/a.py", reg}) == [
        ("IF-1", "introduced-with-cell-change")
    ]
    # A row the commit adds with its body: the new cell's form.
    added = _tree({"IF-2": "new"}, {"IF-2": [("s/a.py", "new")]})
    assert _judge(_tree({}, {}), added, {"s/a.py", reg}) == []
    added_unlike = _tree({"IF-2": "new"}, {"IF-2": [("s/a.py", "newer")]})
    assert _judge(_tree({}, {}), added_unlike, {"s/a.py", reg}) == [
        ("IF-2", "introduced-unlike-cell")
    ]
    # An added row with no data cell has no form its body could match.
    added_no_cell = _tree({"IF-2": None}, {"IF-2": [("s/a.py", "new")]})
    assert _judge(_tree({}, {}), added_no_cell, {"s/a.py", reg}) == [
        ("IF-2", "introduced-unlike-cell")
    ]
    # A body removed: refused unless the row is retired.
    assert _judge(base, _tree({"IF-1": "x y"}, {}), {"s/a.py"}) == [
        ("IF-1", "removed-unmoved")
    ]
    assert _judge(base, _tree({}, {}), {"s/a.py", reg}) == []


def test_the_hand_over_leaves_an_unchanged_or_twice_stated_interface_alone():
    """Implements: TC-693"""
    stale = _tree({"IF-1": "old"}, {"IF-1": [("s/a.py", "new")]})
    # Nothing the commit changed touches it: the standing report's, not this.
    assert _judge(stale, stale, {"s/other.py"}) == []
    twice = _tree({"IF-1": "old"}, {"IF-1": [("s/a.py", "new"), ("s/b.py", "new")]})
    assert _judge(stale, twice, {"s/b.py"}) == []


def test_a_row_edit_to_a_cell_other_than_data_is_judged():
    """Implements: TC-693"""
    # The row differs between the trees in its requestors alone: the interface
    # is one the commit changes, so its standing stale cell is judged.
    base = _tree({"IF-1": "old"}, {"IF-1": [("s/a.py", "new")]})
    head = _tree({"IF-1": "old"}, {"IF-1": [("s/a.py", "new")]})
    head.rows["IF-1"]["Requestors"] = "CMP-003"
    reg = "docs/requirements/interfaces.toml"
    assert _judge(base, head, {reg}) == [("IF-1", "stale")]
    # The same edit on a fresh interface passes.
    fresh = _tree({"IF-1": "new"}, {"IF-1": [("s/a.py", "new")]})
    edited = _tree({"IF-1": "new"}, {"IF-1": [("s/a.py", "new")]})
    edited.rows["IF-1"]["Requestors"] = "CMP-003"
    assert _judge(fresh, edited, {reg}) == []


def test_each_hand_over_line_names_its_tree_interface_state_and_remedy():
    """Implements: TC-693"""
    for state, remedy in (
        ("stale", "regen-forms"),
        ("introduced-unlike-cell", "earlier commit"),
        ("introduced-with-cell-change", "next"),
        ("removed-unmoved", "retire the row"),
    ):
        line = contract_home.handover_line("the index", "IF-9", state, "s/a.py")
        assert line.startswith("the index: IF-9 ")
        assert "s/a.py" in line and remedy in line, line


def test_the_hand_over_runs_in_the_commit_floor_and_on_the_merge_slots_walk():
    """Implements: TC-693"""
    hook = (KIT / "hooks" / "pre-commit").read_text(encoding="utf-8")
    (batched,) = [
        ln for ln in hook.splitlines() if "--run-steps" in ln and not ln.startswith("#")
    ]
    steps = batched.split("--run-steps", 1)[1].split()[0].split(",")
    assert "contract-handover" in steps, steps
    assert "contract-handover" in check.BUILTIN_STEP_NAMES
    assert "contract-handover" not in check._TRUNK_FRESHNESS_STEPS
    riders = [getattr(r, "__name__", "") for r in text_then_act.LANE_COMMIT_RIDERS]
    assert "commit_handover_lines" in riders, riders


# --- the call form and the name reader (LLR-584) --------------------------------

NAMES_PY = (
    '"""Names.\n\nComponent: CMP-001\n"""\n'
    "LIMIT_MAX = 3\n\n\n"
    "def run_scan():\n    def inner_helper():\n        return 1\n    return inner_helper\n\n\n"
    "class RowLoader:\n    def fetch(self):\n        return 2\n"
)


def test_the_name_reader_takes_module_and_class_definitions_and_bindings(tmp_path):
    """Implements: TC-694"""
    _write(tmp_path, "scripts/names.py", NAMES_PY)
    names = gen_arch_map.defined_names([tmp_path / "scripts"])
    assert {"LIMIT_MAX", "run_scan", "RowLoader", "fetch"} <= names
    assert "inner_helper" not in names


def test_in_files_mode_only_the_call_grammar_is_judged(tmp_path):
    """Implements: TC-694"""
    rows_text = _row(
        "IF-010", "CMP-001", ["CMP-002"], "request: `run_scan`; answer: rows"
    ) + _row("IF-011", "CMP-001", ["CMP-002"], "rows")
    _repo(tmp_path, {"scripts/names.py": NAMES_PY}, rows_text)
    rows = spine_carrier.load(tmp_path / "docs/requirements/interfaces.toml", "IF-ID")
    found = contract_home.interface_form_findings(rows, tmp_path)
    # IF-010 writes a defined name as code, IF-011 leaves the grammar.
    assert [ln.split()[1] for ln in found] == ["IF-010", "IF-011"], found
    _repo(tmp_path, {}, rows_text, mode="files")
    found = contract_home.interface_form_findings(rows, tmp_path)
    assert [ln.split()[1] for ln in found] == ["IF-011"], found


def _crossing(iid, channel="call", far=("CMP-002",)):
    return {
        "IF-ID": iid,
        "Owner": "CMP-001",
        "Requestors": ";".join(far),
        "Channel": channel,
    }


def test_a_crossing_call_form_is_a_typed_request_and_answer_naming_no_code():
    """Implements: TC-694"""
    names = frozenset({"LIMIT_MAX", "run_scan", "RowLoader", "fetch"})
    forms = {
        "IF-1": "request: a path;\nanswer: its rows",
        "IF-2": "answer: rows; request: a path",
        "IF-3": "request: a path",
        "IF-4": "request: ; answer: rows",
        "IF-5": "request: `run_scan`; answer: rows",
        "IF-6": "request: a path and LIMIT_MAX; answer: rows",
        "IF-7": "request: a RowLoader; answer: rows",
        "IF-8": "request: a path; answer: what fetch( returns",
        "IF-9": "request: inner_helper or Some_word; answer: rows",
    }
    rows = [_crossing(iid) for iid in forms]
    rows.append(_crossing("IF-10", far=("CMP-001",)))  # internal: not judged
    rows.append(_crossing("IF-13"))  # no form: no data cell and no body
    contracts = {iid: Contract(form, None) for iid, form in forms.items()}
    contracts["IF-10"] = Contract("`run_scan`", None)
    contracts["IF-13"] = Contract(None, None)
    found = contract_home.call_form_findings(rows, contracts, names)
    by = {iid: [ln for ln in found if "IF {} ".format(iid) in ln] for iid in contracts}
    assert by["IF-1"] == [] and by["IF-9"] == [] and by["IF-10"] == []
    for iid in ("IF-2", "IF-3", "IF-4", "IF-13"):
        assert len(by[iid]) == 1 and "request" in by[iid][0], by[iid]
    for iid, token in (
        ("IF-5", "run_scan"),
        ("IF-6", "LIMIT_MAX"),
        ("IF-7", "RowLoader"),
        ("IF-8", "fetch"),
    ):
        assert len(by[iid]) == 1 and repr(token) in by[iid][0], by[iid]
    # With no scan surface only the grammar is judged.
    found = contract_home.call_form_findings(rows, contracts, None)
    assert not any("IF-5 " in ln for ln in found)
    assert any("IF-2 " in ln for ln in found)
    # A crossing to an external party is judged too; another channel is not.
    rows = [
        _crossing("IF-11", far=("external:git",)),
        _crossing("IF-12", channel="file"),
    ]
    contracts = {"IF-11": Contract("rows", None), "IF-12": Contract("rows", None)}
    found = contract_home.call_form_findings(rows, contracts, names)
    assert [ln.split()[1] for ln in found] == ["IF-11"]
