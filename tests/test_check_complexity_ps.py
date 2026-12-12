"""Verifies WI-1157 — the complexity census measures PowerShell.

`check_complexity.py` reads `.ps1` and `.psm1` files through the duplicate
finder's `pwsh` reader (`duplicates/ps_reader.py`), whose helper,
`ps_helper.ps1`, scores each function by SonarSource's cognitive-complexity
rules in the pass that parses it. Three groups:

- THE SCORING, through real `pwsh`: these cases skip with "pwsh not
  installed" where it is absent, since the rules live in the helper and only
  PowerShell's own parser runs it.
- THE CENSUS AND ITS MODES, parametrized over `fake_pwsh.py` (a TEST-ONLY
  STUB, not a parser: it takes a function's score from a `# cognitive: N`
  comment, so each source below carries the score real `pwsh` gives it) and
  real `pwsh`.
- POWERSHELL NOT READ (`pwsh` absent or failing, a file failing to parse),
  by the operator's ruling of 2026-12-12: a notice in every mode; gating
  compares only what it measured and does not fail on what it could not
  read; a re-stamp carries the unread files' stamped rows over unchanged.

Implements: TC-768, TC-769, TC-770
"""

import shutil
import sys
import tempfile
from pathlib import Path

import pytest
from duplicates import ps_reader

# skip_without_env_gates is imported, not called: `pwsh` is not a declared
# environment gate, so the real-pwsh cases probe and skip locally, the shape
# test_env_gates.py exempts for an ungated tool once a module imports a
# declared-gate helper.
from conftest import load_script, skip_without_env_gates  # noqa: F401

pytestmark = pytest.mark.smoke

cc = load_script("check_complexity")

STUB = [sys.executable, str(Path(__file__).with_name("fake_pwsh.py"))]
MOD = "project-trajectory/scripts/mod.ps1"
NOTICE = (
    "check_complexity: NOTICE - {}: PowerShell not read ({}); its rows are not measured"
)


def _use(monkeypatch, tmp_path, command):
    monkeypatch.setattr(ps_reader, "find_pwsh", lambda: command and list(command))
    monkeypatch.setattr(tempfile, "tempdir", str(tmp_path / "temp"))
    (tmp_path / "temp").mkdir(exist_ok=True)


@pytest.fixture
def real(monkeypatch, tmp_path):
    found = shutil.which("pwsh")
    if found is None:
        pytest.skip("pwsh not installed")
    _use(monkeypatch, tmp_path, [found])


@pytest.fixture(params=["stub", "real"])
def pwsh(request, monkeypatch, tmp_path):
    """The command `ps_reader` runs as `pwsh`, its cache under `tmp_path`."""
    command = STUB
    if request.param == "real":
        found = shutil.which("pwsh")
        if found is None:
            pytest.skip("pwsh not installed")
        command = [found]
    _use(monkeypatch, tmp_path, command)


@pytest.fixture
def stub(monkeypatch, tmp_path):
    _use(monkeypatch, tmp_path, STUB)


def write(root, rel, text):
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def measure(tmp_path, text):
    """`({name: cognitive}, {name: sloc})` of the file's census rows."""
    root = tmp_path / "repo"
    write(root, MOD, text)
    unread = []
    rows, _ = cc.census(root, cc.POWERSHELL_INCLUDE, unread)
    assert unread == []
    return {r[1]: r[2] for r in rows}, {r[1]: r[3] for r in rows}


def score(tmp_path, body):
    scores, _ = measure(tmp_path, "function F {\n" + body + "\n}\n")
    return scores["F"]


# --- the scoring (real pwsh) --------------------------------------------------

SWITCH = """function F {
    param($v)
    switch ($v) {
        1 { 'one' }
        2 { 'two' }
        3 { 'three' }
        4 { 'four' }
        5 { 'five' }
        6 { 'six' }
        7 { 'seven' }
        8 { 'eight' }
        9 { 'nine' }
        10 { 'ten' }
        default { 'other' }
    }
}
"""


def test_a_switch_of_ten_cases_scores_one(real, tmp_path):
    """A whole `switch` is one increment, never one per case, so a table of
    cases stays cheap.

    Implements: TC-768
    """
    scores, _ = measure(tmp_path, SWITCH)
    assert scores == {"F": 1}


@pytest.mark.parametrize(
    "construct",
    [
        "if ($b) { 1 }",
        "foreach ($i in $l) { 1 }",
        "for ($i = 0; $i -lt 3; $i++) { 1 }",
        "while ($b) { 1 }",
        "do { 1 } while ($b)",
        "do { 1 } until ($b)",
        "try { 1 } catch { 2 }",
        "trap { continue }\n        1",
        "$x = $b ? 1 : 2",
        "switch ($b) { 1 { 'a' } }",
    ],
    ids=[
        "if",
        "foreach",
        "for",
        "while",
        "do-while",
        "do-until",
        "catch",
        "trap",
        "ternary",
        "switch",
    ],
)
def test_each_branching_construct_scores_one_plus_its_nesting(
    real, tmp_path, construct
):
    """Inside an `if` (1), the construct stands at nesting 1 and scores 1 + 1.

    Implements: TC-768
    """
    assert score(tmp_path, "    if ($a) {\n        " + construct + "\n    }") == 3


def test_nesting_deepens_with_each_level(real, tmp_path):
    """Implements: TC-768"""
    body = (
        "    if ($a) {\n"
        "        foreach ($i in $l) {\n"
        "            if ($i) { 1 }\n"
        "        }\n"
        "    }"
    )
    assert score(tmp_path, body) == 1 + 2 + 3


def test_a_condition_is_not_nested(real, tmp_path):
    """A ternary in an `if`'s condition stands at the `if`'s own level.

    Implements: TC-768
    """
    assert score(tmp_path, "    if ($a ? $b : $c) { 1 }") == 2


@pytest.mark.parametrize(
    "body, expected",
    [
        ("if ($a) { 1 } elseif ($b) { 2 } elseif ($c) { 3 } else { 4 }", 4),
        ("if ($a) { 1 } else { if ($b) { 2 } }", 4),
        ("if ($a) { 1 } elseif ($b) { if ($c) { 2 } }", 4),
    ],
    ids=["ladder", "else-holding-an-if", "elseif-body-nests"],
)
def test_elseif_and_else_are_flat_and_their_bodies_nest(real, tmp_path, body, expected):
    """Implements: TC-768"""
    assert score(tmp_path, "    " + body) == expected


@pytest.mark.parametrize(
    "condition, expected",
    [
        ("$a -and $b -and $c", 2),
        ("$a -and $b -or $c", 3),
        ("$a -or $b -or $c -or $d", 2),
        ("($a -and $b) -and $c", 3),
        ("$a -and $b -or $c -and $d", 4),
        ("$a -xor $b", 2),
        ("-not $a", 1),
        ("$a -eq $b", 1),
    ],
)
def test_logical_operators_score_once_per_run(real, tmp_path, condition, expected):
    """The `if` is 1; each run of one logical operator adds 1.

    Implements: TC-768
    """
    assert score(tmp_path, "    if (" + condition + ") { 1 }") == expected


NESTS = """function F {
    param($l)
    $l | ForEach-Object { if ($_) { 1 } }
    function G {
        if ($b) { 2 }
    }
    $s = { 'no branch' }
}
"""


def test_script_blocks_and_nested_functions_nest_into_their_function(real, tmp_path):
    """Each `if` stands at nesting 1 (2 apiece); the nested function has no
    row of its own.

    Implements: TC-768
    """
    scores, _ = measure(tmp_path, NESTS)
    assert scores == {"F": 4}


def test_try_and_finally_are_free_and_each_catch_is_one(real, tmp_path):
    """Implements: TC-768"""
    body = "    try { 1 } catch [System.IO.IOException] { 2 } catch { 3 } finally { 4 }"
    assert score(tmp_path, body) == 2


SLOC = """function F {
    <#
    .SYNOPSIS
        Help, which is comment.
    #>
    param($a)

    # a comment line
    $b = 1   # a trailing comment
    return $b
}
"""


def test_sloc_counts_the_code_lines_alone(real, tmp_path):
    """The `function` line, `param`, two statements and the closing brace.

    Implements: TC-768
    """
    _, sloc = measure(tmp_path, SLOC)
    assert sloc == {"F": 5}


HERE = """function F {
    $s = @"
line one

    line two
"@
    return $s
}
"""


def test_sloc_counts_every_line_a_string_spans_save_its_blank_ones(real, tmp_path):
    """A here-string's lines are code, its blank lines are not, as the
    Python census counts a multi-line string: seven of the eight lines.

    Implements: TC-768
    """
    _, sloc = measure(tmp_path, HERE)
    assert sloc == {"F": 7}


@pytest.mark.parametrize(
    "body",
    [
        "switch ($v) { 1 { if ($b) { 1 } } }",
        "switch ($v) { default { if ($b) { 1 } } }",
        "try { 1 } catch { if ($b) { 1 } }",
        "trap { if ($b) { continue } }\n    1",
        "$x = $a ? ($b ? 1 : 2) : 3",
        "$x = $a ? 1 : ($b ? 1 : 2)",
    ],
    ids=[
        "switch-clause",
        "switch-default",
        "catch",
        "trap",
        "ternary-true",
        "ternary-false",
    ],
)
def test_each_structure_nests_what_its_body_holds(real, tmp_path, body):
    """The structure scores 1 at the top; the inner one stands at nesting 1
    and scores 2.

    Implements: TC-768
    """
    assert score(tmp_path, "    " + body) == 3


CLASS = """class K {
    [int] M([int] $b) {
        if ($b) { return 1 }
        return 2
    }
}

function F { 1 }
"""


def test_a_class_method_has_no_row(real, tmp_path):
    """Implements: TC-768"""
    scores, _ = measure(tmp_path, CLASS)
    assert scores == {"F": 0}


@pytest.mark.parametrize(
    "name, call, expected",
    [
        ("Rec", "Rec ($n - 1)", 2),
        ("Rec", "rec ($n - 1)", 2),
        ("Rec", "Get-Rec ($n - 1)", 1),
        ("Rec", "$n.Rec()", 1),
    ],
    ids=["recursion", "recursion-any-case", "another-command", "a-method"],
)
def test_a_direct_recursive_call_scores_one(real, tmp_path, name, call, expected):
    """The `if` is 1; a call of the function by its own name adds 1 flat, as
    the Python census's recursion does; any other call adds nothing.

    Implements: TC-768
    """
    text = "function {} {{\n    param($n)\n    if ($n) {{ {} }}\n}}\n".format(
        name, call
    )
    scores, _ = measure(tmp_path, text)
    assert scores == {name: expected}


@pytest.mark.parametrize(
    "jump, expected",
    [("break outer", 7), ("continue outer", 7), ("break", 6), ("continue", 6)],
)
def test_a_labelled_jump_scores_one_flat(real, tmp_path, jump, expected):
    """Two loops and an `if` score 1 + 2 + 3; a jump to a label adds 1 with
    no nesting, as Sonar's rules charge it; a jump with no label adds
    nothing.

    Implements: TC-768
    """
    body = (
        "    :outer foreach ($a in $l) {\n"
        "        foreach ($b in $a) {\n"
        "            if ($b) { " + jump + " }\n"
        "        }\n"
        "    }"
    )
    assert score(tmp_path, body) == expected


ENCODED = "function Get-A {\r\n    if ($x) { 'café' }\r\n}\r\n"


@pytest.mark.parametrize(
    "data",
    [b"\xff\xfe" + ENCODED.encode("utf-16-le"), ENCODED.encode("cp1252")],
    ids=["utf-16-le-bom", "cp1252"],
)
def test_a_file_in_another_encoding_is_measured_from_pwsh_alone(
    real, tmp_path, capsys, data
):
    """A file Windows PowerShell wrote (UTF-16 with a byte-order mark) or an
    ANSI file is read by `pwsh`, and its line count comes from the helper,
    so the census never decodes PowerShell itself.

    Implements: TC-769
    """
    root = tmp_path / "repo"
    (root / MOD).parent.mkdir(parents=True)
    (root / MOD).write_bytes(data)
    unread = []
    rows, modules = cc.census(root, cc.POWERSHELL_INCLUDE, unread)
    assert unread == []
    assert rows == [(MOD, "Get-A", 1, 3)]
    assert modules == [(MOD, 1, 3)]
    for args in (["--report"], ["--mode", "enforce"]):
        assert cc.main(["--root", str(root)] + args) == 0
    assert MOD + "\tGet-A\t1\t3" in capsys.readouterr().out


# --- the census and its modes (stub and real pwsh) ----------------------------

TANGLED = """function Get-Tangled {
    # cognitive: 21
    param($a, $b, $c, $d)
    foreach ($x in $a) {
        if ($b) {
            while ($c) {
                if ($d) {
                    foreach ($y in $d) {
                        if ($y) {
                            'deep'
                        }
                    }
                }
            }
        }
    }
    return $a
}

function Get-Simple {
    # cognitive: 0
    param($a)
    function Inner { 'x' }
    return $a
}
"""
GROWN = TANGLED.replace("# cognitive: 21", "# cognitive: 22").replace(
    "    return $a\n}\n\nfunction Get-Simple",
    "    if ($b) { return $a }\n}\n\nfunction Get-Simple",
)
PYTHON = "def simple(a):\n    return a\n"
PY = "project-trajectory/scripts/mod.py"


def repo(tmp_path, ps=TANGLED, py=PYTHON):
    root = tmp_path / "repo"
    write(root, MOD, ps)
    write(root, PY, py)
    return root


def test_powershell_rows_join_the_census_with_sloc_and_public_symbols(pwsh, tmp_path):
    """Top-level functions are rows keyed by path and name, with SLOC; a
    nested function is none; the file's top-level functions are its public
    symbols.

    Implements: TC-769
    """
    root = repo(tmp_path)
    unread = []
    rows, modules = cc.census(root, cc.POWERSHELL_INCLUDE, unread)
    assert unread == []
    assert rows == [(MOD, "Get-Simple", 0, 5), (MOD, "Get-Tangled", 21, 17)]
    assert modules == [(MOD, 2, len(TANGLED.splitlines()))]


def test_the_command_reads_powershell_by_default(pwsh, tmp_path, capsys):
    """Implements: TC-769"""
    root = repo(tmp_path)
    assert cc.main(["--root", str(root), "--report"]) == 0
    out = capsys.readouterr().out
    assert MOD + "\tGet-Tangled\t21\t17" in out
    assert PY + "\tsimple\t0\t" in out
    assert "# module\t" + MOD + "\t2\t" in out


def test_a_restamp_then_enforce_passes_and_a_growth_fails(pwsh, tmp_path, capsys):
    """Implements: TC-769"""
    root = repo(tmp_path)
    assert cc.main(["--root", str(root), "--restamp"]) == 0
    stamped = cc.read_baseline(root / cc.BASELINE)
    assert stamped == {(MOD, "Get-Tangled"): (21, 17, "")}
    assert cc.main(["--root", str(root), "--mode", "enforce"]) == 0
    write(root, MOD, GROWN)
    assert cc.main(["--root", str(root), "--mode", "enforce"]) == 1
    err = capsys.readouterr().err
    assert "check_complexity: FAIL - " + MOD + "::Get-Tangled cognitive 21 -> 22" in err


# --- PowerShell not read ------------------------------------------------------


def _stamp_with_reason(root):
    """A stamped baseline whose PowerShell row carries a reason."""
    assert cc.main(["--root", str(root), "--threshold", "0", "--restamp"]) == 0
    path = root / cc.BASELINE
    text = path.read_text(encoding="utf-8").replace(
        MOD + "\tGet-Tangled\t21\t17", MOD + "\tGet-Tangled\t21\t17\tcarried debt"
    )
    path.write_text(text, encoding="utf-8", newline="\n")
    return cc.read_baseline(path)


def _absent(monkeypatch, root):
    monkeypatch.setattr(ps_reader, "find_pwsh", lambda: None)
    return "pwsh not found"


def _failing(monkeypatch, root):
    monkeypatch.setenv("FAKE_PWSH_MODE", "fail")
    return "pwsh exited 3"


def _unparsed(monkeypatch, root):
    write(root, MOD, TANGLED + "function Broken {\n")
    return "parse error: "


CAUSES = pytest.mark.parametrize(
    "cause", [_absent, _failing, _unparsed], ids=["absent", "failing", "unparsed"]
)


def _unread(stub_root, monkeypatch, cause):
    """Make the PowerShell file unreadable: a fresh cache would read it
    without `pwsh`, so the cache goes first."""
    ps_reader.cache_path(stub_root).unlink(missing_ok=True)
    return cause(monkeypatch, stub_root)


@CAUSES
def test_report_mode_notes_powershell_not_read(
    stub, monkeypatch, tmp_path, capsys, cause
):
    """Implements: TC-770"""
    root = repo(tmp_path)
    why = _unread(root, monkeypatch, cause)
    assert cc.main(["--root", str(root), "--report"]) == 0
    out = capsys.readouterr()
    assert (
        "check_complexity: NOTICE - {}: PowerShell not read ({}".format(MOD, why)
        in out.err
    )
    assert "Get-Tangled" not in out.out
    assert PY + "\tsimple\t0\t" in out.out
    # The report's stdout stays rows and `#` lines: the notice is not one.
    assert all(
        line.startswith("#") or line.count("\t") == 3 for line in out.out.splitlines()
    )


@CAUSES
@pytest.mark.parametrize("mode", ["warn", "enforce"])
def test_gating_leaves_the_unread_files_out_and_does_not_fail(
    stub, monkeypatch, tmp_path, capsys, cause, mode
):
    """The stamped rows of a file not read are not compared, and the run
    passes; the notice names the file.

    Implements: TC-770
    """
    root = repo(tmp_path)
    _stamp_with_reason(root)
    why = _unread(root, monkeypatch, cause)
    capsys.readouterr()
    assert cc.main(["--root", str(root), "--threshold", "0", "--mode", mode]) == 0
    out = capsys.readouterr()
    assert (
        "check_complexity: NOTICE - {}: PowerShell not read ({}".format(MOD, why)
        in out.err
    )
    assert "unchanged from baseline" in out.out
    assert "FAIL" not in out.out + out.err and "WARN" not in out.err


def test_gating_still_compares_every_row_it_measured(
    stub, monkeypatch, tmp_path, capsys
):
    """Implements: TC-770"""
    root = repo(tmp_path, py="def simple(a):\n    if a:\n        return a\n")
    _stamp_with_reason(root)
    _unread(root, monkeypatch, _absent)
    write(root, PY, "def simple(a):\n    if a:\n        if a:\n            return a\n")
    assert cc.main(["--root", str(root), "--threshold", "0", "--mode", "enforce"]) == 1
    err = capsys.readouterr().err
    assert "FAIL - " + PY + "::simple cognitive 1 -> 3" in err
    assert "FAIL - " + MOD not in err


@CAUSES
def test_a_restamp_carries_the_stamped_rows_of_unread_files(
    stub, monkeypatch, tmp_path, capsys, cause
):
    """Implements: TC-770"""
    root = repo(tmp_path)
    before = _stamp_with_reason(root)
    _unread(root, monkeypatch, cause)
    write(root, PY, "def simple(a):\n    if a:\n        return a\n")
    assert cc.main(["--root", str(root), "--threshold", "0", "--restamp"]) == 0
    after = cc.read_baseline(root / cc.BASELINE)
    assert after[(MOD, "Get-Tangled")] == before[(MOD, "Get-Tangled")]
    assert after[(MOD, "Get-Tangled")] == (21, 17, "carried debt")
    assert after[(PY, "simple")][0] == 1
    assert "1 row(s) of PowerShell not read carried over" in capsys.readouterr().out


READ = "project-trajectory/scripts/a.ps1"
UNREAD = "project-trajectory/scripts/b.ps1"
FUNCTION_A = "function A {\n    # cognitive: 3\n    'a'\n}\n"
FUNCTION_B = "function B {\n    # cognitive: 4\n    'b'\n}\n"


def two_files(tmp_path):
    """A tree of two PowerShell files, both stamped; then `a.ps1` grows and
    `b.ps1` stops parsing, so one file is read and the other is not."""
    root = tmp_path / "repo"
    write(root, READ, FUNCTION_A)
    write(root, UNREAD, FUNCTION_B)
    assert cc.main(["--root", str(root), "--threshold", "0", "--restamp"]) == 0
    write(root, READ, FUNCTION_A.replace("cognitive: 3", "cognitive: 6"))
    write(root, UNREAD, FUNCTION_B + "function Broken {\n")
    return root


def test_gating_judges_the_read_file_beside_an_unread_one(stub, tmp_path, capsys):
    """The unread file is noted and left out; the read file's growth fails.

    Implements: TC-770
    """
    root = two_files(tmp_path)
    capsys.readouterr()
    assert cc.main(["--root", str(root), "--threshold", "0", "--mode", "enforce"]) == 1
    err = capsys.readouterr().err
    notice = "check_complexity: NOTICE - {}: PowerShell not read (parse error: "
    assert notice.format(UNREAD) in err
    assert READ + ": PowerShell not read" not in err
    assert "FAIL - " + READ + "::A cognitive 3 -> 6" in err
    assert "::B" not in err


def test_a_restamp_writes_the_read_file_and_carries_the_unread_one(
    stub, tmp_path, capsys
):
    """Implements: TC-770"""
    root = two_files(tmp_path)
    before = cc.read_baseline(root / cc.BASELINE)
    capsys.readouterr()
    assert cc.main(["--root", str(root), "--threshold", "0", "--restamp"]) == 0
    after = cc.read_baseline(root / cc.BASELINE)
    assert after[(READ, "A")][0] == 6
    assert after[(UNREAD, "B")] == before[(UNREAD, "B")]
    assert set(after) == {(READ, "A"), (UNREAD, "B")}
    out = capsys.readouterr().out
    assert "re-stamped 1 row(s)" in out
    assert "1 row(s) of PowerShell not read carried over" in out


def test_an_unstamped_repo_notes_and_reports_bare(stub, monkeypatch, tmp_path, capsys):
    """Implements: TC-770"""
    root = repo(tmp_path)
    _unread(root, monkeypatch, _absent)
    assert cc.main(["--root", str(root), "--mode", "enforce"]) == 0
    out = capsys.readouterr()
    assert NOTICE.format(MOD, "pwsh not found") in out.err
    assert "no baseline at docs/complexity-baseline" in out.out


@pytest.mark.parametrize("args", [["--report"], ["--mode", "enforce"], ["--restamp"]])
def test_a_tree_without_powershell_sees_no_notice(monkeypatch, tmp_path, capsys, args):
    """Implements: TC-770"""
    monkeypatch.setattr(ps_reader, "find_pwsh", lambda: None)
    root = tmp_path / "repo"
    write(root, PY, PYTHON)
    assert cc.main(["--root", str(root)] + args) == 0
    out = capsys.readouterr()
    assert "PowerShell" not in out.out + out.err
