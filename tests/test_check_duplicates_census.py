"""The standing duplication census, now the duplicate finder's `--census`
(WI-507, re-cut by WI-1152).

WARN-ONLY FOREVER, by the D-7 ruling this reactivates a narrower half of:
never gates, not even under --strict. The reading is the finder's identical
mode over the kit's script tree, counted as groups, redundant copies and
redundant lines against `docs/stack.ini` `[dupes-census]`. Fixtures build
tiny synthetic `project-trajectory/scripts/` trees so the tests never depend
on this repo's own live population (which drifts every commit).

Implements: TC-190
"""

import pytest
from conftest import ROOT, SCRIPTS, load_script, run_py

pytestmark = pytest.mark.smoke

DUPE_FN = """
def {name}():
    a = 1
    b = 2
    c = 3
    return a + b + c
"""

# The same function with its locals renamed: one identical class with the
# first spelling, which the retired body hash did not see.
RENAMED_FN = """
def {name}():
    x = 1
    y = 2
    z = 3
    return x + y + z
"""

UNIQUE_FN = """
def solo():
    return 42
"""


def make_scripts_repo(root, files):
    """`files`: {relative_path: source}, rooted under project-trajectory/scripts/."""
    base = root / "project-trajectory" / "scripts"
    base.mkdir(parents=True, exist_ok=True)
    for rel, src in files.items():
        path = base / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(src, encoding="utf-8")
    return root


def stamp_baseline(root, groups, copies, lines):
    (root / "docs").mkdir(parents=True, exist_ok=True)
    (root / "docs" / "stack.ini").write_text(
        "[dupes-census]\ngroups = {}\ncopies = {}\nlines = {}\n".format(
            groups, copies, lines
        ),
        encoding="utf-8",
    )


def census(root, *args):
    return run_py(
        [SCRIPTS / "check_duplicates.py", "--root", ".", "--census", *args], cwd=root
    )


def test_no_baseline_reports_the_reading_and_passes(tmp_path):
    """Unstamped: the bare reading, exit 0."""
    make_scripts_repo(
        tmp_path, {"a.py": DUPE_FN.format(name="f1"), "b.py": DUPE_FN.format(name="f2")}
    )
    proc = census(tmp_path)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "no baseline stamped" in proc.stdout
    assert "1 group(s) / 1 redundant copy/copies / 5 redundant line(s)" in proc.stdout


def test_unchanged_reading_passes_ok(tmp_path):
    make_scripts_repo(
        tmp_path, {"a.py": DUPE_FN.format(name="f1"), "b.py": DUPE_FN.format(name="f2")}
    )
    stamp_baseline(tmp_path, groups=1, copies=1, lines=5)
    proc = census(tmp_path)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "OK" in proc.stdout
    assert "unchanged from baseline" in proc.stdout


def test_a_regression_warns_but_never_gates_even_under_strict(tmp_path):
    make_scripts_repo(
        tmp_path,
        {
            "a.py": DUPE_FN.format(name="f1"),
            "b.py": DUPE_FN.format(name="f2"),
            "c.py": DUPE_FN.format(name="f3"),
        },
    )
    stamp_baseline(tmp_path, groups=1, copies=1, lines=5)
    for extra in ((), ("--strict",)):
        proc = census(tmp_path, *extra)
        assert proc.returncode == 0, "never a gate, even under --strict"
        assert "WARN" in proc.stderr
        assert "duplication grew" in proc.stderr


def test_an_improvement_asks_for_a_downward_restamp(tmp_path):
    make_scripts_repo(tmp_path, {"a.py": UNIQUE_FN})
    stamp_baseline(tmp_path, groups=1, copies=1, lines=5)
    proc = census(tmp_path)
    assert proc.returncode == 0
    assert "the census improved" in proc.stderr
    assert "Re-stamp" in proc.stderr


def test_no_scripts_dir_is_vacuously_ok(tmp_path):
    (tmp_path / "docs").mkdir()
    proc = census(tmp_path)
    assert proc.returncode == 0
    assert "OK" in proc.stdout


SHORT_FN = """
def {name}():
    a = 1
    return a
"""


def test_the_census_counts_the_identical_modes_classes(tmp_path):
    """A renamed copy is in the class; a body of two code lines is not a
    unit, so it makes no class.

    Implements: TC-190
    """
    make_scripts_repo(
        tmp_path,
        {
            "a.py": DUPE_FN.format(name="f1"),
            "b.py": RENAMED_FN.format(name="f2"),
            "c.py": SHORT_FN.format(name="s1"),
            "d.py": SHORT_FN.format(name="s2"),
        },
    )
    proc = census(tmp_path)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "1 group(s) / 1 redundant copy/copies / 5 redundant line(s)" in proc.stdout


def test_a_bytecode_cache_directory_is_not_walked(tmp_path):
    """A duplicated function under a bytecode cache directory of the script
    tree is not read.

    Implements: TC-190
    """
    make_scripts_repo(tmp_path, {"a.py": UNIQUE_FN})
    cache = tmp_path / "project-trajectory" / "scripts" / "__pycache__"
    cache.mkdir()
    (cache / "x.py").write_text(DUPE_FN.format(name="f1"), encoding="utf-8")
    (cache / "y.py").write_text(DUPE_FN.format(name="f2"), encoding="utf-8")
    proc = census(tmp_path)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "0 group(s)" in proc.stdout


def test_this_repository_runs_the_census_as_a_product_step_from_impl():
    """This repository's stack profile wires the census as a declared step of
    the product layer from DevStg-Impl, running the finder's census without
    the strict flag.

    Implements: TC-190
    """
    check = load_script("check")
    profile = check.load_profile(ROOT / "docs" / "stack.ini")
    steps = {s[0]: s for s in check.extra_steps(profile, {"py": "python"})}
    _name, _requires, cmd, threshold, layer = steps["dupes-census"]
    assert layer == "product"
    assert threshold == "DevStg-Impl"
    assert any(part.endswith("check_duplicates.py") for part in cmd), cmd
    assert "--census" in cmd
    assert "--strict" not in cmd
