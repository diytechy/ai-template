"""The duplicate finder's shell and PowerShell readers, the redefinition
report, the rule-scan-only files and the extension table (WI-1153).

PowerShell is read through `pwsh`. The PowerShell cases run twice: once
through `fake_pwsh.py`, a TEST-ONLY STUB that tokenizes these small sources
by regular expressions in the helper's documented output shape (it tests the
Python side, not PowerShell's parser), and once through the real helper and
real `pwsh`, which skips with "pwsh not installed" where it is absent. The
real-`pwsh` cases are owed to a machine with `pwsh`.
"""

import os
import shutil
import sys
import tempfile
from pathlib import Path

import pytest
from duplicates import ps_reader, ps_scan, readers, scan_only, shell_reader
from test_check_duplicates import report, write_tree
from test_check_duplicates_declared import RULES

# skip_without_env_gates is imported, not called: `pwsh` is not a declared
# environment gate, so the real-pwsh cases probe and skip locally, the shape
# test_env_gates.py exempts for an ungated tool once a module imports a
# declared-gate helper.
from conftest import load_script, skip_without_env_gates  # noqa: F401

pytestmark = pytest.mark.smoke

STUB = [sys.executable, str(Path(__file__).with_name("fake_pwsh.py"))]


def fill(template, **values):
    for name, value in values.items():
        template = template.replace("<{}>".format(name), value)
    return template


BASE = {"F": "total", "A": "items", "B": "sum", "C": "item", "OP": "+", "K": "2"}
RENAMED = dict(BASE, F="grand", A="list", B="acc", C="x")


# --- shell --------------------------------------------------------------------

SHELL = """<F>() {
  local <B>=0
  for <C> in "$@"; do
    <B>=$(( <B> <OP> <C> * <K> ))
  done
  echo "total: $<B>"
}
"""


def shell_unit(**values):
    found = shell_reader.READER.read("s.sh", fill(SHELL, **values))
    assert len(found) == 1
    return found[0]


def test_a_renamed_shell_copy_matches_and_a_changed_operator_or_constant_does_not():
    """A renamed shell copy has its key; a changed operator or constant does
    not.

    Implements: TC-793
    """
    base = shell_unit(**BASE)
    assert base.compared
    assert shell_unit(**RENAMED).key == base.key
    assert shell_unit(**dict(BASE, OP="-")).key != base.key
    assert shell_unit(**dict(BASE, K="3")).key != base.key


HEREDOC = """emit() {
  cat <<EOF
function fake() {
}
EOF
  cat <<-'DONE'
	} not a brace $(neither)
	DONE
  echo done
}
after() {
  echo after
}
"""


def test_a_heredoc_body_is_text_and_never_a_unit_or_a_brace():
    """A heredoc body's braces and function keyword are text.

    Implements: TC-793
    """
    found = {u.qualname: u for u in shell_reader.READER.read("h.sh", HEREDOC)}
    assert sorted(found) == ["after", "emit"]
    assert (found["emit"].line, found["emit"].end_line) == (1, 10)
    assert "call:neither" not in found["emit"].features


CASE_AND_DECLARING = """pick() {
  case "$1" in
    a) echo x ;;
    (b|c) echo y ;;
  esac
  local x=$(cat <<EOF
hi
EOF
)
  y=$(cat foo)
}
"""


def test_case_patterns_are_no_calls_and_a_declared_substitution_keeps_its_call():
    """A `case` pattern is no command, and a substitution in a declaring
    builtin's argument reads its own command.

    Implements: TC-793
    """
    (unit,) = shell_reader.READER.read("p.sh", CASE_AND_DECLARING)
    assert not {"call:a", "call:b", "call:c"} & set(unit.features)
    assert unit.features["call:cat"] == 2
    assert unit.features["call:echo"] == 2


REDEFINED_SHELL = """setup() {
  echo one
}
outer_a() {
  inner() { echo a; }
  inner
}
outer_b() {
  inner() { echo b; }
  inner
}
setup() {
  echo two
}
"""


def test_a_shell_function_defined_twice_is_reported_with_both_lines(tmp_path):
    """A shell function defined twice is one finding naming both lines;
    same-named inner functions of two outers are not.

    Implements: TC-797
    """
    write_tree(tmp_path, {"run.sh": REDEFINED_SHELL})
    found = report(tmp_path, "--mode", "redefinition")["findings"]
    assert [f["members"] for f in found] == [["run.sh::setup", "run.sh::setup#2"]]
    assert "defined at lines 1, 12" in found[0]["note"]


ALTERNATIVE_SHELL = """if command -v gdate >/dev/null; then
  now() {
    gdate +%s
  }
else
  now() {
    date +%s
  }
fi
case "$OSTYPE" in
  darwin*) open_url() { open "$1"; } ;;
  *) open_url() { xdg-open "$1"; } ;;
esac
command -v pbcopy >/dev/null || clip() { xclip; }
clip() { cat; }
( sub() { echo a; } )
sub() { echo b; }
if true; then
  dup() { echo 1; }
  dup() { echo 2; }
fi
"""


def test_alternative_shell_definitions_in_other_blocks_are_not_redefinitions(
    tmp_path,
):
    """Definitions in two branches of a conditional, a `case`, an `||` list
    or a subshell are alternatives; two in one branch are a redefinition.

    Implements: TC-797
    """
    write_tree(tmp_path, {"alt.sh": ALTERNATIVE_SHELL})
    found = report(tmp_path, "--mode", "redefinition")["findings"]
    assert [f["members"] for f in found] == [["alt.sh::dup", "alt.sh::dup#2"]]
    assert "defined at lines 19, 20" in found[0]["note"]


def test_a_redefinition_is_never_suppressed_or_emitted(tmp_path):
    """A reviewed entry answers no redefinition, and none is emitted.

    Implements: TC-797
    """
    reviewed = """[[entry]]
id = "DUP-1"
mode = "redefinition"
members = ["run.sh::setup", "run.sh::setup#2"]
reason = "kept"
fork = true
"""
    write_tree(
        tmp_path,
        {"run.sh": REDEFINED_SHELL, "docs/duplicates-reviewed.toml": reviewed},
    )
    data = report(tmp_path, "--mode", "redefinition")
    assert len(data["findings"]) == 1
    assert any("removing the earlier definition" in p for p in data["problems"])
    mod = load_script("check_duplicates")
    run = mod.Run(tmp_path, mod._parser().parse_args(["--mode", "redefinition"]))
    findings, _ = run.findings(False)
    assert len(findings) == 1
    assert "[[entry]]" not in mod.suppress.emit(findings, run.digests, [])


# --- PowerShell ---------------------------------------------------------------


@pytest.fixture(params=["stub", "real"])
def pwsh(request, monkeypatch, tmp_path):
    """The command `ps_reader` runs as `pwsh`, its cache under `tmp_path`."""
    if request.param == "real":
        found = shutil.which("pwsh")
        if found is None:
            pytest.skip("pwsh not installed")
        command = [found]
    else:
        command = STUB
    monkeypatch.setattr(ps_reader, "find_pwsh", lambda: list(command))
    monkeypatch.setattr(tempfile, "tempdir", str(tmp_path / "temp"))
    (tmp_path / "temp").mkdir()
    return command


@pytest.fixture
def stub(monkeypatch, tmp_path):
    monkeypatch.setattr(ps_reader, "find_pwsh", lambda: list(STUB))
    monkeypatch.setattr(tempfile, "tempdir", str(tmp_path / "temp"))
    (tmp_path / "temp").mkdir()
    return STUB


def ps_units(root, files, by="qualname"):
    """`({qualname: unit}, notices)` of the PowerShell files, one prepare;
    a file whose text is unchanged is not rewritten, so its cache entry
    stays fresh."""
    tree = root / "tree"
    write_tree(
        tree,
        {
            rel: text
            for rel, text in files.items()
            if not (tree / rel).is_file()
            or (tree / rel).read_text(encoding="utf-8") != text
        },
    )
    reader = ps_reader.READER
    rels = sorted(files)
    reader.prepare(tree, rels)
    notices, found = [], {}
    for rel in rels:
        text = (tree / rel).read_text(encoding="utf-8")
        try:
            found.update({getattr(u, by): u for u in reader.read(rel, text)})
        except ps_reader.NotRead as exc:
            notices.append("{}: {}".format(rel, exc))
    return found, notices


POWERSHELL = """function <F> {
    param($<A>)
    $<B> = 0
    foreach ($<C> in $<A>) {
        $<B> = $<B> <OP> $<C>.Price * <K>
    }
    return "total $($<B>) of $<A>"
}
"""


def test_a_renamed_powershell_copy_matches_and_a_change_does_not(pwsh, tmp_path):
    """A renamed PowerShell copy has its key; a changed operator or constant
    does not.

    Implements: TC-794
    """
    files = {
        "base.ps1": fill(POWERSHELL, **BASE),
        "renamed.ps1": fill(POWERSHELL, **RENAMED),
        "op.ps1": fill(POWERSHELL, **dict(BASE, OP="-")),
        "const.ps1": fill(POWERSHELL, **dict(BASE, K="3")),
    }
    found, notices = ps_units(tmp_path, files, by="path")
    assert notices == []
    base = found["base.ps1"]
    assert base.compared
    assert found["renamed.ps1"].key == base.key
    assert found["op.ps1"].key != base.key
    assert found["const.ps1"].key != base.key


SUBEXPRESSION = """function First {
    param($Name)
    $label = "item $(Get-Alpha $Name) done"
    Write-Output $label
}
function Second {
    param($Name)
    $label = "item $(Get-Beta $Name) done"
    Write-Output $label
}
"""


def test_a_subexpression_inside_a_string_keeps_its_tokens(pwsh, tmp_path):
    """A `$(...)` inside a string keeps its own tokens.

    Implements: TC-794
    """
    found, notices = ps_units(tmp_path, {"s.ps1": SUBEXPRESSION})
    assert notices == []
    assert found["First"].features["call:get-alpha"] == 1
    assert found["First"].features['const:"item  done"'] == 1
    assert found["First"].key != found["Second"].key
    assert len(found["First"].tokens) == len(found["Second"].tokens)


NESTED = """function Outer {
    function Inner {
        Write-Host 'x'
    }
    Inner
}
"""


def test_a_nested_powershell_function_is_named_by_its_outer(pwsh, tmp_path):
    """A nested function is `Outer.Inner`.

    Implements: TC-794
    """
    found, _ = ps_units(tmp_path, {"n.ps1": NESTED})
    assert sorted(found) == ["Outer", "Outer.Inner"]
    assert ("name", "Inner", "") in found["Outer"].calls


HERE_STRINGS = """function Empty {
    $a = @"
"@
    $b = @'
'@
    return $a + $b
}
function After {
    Write-Output 'after'
}
"""


def test_empty_here_strings_are_read(pwsh, tmp_path):
    """Empty here-strings, both quotes, are read.

    Implements: TC-794
    """
    found, notices = ps_units(tmp_path, {"h.ps1": HERE_STRINGS})
    assert notices == []
    assert sorted(found) == ["After", "Empty"]
    assert (found["Empty"].line, found["Empty"].end_line) == (1, 7)
    assert ps_scan.blank(HERE_STRINGS).count("\n") == HERE_STRINGS.count("\n")


REDEFINED_PS = """function Get-Item2 {
    'one'
}
function Outer-A {
    function Helper { 'a' }
}
function Outer-B {
    function Helper { 'b' }
}
function get-item2 {
    'two'
}
"""


def test_a_powershell_function_defined_twice_is_reported_case_blind(pwsh, tmp_path):
    """A PowerShell function defined twice, in either case, is one finding;
    same-named inner functions of two outers are not.

    Implements: TC-797
    """
    write_tree(tmp_path, {"m.ps1": REDEFINED_PS})
    found = report(tmp_path, "--mode", "redefinition")["findings"]
    assert [f["members"] for f in found] == [["m.ps1::Get-Item2", "m.ps1::get-item2"]]
    assert "defined at lines 1, 10" in found[0]["note"]


ALTERNATIVE_PS = """if ($IsWindows) {
    function Get-Home { $env:USERPROFILE }
} else {
    function Get-Home { $env:HOME }
}
& {
    function Get-Home { 'child' }
}
if ($true) {
    function Pair { 1 }
    function Pair { 2 }
}
"""


def test_alternative_powershell_definitions_in_other_blocks_are_not_redefinitions(
    pwsh, tmp_path
):
    """Definitions in two branches of an `if`, or in a child script block,
    are alternatives; two in one block are a redefinition. Against the stub
    this proves the Python side only; the real-`pwsh` case is owed.

    Implements: TC-797
    """
    write_tree(tmp_path, {"alt.ps1": ALTERNATIVE_PS})
    found = report(tmp_path, "--mode", "redefinition")["findings"]
    assert [f["members"] for f in found] == [["alt.ps1::Pair", "alt.ps1::Pair#2"]]
    assert "defined at lines 10, 11" in found[0]["note"]


# --- PowerShell not read ------------------------------------------------------


def test_pwsh_absent_reports_every_file_not_read(monkeypatch, tmp_path):
    """`pwsh` absent: each PowerShell file is a not-read notice.

    Implements: TC-795
    """
    monkeypatch.setattr(ps_reader, "find_pwsh", lambda: None)
    monkeypatch.setattr(tempfile, "tempdir", str(tmp_path / "temp"))
    (tmp_path / "temp").mkdir()
    write_tree(tmp_path, {"a.ps1": NESTED, "b.psm1": NESTED})
    data = report(tmp_path, "--mode", "identical")
    assert data["notices"] == [
        "a.ps1: PowerShell not read (pwsh not found)",
        "b.psm1: PowerShell not read (pwsh not found)",
    ]


@pytest.mark.parametrize(
    "mode, reason",
    [("fail", "pwsh exited 3"), ("garbage", "pwsh wrote no readable output")],
)
def test_a_failing_pwsh_run_reports_its_files_not_read(
    stub, monkeypatch, tmp_path, mode, reason
):
    """A failing `pwsh` run: each of its files is a not-read notice.

    Implements: TC-795
    """
    monkeypatch.setenv("FAKE_PWSH_MODE", mode)
    _, notices = ps_units(tmp_path, {"a.ps1": NESTED})
    assert notices == ["a.ps1: PowerShell not read ({})".format(reason)]


def test_a_file_with_parse_errors_is_not_read(pwsh, tmp_path):
    """A file whose parse has errors is a not-read notice.

    Implements: TC-795
    """
    _, notices = ps_units(tmp_path, {"bad.ps1": "function Broken {\n  'x'\n"})
    assert len(notices) == 1
    assert notices[0].startswith("bad.ps1: PowerShell not read (parse error: ")


def test_the_rule_scan_blanks_powershell_without_pwsh(monkeypatch, tmp_path):
    """The rule scan blanks a `.ps1` without `pwsh`.

    Implements: TC-795
    """
    monkeypatch.setattr(ps_reader, "find_pwsh", lambda: None)
    mod = load_script("check_duplicates")
    write_tree(tmp_path, {"a.ps1": "# Secret-Call\nSecret-Call\n"})
    notices = []
    units, blanked = mod.read_units(tmp_path, ["a.ps1"], notices, blank=True)
    assert units == []
    assert blanked["a.ps1"] == " " * len("# Secret-Call") + "\nSecret-Call\n"


# --- the cache ----------------------------------------------------------------


def runs(log):
    return len(log.read_text().splitlines()) if log.exists() else 0


def test_one_pwsh_run_per_run_and_a_fresh_cache_needs_none(stub, monkeypatch, tmp_path):
    """One `pwsh` run reads every file; a fresh cache needs no `pwsh`.

    Implements: TC-796
    """
    log = tmp_path / "runs.log"
    monkeypatch.setenv("FAKE_PWSH_LOG", str(log))
    files = {"a.ps1": NESTED, "b.ps1": SUBEXPRESSION}
    found, _ = ps_units(tmp_path, files)
    assert runs(log) == 1
    monkeypatch.setattr(ps_reader, "find_pwsh", lambda: None)
    again, notices = ps_units(tmp_path, files)
    assert runs(log) == 1 and notices == []
    assert sorted(again) == sorted(found)


def test_a_changed_file_is_read_again_and_a_corrupt_cache_ignored(
    stub, monkeypatch, tmp_path
):
    """A changed file is read again; a corrupt cache is ignored.

    Implements: TC-796
    """
    log = tmp_path / "runs.log"
    monkeypatch.setenv("FAKE_PWSH_LOG", str(log))
    ps_units(tmp_path, {"a.ps1": NESTED})
    found, _ = ps_units(tmp_path, {"a.ps1": NESTED.replace("Outer", "Wrapper")})
    assert runs(log) == 2
    assert "Wrapper.Inner" in found
    ps_reader.cache_path(tmp_path / "tree").write_text("{not json", encoding="utf-8")
    ps_units(tmp_path, {"a.ps1": NESTED})
    assert runs(log) == 3


@pytest.mark.skipif(not hasattr(os, "getuid"), reason="no user ids here")
def test_a_cache_file_another_user_owns_is_ignored(stub, monkeypatch, tmp_path):
    """The cache sits in the shared temporary folder, so a file there that
    another user owns could have been planted: it is read as no cache.

    Implements: TC-796
    """
    log = tmp_path / "runs.log"
    monkeypatch.setenv("FAKE_PWSH_LOG", str(log))
    ps_units(tmp_path, {"a.ps1": NESTED})
    assert ps_reader.load_cache(tmp_path / "tree") != {}
    owner = ps_reader.cache_path(tmp_path / "tree").stat().st_uid
    monkeypatch.setattr(os, "getuid", lambda: owner + 1)
    assert ps_reader.load_cache(tmp_path / "tree") == {}
    ps_units(tmp_path, {"a.ps1": NESTED})
    assert runs(log) == 2


def test_a_cache_write_that_fails_leaves_the_previous_cache_whole(
    stub, monkeypatch, tmp_path
):
    """The cache is written to a file beside it and moved into place, so a
    write that fails, or a second run reading meanwhile, never meets half a
    cache; the failed write leaves no file behind.

    Implements: TC-796
    """
    tree = tmp_path / "tree"
    ps_units(tmp_path, {"a.ps1": NESTED})
    path = ps_reader.cache_path(tree)
    before = path.read_bytes()

    def refuse(*args):
        raise OSError("refused")

    monkeypatch.setattr(os, "replace", refuse)
    ps_reader.save_cache(tree, {"other.ps1": {"stamp": [1, 2], "result": {}}})
    assert path.read_bytes() == before
    assert sorted(p.name for p in path.parent.iterdir()) == [path.name]


def test_a_file_changed_during_the_pwsh_run_is_read_again(stub, monkeypatch, tmp_path):
    """The cache keeps the stamp a file had before the `pwsh` run, so a file
    edited during the run is stale on the next.

    Implements: TC-796
    """
    log = tmp_path / "runs.log"
    monkeypatch.setenv("FAKE_PWSH_LOG", str(log))
    tree = tmp_path / "tree"
    write_tree(tree, {"a.ps1": NESTED})
    real = ps_reader.run_helper

    def edited_during(root, rels):
        results = real(root, rels)
        (tree / "a.ps1").write_text(NESTED + "\n", encoding="utf-8")
        return results

    monkeypatch.setattr(ps_reader, "run_helper", edited_during)
    ps_reader.READER.prepare(tree, ["a.ps1"])
    monkeypatch.setattr(ps_reader, "run_helper", real)
    ps_reader.READER.prepare(tree, ["a.ps1"])
    assert runs(log) == 2


# --- the rule-scan-only files and the extension table -------------------------

PSD1 = """@{
    # Secret-Call is only mentioned here
    RootModule = 'Main.psm1' # Secret-Call again
    <# Secret-Call
       in a block #>
    Note = "# not a comment"
}
"""

RULE = """[[rule]]
id = "R-1"
concern = "the secret call"
owner = ["owner.ps1"]
fingerprints = ['Secret-Call']
reason = "one home"
"""


def test_psd1_comments_are_blanked_before_the_rule_scan(monkeypatch, tmp_path):
    """`.psd1` and launcher comments are blanked before the rule scan.

    Implements: TC-798
    """
    monkeypatch.setattr(ps_reader, "find_pwsh", lambda: None)
    write_tree(
        tmp_path,
        {
            "m.psd1": PSD1,
            "go.cmd": "@echo off\nREM Secret-Call\n:: Secret-Call\necho hi\n",
            "use.psd1": "@{ Call = 'Secret-Call' }\n",
            "owner.ps1": "Secret-Call\n",
            RULES: RULE,
        },
    )
    found = report(tmp_path, "--mode", "rule")["findings"]
    assert [(f["members"], f["line"]) for f in found] == [(["use.psd1"], 1)]
    blanked = scan_only.DATA_FILE.blank(PSD1)
    assert blanked.count("\n") == PSD1.count("\n")
    assert '"# not a comment"' in blanked


EXTENSIONS = {
    "python": (".py", ".pyw"),
    "powershell": (".ps1", ".psm1"),
    "js": (".js", ".mjs", ".cjs", ".jsx", ".ts", ".tsx", ".mts", ".cts"),
    "csharp": (".cs",),
    "java": (".java",),
    "kotlin": (".kt", ".kts"),
    "go": (".go",),
    "rust": (".rs",),
    "c": (".c", ".h", ".cc", ".cpp", ".cxx", ".hpp"),
    "shell": (".sh", ".bash"),
}


def test_every_listed_extension_is_read_into_its_family_and_no_other():
    """Every listed extension reads into its family; others are not read.

    Implements: TC-799
    """
    for family, extensions in EXTENSIONS.items():
        for ext in extensions:
            reader = readers.reader_for("dir/file" + ext.upper())
            assert reader is not None and reader.family == family, ext
    for ext in (".psd1", ".cmd", ".bat"):
        reader = readers.reader_for("file" + ext)
        assert reader is not None and reader.read("file" + ext, "x\n") == [], ext
    for ext in (".txt", ".rb", ".php", ".swift", ".ps1xml", ".md"):
        assert readers.reader_for("file" + ext) is None, ext
