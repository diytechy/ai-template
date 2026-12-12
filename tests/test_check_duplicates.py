"""The duplicate finder's units and modes (WI-1152).

Each test builds a tiny tree in a temporary directory and runs the finder's
command in process, reading its JSON report, so no test depends on this
repository's own population (which drifts every commit). The files the finder
declares (rules, reviewed), its scope and its census are
`test_check_duplicates_declared.py`.

Implements: TC-836, TC-837, TC-838, TC-839, TC-840
"""

import contextlib
import io
import json

import pytest
from conftest import load_script

pytestmark = pytest.mark.smoke


def write_tree(root, files):
    for rel, text in files.items():
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    return root


def run_finder(root, *args):
    """`(exit code, stdout)` of one in-process run of the command."""
    mod = load_script("check_duplicates")
    out = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
        code = mod.main(["--root", str(root), *args])
    return code, out.getvalue()


def report(root, *args):
    code, out = run_finder(root, "--format", "json", *args)
    assert code == 0, out
    return json.loads(out)


def pairs(data, mode):
    return sorted(
        tuple(sorted(f["members"])) for f in data["findings"] if f["mode"] == mode
    )


def groups(data, mode):
    return sorted(sorted(f["members"]) for f in data["findings"] if f["mode"] == mode)


# --- identical ----------------------------------------------------------------

RENAMED_A = '''import json


def first(path, limit: int = 3) -> list:
    """The first spelling."""
    import json as js
    out: list = []
    for item in js.loads(path):
        try:
            out.append(item["k"])
        except KeyError as err:
            out.append(str(err))
    match path:
        case {"k": value, **rest}:
            out.append((value, rest))
    return [x for x in out if x][:limit]
'''

RENAMED_B = '''import json


def second(source, cap=3):
    # a comment the first spelling does not have
    import json as j
    res = []
    for el in j.loads(source):
        try:
            res.append(el["k"])
        except KeyError as e:
            res.append(str(e))
    match source:
        case {"k": v, **others}:
            res.append((v, others))
    return [y for y in res if y][:cap]
'''

# The first spelling with one constant changed: a different function.
RENAMED_C = RENAMED_A.replace('item["k"]', 'item["j"]').replace("first", "third")


def test_identical_matches_through_renamed_locals_docstrings_and_annotations(
    tmp_path,
):
    """Parameters, assigned names, loop and comprehension targets, an except
    capture, a match capture, a mapping pattern's `**rest` and an import alias
    are renamed in order of first use; docstrings, comments and annotations
    are dropped. A changed constant is a different function.

    Implements: TC-837
    """
    write_tree(
        tmp_path, {"a.py": RENAMED_A, "b.py": RENAMED_B, "c.py": RENAMED_C}
    )
    data = report(tmp_path, "--mode", "identical")
    assert groups(data, "identical") == [["a.py::first", "b.py::second"]]


REST_A = """def m1(d):
    match d:
        case {"k": v, **rest}:
            return rest
    return None
"""

REST_B = REST_A.replace("m1", "m2").replace("rest", "extra")


def test_a_mapping_patterns_rest_capture_is_a_renamed_local(tmp_path):
    """Two functions that differ only in a mapping pattern's `**rest` name.

    Implements: TC-837
    """
    write_tree(tmp_path, {"a.py": REST_A, "b.py": REST_B})
    data = report(tmp_path, "--mode", "identical")
    assert groups(data, "identical") == [["a.py::m1", "b.py::m2"]]


SHORT = """def {name}(a):
    b = a + 1
    return b
"""


def test_a_body_under_three_code_lines_is_not_compared(tmp_path):
    """Two identical two-line bodies are not units; the same bodies with a
    third line are.

    Implements: TC-836
    """
    write_tree(
        tmp_path,
        {"a.py": SHORT.format(name="f"), "b.py": SHORT.format(name="g")},
    )
    assert report(tmp_path)["findings"] == []
    longer = SHORT.replace("    return b", "    b = b * 2\n    return b")
    write_tree(
        tmp_path,
        {"a.py": longer.format(name="f"), "b.py": longer.format(name="g")},
    )
    assert groups(report(tmp_path), "identical") == [["a.py::f", "b.py::g"]]


METHODS = """class Box:
    def put(self, item):
        self.items.append(item)
        self.count += 1
        return self

    def outer(self, x):
        def helper(y):
            z = y * 2
            z += 1
            return z
        return helper(x)
"""


def test_units_are_named_by_qualified_name_and_nested_functions_count(tmp_path):
    """A method is `Class.method` and a nested function `outer.inner`.

    Implements: TC-836
    """
    twin = METHODS.replace("Box", "Crate")
    write_tree(tmp_path, {"a.py": METHODS, "b.py": twin})
    data = report(tmp_path, "--mode", "identical")
    assert groups(data, "identical") == [
        ["a.py::Box.outer", "b.py::Crate.outer"],
        ["a.py::Box.outer.helper", "b.py::Crate.outer.helper"],
        ["a.py::Box.put", "b.py::Crate.put"],
    ]


def test_a_file_that_fails_to_parse_is_a_notice_and_is_skipped(tmp_path):
    """A syntax error, or bytes that are not UTF-8, is named and the rest of
    the tree is still read.

    Implements: TC-836
    """
    longer = SHORT.replace("    return b", "    b = b * 2\n    return b")
    write_tree(
        tmp_path,
        {
            "a.py": longer.format(name="f"),
            "b.py": longer.format(name="g"),
            "broken.py": "def f(:\n    pass\n",
        },
    )
    (tmp_path / "latin.py").write_bytes(b"x = '\xe9'\n")
    data = report(tmp_path)
    assert groups(data, "identical") == [["a.py::f", "b.py::g"]]
    notices = " ".join(data["notices"])
    assert "broken.py" in notices
    assert "latin.py" in notices


def test_a_cache_or_hidden_directory_is_not_walked(tmp_path):
    """`__pycache__` and dot-directories hold no units.

    Implements: TC-836
    """
    longer = SHORT.replace("    return b", "    b = b * 2\n    return b")
    write_tree(
        tmp_path,
        {
            "__pycache__/a.py": longer.format(name="f"),
            ".venv/b.py": longer.format(name="g"),
            "c.py": longer.format(name="h"),
        },
    )
    assert report(tmp_path)["findings"] == []


# --- similar ------------------------------------------------------------------

NEAR = '''def {name}(rows, out):
    total = 0
    for row in rows:
        if row.get("kind") == "x":
            total += row["n"] * 2
        elif row.get("kind") == "y":
            total -= row["n"]
        else:
            out.append(row)
    names = {call}(r["name"] for r in out)
    report = {{"total": total, "names": names, "count": len(names)}}
    return report
'''


def test_similar_reports_a_near_identical_pair_and_not_an_unrelated_one(
    tmp_path,
):
    """One changed call name keeps the pair at or above 0.85; an unrelated
    function of the same size is not paired.

    Implements: TC-838
    """
    unrelated = '''def other(items, limit):
    seen = set()
    picked = []
    for item in items:
        key = item.strip().lower()
        if key and key not in seen:
            seen.add(key)
            picked.append(key)
        if len(picked) >= limit:
            break
    return ", ".join(picked)
'''
    write_tree(
        tmp_path,
        {
            "a.py": NEAR.format(name="build", call="sorted"),
            "b.py": NEAR.format(name="compose", call="list"),
            "c.py": unrelated,
        },
    )
    data = report(tmp_path)
    assert groups(data, "identical") == []
    assert pairs(data, "similar") == [("a.py::build", "b.py::compose")]
    (finding,) = [f for f in data["findings"] if f["mode"] == "similar"]
    assert finding["score"] >= 0.85


def test_a_unit_under_thirty_tokens_is_not_paired_by_similar(tmp_path):
    """Short units take no part in the similar mode.

    Implements: TC-838
    """
    small = """def {name}(a, b):
    c = a + b
    d = c * {k}
    return d - a
"""
    write_tree(
        tmp_path,
        {"a.py": small.format(name="f", k=2), "b.py": small.format(name="g", k=3)},
    )
    assert pairs(report(tmp_path, "--mode", "similar"), "similar") == []


# --- behaviour ----------------------------------------------------------------

SIX_WAYS = '''import json


def v1(path):
    with open(path, encoding="utf-8") as fh:
        data = json.load(fh)
    return data.get("name", "")


def v2(path):
    data = json.load(open(path, encoding="utf-8"))
    name = data.get("name", "")
    return name


def v3(path):
    with open(path, encoding="utf-8") as fh:
        result = json.load(fh).get("name", "")
    return result


def v4(path):
    handle = open(path, encoding="utf-8")
    loaded = json.load(handle)
    return loaded.get("name", "")


def v5(path):
    data = {}
    with open(path, encoding="utf-8") as stream:
        data = json.load(stream)
    return data.get("name", "")


def v6(path):
    if path:
        with open(path, encoding="utf-8") as fh:
            return json.load(fh).get("name", "")
    return ""
'''

UNRELATED = '''def tally(items, limit):
    seen = set()
    for item in items:
        seen.add(item.strip())
    return sorted(seen)[:limit]


def shout(words, sep):
    loud = [w.upper() for w in words]
    joined = sep.join(loud)
    return joined.center(40, "*")
'''


def test_a_six_way_behaviour_clone_gives_fifteen_pairs(tmp_path):
    """Six functions written differently that do one job pair two by two.

    Implements: TC-839
    """
    write_tree(tmp_path, {"read.py": SIX_WAYS, "other.py": UNRELATED})
    data = report(tmp_path, "--mode", "behavior")
    found = pairs(data, "behavior")
    assert len(found) == 15, found
    assert {m for pair in found for m in pair} == {
        "read.py::v{}".format(i) for i in range(1, 7)
    }


# Three features each (the parameter, the call, the constant), the same three:
# a perfect overlap the four-feature floor keeps out.
THREE_FEATURES = '''def opener(path):
    handle = open(path, "r")
    content = handle
    return content


def reopener(path):
    stream = open(path, "r")
    if stream:
        return stream
    return stream
'''


def one_shared(name, param, attr, const):
    """Four features, one of them (forty calls of `emit`) shared and heavy."""
    calls = "".join("    emit({})\n".format(param) for _ in range(40))
    return "def {}({}):\n{}    return {}.{} + {}\n".format(
        name, param, calls, param, attr, const
    )


def test_behaviour_needs_four_features_and_two_shared(tmp_path):
    """Units of three features overlapping wholly take no part; units of four
    sharing only one, weighted past the threshold by its count, are no pair.

    Implements: TC-839
    """
    write_tree(tmp_path, {"a.py": THREE_FEATURES})
    assert pairs(report(tmp_path, "--mode", "behavior"), "behavior") == []
    write_tree(
        tmp_path / "second",
        {
            "a.py": one_shared("left", "p", "alpha", 1),
            "b.py": one_shared("right", "q", "beta", 2),
        },
    )
    assert pairs(report(tmp_path / "second", "--mode", "behavior"), "behavior") == []


def test_the_join_finds_every_pair_an_exhaustive_comparison_finds():
    """The prefix-filtered join, over seeded random weighted vectors at three
    thresholds, returns exactly the pairs comparing every pair returns.

    Implements: TC-839
    """
    import random

    from conftest import SCRIPTS

    join = load_script("join", SCRIPTS / "duplicates")
    rng = random.Random(1152)
    vectors = []
    for _ in range(60):
        size = rng.randint(1, 8)
        vectors.append(
            {rng.randrange(14): rng.choice((0.5, 1.0, 2.0, 3.5)) for _ in range(size)}
        )
    # Near copies, so the high threshold has pairs to find too.
    for vector in vectors[:15]:
        copy = dict(vector)
        copy[rng.choice(sorted(copy))] += 0.5
        vectors.append(copy)
    for threshold in (0.3, 0.6, 0.85):
        expected = {
            (i, j)
            for i in range(len(vectors))
            for j in range(i + 1, len(vectors))
            if join.score(vectors[i], vectors[j]) >= threshold - join.EPSILON
        }
        found = {(i, j) for i, j, _ in join.self_join(vectors, threshold)}
        assert expected, threshold
        assert found == expected, threshold


# --- filters ------------------------------------------------------------------

LIBRARY_CALL = '''import json


def load(path):
    with open(path, encoding="utf-8") as fh:
        data = json.load(fh)
    return data.get("name", "")


def read_name(path):
    handle = open(path, encoding="utf-8")
    loaded = json.load(handle)
    return loaded.get("name", "")
'''


def test_a_library_call_never_makes_a_local_function_a_wrapper(tmp_path):
    """`json.load(...)` is not a call of the local `load`, so the pair is
    reported.

    Implements: TC-840
    """
    write_tree(tmp_path, {"a.py": LIBRARY_CALL, "b.py": UNRELATED})
    data = report(tmp_path, "--mode", "behavior")
    assert pairs(data, "behavior") == [("a.py::load", "a.py::read_name")]


WRAPPERS = '''import json


def read_name(path):
    handle = open(path, encoding="utf-8")
    loaded = json.load(handle)
    return loaded.get("name", "")


def read_name_again(path):
    with open(path, encoding="utf-8") as fh:
        value = json.load(fh).get("name", "")
    return read_name(path) or value


class Reader:
    def read(self, path):
        handle = open(path, encoding="utf-8")
        loaded = json.load(handle)
        return loaded.get("name", "")

    def read_twice(self, path):
        with open(path, encoding="utf-8") as fh:
            value = json.load(fh).get("name", "")
        return self.read(path) or value
'''


def test_a_direct_call_pair_is_a_wrapper_and_is_skipped(tmp_path):
    """`f()` and `self.f()` make the caller a wrapper of the callee; the
    other pairs stand.

    Implements: TC-840
    """
    write_tree(tmp_path, {"a.py": WRAPPERS, "b.py": UNRELATED})
    found = pairs(report(tmp_path, "--mode", "behavior"), "behavior")
    assert ("a.py::read_name", "a.py::read_name_again") not in found
    assert ("a.py::Reader.read", "a.py::Reader.read_twice") not in found
    assert ("a.py::Reader.read", "a.py::read_name") in found


NESTED = '''import json


def outer(path):
    def inner(path):
        with open(path, encoding="utf-8") as fh:
            data = json.load(fh)
        return data.get("name", "")

    with open(path, encoding="utf-8") as fh:
        data = json.load(fh)
    return data.get("name", "")
'''

# The enclosing function is little more than the nested one, so the pair
# overlaps past the thresholds and only the nested filter keeps it out.
HOLDER = '''import json


def outer(path):
    def inner(path):
        with open(path, encoding="utf-8") as fh:
            data = json.load(fh)
        return data.get("name", "")

    return inner
'''


def test_a_nested_pair_is_skipped(tmp_path):
    """A unit is never paired with a unit inside it.

    Implements: TC-840
    """
    write_tree(tmp_path, {"a.py": NESTED, "b.py": UNRELATED})
    assert pairs(report(tmp_path), "behavior") == []
    assert pairs(report(tmp_path), "similar") == []
    write_tree(tmp_path, {"a.py": HOLDER})
    data = report(tmp_path)
    assert [f for f in data["findings"] if f["mode"] != "identical"] == []


def test_a_looser_mode_never_repeats_a_stricter_modes_pair(tmp_path):
    """An identical pair is one finding, not three.

    Implements: TC-840
    """
    write_tree(
        tmp_path,
        {
            "a.py": NEAR.format(name="build", call="sorted"),
            "b.py": NEAR.format(name="compose", call="sorted"),
        },
    )
    data = report(tmp_path)
    assert [f["mode"] for f in data["findings"]] == ["identical"]
    # Each looser mode alone still finds it.
    assert pairs(report(tmp_path, "--mode", "similar"), "similar") == [
        ("a.py::build", "b.py::compose")
    ]


# --- output -------------------------------------------------------------------


def test_every_format_reports_and_exits_0(tmp_path):
    """Text, JSON and Markdown each carry the finding; a test-only finding is
    tagged and listed last.

    Implements: TC-836
    """
    longer = SHORT.replace("    return b", "    b = b * 2\n    return b")
    write_tree(
        tmp_path,
        {
            "a.py": longer.format(name="f"),
            "b.py": longer.format(name="g"),
            "tests/test_x.py": RENAMED_A,
            "tests/test_y.py": RENAMED_B,
        },
    )
    code, text = run_finder(tmp_path)
    assert code == 0
    assert "a.py::f" in text and "b.py::g" in text
    code, md = run_finder(tmp_path, "--format", "md")
    assert code == 0
    assert md.lstrip().startswith("#") and "a.py::f" in md
    data = report(tmp_path, "--mode", "identical")
    tags = [f["test"] for f in data["findings"]]
    assert tags == sorted(tags), tags
    assert tags[0] is False and tags[-1] is True
