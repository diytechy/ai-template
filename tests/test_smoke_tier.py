"""WI-1113 — the meta suite's opt-in smoke tier stays honest.

This suite tiers its tests as the shipped template does: a test runs in the
smoke tier only when its module carries the module-level smoke mark, and an
unmarked test runs in the full tier (the marking rule is stated beside the
marker, in the root pytest.ini). `smoke_tier_for` reads a module's mark
statically, which is what the evidence-join guard binds its tier function to,
so these guard the ways that reading could go false: an unmarked module read
as smoke, a mark form the reader misses, a heavy module marked smoke, a smoke
mark below module level (which the path-granular reading cannot see), and a
collection hook that tiers tests behind their modules' backs.
"""

import ast
from types import SimpleNamespace

import pytest
from conftest import CANARY, ROOT, pytest_collection_modifyitems, smoke_tier_for

pytestmark = pytest.mark.smoke

TESTS = ROOT / "tests"
SMOKE = "pytest.mark.smoke"
HEAVY_FIXTURES = frozenset({"scaffold", "hooked_checkout", "claimed_lane"})


def _test_modules():
    modules = sorted(TESTS.glob("test_*.py"))
    assert len(modules) > 100, "vacuous: the suite's modules are gone"
    return modules


def _write(directory, stem, text):
    (directory / (stem + ".py")).write_text(text, encoding="utf-8")
    return stem


def test_unmarked_module_defaults_to_full_tier(tmp_path):
    # Opt-in, deny by default: a module nobody marked runs in the full tier,
    # never the smoke tier. The named modules drive scaffolds, hooks and the
    # generator as subprocesses; a brand-new module carries no mark at all.
    for stem in ("test_bootstrap", "test_gen_trajectory", "test_pre_push_hook"):
        assert smoke_tier_for(stem) == "full", stem
    stems = sorted(p.stem for p in TESTS.glob("test_traj_*.py"))
    assert stems, "vacuous: the generator's split modules are gone"
    for stem in stems:
        assert smoke_tier_for(stem) == "full", stem
    new = _write(tmp_path, "test_brand_new", "def test_x():\n    pass\n")
    assert smoke_tier_for(new, tmp_path) == "full"


def test_smoke_mark_reader_handles_single_list_tuple_and_unmarked(tmp_path):
    marked = {
        "test_single": "import pytest\n\npytestmark = pytest.mark.smoke\n",
        "test_list": (
            "import pytest\n\n"
            'pytestmark = [pytest.mark.usefixtures("x"), pytest.mark.smoke]\n'
        ),
        "test_tuple": (
            "import pytest\n\n"
            'pytestmark = (pytest.mark.usefixtures("x"), pytest.mark.smoke)\n'
        ),
    }
    unmarked = {
        "test_plain": "def test_x():\n    pass\n",
        "test_other_mark": (
            'import pytest\n\npytestmark = pytest.mark.usefixtures("x")\n'
        ),
        "test_commented": "import pytest\n\n# pytestmark = pytest.mark.smoke\n",
        "test_per_test": (
            "import pytest\n\n\n@pytest.mark.smoke\ndef test_x():\n    pass\n"
        ),
        "test_nested": (
            "import pytest\n\n\nclass TestX:\n    pytestmark = pytest.mark.smoke\n"
        ),
    }
    for stem, text in marked.items():
        assert smoke_tier_for(_write(tmp_path, stem, text), tmp_path) == "smoke", stem
    for stem, text in unmarked.items():
        assert smoke_tier_for(_write(tmp_path, stem, text), tmp_path) == "full", stem
    assert smoke_tier_for("test_missing", tmp_path) == "full"


def test_every_smoke_marked_module_has_no_heavy_fixture():
    # The marking rule's "light", as far as it reads statically: no test in a
    # smoke-marked module takes a heavy fixture, and none of the generator's
    # split modules (each drives the generator as a subprocess) is marked.
    marked = [p for p in _test_modules() if smoke_tier_for(p.stem) == "smoke"]
    assert marked, "vacuous: no module is marked smoke"
    heavy = []
    for path in marked:
        assert not path.stem.startswith("test_traj_"), path.name
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                args = node.args.posonlyargs + node.args.args + node.args.kwonlyargs
                taken = sorted(HEAVY_FIXTURES & {a.arg for a in args})
                if taken:
                    heavy.append("{}::{} takes {}".format(path.name, node.name, taken))
    assert not heavy, heavy


def test_smoke_marks_are_module_level_so_path_tiering_stays_exact():
    # The evidence-join guard tiers a path by its module's mark. A smoke mark
    # anywhere else in an unmarked module (a decorator, a parametrized case's
    # marks, a class's own mark) would run part of it in the smoke tier while
    # the path reads full, so it is refused outright.
    stray = []
    for path in _test_modules():
        if smoke_tier_for(path.stem) == "smoke":
            continue
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            if isinstance(node, ast.Attribute) and ast.unparse(node) == SMOKE:
                stray.append("{}:{}".format(path.name, node.lineno))
    assert not stray, stray


def test_collection_hook_adds_only_canary_never_a_tier_marker():
    # Tiers are the modules' own marks: the collection hook adds the canary
    # mark to a listed node and nothing to any other, so no test is tiered
    # behind its module's back.
    assert CANARY, "vacuous: the canary list is empty"

    def item(nodeid):
        marks = []
        return SimpleNamespace(nodeid=nodeid, marks=marks, add_marker=marks.append)

    listed = item(sorted(CANARY)[0])
    unlisted = item("tests/test_brand_new.py::test_x")
    pytest_collection_modifyitems(None, [listed, unlisted])
    assert listed.marks == ["canary"]
    assert unlisted.marks == []
