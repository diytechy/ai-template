"""The iterate checks: a change selects the tests it names, a shared module is
narrowed by the definitions it touches, what cannot be focused widens or is
reported, never passed silently, a stack with no change selector runs its
smoke tier and canary set, and the canary list is refused whenever it cannot
be the fixed-size set it promises (project-trajectory/scripts/iterate_checks.py)."""

import ast
import json
import subprocess
import sys

import pytest
from conftest import (
    CANARY,
    ROOT,
    fixture_commit,
    fixture_git,
    load_script,
    read_canary,
)
from kitlib import config as kconfig

pytestmark = pytest.mark.smoke

STEP = load_script("iterate_checks")
SRC = "project-trajectory/scripts/"
# This repository's own layout: the kit's scripts and its tooling are sources.
LAYOUT = STEP.Layout((SRC, "scripts/"), "tests", "tests/canary.txt", ())


def _index(files):
    """A test index from `{file name: source}`, as `read_tests` builds it."""
    stems = frozenset(name[: -len(".py")] for name in files)
    return {
        "tests/" + name: STEP.read_test_file(text, stems)
        for name, text in files.items()
    }


def _select(tmp_path, paths, index, **kwargs):
    kwargs.setdefault("spine", lambda root, path: [])
    kwargs.setdefault("tagged", lambda root, tags: [])
    kwargs.setdefault("layout", LAYOUT)
    return STEP.select(tmp_path, paths, index, **kwargs)


def _touch(tmp_path, *names):
    for name in names:
        target = tmp_path / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text("", encoding="utf-8")


def test_a_source_path_reads_as_its_importable_module():
    """Implements: TC-727"""
    assert STEP.source_module(SRC + "trace.py", LAYOUT) == ("trace", "trace")
    assert STEP.source_module(SRC + "kitlib/spine.py", LAYOUT) == (
        "kitlib.spine",
        "spine",
    )
    assert STEP.source_module(SRC + "kitlib/__init__.py", LAYOUT) == (
        "kitlib",
        "kitlib",
    )
    assert STEP.source_module("scripts/check_resync.py", LAYOUT).leaf == "check_resync"
    assert STEP.source_module("docs/stack.ini", LAYOUT) is None
    assert STEP.source_module("tests/test_trace.py", LAYOUT) is None
    # The shipped default reads the template's source root.
    assert STEP.source_module("src/app/core.py") == ("app.core", "core")


def test_a_test_names_a_module_by_import_by_load_and_by_file_name():
    """Implements: TC-727"""
    index = _index(
        {
            "test_a.py": "from kitlib import spine\n",
            "test_b.py": 'mod = load_script("spine", SCRIPTS / "kitlib")\n',
            "test_c.py": 'run_py([SCRIPTS / "kitlib" / "spine.py"], cwd)\n',
            "test_d.py": "import spine_rules\n",  # a different module
        }
    )
    module = STEP.source_module(SRC + "kitlib/spine.py", LAYOUT)
    assert STEP.tests_naming(index, module) == [
        "tests/test_a.py",
        "tests/test_b.py",
        "tests/test_c.py",
    ]


def test_a_helper_carries_what_it_names_and_conftest_carries_nothing():
    """Implements: TC-727"""
    index = _index(
        {
            "lane_fixtures.py": 'INTEGRATE = load_script("integrate")\n',
            "conftest.py": 'BOOT = "bootstrap.py"\n',
            "test_uses_helper.py": "from lane_fixtures import INTEGRATE\n",
            "test_plain.py": "from conftest import ROOT\n",
        }
    )
    integrate = STEP.source_module(SRC + "integrate.py", LAYOUT)
    assert STEP.tests_naming(index, integrate) == ["tests/test_uses_helper.py"]
    boot = STEP.source_module(SRC + "bootstrap.py", LAYOUT)
    assert STEP.tests_naming(index, boot) == []


def test_a_changed_test_file_selects_itself_and_a_deleted_one_does_not(tmp_path):
    """Implements: TC-727"""
    _touch(tmp_path, "tests/test_here.py")
    got = _select(tmp_path, ["tests/test_here.py", "tests/test_gone.py"], {})
    assert list(got.files) == ["tests/test_here.py"]
    assert got.behaviour and got.widen is None


def test_a_change_of_records_and_lint_held_state_runs_no_test(tmp_path):
    """Implements: TC-727"""
    paths = [
        "docs/reviews/wi-1/round-1.md",
        "docs/handoff-2026-11-11.md",
        "docs/work/active/WI-1.md",
        "PROJECT_STATE.html",
        "tests/canary.txt",
    ]
    got = _select(tmp_path, paths, {})
    assert not got.behaviour and not got.files and not got.unmapped
    assert STEP.pytest_command(got, ["tests/test_x.py::test_y"], {}) == (None, 0)


def test_a_declared_generated_view_runs_no_test_and_a_generated_test_file_does(
    tmp_path,
):
    """Implements: TC-727"""
    layout = LAYOUT._replace(generated=("docs/cli-reference.md", "docs/rollup/"))
    got = _select(
        tmp_path, ["docs/cli-reference.md", "docs/rollup/a.md"], {}, layout=layout
    )
    assert not got.behaviour
    # A generated path that is Python is never read as one (read_config drops it).
    assert STEP.records_only("docs/rollup/x.md", layout)
    assert not STEP.records_only("docs/cli-reference.md.bak", layout)


def test_what_no_selection_can_be_honest_about_widens(tmp_path):
    """Implements: TC-727"""
    assert _select(tmp_path, None, {}).widen  # the comparison was unavailable
    assert "pytest.ini" in _select(tmp_path, ["pytest.ini"], {}).widen
    wide = _select(tmp_path, ["pytest.ini"], {})
    assert STEP.pytest_command(wide, ["tests/test_x.py::test_y"], {}) == (None, 0)


def test_a_widened_run_is_the_smoke_tier_then_the_canary_set():
    """Implements: TC-727"""
    config = STEP.read_config(ROOT)
    canary = ["tests/test_x.py::test_y"]
    runs = STEP.wide_runs(config, canary)
    assert [label for label, _cmd in runs] == ["smoke tier", "canary set"]
    smoke, nodes = runs[0][1], runs[1][1]
    assert smoke[-2:] == ["-m", "smoke"] and "pytest" in smoke
    assert nodes[-1] == "tests/test_x.py::test_y" and "smoke" not in nodes


def test_an_unnamed_source_file_is_reported_unmapped_not_dropped(tmp_path):
    """Implements: TC-727"""
    got = _select(tmp_path, [SRC + "brand_new.py"], _index({"test_a.py": "x = 1\n"}))
    assert got.unmapped == [SRC + "brand_new.py (no test names it)"]
    assert got.behaviour  # so the canary set still runs


def test_a_non_python_file_selects_the_tests_that_name_it(tmp_path):
    """Implements: TC-727"""
    index = _index(
        {
            "test_hook.py": 'HOOK = KIT / "hooks" / "pre-commit"\n',
            "test_other.py": 'NAME = "pre-commit-config"\n',  # a longer name
        }
    )
    got = _select(tmp_path, ["project-trajectory/hooks/pre-commit"], index)
    assert list(got.files) == ["tests/test_hook.py"]


def test_a_broadly_named_file_keeps_only_the_readers_of_the_repos_own_copy(tmp_path):
    """Implements: TC-727"""
    files = {
        "test_scaffold_{}.py".format(
            n
        ): '(scaffold / "docs" / "stack.ini").write_text("")\n'
        for n in range(STEP.BROAD_MENTION + 1)
    }
    files["test_live.py"] = 'STACK = ROOT / "docs" / "stack.ini"\n'
    got = _select(tmp_path, ["docs/stack.ini"], _index(files))
    assert list(got.files) == ["tests/test_live.py"]
    del files["test_live.py"]
    got = _select(tmp_path, ["docs/stack.ini"], _index(files))
    assert not got.files and "too broad to focus" in got.unmapped[0]


def test_the_breadth_limit_is_twelve_test_files(tmp_path):
    """Implements: TC-727"""
    # The value is stated here as a number, not read from the step: twelve
    # test files naming a non-source file are all selected, and a thirteenth
    # trims them to the one naming the repository's own copy.
    scaffold = '(scaffold / "docs" / "stack.ini").write_text("")\n'
    files = {"test_scaffold_{:02}.py".format(n): scaffold for n in range(11)}
    files["test_live.py"] = 'STACK = ROOT / "docs" / "stack.ini"\n'
    assert len(files) == 12
    got = _select(tmp_path, ["docs/stack.ini"], _index(files))
    assert len(got.files) == 12 and not got.unmapped
    files["test_scaffold_11.py"] = scaffold
    assert len(files) == 13
    got = _select(tmp_path, ["docs/stack.ini"], _index(files))
    assert list(got.files) == ["tests/test_live.py"] and not got.unmapped


SOURCE = '''"""Module docstring."""

import os

LIMIT = 3


def judge(row):
    """Decide one row.

    Implements: SR-210, LLR-249
    """
    return row


class Reader:
    def load(self):
        """Implements: LLR-300"""
        return os.getcwd()


if os.name == "nt":
    LIMIT = 4
'''


def _line(needle):
    return SOURCE.splitlines().index(needle) + 1


def test_a_changed_line_names_its_definition_and_that_definitions_requirements():
    """Implements: TC-727"""
    at = _line("    return row")
    got = STEP.touched(SOURCE, [(at, at)])
    assert got == (frozenset({"judge"}), frozenset({"SR-210", "LLR-249"}), False)
    at = _line("        return os.getcwd()")
    got = STEP.touched(SOURCE, [(at, at)])
    assert got.symbols == {"Reader", "load"} and got.tags == {"LLR-300"}
    assert STEP.touched(SOURCE, [(_line("LIMIT = 3"),) * 2]).symbols == {"LIMIT"}


def test_comments_imports_and_the_docstring_touch_nothing_and_loose_code_is_whole():
    """Implements: TC-727"""
    quiet = [(1, 1), (_line("import os"),) * 2, (2, 2)]
    assert STEP.touched(SOURCE, quiet) == (frozenset(), frozenset(), False)
    at = _line("    LIMIT = 4")
    assert STEP.touched(SOURCE, [(at, at)]).whole
    assert STEP.touched("def broken(:\n", [(1, 1)]) is None


def test_hunk_ranges_read_the_new_side_and_a_pure_removal_touches_one_line():
    """Implements: TC-727"""
    diff = "@@ -10,2 +12,3 @@ def f\n+a\n@@ -40 +44 @@\n+b\n@@ -50,4 +53,0 @@\n-c\n"
    assert STEP.hunk_ranges(diff) == [(12, 14), (44, 44), (53, 53)]


def _hub(extra):
    """An index in which agent_common's tests hold more than HUB_FUNCTIONS
    test functions, spread over four filler files, plus `extra`."""
    case = ["def test_case():", "    pass"] * (STEP.HUB_FUNCTIONS // 4 + 1)
    body = "\n".join(['load_script("agent_common")', *case, ""])
    files = {"test_filler_{}.py".format(n): body for n in range(4)}
    files.update(extra)
    return _index(files)


def test_a_shared_module_is_narrowed_to_its_own_tests_mentions_and_tagged_evidence(
    tmp_path,
):
    """Implements: TC-727"""
    index = _hub(
        {
            "test_agent_common_harness.py": 'ac = load_script("agent_common")\n',
            "test_route.py": 'ac = load_script("agent_common")\nac.judge(1)\n',
            "test_tagged.py": "x = 1\n",
        }
    )
    path = SRC + "agent_common.py"
    change = STEP.Touched(frozenset({"judge"}), frozenset({"LLR-249"}), False)
    got = _select(
        tmp_path,
        [path],
        index,
        change_of=lambda p: change,
        tagged=lambda root, tags: ["tests/test_tagged.py"] if "LLR-249" in tags else [],
    )
    assert list(got.files) == [
        "tests/test_agent_common_harness.py",
        "tests/test_route.py",
        "tests/test_tagged.py",
    ]
    assert got.notes and "kept 3" in got.notes[0]


def test_a_shared_module_changed_outside_a_definition_keeps_every_test(tmp_path):
    """Implements: TC-727"""
    index = _hub({"test_route.py": 'ac = load_script("agent_common")\n'})
    path = SRC + "agent_common.py"
    for change in (None, STEP.Touched(frozenset(), frozenset(), True)):
        got = _select(tmp_path, [path], index, change_of=lambda p, c=change: c)
        assert len(got.files) == 5 and not got.notes


def test_the_hub_threshold_is_150_test_functions(tmp_path):
    """Implements: TC-727"""

    # The value is stated here as a number, not read from the step: the tests
    # naming agent_common hold exactly 150 test functions and are kept whole,
    # then 151 and are narrowed to the module's own test file.
    def index(functions):
        cases = ["def test_case():", "    pass"] * functions
        return _index(
            {
                "test_agent_common_harness.py": 'ac = load_script("agent_common")\n',
                "test_filler.py": "\n".join(['load_script("agent_common")', *cases]),
            }
        )

    path = SRC + "agent_common.py"
    change = STEP.Touched(frozenset({"judge"}), frozenset(), False)
    at = index(150)
    assert sum(entry.functions for entry in at.values()) == 150
    got = _select(tmp_path, [path], at, change_of=lambda p: change)
    assert len(got.files) == 2 and not got.notes
    past = index(151)
    assert sum(entry.functions for entry in past.values()) == 151
    got = _select(tmp_path, [path], past, change_of=lambda p: change)
    assert list(got.files) == ["tests/test_agent_common_harness.py"]
    assert got.notes and "2 test files name it; kept 1" in got.notes[0]


def test_a_conftest_helper_selects_its_users_and_a_conftest_hook_widens(tmp_path):
    """Implements: TC-727"""
    index = _index(
        {
            "test_tier.py": "from conftest import CANARY\n",
            "test_other.py": "from conftest import ROOT\n",
        }
    )
    helper = STEP.Touched(frozenset({"CANARY"}), frozenset(), False)
    got = _select(tmp_path, ["tests/conftest.py"], index, change_of=lambda p: helper)
    assert list(got.files) == ["tests/test_tier.py"] and got.widen is None
    hook = STEP.Touched(
        frozenset({"pytest_collection_modifyitems"}), frozenset(), False
    )
    assert _select(
        tmp_path, ["tests/conftest.py"], index, change_of=lambda p: hook
    ).widen
    assert _select(tmp_path, ["conftest.py"], index).widen  # the change is unreadable


def test_the_one_run_names_the_focus_files_and_the_canary_nodes_outside_them(tmp_path):
    """Implements: TC-727"""
    _touch(tmp_path, "tests/test_a.py")
    index = _index({"test_a.py": "def test_one():\n    pass\n"})
    got = _select(tmp_path, ["tests/test_a.py"], index)
    canary = ["tests/test_a.py::test_one", "tests/test_b.py::test_alive"]
    command, functions = STEP.pytest_command(got, canary, index)
    assert command[-2:] == ["tests/test_a.py", "tests/test_b.py::test_alive"]
    assert functions == 2 and "no:xdist" in command


def test_a_handful_runs_serially_and_a_large_run_never_takes_the_whole_machine():
    """Implements: TC-727"""
    half = max(1, (STEP.os.cpu_count() or 2) // 2)
    assert STEP.workers_for(STEP.SERIAL_BELOW - 1) == 0
    assert STEP.workers_for(STEP.SERIAL_BELOW) == 2
    assert STEP.workers_for(10**6) <= half
    assert STEP.workers_for(20, heavy=16) == min(half, 8)  # one per two canaries


def test_an_inventory_of_script_names_does_not_name_each_script():
    """Implements: TC-727"""
    sources = frozenset("script_{}".format(n) for n in range(40))
    names = ", ".join('"scripts/script_{}.py"'.format(n) for n in range(40))
    listing = "FILES = [{}]; ".format(names)
    inventory = STEP.read_test_file(listing, (), sources)
    loader = STEP.read_test_file(listing + 'load_script("script_3")', (), sources)
    driver = STEP.read_test_file('run_py([SCRIPTS / "script_3.py"])', (), sources)
    module = STEP.Module("script_3", "script_3")
    assert inventory.inventory and not STEP.names_module(inventory, module)
    assert STEP.names_module(loader, module)  # a load still names it
    assert not driver.inventory and STEP.names_module(driver, module)


def test_this_repos_lints_are_its_declared_strict_lints():
    """Implements: TC-727"""
    config = STEP.read_config(ROOT)
    lints = STEP.declared_lints(ROOT, config)
    assert lints[0] == "python project-trajectory/scripts/trace.py --strict"
    assert all("pytest" not in step for step in lints)
    # The four are the smoke checks' own lints, ahead of their tier step.
    smoke = kconfig.read_stack_ini(ROOT / "docs" / "stack.ini")
    chain = [s.strip() for s in smoke.get("run", "smoke").split("&&")]
    assert lints == chain[:-1]


def test_this_repos_canary_set_is_capped_and_every_node_it_lists_is_a_real_test():
    """Implements: TC-729"""
    # Non-empty, within its declared cap, and every entry a test the runner
    # collects: no count is pinned, so a list that grows or shrinks within the
    # cap passes as long as each entry is real.
    config = STEP.read_config(ROOT)
    listed = read_canary()
    assert listed and len(listed) == len(set(listed)) == len(CANARY)
    assert tuple(STEP.read_canary(ROOT, config.layout)) == listed  # one list
    assert len(listed) <= config.canary_max
    assert STEP.validate_canary(ROOT, config) == []
    for node in listed:
        path, _sep, name = node.partition("::")
        tree = ast.parse((ROOT / path).read_text(encoding="utf-8"))
        defined = {n.name for n in tree.body if isinstance(n, ast.FunctionDef)}
        assert name in defined, node
    collect = [sys.executable, "-m", "pytest", "--collect-only", "-q"]
    proc = subprocess.run(
        [*collect, "-p", "no:cacheprovider", *listed],
        cwd=ROOT,
        capture_output=True,
        text=True,
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr
    collected = [line for line in proc.stdout.splitlines() if "::" in line]
    assert sorted(collected) == sorted(listed)


def test_a_definitions_design_rows_are_followed_before_its_system_requirement():
    """Implements: TC-727"""
    assert STEP.design_tags({"SR-156", "LLR-207"}) == {"LLR-207"}
    assert STEP.design_tags({"SR-156"}) == {"SR-156"}  # no design row named


def test_a_spine_link_outside_the_index_is_skipped_and_only_test_files_can_run(
    tmp_path,
):
    # The spine can link a path the index does not hold (evidence names a
    # golden file, or a file since removed). Narrowing skips it; it is not an
    # error, and only a test file is ever a candidate for the run.
    """Implements: TC-727"""
    path = SRC + "agent_common.py"
    change = STEP.Touched(frozenset({"judge"}), frozenset({"LLR-1"}), False)
    got = _select(
        tmp_path,
        [path],
        _hub({}),
        spine=lambda root, p: ["tests/test_linked_elsewhere.py"],
        change_of=lambda p: change,
    )
    assert "tests/test_linked_elsewhere.py" not in got.files
    assert STEP._is_test("tests/test_a.py")
    assert not STEP._is_test("tests/golden/a.txt")
    assert not STEP._is_test("tests/traj_fixtures.py")


# --- A project the step runs in -----------------------------------------------
# A real repository in tmp: one source module with its test, an unrelated
# test, one canary test, and a profile whose lint writes a marker file and
# prints, so a case can tell whether the lints ran.
PROFILE = """[paths]
src = src
tests = tests

[product]
test = {test}

[tiers]
smoke = -m smoke

[iterate]
selector = {selector}
canary_max = {cap}
lints =
    python -c "import pathlib; pathlib.Path('lint-ran').write_text('x'); print('lint ok'); raise SystemExit({lint})"
"""
WIDGET = "def shape():\n    return 1\n"
WIDGET_TEST = """import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "src"))
import widget  # noqa: E402


def test_shape():
    assert widget.shape() == 1
"""
ALIVE = "def test_alive():\n    assert True\n"
OTHER = "def test_other():\n    assert True\n"


def _profile(repo, *, selector="python-pytest", cap=20, lint=0, extra="", test=None):
    text = PROFILE.format(
        selector=selector,
        cap=cap,
        lint=lint,
        test=test or "{py} -m pytest -q",
    )
    (repo / "docs").mkdir(exist_ok=True)
    (repo / "docs" / "stack.ini").write_text(text + extra, encoding="utf-8")


def _project(tmp_path, canary="tests/test_alive.py::test_alive\n", **profile):
    repo = tmp_path / "project"
    for rel, text in {
        "src/widget.py": WIDGET,
        "tests/test_widget.py": WIDGET_TEST,
        "tests/test_alive.py": ALIVE,
        "tests/test_other.py": OTHER,
    }.items():
        (repo / rel).parent.mkdir(parents=True, exist_ok=True)
        (repo / rel).write_text(text, encoding="utf-8")
    if canary is not None:
        (repo / "tests" / "canary.txt").write_text(canary, encoding="utf-8")
    (repo / ".gitignore").write_text("lint-ran\n__pycache__/\n", encoding="utf-8")
    _profile(repo, **profile)
    fixture_git(repo, "init", "-q")
    fixture_commit(repo, "seed")
    return repo


def _plan(repo, capsys, *extra):
    assert STEP.main(["--root", str(repo), "--print", *extra]) == 0
    return json.loads(capsys.readouterr().out)


def _run(repo, capsys, *extra):
    code = STEP.main(["--root", str(repo), *extra])
    out = capsys.readouterr()
    return code, out.out + out.err


def test_a_change_of_records_alone_runs_the_lints_and_no_test(tmp_path, capsys):
    """Implements: TC-727"""
    repo = _project(tmp_path)
    (repo / "docs" / "log.d").mkdir(parents=True)
    (repo / "docs" / "log.d" / "note.md").write_text("## a note\n", encoding="utf-8")
    plan = _plan(repo, capsys)
    assert plan["changed"] == ["docs/log.d/note.md"]
    assert plan["runs"] == [] and plan["canary"] == [] and plan["focus"] == {}
    code, out = _run(repo, capsys)
    assert code == 0, out
    assert "no test - the change is records" in out and "lint ok" in out
    assert "passed" not in out.replace("iterate: passed", "")


def test_a_one_script_change_runs_the_tests_naming_it_and_the_canary_set(
    tmp_path, capsys
):
    """Implements: TC-727"""
    repo = _project(tmp_path)
    (repo / "src" / "widget.py").write_text(
        WIDGET + "\n\nLIMIT = 2\n", encoding="utf-8"
    )
    fixture_git(repo, "add", "src/widget.py")  # a staged change is in the change
    plan = _plan(repo, capsys)
    assert plan["changed"] == ["src/widget.py"]
    assert list(plan["focus"]) == ["tests/test_widget.py"]
    assert plan["canary"] == ["tests/test_alive.py::test_alive"]
    ((label, argv),) = plan["runs"]
    assert argv[-2:] == ["tests/test_widget.py", "tests/test_alive.py::test_alive"]
    assert "tests/test_other.py" not in argv
    code, out = _run(repo, capsys)
    assert code == 0, out
    assert "2 passed" in out and (repo / "lint-ran").is_file()


def test_a_failing_lint_fails_the_run(tmp_path, capsys):
    """Implements: TC-727"""
    repo = _project(tmp_path, lint=3)
    (repo / "src" / "widget.py").write_text(WIDGET + "\nX = 1\n", encoding="utf-8")
    code, out = _run(repo, capsys)
    assert code == 3, out
    assert "FAIL" in out and "iterate: FAILED" in out


def test_a_failing_selected_test_fails_the_run(tmp_path, capsys):
    """Implements: TC-727"""
    # The lint passes; the test the change selects fails, beside the passing
    # canary node in the same invocation, and that alone fails the run.
    repo = _project(tmp_path)
    (repo / "src" / "widget.py").write_text(
        "def shape():\n    return 2\n", encoding="utf-8"
    )
    plan = _plan(repo, capsys)
    assert list(plan["focus"]) == ["tests/test_widget.py"]
    code, out = _run(repo, capsys)
    assert code == 1, out
    assert "lint ok" in out and "1 failed, 1 passed" in out
    assert "iterate: FAILED" in out


def test_an_unmapped_behaviour_file_is_reported_and_does_not_fail(tmp_path, capsys):
    """Implements: TC-727"""
    repo = _project(tmp_path)
    (repo / "notes.cfg").write_text("x = 1\n", encoding="utf-8")
    plan = _plan(repo, capsys)
    assert plan["unmapped"] == ["notes.cfg (no test names it)"]
    assert plan["canary"]  # a behaviour change still runs the canary set
    assert plan["widen"] is None  # and an unmapped file never widens the run
    code, out = _run(repo, capsys)
    assert code == 0, out
    assert "UNMAPPED notes.cfg" in out


def test_a_harness_change_or_wide_widens_to_the_smoke_tier_and_says_why(
    tmp_path, capsys
):
    """Implements: TC-727"""
    repo = _project(tmp_path)
    plan = _plan(repo, capsys, "--wide")
    assert plan["widen"] == "--wide was asked for"
    assert [label for label, _argv in plan["runs"]] == ["smoke tier", "canary set"]
    (repo / "pytest.ini").write_text("[pytest]\n", encoding="utf-8")
    plan = _plan(repo, capsys)
    assert plan["widen"] == "pytest.ini is shared by every test"
    code, out = _run(repo, capsys)
    assert "WIDE - pytest.ini is shared by every test" in out
    # The smoke tier selects nothing in this project (pytest exits 5), and that
    # is a failing step, never a silent pass.
    assert code != 0
    # With a smoke test to run, both steps run and pass, the canary set after
    # the smoke tier.
    _smoke_test(repo)
    code, out = _run(repo, capsys)
    _assert_wide_run(code, out, "pytest.ini is shared by every test")


def _smoke_test(repo):
    """A passing test the smoke tier's marker selects."""
    (repo / "tests" / "test_smoke.py").write_text(
        "import pytest\n\n\n@pytest.mark.smoke\ndef test_smoke():\n    pass\n",
        encoding="utf-8",
    )


def _assert_wide_run(code, out, why):
    """The run printed why it widened, then ran the smoke tier and then the
    canary set, each step passing, and passed."""
    assert code == 0, out
    lines = out.splitlines()
    after = lines[lines.index("iterate: WIDE - " + why) + 1 :]
    ran = [
        label
        for line in after
        for label in ("smoke tier", "canary set")
        if line.startswith("iterate: ok") and "  {}  |".format(label) in line
    ]
    assert ran == ["smoke tier", "canary set"], out


FIXTURES = """import pathlib
import sys

import pytest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "src"))


@pytest.fixture
def sized():
    return 1
"""


def test_a_named_fixture_selects_its_users_and_fixture_code_outside_one_widens(
    tmp_path, capsys
):
    """Implements: TC-727"""
    # Fixture code that parses: a change inside a fixture's definition, a named
    # helper, selects the tests that name it, and a change to the fixture
    # file's module-level code, outside every definition, widens and says why.
    repo = _project(tmp_path)
    fixtures = repo / "tests" / "conftest.py"
    fixtures.write_text(FIXTURES, encoding="utf-8")
    (repo / "tests" / "test_sized.py").write_text(
        "def test_sized(sized):\n    assert sized == 1\n", encoding="utf-8"
    )
    _smoke_test(repo)
    fixture_commit(repo, "a fixture file")
    inside = FIXTURES.replace("return 1", "return int('1')")
    fixtures.write_text(inside, encoding="utf-8")
    plan = _plan(repo, capsys)
    assert plan["changed"] == ["tests/conftest.py"]
    assert list(plan["focus"]) == ["tests/test_sized.py"] and plan["widen"] is None
    outside = FIXTURES.replace("sys.path.insert(0, ", "sys.path.append(")
    fixtures.write_text(outside, encoding="utf-8")
    plan = _plan(repo, capsys)
    why = "tests/conftest.py changed outside a named helper"
    assert plan["widen"] == why and plan["focus"] == {}
    assert [label for label, _argv in plan["runs"]] == ["smoke tier", "canary set"]
    code, out = _run(repo, capsys)
    _assert_wide_run(code, out, why)


# --- The canary list ----------------------------------------------------------
def _refusal(repo, capsys):
    code, out = _run(repo, capsys)
    assert not (repo / "lint-ran").exists(), "a lint ran before the refusal"
    return code, out


def test_a_canary_list_at_its_cap_passes_and_one_over_refuses(tmp_path, capsys):
    """Implements: TC-729"""
    two = "tests/test_alive.py::test_alive\ntests/test_other.py::test_other\n"
    repo = _project(tmp_path, canary=two, cap=2)
    assert _plan(repo, capsys)["changed"] == []
    three = two + "tests/test_widget.py::test_shape\n"
    (repo / "tests" / "canary.txt").write_text(three, encoding="utf-8")
    code, out = _refusal(repo, capsys)
    assert code == 1
    assert "the canary list tests/canary.txt holds 3 entries, over its cap of 2" in out


def test_a_canary_list_with_a_duplicate_refuses(tmp_path, capsys):
    """Implements: TC-729"""
    node = "tests/test_alive.py::test_alive"
    repo = _project(tmp_path, canary="{0}\n{0}  # again\n".format(node))
    code, out = _refusal(repo, capsys)
    assert code == 1 and "tests/canary.txt lists {} twice".format(node) in out


@pytest.mark.parametrize(
    "node, cause",
    [
        ("tests/test_gone.py::test_alive", "a test file that does not exist"),
        ("tests/test_alive.py::test_renamed", "a test its file does not define"),
        ("tests/test_alive.py::Klass::test_alive", "a test its file does not define"),
        ("tests/test_alive.py", "which is not a test node"),
    ],
    ids=["dangling-file", "dangling-test", "dangling-class", "no-node"],
)
def test_a_canary_entry_naming_no_test_refuses(tmp_path, capsys, node, cause):
    """Implements: TC-729"""
    repo = _project(tmp_path, canary=node + "\n")
    code, out = _refusal(repo, capsys)
    assert code == 1 and "tests/canary.txt names {}".format(node) in out
    assert cause in out


def test_a_canary_entry_names_a_class_method_and_a_real_parametrized_case(tmp_path):
    """Implements: TC-729"""
    repo = _project(tmp_path)
    (repo / "tests" / "test_k.py").write_text(
        "class TestK:\n    def test_m(self):\n        pass\n", encoding="utf-8"
    )
    (repo / "tests" / "test_p.py").write_text(
        "import pytest\n\n\n@pytest.mark.parametrize('n', [1, 2])\n"
        "def test_p(n):\n    pass\n",
        encoding="utf-8",
    )
    nodes = ["tests/test_k.py::TestK::test_m", "tests/test_p.py::test_p[2]"]
    (repo / "tests" / "canary.txt").write_text("\n".join(nodes), encoding="utf-8")
    assert STEP.validate_canary(repo, STEP.read_config(repo)) == []
    # The complete collected id is what is checked, its parameters included:
    # a case the parametrization does not make, or one on a test that takes
    # none, is refused.
    for node in ("tests/test_p.py::test_p[3]", "tests/test_alive.py::test_alive[1]"):
        (repo / "tests" / "canary.txt").write_text(node + "\n", encoding="utf-8")
        assert STEP.validate_canary(repo, STEP.read_config(repo)) == [
            "the canary list tests/canary.txt names {}, a test case its file "
            "does not collect".format(node)
        ]


@pytest.mark.parametrize("listing", [None, "", "# only a comment\n\n"])
def test_an_absent_or_empty_canary_list_refuses_even_a_change_of_records(
    tmp_path, capsys, listing
):
    """Implements: TC-729"""
    repo = _project(tmp_path, canary=listing)
    (repo / "docs" / "log.md").write_text("## a record\n", encoding="utf-8")
    code, out = _refusal(repo, capsys)
    assert code == 1
    why = "is absent" if listing is None else "holds no entry"
    assert "the canary list tests/canary.txt {}".format(why) in out


@pytest.mark.parametrize(
    "key, value, cause",
    [
        ("canary_max", "0", "is not a positive whole number"),
        ("canary_max", "many", "is not a positive whole number"),
        ("selector", "ast", "is not one of auto, python-pytest, none"),
    ],
    ids=["zero-cap", "word-cap", "unknown-selector"],
)
def test_an_unusable_iterate_declaration_refuses_before_running(
    tmp_path, capsys, key, value, cause
):
    """Implements: TC-728, TC-729"""
    repo = _project(tmp_path)
    text = (repo / "docs" / "stack.ini").read_text(encoding="utf-8")
    old = {"canary_max": "canary_max = 20", "selector": "selector = python-pytest"}
    (repo / "docs" / "stack.ini").write_text(
        text.replace(old[key], "{} = {}".format(key, value)), encoding="utf-8"
    )
    code, out = _refusal(repo, capsys)
    assert code == 2
    assert "docs/stack.ini [iterate] {} - ".format(key) in out and cause in out


def test_the_template_and_this_repo_declare_the_iterate_suite():
    """Implements: TC-729"""
    tmpl = kconfig.read_stack_ini(ROOT / "project-trajectory" / "stack.ini.template")
    live = kconfig.read_stack_ini(ROOT / "docs" / "stack.ini")
    assert tmpl.get("check-suites", "iterate") == "python scripts/iterate_checks.py"
    assert tmpl.get("iterate", "canary_max") == "20"
    assert tmpl.get("iterate", "canary_list") == "tests/canary.txt"
    assert "iterate_checks.py" in live.get("run", "iterate")
    marker = (ROOT / "project-trajectory" / "pytest.ini").read_text(encoding="utf-8")
    assert "\n    canary:" in marker


# --- A stack with no change selector ------------------------------------------
CANARY_COMMAND = (
    "canary_command = python -c \"import pathlib; pathlib.Path('canary-ran')"
    ".write_text('x'); print('canary ok')\"\n"
)


def test_a_stack_with_no_selector_runs_lints_alone_on_a_change_of_records(
    tmp_path, capsys
):
    """Implements: TC-728"""
    repo = _project(tmp_path, canary=None, selector="none", extra=CANARY_COMMAND)
    (repo / "docs" / "log.md").write_text("## a record\n", encoding="utf-8")
    plan = _plan(repo, capsys)
    assert plan["runs"] == [] and plan["fallback"] is None


def test_a_stack_with_no_selector_runs_its_smoke_tier_and_canary_command(
    tmp_path, capsys
):
    # The smoke tier is any declared command line; here, `[product] test` with
    # `[tiers] smoke` runs pytest by path so the case needs no marker.
    """Implements: TC-728, TC-729"""
    repo = _project(
        tmp_path,
        canary=None,
        selector="none",
        test="{py} -m pytest -q -p no:cacheprovider",
        extra=CANARY_COMMAND,
    )
    text = (repo / "docs" / "stack.ini").read_text(encoding="utf-8")
    (repo / "docs" / "stack.ini").write_text(
        text.replace("smoke = -m smoke", "smoke = tests/test_alive.py"),
        encoding="utf-8",
    )
    fixture_git(repo, "add", "-A")
    (repo / "src" / "widget.py").write_text(WIDGET + "\nX = 1\n", encoding="utf-8")
    code, out = _run(repo, capsys)
    assert code == 0, out
    assert "no change selector for this stack" in out
    assert "running the declared smoke tier and canary set" in out
    assert "1 passed" in out and "canary ok" in out
    assert (repo / "canary-ran").is_file() and (repo / "lint-ran").is_file()


def test_auto_reads_a_non_pytest_runner_as_a_stack_with_no_selector(tmp_path):
    """Implements: TC-728"""
    repo = _project(tmp_path, selector="auto", test="npx vitest run")
    config = STEP.read_config(repo)
    assert not config.selectable
    assert config.why_not == "[product] test does not run pytest"
    # A files-mode architecture map has no Python symbols to select by.
    _profile(repo, selector="auto", extra="\n[arch-map]\nmode = files\n")
    config = STEP.read_config(repo)
    assert not config.selectable
    assert config.why_not == "the architecture map is in files mode"
    # The explicit reference mode over another runner is a contradiction.
    _profile(repo, selector="python-pytest", test="npx vitest run")
    with pytest.raises(STEP.ConfigError, match="does not run pytest"):
        STEP.read_config(repo)


def test_an_absent_iterate_section_reads_the_shipped_defaults(tmp_path):
    """Implements: TC-727, TC-729"""
    (tmp_path / "docs").mkdir()
    (tmp_path / "docs" / "stack.ini").write_text(
        "[paths]\nsrc = lib\n", encoding="utf-8"
    )
    config = STEP.read_config(tmp_path)
    assert config.layout.canary_list == "tests/canary.txt"
    assert config.canary_max == 20 and config.selectable
    assert config.layout.sources == ("lib/",) and config.layout.tests == "tests"
    # With no lints declared, the lints are the gate harness at the smoke
    # tier with its test step left out.
    assert STEP.declared_lints(tmp_path, config) == [
        [
            sys.executable,
            str(STEP.SCRIPTS / "check.py"),
            "--jobs",
            "0",
            "--tier",
            "smoke",
            "--skip-tests",
        ]
    ]


def test_a_spine_linked_test_file_is_selected_for_its_module(tmp_path):
    """Implements: TC-727"""
    _touch(tmp_path, "tests/test_linked.py")
    index = _index({"test_linked.py": "x = 1\n", "test_other.py": "y = 2\n"})
    got = _select(
        tmp_path,
        [SRC + "solo.py"],
        index,
        spine=lambda root, path: ["tests/test_linked.py"],
    )
    assert got.files == {"tests/test_linked.py": ["spine links " + SRC + "solo.py"]}


def test_a_stack_with_no_selector_hands_the_canary_list_to_its_test_command(
    tmp_path, capsys
):
    """Implements: TC-728"""
    repo = _project(
        tmp_path, selector="none", test="{py} -m pytest -q -p no:cacheprovider"
    )
    text = (repo / "docs" / "stack.ini").read_text(encoding="utf-8")
    (repo / "docs" / "stack.ini").write_text(
        text.replace("smoke = -m smoke", "smoke = tests/test_other.py"),
        encoding="utf-8",
    )
    fixture_git(repo, "add", "-A")
    (repo / "src" / "widget.py").write_text(WIDGET + "\nX = 1\n", encoding="utf-8")
    plan = _plan(repo, capsys)
    (_label, smoke), (_label2, canary) = plan["runs"]
    assert smoke.endswith("tests/test_other.py")
    assert canary.endswith("tests/test_alive.py::test_alive")
    code, out = _run(repo, capsys)
    assert code == 0, out
    assert out.count("1 passed") == 2


@pytest.mark.parametrize(
    "edit, cause",
    [
        (("smoke = -m smoke\n", ""), "docs/stack.ini [tiers] smoke is absent"),
        (
            ("test = {py} -m pytest -q\n", ""),
            "docs/stack.ini [product] test is absent or empty",
        ),
        (
            ("test = {py} -m pytest -q\n", "test =\n"),
            "docs/stack.ini [product] test is absent or empty",
        ),
    ],
    ids=["no-smoke-tier", "no-test-command", "empty-test-command"],
)
def test_a_stack_with_no_selector_and_no_smoke_tier_refuses_before_running(
    tmp_path, capsys, edit, cause
):
    """Implements: TC-728"""
    repo = _project(tmp_path, canary=None, selector="none", extra=CANARY_COMMAND)
    text = (repo / "docs" / "stack.ini").read_text(encoding="utf-8")
    (repo / "docs" / "stack.ini").write_text(text.replace(*edit), encoding="utf-8")
    (repo / "src" / "widget.py").write_text(WIDGET + "\nX = 1\n", encoding="utf-8")
    code, out = _refusal(repo, capsys)
    assert code == 2 and cause in out
    assert not (repo / "canary-ran").exists()


def test_the_step_runs_as_a_script_from_the_project_root(tmp_path):
    """Implements: TC-727"""
    repo = _project(tmp_path)
    proc = subprocess.run(
        [sys.executable, str(STEP.SCRIPTS / "iterate_checks.py"), "--print"],
        cwd=repo,
        capture_output=True,
        text=True,
    )
    assert proc.returncode == 0, proc.stderr
    assert json.loads(proc.stdout)["changed"] == []


def test_an_unavailable_comparison_base_widens_and_says_so(tmp_path, capsys):
    """Implements: TC-727"""
    repo = _project(tmp_path)
    _smoke_test(repo)
    plan = _plan(repo, capsys, "--base", "no-such-revision")
    assert plan["changed"] is None and plan["base"] is None
    assert plan["widen"] == "the comparison base is unavailable"
    assert [label for label, _argv in plan["runs"]] == ["smoke tier", "canary set"]
    code, out = _run(repo, capsys, "--base", "no-such-revision")
    assert "no merge base with 'no-such-revision'" in out
    assert "changed path(s) against an unavailable base" in out
    # A widened run, not a refusal before planning: both steps run and pass.
    _assert_wide_run(code, out, "the comparison base is unavailable")
