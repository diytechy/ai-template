"""An interface's contract has one home at a time (WI-1025, variant F's fifth
row): the row's `Data` cell until exactly one file states its `Contract
IF-###:` body, then the body (`contract_home.effective_contracts`, LLR-581).
The cell is generated from the body (`trace.py --regen-forms`) and a stale one
is reported (LLR-582); a commit hands the contract between the two homes only
as the transition states allow (`contract_home.judge_handover`, LLR-583); a
crossing `call` row's form reads `request: ...; answer: ...` and names no name
the shipped scripts define written as code (LLR-584). All warn-first in slice
1. The real-repository cases of the hand-over live in
`test_contract_handover_git.py` (slow tier); this module is their in-process
pin.
"""

import pytest
from conftest import KIT, load_script

contract_home = load_script("contract_home")
gen_arch_map = load_script("gen_arch_map")
spine_carrier = load_script("spine_carrier")
amendment_brief = load_script("amendment_brief")
check = load_script("check")
text_then_act = load_script("text_then_act")
spine = contract_home._kitspine
Contract = spine.Contract

PARTIES = "# External party: git\n"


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
    found = contract_home.interface_form_advisories(rows, tmp_path)
    stale = [ln for ln in found if "data cell is not the form" in ln]
    calls = [ln for ln in found if " call form " in ln]
    assert len(stale) == 1 and "IF-003" in stale[0]
    # IF-001 and IF-006 are crossing call rows whose forms break the grammar;
    # IF-003's body is a typed request and answer.
    assert sorted(ln.split()[1] for ln in calls) == ["IF-001", "IF-006"]
    _write(tmp_path, "docs/process.toml", "[checks]\ninterfaces_check = false\n")
    found = contract_home.interface_form_advisories(rows, tmp_path)
    assert not [ln for ln in found if "data cell is not the form" in ln]


def test_the_console_prints_ten_of_each_long_class_and_counts_the_rest():
    """Implements: TC-692, TC-694"""
    calls = [
        "IF IF-{} call form is not a typed request and answer".format(i)
        for i in range(12)
    ]
    stale = [
        "IF IF-{}'s data cell is not the form its body states".format(i)
        for i in range(11)
    ]
    other = ["IF IF-900 Data argues ('since')"]
    shown = contract_home.console_lines(other + calls + stale)
    assert shown[0] == other[0]
    assert [ln for ln in shown if " call form " in ln] == calls[:10]
    assert [ln for ln in shown if "data cell is not the form" in ln] == stale[:10]
    assert "... +2 more call-form advisory(ies) in the report (12 in all)" in shown
    assert "... +1 more stale form cell(s) in the report (11 in all)" in shown
    # Ten or fewer of a class print whole, with no count line.
    assert contract_home.console_lines(other + calls[:10]) == other + calls[:10]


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
    contracts = {iid: Contract(form, None) for iid, form in forms.items()}
    contracts["IF-10"] = Contract("`run_scan`", None)
    found = contract_home.call_form_findings(rows, contracts, names)
    by = {iid: [ln for ln in found if "IF {} ".format(iid) in ln] for iid in contracts}
    assert by["IF-1"] == [] and by["IF-9"] == [] and by["IF-10"] == []
    for iid in ("IF-2", "IF-3", "IF-4"):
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
