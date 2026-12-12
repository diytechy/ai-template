"""The duplicate finder's declared files, its scope and its exit codes
(WI-1152): the reviewed file's digest-pinned suppressions, the rules file's
rule mode and code map, `--changed-since`, and the usage errors that exit 2.

Each test builds its own tree in a temporary directory and runs the command
in process (or, for the exit codes, as a subprocess).

Implements: TC-841, TC-842, TC-843, TC-844
"""

import contextlib
import io
import json
import subprocess

import pytest
from conftest import SCRIPTS, load_script, pin_autocrlf, run_py

pytestmark = pytest.mark.smoke

REVIEWED = "docs/duplicates-reviewed.toml"
RULES = "docs/duplicates-rules.toml"

BODY = """def {name}(a):
    b = a + 1
    b = b * 2
    return b
"""


# `g` with its local renamed: still an identical twin of `f`, another body.
EDITED_G = BODY.format(name="g").replace("b", "c")


def write_tree(root, files):
    for rel, text in files.items():
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    return root


def run_finder(root, *args):
    mod = load_script("check_duplicates")
    out = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
        code = mod.main(["--root", str(root), *args])
    return code, out.getvalue()


def report(root, *args):
    code, out = run_finder(root, "--format", "json", *args)
    assert code == 0, out
    return json.loads(out)


def members(data, mode="identical"):
    return sorted(sorted(f["members"]) for f in data["findings"] if f["mode"] == mode)


def twins(root, names=("f", "g")):
    return write_tree(root, {"{}.py".format(n): BODY.format(name=n) for n in names})


def emitted(root, *args):
    code, out = run_finder(root, "--emit-suppressions", *args)
    assert code == 0
    return out


# --- the reviewed file --------------------------------------------------------


def test_an_emitted_entry_suppresses_and_a_body_edit_reopens_it(tmp_path):
    """`--emit-suppressions` prints a ready entry; filed, it suppresses the
    finding; an edit to a member's body changes its digest and re-opens it,
    naming the entry and the member.

    Implements: TC-841
    """
    twins(tmp_path)
    write_tree(tmp_path, {REVIEWED: emitted(tmp_path)})
    data = report(tmp_path)
    assert data["findings"] == [] and data["problems"] == [], data
    write_tree(tmp_path, {"g.py": EDITED_G})
    data = report(tmp_path)
    assert members(data) == [["f.py::f", "g.py::g"]]
    (finding,) = data["findings"]
    assert "DUP-1" in finding["note"] and "g.py::g" in finding["note"]


FORK = """[[entry]]
id = "DUP-1"
mode = "identical"
members = ["f.py::f", "g.py::g"]
fork = true
reason = "confirmed fork: each copy will diverge"
"""


def test_a_fork_entry_never_reopens(tmp_path):
    """A fork entry carries no digests and holds through an edit.

    Implements: TC-841
    """
    twins(tmp_path)
    write_tree(tmp_path, {REVIEWED: FORK})
    assert report(tmp_path)["findings"] == []
    write_tree(tmp_path, {"g.py": EDITED_G})
    data = report(tmp_path)
    assert data["findings"] == [] and data["problems"] == []


def test_an_entry_with_both_or_neither_mark_is_malformed(tmp_path):
    """Both a fork mark and digests, or neither, is one problem naming the
    entry; the entry suppresses nothing and nothing raises.

    Implements: TC-841
    """
    twins(tmp_path)
    both = FORK + 'digests = { "f.py::f" = "x", "g.py::g" = "y" }\n'
    neither = FORK.replace("fork = true\n", "")
    for text, why in ((both, "both"), (neither, "neither")):
        write_tree(tmp_path, {REVIEWED: text})
        data = report(tmp_path)
        assert members(data) == [["f.py::f", "g.py::g"]]
        (problem,) = data["problems"]
        assert "DUP-1" in problem and why in problem, problem


def test_a_group_that_grows_names_the_entry_it_grew_past(tmp_path):
    """A third copy joins a reviewed pair: the group is reported and names
    the entry.

    Implements: TC-841
    """
    twins(tmp_path)
    write_tree(tmp_path, {REVIEWED: emitted(tmp_path)})
    twins(tmp_path, names=("h",))
    data = report(tmp_path)
    assert members(data) == [["f.py::f", "g.py::g", "h.py::h"]]
    assert "grew past DUP-1" in data["findings"][0]["note"]


def test_a_stale_entry_is_listed_on_a_full_tree_run_only(tmp_path):
    """An entry matching nothing is stale on a full-tree run, and not on a
    run scoped to named paths.

    Implements: TC-841
    """
    twins(tmp_path)
    write_tree(tmp_path, {REVIEWED: FORK.replace("g.py::g", "gone.py::gone")})
    data = report(tmp_path)
    assert data["stale"] == ["DUP-1"]
    assert report(tmp_path, "f.py", "g.py")["stale"] == []


def test_malformed_entries_and_files_are_reported_not_raised(tmp_path):
    """A file that does not parse, a wrong root shape and a malformed entry
    beside a good one: each a problem line, the good entry still applied.

    Implements: TC-841
    """
    twins(tmp_path)
    for bad in ("[[entry\n", "entry = 3\n"):
        write_tree(tmp_path, {REVIEWED: bad})
        data = report(tmp_path)
        assert len(data["problems"]) == 1, data["problems"]
        assert members(data) == [["f.py::f", "g.py::g"]]
    good = emitted(tmp_path)
    write_tree(
        tmp_path,
        {
            REVIEWED: good
            + '\n[[entry]]\nid = "DUP-9"\nmode = "rule"\nmembers = ["x"]\n'
        },
    )
    data = report(tmp_path)
    assert data["findings"] == []
    assert len(data["problems"]) == 1 and "DUP-9" in data["problems"][0]


def test_skip_tests_drops_test_findings_after_suppression(tmp_path):
    """A test-only finding is dropped under `--skip-tests`, and the entry
    that reviews it is still matched, so it is not reported stale.

    Implements: TC-841
    """
    write_tree(
        tmp_path,
        {
            "tests/test_a.py": BODY.format(name="t1"),
            "tests/test_b.py": BODY.format(name="t2"),
        },
    )
    write_tree(tmp_path, {REVIEWED: emitted(tmp_path)})
    data = report(tmp_path, "--skip-tests")
    assert data["findings"] == [] and data["stale"] == []
    other = write_tree(
        tmp_path / "second",
        {
            "tests/test_a.py": BODY.format(name="t1"),
            "tests/test_b.py": BODY.format(name="t2"),
        },
    )
    data = report(other, "--skip-tests")
    assert data["findings"] == []
    data = report(other)
    assert [f["test"] for f in data["findings"]] == [True]


def test_a_reopened_entry_is_emitted_as_its_replacement(tmp_path):
    """`--emit-suppressions` for a re-opened finding prints the entry it
    re-opened, same id and reason, with fresh digests; filed in its place,
    the finding is suppressed again with no problem and nothing stale.

    Implements: TC-841
    """
    twins(tmp_path)
    write_tree(tmp_path, {REVIEWED: emitted(tmp_path)})
    write_tree(tmp_path, {"g.py": EDITED_G})
    replacement = emitted(tmp_path)
    assert 'id = "DUP-1"' in replacement and "DUP-2" not in replacement
    assert "replaces" in replacement
    write_tree(tmp_path, {REVIEWED: replacement})
    data = report(tmp_path)
    assert data["findings"] == [] and data["problems"] == [] and data["stale"] == []


def test_two_entries_with_one_member_set_are_a_problem(tmp_path):
    """A second entry of one mode naming the same members as an earlier one
    is a problem naming both, and only the earlier one applies.

    Implements: TC-841
    """
    twins(tmp_path)
    first = emitted(tmp_path)
    write_tree(tmp_path, {"g.py": EDITED_G})
    second = FORK.replace("DUP-1", "DUP-2")
    write_tree(tmp_path, {REVIEWED: first + "\n" + second})
    data = report(tmp_path)
    (problem,) = data["problems"]
    assert "DUP-2" in problem and "DUP-1" in problem, problem
    (finding,) = data["findings"]
    assert "re-opens DUP-1" in finding["note"]


def test_a_repeated_id_is_caught_beside_a_malformed_entry_or_rule(tmp_path):
    """An id is repeated whether or not the earlier table holding it was
    valid.

    Implements: TC-841
    """
    twins(tmp_path)
    good = emitted(tmp_path)
    malformed = '[[entry]]\nid = "DUP-1"\nmode = "identical"\n\n'
    write_tree(tmp_path, {REVIEWED: malformed + good})
    problems = report(tmp_path)["problems"]
    assert len(problems) == 2 and "repeated id" in problems[1], problems
    rules = '[[rule]]\nid = "R-1"\n\n' + RULES_TEXT.split("\n", 2)[2]
    write_tree(tmp_path, {RULES: rules})
    problems = report(tmp_path, "--mode", "rule")["problems"]
    assert any("R-1" in p and "repeated id" in p for p in problems), problems


# --- the rules file -----------------------------------------------------------

RULES_TEXT = r"""exclude = ["vendor/*"]

[[rule]]
id = "R-1"
concern = "reading the profile"
owner = ["pkg/config.py"]
allowed = [{ glob = "pkg/allowed.py", reason = "a fixture writes one" }]
fingerprints = ['ConfigParser\(']
reason = "the profile reader has one home"

[[rule]]
id = "R-2"
concern = "the ghost concern"
owner = ["pkg/missing_*.py"]
fingerprints = []
reason = "an owner recorded for the code map only"
"""

RULE_FILES = {
    "pkg/config.py": "import configparser\nCP = configparser.ConfigParser()\n",
    "pkg/allowed.py": "import configparser\nCP = configparser.ConfigParser()\n",
    "pkg/other.py": "import configparser\n\n\nCP = configparser.ConfigParser()\n",
    "pkg/quiet.py": (
        '"""Mentions ConfigParser( in a docstring."""\n'
        "# ConfigParser( in a comment\n"
        "def f():\n"
        '    """ConfigParser( again."""\n'
        "    return 1\n"
    ),
    "vendor/lib.py": "import configparser\nCP = configparser.ConfigParser()\n",
}


def rule_findings(data):
    return sorted(
        (f["rule"], f["members"][0], f.get("line"))
        for f in data["findings"]
        if f["mode"] == "rule"
    )


def test_the_rule_mode_reports_a_fingerprint_outside_its_owner(tmp_path):
    """A fingerprint in code outside the owner and the allowed globs is
    reported with its line; one in a comment or a docstring is not, nor one
    in an excluded file; a full-tree run reports an owner glob matching no
    file.

    Implements: TC-842
    """
    write_tree(tmp_path, dict(RULE_FILES, **{RULES: RULES_TEXT}))
    data = report(tmp_path, "--mode", "rule")
    assert rule_findings(data) == [
        ("R-1", "pkg/other.py", 4),
        ("R-2", "pkg/missing_*.py", None),
    ]
    scoped = report(tmp_path, "--mode", "rule", "pkg")
    assert rule_findings(scoped) == [("R-1", "pkg/other.py", 4)]


def test_a_rule_with_file_scope_reads_only_its_scope(tmp_path):
    """`scope` globs limit the files a rule reads.

    Implements: TC-842
    """
    scoped = RULES_TEXT.replace(
        "fingerprints = ['ConfigParser\\(']",
        "scope = [\"lib/*\"]\nfingerprints = ['ConfigParser\\(']",
    )
    write_tree(tmp_path, dict(RULE_FILES, **{RULES: scoped}))
    data = report(tmp_path, "--mode", "rule")
    assert ("R-1", "pkg/other.py", 4) not in rule_findings(data)


def test_a_malformed_rule_or_rules_file_is_reported_not_raised(tmp_path):
    """A bad regular expression or a missing field is one problem naming the
    rule; a file that does not parse reads as empty.

    Implements: TC-842
    """
    bad = RULES_TEXT.replace("ConfigParser\\(", "ConfigParser(")
    write_tree(tmp_path, dict(RULE_FILES, **{RULES: bad}))
    data = report(tmp_path, "--mode", "rule")
    assert any("R-1" in p for p in data["problems"]), data["problems"]
    write_tree(tmp_path, {RULES: "[[rule\n"})
    data = report(tmp_path, "--mode", "rule")
    assert len(data["problems"]) == 1 and rule_findings(data) == []


def test_the_code_map_renders_owners_and_open_overlaps(tmp_path):
    """`--code-map` lists each concern with its owners and its open
    overlaps.

    Implements: TC-842
    """
    write_tree(tmp_path, dict(RULE_FILES, **{RULES: RULES_TEXT}))
    code, out = run_finder(tmp_path, "--code-map")
    assert code == 0
    lines = out.splitlines()
    (r1,) = [line for line in lines if "R-1" in line]
    assert "reading the profile" in r1 and "pkg/config.py" in r1
    assert "1 open" in r1
    (r2,) = [line for line in lines if "R-2" in line]
    assert "0 open" in r2
    code, out = run_finder(tmp_path, "--code-map", "--format", "json")
    rows = {row["id"]: row for row in json.loads(out)["code_map"]}
    assert rows["R-1"]["open"] == 1 and rows["R-1"]["owner"] == ["pkg/config.py"]


def test_the_code_map_carries_problems_notices_and_absent_inputs(tmp_path):
    """A rules file that does not parse, a file that does not parse and an
    absent reviewed file are each named by the code map in text and in
    Markdown, as the findings report names them.

    Implements: TC-842
    """
    write_tree(tmp_path, {RULES: "[[rule\n", "broken.py": "def f(:\n"})
    code, text = run_finder(tmp_path, "--code-map")
    assert code == 0
    assert "WARN - docs/duplicates-rules.toml: does not parse" in text, text
    assert "NOTICE - broken.py: not read" in text, text
    assert "no reviewed file at docs/duplicates-reviewed.toml" in text, text
    code, md = run_finder(tmp_path, "--code-map", "--format", "md")
    for heading in ("## Problems", "## Notices", "## Absent inputs"):
        assert heading in md, md
    assert "broken.py" in md and "does not parse as TOML" in md


def test_a_form_feed_never_shifts_the_rule_scans_blanking(tmp_path):
    """A form feed on a line of its own, and a line separator inside a
    string, are no line breaks to the rule scan: the comment after them is
    blanked and the code fingerprint is reported on its own line.

    Implements: TC-842
    """
    text = (
        "import configparser\n"
        "\x0c\n"
        "NOTE = 'caf e'\n"
        "# ConfigParser( in a comment\n"
        "CP = configparser.ConfigParser()\n"
    )
    write_tree(tmp_path, {RULES: RULES_TEXT, "pkg/other.py": text})
    data = report(tmp_path, "--mode", "rule", "pkg")
    assert rule_findings(data) == [("R-1", "pkg/other.py", 5)]


# --- scope and exit codes -----------------------------------------------------


def git(root, *args):
    subprocess.run(
        ["git", "-C", str(root), *args],
        check=True,
        capture_output=True,
        encoding="utf-8",
    )


def make_repo(root):
    git(root, "init", "-q")
    pin_autocrlf(root)
    git(root, "config", "user.email", "t@example.test")
    git(root, "config", "user.name", "T")
    git(root, "config", "commit.gpgsign", "false")


def commit_all(root, message):
    git(root, "add", "-A")
    git(root, "commit", "-q", "-m", message)


def test_changed_since_keeps_findings_touching_a_changed_file(tmp_path):
    """A non-ASCII path survives the change listing, untracked files count,
    and a root inside the repository reads a tracked file's change relative
    to itself.

    Implements: TC-843
    """
    make_repo(tmp_path)
    root = tmp_path / "sub"
    write_tree(
        root,
        {
            "old1.py": BODY.format(name="f"),
            "old2.py": BODY.format(name="g"),
            "keep1.py": BODY.replace("2", "3").format(name="k1"),
            "partner.py": BODY.replace("2", "5").format(name="p"),
            "edit.py": "x = 1\n",
        },
    )
    commit_all(tmp_path, "base")
    write_tree(root, {"nouveaué.py": BODY.replace("2", "3").format(name="k2")})
    write_tree(root, {"edit.py": BODY.replace("2", "5").format(name="e")})
    data = report(root, "--changed-since", "HEAD")
    assert members(data) == [
        ["edit.py::e", "partner.py::p"],
        ["keep1.py::k1", "nouveaué.py::k2"],
    ]
    full = report(root)
    assert members(full) == [
        ["edit.py::e", "partner.py::p"],
        ["keep1.py::k1", "nouveaué.py::k2"],
        ["old1.py::f", "old2.py::g"],
    ]


def variant(name, k):
    return BODY.replace("* 2", "* {}".format(k)).format(name=name)


def test_changed_since_reads_committed_staged_and_unstaged_changes(tmp_path):
    """A change committed since the merge base, one staged and one unstaged
    each count; a pair touching no changed file is left out.

    Implements: TC-843
    """
    make_repo(tmp_path)
    write_tree(
        tmp_path,
        {
            "a.py": "x = 1\n",
            "b.py": "y = 1\n",
            "c.py": "z = 1\n",
            "p1.py": variant("p1", 5),
            "p2.py": variant("p2", 6),
            "p3.py": variant("p3", 7),
            "u1.py": variant("u1", 8),
            "u2.py": variant("u2", 8),
        },
    )
    commit_all(tmp_path, "base")
    git(tmp_path, "branch", "base")
    write_tree(tmp_path, {"a.py": variant("a", 5)})
    commit_all(tmp_path, "committed")
    write_tree(tmp_path, {"b.py": variant("b", 6)})
    git(tmp_path, "add", "b.py")
    write_tree(tmp_path, {"c.py": variant("c", 7)})
    data = report(tmp_path, "--changed-since", "base")
    assert members(data) == [
        ["a.py::a", "p1.py::p1"],
        ["b.py::b", "p2.py::p2"],
        ["c.py::c", "p3.py::p3"],
    ]
    assert ["u1.py::u1", "u2.py::u2"] in members(report(tmp_path))


def test_a_usage_error_exits_2_with_no_report(tmp_path):
    """An unresolvable `--changed-since` ref, or a named path that does not
    exist, exits 2 and prints no report; a report with findings exits 0.

    Implements: TC-844
    """
    make_repo(tmp_path)
    twins(tmp_path)
    commit_all(tmp_path, "base")
    script = SCRIPTS / "check_duplicates.py"
    proc = run_py([script, "--root", ".", "--changed-since", "no-such-ref"], tmp_path)
    assert proc.returncode == 2 and proc.stdout == "", proc.stdout
    assert "no-such-ref" in proc.stderr
    proc = run_py([script, "--root", ".", "missing.py"], tmp_path)
    assert proc.returncode == 2 and proc.stdout == "", proc.stdout
    assert "missing.py" in proc.stderr
    proc = run_py([script, "--root", "."], tmp_path)
    assert proc.returncode == 0 and "f.py::f" in proc.stdout
    proc = run_py([script, "--root", ".", "--strict"], tmp_path)
    assert proc.returncode == 0


def test_absent_declared_files_are_named_and_read_as_empty(tmp_path):
    """No rules file and no reviewed file: both named once, the run goes on.

    Implements: TC-844
    """
    twins(tmp_path)
    data = report(tmp_path)
    absent = " ".join(data["absent"])
    assert RULES in absent and REVIEWED in absent
    assert members(data) == [["f.py::f", "g.py::g"]]
