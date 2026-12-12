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
from duplicates import python_reader, readers
from duplicates import units as units_module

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

RENAMED_B = """import json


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
"""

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
    write_tree(tmp_path, {"a.py": RENAMED_A, "b.py": RENAMED_B, "c.py": RENAMED_C})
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

NEAR = """def {name}(rows, out):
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
"""


def test_similar_reports_a_near_identical_pair_and_not_an_unrelated_one(
    tmp_path,
):
    """One changed call name keeps the pair at or above 0.85; an unrelated
    function of the same size is not paired.

    Implements: TC-838
    """
    unrelated = """def other(items, limit):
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
"""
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

SIX_WAYS = """import json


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
"""

UNRELATED = """def tally(items, limit):
    seen = set()
    for item in items:
        seen.add(item.strip())
    return sorted(seen)[:limit]


def shout(words, sep):
    loud = [w.upper() for w in words]
    joined = sep.join(loud)
    return joined.center(40, "*")
"""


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
THREE_FEATURES = """def opener(path):
    handle = open(path, "r")
    content = handle
    return content


def reopener(path):
    stream = open(path, "r")
    if stream:
        return stream
    return stream
"""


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

LIBRARY_CALL = """import json


def load(path):
    with open(path, encoding="utf-8") as fh:
        data = json.load(fh)
    return data.get("name", "")


def read_name(path):
    handle = open(path, encoding="utf-8")
    loaded = json.load(handle)
    return loaded.get("name", "")
"""


def test_a_library_call_never_makes_a_local_function_a_wrapper(tmp_path):
    """`json.load(...)` is not a call of the local `load`, so the pair is
    reported.

    Implements: TC-840
    """
    write_tree(tmp_path, {"a.py": LIBRARY_CALL, "b.py": UNRELATED})
    data = report(tmp_path, "--mode", "behavior")
    assert pairs(data, "behavior") == [("a.py::load", "a.py::read_name")]


WRAPPERS = """import json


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
"""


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


NESTED = """import json


def outer(path):
    def inner(path):
        with open(path, encoding="utf-8") as fh:
            data = json.load(fh)
        return data.get("name", "")

    with open(path, encoding="utf-8") as fh:
        data = json.load(fh)
    return data.get("name", "")
"""

# The enclosing function is little more than the nested one, so the pair
# overlaps past the thresholds and only the nested filter keeps it out.
HOLDER = """import json


def outer(path):
    def inner(path):
        with open(path, encoding="utf-8") as fh:
            data = json.load(fh)
        return data.get("name", "")

    return inner
"""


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


# A wrapper is judged by where the call resolves, not by the bare name: the
# callee lives in b.py, and each caller below calls a function of its name.
CALLEE = """import json


def validate(path):
    handle = open(path, encoding="utf-8")
    loaded = json.load(handle)
    return loaded.get("name", "")
"""

CALLER = """import json
{imports}

def check(path):
    with open(path, encoding="utf-8") as fh:
        value = json.load(fh).get("name", "")
    return validate(path) or value
"""

OTHER_CLASS = """import json


class Checker:
    def validate(self, path):
        handle = open(path, encoding="utf-8")
        loaded = json.load(handle)
        return loaded.get("name", "")


class Runner:
    def run(self, path):
        with open(path, encoding="utf-8") as fh:
            value = json.load(fh).get("name", "")
        return self.validate(path) or value
"""


def behaviour_pairs_for(root, files):
    write_tree(root, dict(files, **{"c.py": UNRELATED}))
    return pairs(report(root, "--mode", "behavior"), "behavior")


def test_a_call_is_a_wrapper_only_where_it_resolves_to_the_callee(tmp_path):
    """A bare-name call makes a wrapper only of a function in the caller's
    own file or in the module it imports the name from; `self.f()` only of a
    method of the caller's own class. A same-named function elsewhere, or a
    same-named method of another class, still pairs.

    Implements: TC-840
    """
    elsewhere = CALLER.format(imports="from helpers import validate\n")
    found = behaviour_pairs_for(tmp_path / "e", {"a.py": elsewhere, "b.py": CALLEE})
    assert ("a.py::check", "b.py::validate") in found
    unimported = CALLER.format(imports="")
    found = behaviour_pairs_for(tmp_path / "u", {"a.py": unimported, "b.py": CALLEE})
    assert ("a.py::check", "b.py::validate") in found
    found = behaviour_pairs_for(tmp_path / "k", {"a.py": OTHER_CLASS})
    assert ("a.py::Checker.validate", "a.py::Runner.run") in found
    resolved = CALLER.format(imports="from b import validate\n")
    found = behaviour_pairs_for(tmp_path / "r", {"a.py": resolved, "b.py": CALLEE})
    assert ("a.py::check", "b.py::validate") not in found
    relative = CALLER.format(imports="from .b import validate as validate\n")
    found = behaviour_pairs_for(
        tmp_path / "p", {"pkg/a.py": relative, "pkg/b.py": CALLEE}
    )
    assert ("pkg/a.py::check", "pkg/b.py::validate") not in found


# --- the reader ---------------------------------------------------------------

FUNC = """def f(a):
    b = a + 1
    b = b * 2
    return b
"""


def test_a_form_feed_or_unicode_line_break_never_shifts_a_unit():
    """The reader counts lines as the parser does: a form feed, an
    information separator, NEL or a Unicode line separator is no line break,
    and CRLF or a lone CR is one. So a unit's line and its body digest hold,
    and an edit to its last line still changes the digest.

    Implements: TC-836
    """
    (plain,) = python_reader.read("a.py", FUNC)
    head = "x = 1\n\x0c\ns = 'caf e\x85'\n# a \x1c note\n"
    (unit,) = python_reader.read("a.py", head + FUNC)
    assert unit.line == 5 and unit.end_line == 8
    assert unit.digest == plain.digest
    edited = (head + FUNC).replace("    return b\n", "    return b + 0\n")
    assert python_reader.read("a.py", edited)[0].digest != unit.digest
    (crlf,) = python_reader.read("a.py", FUNC.replace("\n", "\r\n"))
    assert crlf.digest == plain.digest
    (lone,) = python_reader.read("a.py", "x = 1\ry = 2\n" + FUNC)
    assert lone.line == 3 and lone.digest == plain.digest


def test_a_unit_nested_too_deep_to_normalize_is_a_read_notice(tmp_path):
    """A file that parses but is too deeply nested to normalize is named in a
    notice and skipped; the rest of the tree is still reported, exit 0.

    Implements: TC-836
    """
    deep = "def deep(a):\n    b = " + " + ".join(["a"] * 1200) + "\n    return b\n"
    write_tree(
        tmp_path,
        {"a.py": FUNC, "b.py": FUNC.replace("def f", "def g"), "deep.py": deep},
    )
    data = report(tmp_path)
    assert groups(data, "identical") == [["a.py::f", "b.py::g"]]
    assert any("deep.py" in n for n in data["notices"]), data["notices"]


NESTED_DOCS = '''def outer(a):
    class Holder:
        """A nested class docstring."""
        value = 1
    def inner(b):
        """A nested function docstring
        over two lines."""
        return b
    return inner(a) + Holder.value
'''


def test_a_nested_scopes_docstring_adds_no_code_line_or_feature():
    """Docstrings of the functions and classes nested in a unit count toward
    neither its code lines (the lines a body node starts or ends on) nor its
    behaviour features.

    Implements: TC-836
    """
    outer = python_reader.read("a.py", NESTED_DOCS)[0]
    assert outer.qualname == "outer"
    assert outer.code_lines == 5, outer.code_lines
    assert not [f for f in outer.features if "docstring" in f], outer.features


STUB_LAST = '''def f(a):
    x = 1

    def g():
        """doc
        more
        """

    return x
'''


def test_a_nested_scope_ending_in_its_docstring_adds_no_code_line():
    """A nested stub whose body is only its docstring counts its `def` line
    alone, not the docstring's last line (round 2's finding).

    Implements: TC-836
    """
    unit = python_reader.read("a.py", STUB_LAST)[0]
    assert unit.qualname == "f"
    assert unit.code_lines == 3, unit.code_lines


def test_the_test_tag_is_the_readers_own_predicate(tmp_path, monkeypatch):
    """Each reader says which of its paths are tests; the default knows
    `tests`/`test` directories and `test_*`/`*_test` names, and the Python
    reader adds `conftest.py`. A reader with its own rule tags its units by it.

    Implements: TC-836
    """
    base = units_module.Reader()
    assert base.is_test("tests/x.js") and base.is_test("pkg/test_x.go")
    assert base.is_test("pkg/x_test.go") and not base.is_test("pkg/conftest.py")
    assert python_reader.READER.is_test("pkg/conftest.py")
    assert not python_reader.READER.is_test("pkg/contest.py")

    class SpecReader(units_module.Reader):
        family = "spec"
        extensions = (".fake",)

        def read(self, rel, text):
            return python_reader.read(rel, text)

        def blank(self, text):
            return python_reader.blank(text)

        def is_test(self, rel):
            return rel.endswith(".spec.fake")

    monkeypatch.setattr(readers, "READERS", readers.READERS + (SpecReader(),))
    write_tree(
        tmp_path,
        {"x.spec.fake": FUNC, "y.spec.fake": FUNC.replace("def f", "def g")},
    )
    data = report(tmp_path, "--mode", "identical")
    assert [f["test"] for f in data["findings"]] == [True]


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
