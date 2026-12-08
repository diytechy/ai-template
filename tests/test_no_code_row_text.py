"""The no-code row-text rule, in process (WI-1028): a requirement or
architecture row names no code, and a boundary file only at the design tier.
The pure rule's three token classes, the text it admits, the added-only
judgement and the universe read from the shipped-file inventory's boundary
class; the standing view over a working tree under each opt-out; the wiring
of the commit hook's step, the merge slot's rider and the traceability check's
warn-only advisory. The repository cases are `test_no_code_row_text_git.py`.
"""

import sys

import pytest
from conftest import KIT, load_script

pytestmark = pytest.mark.smoke

trace_text = load_script("trace_text")
row_text_gate = load_script("row_text_gate")
check = load_script("check")
text_then_act = load_script("text_then_act")
trace = load_script("trace")

U = trace_text.NoCodeUniverse(
    sources=frozenset(
        {"src/pkg/engine.py", "src/pkg/kitlib/spine.py", "src/README.md"}
    ),
    boundary=frozenset(
        {
            "docs/stack.ini",
            "docs/requirements/interfaces.toml",
            "run.cmd",
            "docs/stage",
            "docs/id-watermark",
            "README.md",
        }
    ),
    names=frozenset({"run_scan", "RowLoader", "LIMIT_MAX", "fetch", "engine", "Tree"}),
)
CELL = {
    "SN": ("SN-ID", "Need"),
    "SR": ("SR-ID", "Rationale"),
    "LLR": ("LLR-ID", "Detail"),
    "IF": ("IF-ID", "Notes"),
    "CMP": ("CMP-ID", "Notes"),
}
TIERS = tuple(CELL)


def _found(label, text, universe=U, rid=None):
    """`[(kind, token)]` the standing rule reports for one cell of `label`."""
    key, col = CELL[label]
    row = {key: rid or "{}-001".format(label), col: text}
    return [
        (kind, token)
        for _l, _r, _c, kind, token, _d in trace_text.no_code_findings(
            [(label, [row])], universe
        )
    ]


def test_the_rule_judges_the_five_tiers_text_cells():
    """Implements: TC-716, TC-717"""
    assert [t[0] for t in trace_text.NO_CODE_COLS] == ["SN", "SR", "LLR", "IF", "CMP"]
    cols = {label: cells for label, _key, cells in trace_text.NO_CODE_COLS}
    assert cols["SN"] == ("Need", "Why", "Acceptance")
    assert cols["SR"] == (
        "Title",
        "Requirement",
        "Rationale",
        "AcceptanceCriteria",
        "Coincident",
    )
    assert cols["LLR"] == ("Title", "Detail", "Rationale")
    assert cols["IF"] == ("Data", "Notes", "Rationale", "Coincident")
    assert cols["CMP"] == ("Name", "Notes")


def test_a_source_file_that_is_not_a_boundary_file_is_refused_in_every_tier():
    """Implements: TC-716, TC-717"""
    text = "reads src/pkg/engine.py, pkg/kitlib/spine.py and engine.py."
    for label in TIERS:
        assert sorted(_found(label, text)) == [
            ("source", "engine.py"),
            ("source", "pkg/kitlib/spine.py"),
            ("source", "src/pkg/engine.py"),
        ], label


def test_a_defined_name_written_as_code_is_refused_in_every_tier_by_each_shape():
    """Implements: TC-716, TC-717"""
    cases = {
        "the `fetch` step": ("fetch", "backticked"),
        "the ` fetch ` step": ("fetch", "backticked"),  # its end spaces set aside
        "the `pkg.engine` module": ("engine", "backticked"),
        "calls run_scan on it": ("run_scan", "containing an underscore"),
        "a RowLoader reads it": ("RowLoader", "with an internal capital"),
        "what fetch( returns": ("fetch", "followed by a parenthesis"),
        "the `run_scan --all` call": (
            "run_scan",
            "backticked, containing an underscore",
        ),
    }
    for text, (name, shape) in cases.items():
        for label in TIERS:
            key, col = CELL[label]
            found = trace_text.no_code_findings(
                [(label, [{key: label + "-001", col: text}])], U
            )
            assert [(f[3], f[4], f[5]) for f in found] == [("name", name, shape)], (
                text,
                label,
            )


def test_a_slash_joined_list_of_names_is_code_and_a_glued_name_in_a_phrase_is_not():
    """Outside backticks each name is judged on its own, whatever joins it to
    its neighbours; inside a backticked phrase a name joined to a hyphen, a
    slash or an angle bracket is not code.

    Implements: TC-716, TC-717
    """
    # In prose: a list of names joined by slashes is code wherever one of its
    # names is in a code shape, and a hyphen or an angle bracket changes nothing.
    assert _found("LLR", "reuses run_scan/RowLoader") == [
        ("name", "run_scan"),
        ("name", "RowLoader"),
    ]
    assert _found("LLR", "reuses engine/run_scan") == [("name", "run_scan")]
    assert _found("LLR", "a run_scan-based reader and <RowLoader>") == [
        ("name", "run_scan"),
        ("name", "RowLoader"),
    ]
    # Inside backticks: the same list is a phrase, each name joined to a slash.
    assert _found("LLR", "reuses `run_scan/RowLoader`") == []
    assert _found("LLR", "run `scan --x <run_scan>` or `scan --run_scan`") == []
    # A phrase's name with a space on each side is not joined to anything.
    assert _found("LLR", "reuses `run_scan / RowLoader`") == [
        ("name", "run_scan"),
        ("name", "RowLoader"),
    ]


NAMES_TEXT = (
    "LIMIT = 3\n"
    "A, (B, C) = 1, (2, 3)\n"
    "D: int = 4\n\n\n"
    "def run_scan():\n    def inner():\n        pass\n\n\n"
    "async def fetch():\n    pass\n\n\n"
    "class RowLoader:\n    size = 1\n\n"
    "    def read(self):\n        pass\n\n"
    "    async def poll(self):\n        pass\n"
)


def test_the_name_reader_reads_a_trees_texts_as_it_reads_files(tmp_path):
    """Implements: TC-716"""
    # Module- and class-level `def`, `async def` and `class`, and module-level
    # bindings (unpacked and annotated); not a nested function, not a
    # class-level assignment; a text that does not parse defines nothing.
    gen_arch_map = load_script("gen_arch_map")
    names = gen_arch_map.defined_names_from_texts([NAMES_TEXT, "def broken(:\n"])
    assert names == frozenset(
        {"LIMIT", "A", "B", "C", "D", "run_scan", "fetch", "RowLoader", "read", "poll"}
    )
    (tmp_path / "m.py").write_text(NAMES_TEXT, encoding="utf-8")
    assert gen_arch_map.defined_names([tmp_path]) == names


def test_text_outside_the_three_classes_is_admitted():
    """Implements: TC-716, TC-717"""
    admitted = (
        "the engine scans the tree",  # a defined name, bare and lowercase
        "DERIVED and LIMIT rows",  # all capitals, no internal capital
        "a Tree of rows",  # a defined name with one leading capital
        "Some_word and OtherWord",  # code-shaped, but defined nowhere
        "run `trace.py --regen-forms` with `<run_scan>`",  # a flag, a placeholder
        "the stage moves",  # a boundary file's bare basename with no dot or hyphen
        "see docs/plans/x/README.md",  # a path that is no inventory destination
        "SR-157 and IF-022 and CMP-006",  # registry ids
    )
    for text in admitted:
        for label in TIERS:
            assert _found(label, text) == [], (text, label)


def test_a_boundary_file_is_refused_except_in_a_design_row():
    """Implements: TC-716, TC-717"""
    text = (
        "set in docs/stack.ini, stack.ini, interfaces.toml, run.cmd, id-watermark, "
        "docs/stage and README.md"
    )
    refused = [
        ("boundary", "README.md"),
        ("boundary", "docs/stack.ini"),
        ("boundary", "docs/stage"),
        ("boundary", "id-watermark"),
        ("boundary", "interfaces.toml"),
        ("boundary", "run.cmd"),
        ("boundary", "stack.ini"),
    ]
    for label in ("SN", "SR", "IF", "CMP"):
        assert sorted(_found(label, text)) == refused, label
    # A design row may name a boundary file; `README.md` is a boundary file's
    # basename before it is the source root's own README's.
    assert _found("LLR", text) == []
    assert _found("LLR", "see src/README.md") == [("source", "src/README.md")]


def test_pointer_cells_and_example_rows_are_not_judged():
    """Implements: TC-716, TC-717"""
    found = trace_text.no_code_findings(
        [
            ("SN", [{"SN-ID": "SN-001", "Source": "src/pkg/engine.py"}]),
            ("CMP", [{"CMP-ID": "CMP-001", "Ruling": "run_scan"}]),
            ("SR", [{"SR-ID": "SR-000", "Rationale": "run_scan"}]),
            ("LLR", {"LLR-000": {"LLR-ID": "LLR-000", "Detail": "run_scan"}}),
        ],
        U,
    )
    assert found == []


def test_no_names_and_no_sources_judge_only_the_boundary_class():
    """Implements: TC-716, TC-717"""
    # Files mode reads no defined names; an absent source root no source file.
    files_mode = U._replace(names=None)
    assert _found("SR", "run_scan and engine.py", files_mode) == [
        ("source", "engine.py")
    ]
    no_root = U._replace(sources=frozenset(), names=None)
    assert _found("SR", "run_scan, engine.py, docs/stack.ini", no_root) == [
        ("boundary", "docs/stack.ini")
    ]


def _llr(detail, rationale=""):
    row = {"LLR-ID": "LLR-001", "Detail": detail}
    if rationale:
        row["Rationale"] = rationale
    return [("LLR", [row])]


def _added(bases, head):
    return [
        (f[2], f[4])
        for f in trace_text.added_no_code_findings(
            [_llr(*b) for b in bases], _llr(*head), U
        )
    ]


def test_only_a_token_the_commit_adds_is_refused():
    """Implements: TC-716"""
    # An inherited token is never judged; a second occurrence is an addition.
    assert _added([("uses run_scan",)], ("uses run_scan, rewritten",)) == []
    assert _added([("uses run_scan",)], ("uses run_scan and run_scan",)) == [
        ("Detail", "run_scan")
    ]
    # A removal is no addition; a token moved into another cell is one.
    assert _added([("uses run_scan",)], ("uses the scan",)) == []
    assert _added([("uses run_scan",)], ("uses the scan", "see run_scan")) == [
        ("Rationale", "run_scan")
    ]
    # A merge inherits from either parent.
    assert (
        _added([("uses run_scan",), ("reads engine.py",)], ("engine.py, run_scan",))
        == []
    )
    # A row the commit adds is judged whole.
    found = trace_text.added_no_code_findings([[("LLR", [])]], _llr("uses run_scan"), U)
    assert [(f[1], f[4]) for f in found] == [("LLR-001", "run_scan")]


def test_the_standing_view_reports_each_distinct_token_once():
    """Implements: TC-717"""
    text = "run_scan reads engine.py; engine.py feeds run_scan( again"
    assert sorted(_found("SR", text)) == [("name", "run_scan"), ("source", "engine.py")]


def test_each_line_names_the_row_cell_token_and_what_it_is():
    """Each advisory and each refusal names the tier, the row, the cell and
    the token with what it is: a code file and a boundary file each with the
    path it resolves to where that differs from the token as written, a
    defined name with how it is written as code.

    Implements: TC-716, TC-717
    """
    cases = (
        (
            (
                "SR",
                "SR-001",
                "Rationale",
                "boundary",
                "docs/stack.ini",
                "docs/stack.ini",
            ),
            "the boundary file 'docs/stack.ini', which only a design row may name",
        ),
        (
            ("IF", "IF-001", "Notes", "boundary", "stack.ini", "docs/stack.ini"),
            "the boundary file 'stack.ini' (docs/stack.ini), which only a design row",
        ),
        (
            ("SN", "SN-001", "Need", "source", "engine.py", "src/pkg/engine.py"),
            "the code file 'engine.py' (src/pkg/engine.py), which is not a boundary file",
        ),
        (
            (
                "CMP",
                "CMP-001",
                "Notes",
                "source",
                "src/pkg/engine.py",
                "src/pkg/engine.py",
            ),
            "the code file 'src/pkg/engine.py', which is not a boundary file",
        ),
        (
            (
                "LLR",
                "LLR-001",
                "Detail",
                "name",
                "run_scan",
                "containing an underscore",
            ),
            "'run_scan', a name the scanned code defines, written as code (containing "
            "an underscore)",
        ),
    )
    for finding, what in cases:
        advisory = trace_text.no_code_advisory(finding)
        refusal = trace_text.no_code_refusal(finding)
        where = " ".join(finding[:3]) + " "
        assert advisory.startswith(where + "names " + what), advisory
        assert refusal.startswith(where + "adds " + what), refusal
        assert "warn-only" in advisory and "warn-only" not in refusal


# --- the universe: the inventory's boundary class and the Trust ruling ----------

ROWS = [
    ("scripts/run.template.cmd", "run.cmd", None, "boundary"),
    ("stack.ini.template", "docs/stack.ini", None, "boundary"),
    ("scripts/engine.py", "scripts/engine.py"),
]
FILES = ["kit/scripts/engine.py", "kit/scripts/run.template.cmd"]


def test_the_universe_takes_the_boundary_class_from_the_inventory():
    """Implements: TC-716"""
    universe = row_text_gate.universe(FILES, ROWS, frozenset({"run_scan"}))
    assert universe.sources == frozenset({"kit/scripts/engine.py"})
    assert universe.boundary == frozenset({"run.cmd", "docs/stack.ini"})
    assert _found("LLR", "launched by run.template.cmd", universe) == []


def test_an_entry_with_no_class_or_an_invalid_one_is_not_a_boundary_file():
    """The Trust ruling, shared by every consumer of the inventory's reader.

    Implements: TC-716
    """
    for cls in (None, "Boundary", "code"):
        rows = [(ROWS[0][0], ROWS[0][1], None, cls)] + ROWS[1:]
        universe = row_text_gate.universe(FILES, rows, frozenset())
        assert "run.cmd" not in universe.boundary, cls
        assert "kit/scripts/run.template.cmd" in universe.sources, cls
        assert _found("LLR", "launched by run.template.cmd", universe) == [
            ("source", "run.template.cmd")
        ], cls


# --- the standing view over a working tree, under each opt-out ----------------

ENGINE = "LIMIT_MAX = 3\n\n\ndef run_scan():\n    return 1\n"


def _write(root, rel, text):
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(text.encode("utf-8"))


def _tree(root, stack="[paths]\nsrc = scripts\n"):
    """A working tree whose rows each name `run_scan`, `engine.py` and
    `docs/stack.ini`."""
    said = "uses run_scan in engine.py, set in docs/stack.ini"
    _write(root, "docs/stack.ini", stack)
    _write(root, "scripts/engine.py", ENGINE)
    _write(
        root,
        "docs/requirements/stakeholder-needs.toml",
        '[need.SN-001]\nneed = "{}"\nstatus = "Accepted"\n'.format(said),
    )
    _write(
        root,
        "docs/requirements/system-requirements.toml",
        '[requirement.SR-001]\ntitle = "t"\nrationale = "{}"\n'.format(said),
    )
    _write(
        root,
        "docs/requirements/low-level-requirements.toml",
        '[design.LLR-001]\ntitle = "t"\ndetail = "{}"\n'.format(said),
    )
    _write(
        root,
        "docs/requirements/interfaces.toml",
        '[interface.IF-001]\nowner = "CMP-001"\nnotes = "{}"\n'.format(said),
    )
    _write(
        root,
        "docs/requirements/components.toml",
        '[component.CMP-001]\nname = "n"\nnotes = "{}"\n'.format(said),
    )


def _standing(root):
    return sorted((f[0], f[3], f[4]) for f in row_text_gate.standing_findings(root))


def _kinds(found, label):
    return [(k, t) for lab, k, t in found if lab == label]


def test_the_standing_view_reads_the_working_tree(tmp_path):
    """Implements: TC-717"""
    _tree(tmp_path)
    found = _standing(tmp_path)
    for label in ("SN", "SR", "IF", "CMP"):
        assert _kinds(found, label) == [
            ("boundary", "docs/stack.ini"),
            ("name", "run_scan"),
            ("source", "engine.py"),
        ], label
    assert _kinds(found, "LLR") == [("name", "run_scan"), ("source", "engine.py")]


def test_the_declared_source_root_reads_as_a_repository_relative_path(tmp_path):
    """Implements: TC-716, TC-717"""
    for raw, src in (
        ("scripts", "scripts"),
        ("./scripts", "scripts"),
        ("scripts/", "scripts"),
        (".\\scripts\\", "scripts"),
        (".", ""),
        ("./", ""),
    ):
        assert row_text_gate.source_root(raw) == src, raw
    # The repository root holds every file but a hidden or cache one.
    assert row_text_gate._under("engine.py", "")
    assert row_text_gate._under("scripts/engine.py", "")
    assert not row_text_gate._under(".github/check.yml", "")
    assert not row_text_gate._under("scripts/__pycache__/engine.pyc", "scripts")
    # The standing view reads the same tree whichever way the root is spelled.
    for stack in ("[paths]\nsrc = ./scripts\n", "[paths]\nsrc = scripts/\n"):
        _tree(tmp_path, stack)
        assert _kinds(_standing(tmp_path), "SR") == [
            ("boundary", "docs/stack.ini"),
            ("name", "run_scan"),
            ("source", "engine.py"),
        ], stack
    _tree(tmp_path, "[paths]\nsrc = .\n")
    assert ("name", "run_scan") in _kinds(_standing(tmp_path), "SR")
    assert ("source", "engine.py") in _kinds(_standing(tmp_path), "SR")


def test_each_opt_out_stands_down_only_what_it_names(tmp_path):
    """Implements: TC-717"""
    _tree(tmp_path)
    _write(tmp_path, "docs/process.toml", "[checks]\ninterfaces_check = false\n")
    found = _standing(tmp_path)
    assert _kinds(found, "IF") == [] and _kinds(found, "CMP") != []
    _write(tmp_path, "docs/process.toml", "[checks]\ncomponents_check = false\n")
    found = _standing(tmp_path)
    assert _kinds(found, "CMP") == [] and _kinds(found, "IF") != []
    (tmp_path / "docs/process.toml").unlink()
    # Files mode: no defined name is read, the paths still are.
    _tree(tmp_path, "[paths]\nsrc = scripts\n[arch-map]\nmode = files\n")
    assert _kinds(_standing(tmp_path), "SR") == [
        ("boundary", "docs/stack.ini"),
        ("source", "engine.py"),
    ]
    # An absent source root: only the boundary class is judged.
    _tree(tmp_path, "[paths]\nsrc = nowhere\n")
    assert _kinds(_standing(tmp_path), "SR") == [("boundary", "docs/stack.ini")]


# --- the wiring -------------------------------------------------------------------


def test_the_step_rides_the_commit_hooks_floor_and_the_rider_the_merge_slot():
    """Implements: TC-716"""
    hook = (KIT / "hooks" / "pre-commit").read_text(encoding="utf-8")
    floor = next(ln for ln in hook.splitlines() if "--run-steps" in ln and "$PY" in ln)
    assert "row-text-no-code" in floor.split("--run-steps", 1)[1].split()[0].split(",")
    assert "row-text-no-code" in check.BUILTIN_STEP_NAMES
    step = next(
        s for s in check.steps(80, "smoke", "all") if s[0] == "row-text-no-code"
    )
    assert step[2][1:] == [str(check._SCRIPTS / "row_text_gate.py"), "--staged"]
    assert text_then_act.commit_no_code_lines in text_then_act.LANE_COMMIT_RIDERS


def test_the_console_prints_ten_lines_and_counts_the_rest():
    """Implements: TC-717"""
    lines = ["line {}".format(i) for i in range(12)]
    assert row_text_gate.console_lines(lines) == lines[:10] + [
        "... +2 more no-code advisory(ies) in the report (12 in all)"
    ]
    assert row_text_gate.console_lines(lines[:3]) == lines[:3]
    report = row_text_gate.report_lines(lines)
    assert report[1].startswith("## ") and report[3:] == ["- " + ln for ln in lines]
    assert row_text_gate.report_lines([])[3].startswith("None.")


def _trace_strict(monkeypatch, capsys, root):
    """`trace.py --strict` over `root` in process: (exit, stdout)."""
    monkeypatch.setattr(sys, "argv", ["trace.py", "--root", str(root), "--strict"])
    try:
        trace.main()  # a clean run returns; a failing one exits nonzero
        code = 0
    except SystemExit as exc:
        code = exc.code
    return code, capsys.readouterr().out


def test_the_traceability_check_warns_and_never_changes_its_exit(
    tmp_path, monkeypatch, capsys
):
    """Four requirement rows each naming three tokens: twelve advisories, the
    console printing ten and a line counting the rest, the report listing all
    twelve; the strict run's exit is the one the same rows give in contract
    voice.

    Implements: TC-717
    """
    said = "uses run_scan in engine.py, set in docs/stack.ini"
    _write(tmp_path, "docs/stack.ini", "[paths]\nsrc = scripts\n")
    _write(tmp_path, "scripts/engine.py", ENGINE)
    rows = "".join(
        '[requirement.SR-00{}]\ntitle = "t"\nrationale = "{}"\n\n'.format(i, said)
        for i in range(1, 5)
    )
    reg = "docs/requirements/system-requirements.toml"
    _write(tmp_path, reg, rows)
    trace.bump_watermark(tmp_path)
    code, out = _trace_strict(monkeypatch, capsys, tmp_path)
    warned = [ln for ln in out.splitlines() if "warn-only until the row" in ln]
    assert len(warned) == 10, out
    assert all(ln.startswith("WARNING (advisory): SR SR-00") for ln in warned)
    assert (
        "WARNING (advisory): ... +2 more no-code advisory(ies) in the report "
        "(12 in all)" in out
    )
    report = (tmp_path / "docs" / "test" / "report.md").read_text(encoding="utf-8")
    assert report.count("warn-only until the row is rewritten") == 12
    _write(tmp_path, reg, rows.replace(said, "uses the scan"))
    clean_code, clean_out = _trace_strict(monkeypatch, capsys, tmp_path)
    assert "warn-only until the row" not in clean_out
    assert code == clean_code
