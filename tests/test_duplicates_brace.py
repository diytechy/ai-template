"""The duplicate finder's brace-language readers (WI-1153): JS/TS, C#,
Java, Kotlin, Go, Rust and C/C++.

For each family, a copy that renames the function and its locals matches,
and one that changes an operator or a constant does not. Then each construct
the effort doc lists is read correctly: regex literals, nested template
literals, Rust raw strings and macros, C `void` functions, C++ `Foo::Bar`
and initializer lists, generic methods, object-literal members, typed and
defaulted arrow functions, and statements written without semicolons.
"""

import pytest
from duplicates import brace_reader, readers
from test_check_duplicates import report, write_tree

pytestmark = pytest.mark.smoke


def units_of(rel, text):
    reader = readers.reader_for(rel)
    assert reader is not None, rel
    return {u.qualname: u for u in reader.read(rel, text)}


def fill(template, **values):
    for name, value in values.items():
        template = template.replace("<{}>".format(name), value)
    return template


BASE = {"F": "total", "A": "items", "B": "sum", "C": "item", "OP": "+", "K": "2"}
VARIANTS = {
    "renamed": dict(BASE, F="grand", A="list", B="acc", C="x"),
    "operator": dict(BASE, OP="-"),
    "constant": dict(BASE, K="3"),
}

# One function per family, its name, its locals, one operator and one
# constant left as placeholders.
FAMILIES = {
    "f.js": """function <F>(<A>) {
  let <B> = 0;
  for (const <C> of <A>) {
    <B> <OP>= <C>.price * <K>;
  }
  return <B>;
}
""",
    "f.ts": """function <F>(<A>: Item[]): number {
  let <B> = 0
  for (const <C> of <A>) {
    <B> <OP>= <C>.price * <K>
  }
  return <B>
}
""",
    "f.cs": """class Shop {
    public int <F>(List<Item> <A>) {
        int <B> = 0;
        foreach (var <C> in <A>) {
            <B> <OP>= <C>.Price * <K>;
        }
        return <B>;
    }
}
""",
    "f.java": """class Shop {
    int <F>(List<Item> <A>) {
        int <B> = 0;
        for (Item <C> : <A>) {
            <B> <OP>= <C>.price * <K>;
        }
        return <B>;
    }
}
""",
    "f.kt": """fun <F>(<A>: List<Item>): Int {
    var <B> = 0
    for (<C> in <A>) {
        <B> <OP>= <C>.price * <K>
    }
    return <B>
}
""",
    "f.go": """func <F>(<A> []Item) int {
	<B> := 0
	for _, <C> := range <A> {
		<B> <OP>= <C>.Price * <K>
	}
	return <B>
}
""",
    "f.rs": """fn <F>(<A>: &[Item]) -> u32 {
    let mut <B> = 0;
    for <C> in <A> {
        <B> <OP>= <C>.price * <K>;
    }
    <B>
}
""",
    "f.cpp": """int <F>(const struct row *<A>, int n) {
    int <B> = 0;
    for (int <C> = 0; <C> < n; <C>++) {
        <B> <OP>= <A>[<C>].price * <K>;
    }
    return <B>;
}
""",
}


def keyed(rel, values):
    """The one unit read from the family's template filled with `values`."""
    found = units_of(rel, fill(FAMILIES[rel], **values))
    assert len(found) == 1, sorted(found)
    return next(iter(found.values()))


@pytest.mark.parametrize("rel", sorted(FAMILIES))
def test_a_renamed_copy_matches_and_a_changed_operator_or_constant_does_not(rel):
    """A renamed copy of a family's function has its key; a changed operator or
    constant does not.

    Implements: TC-791
    """
    base = keyed(rel, BASE)
    assert base.compared
    assert keyed(rel, VARIANTS["renamed"]).key == base.key
    assert keyed(rel, VARIANTS["operator"]).key != base.key
    assert keyed(rel, VARIANTS["constant"]).key != base.key


def test_js_and_ts_copies_are_one_family_and_reported_identical(tmp_path):
    """A JavaScript and a TypeScript copy are one family's identical pair.

    Implements: TC-791
    """
    write_tree(
        tmp_path,
        {
            "a.js": fill(FAMILIES["f.js"], **BASE),
            "b.ts": fill(FAMILIES["f.js"], **VARIANTS["renamed"]),
            "c.go": fill(FAMILIES["f.go"], **BASE),
            "d.go": fill(FAMILIES["f.go"], **VARIANTS["renamed"]),
        },
    )
    found = sorted(
        sorted(f["members"])
        for f in report(tmp_path, "--mode", "identical")["findings"]
    )
    assert found == [["a.js::total", "b.ts::grand"], ["c.go::total", "d.go::grand"]]


# --- the constructs -----------------------------------------------------------


REGEX = r"""function clean(text) {
  const quote = /["'}{]+/g;
  const ratio = text.length / 2 / 3;
  return text.replace(quote, "").slice(ratio);
}
function after(x) {
  return x;
}
"""


def test_a_regex_literal_holding_quotes_and_braces_is_read():
    """A regular expression literal's quotes and braces are text; a division
    is not a regular expression.

    Implements: TC-792
    """
    found = units_of("r.js", REGEX)
    assert sorted(found) == ["after", "clean"]
    assert (found["clean"].line, found["clean"].end_line) == (1, 5)
    assert "const:/[\"'}{]+/g" in found["clean"].features


TEMPLATE = """function label(item) {
  const text = `a ${ `b ${ {k: item.name}.k } }` } ${ `}` }`;
  return text.trim();
}
function after(x) {
  return x;
}
"""


def test_a_nested_template_literal_is_read_to_its_end():
    """A template literal nested in a template's `${...}` is read to its end.

    Implements: TC-792
    """
    found = units_of("t.ts", TEMPLATE)
    assert sorted(found) == ["after", "label"]
    assert (found["label"].line, found["label"].end_line) == (1, 4)
    assert "attr:name" in found["label"].features


RUST = """macro_rules! twice {
    ($e:expr) => { { $e; $e } };
}
fn quoted(name: &str) -> String {
    let raw = r#"a "quoted" } brace"#;
    let c = '}';
    println!("{} {}", raw, c);
    format!("{}{}", raw, name)
}
fn borrow<'a>(x: &'a str) -> &'a str {
    x
}
"""


def test_rust_raw_strings_char_literals_and_macros_are_read():
    """A Rust raw string, a character literal and a macro are read; a macro
    definition is not a unit.

    Implements: TC-792
    """
    found = units_of("m.rs", RUST)
    assert sorted(found) == ["borrow", "quoted"]
    assert (found["quoted"].line, found["quoted"].end_line) == (4, 9)
    assert found["quoted"].features["call:println"] == 1
    assert found["quoted"].features["call:format"] == 1


CPP = """#include <stdio.h>
void reset(void) {
    count = 0;
}
Foo::Foo(int a) : a_(a), b_{a} {
    init();
}
int Foo::Bar() const noexcept {
    return a_;
}
"""


def test_c_void_functions_cpp_qualified_names_and_initializer_lists():
    """C `void` functions, C++ `Foo::Bar` and an initializer list.

    Implements: TC-792
    """
    found = units_of("c.cpp", CPP)
    assert sorted(found) == ["Foo.Bar", "Foo.Foo", "reset"]
    assert (found["Foo.Foo"].line, found["Foo.Foo"].end_line) == (5, 7)
    assert found["Foo.Foo"].features["call:init"] == 1
    assert found["Foo.Bar"].is_method


JSX = """function Card({ title, items }) {
  return (
    <div className="card" data-x='a'>
      <h1>{title}</h1>
      Don't "quote" // no comment {/* a comment */}
      {items.map((item) => <Item key={item.id} {...item} />)}
      <>
        <p>{`a ${title}`}</p>
      </>
    </div>
  );
}
const after = (x) => {
  return x < 2 ? <b>small</b> : x / 2;
};
"""

TSX = """const first = <T,>(xs: T[]): T => {
  return xs[0];
};
function View(props: Props) {
  return <span title="it's">it's {props.n > 1 ? "many" : "one"}</span>;
}
"""


def test_jsx_element_text_is_text_and_its_expressions_are_code():
    """JSX element text and attribute strings are text, an expression
    container is code, and a generic arrow in `.tsx` is not an element.

    Implements: TC-792
    """
    found = units_of("c.jsx", JSX)
    assert sorted(found) == ["Card", "after"]
    assert (found["Card"].line, found["Card"].end_line) == (1, 12)
    assert found["Card"].features["call:map"] == 1
    assert "const:Don't " + '"quote" // no comment' in found["Card"].features
    assert (found["after"].line, found["after"].end_line) == (13, 15)
    assert sorted(units_of("v.tsx", TSX)) == ["View", "first"]
    blanked = readers.reader_for("c.jsx").blank(JSX)
    assert "// no comment" in blanked and "a comment" not in blanked


TEMPLATED_CPP = """template <typename T>
T Foo<T>::get() const {
    return a_;
}
Foo<int>::Foo() : a_(1) {
    b_ = 2;
}
int total() {
    int b = 1'000'000;
    return b + 0x7FFF'FFFF;
}
struct Fast {
    __attribute__((always_inline)) int now() {
        return 1;
    }
};
"""


def test_cpp_template_qualifiers_and_digit_separators_are_read():
    """A qualified name with template arguments, C++14 digit separators,
    and a method under a GCC attribute with arguments.

    Implements: TC-792
    """
    found = units_of("t.cpp", TEMPLATED_CPP)
    assert sorted(found) == ["Fast.now", "Foo.Foo", "Foo.get", "total"]
    assert (found["Foo.get"].line, found["Foo.get"].end_line) == (2, 4)
    assert found["Foo.Foo"].is_method
    assert found["total"].features["const:1'000'000"] == 1


ANNOTATED_JAVA = """class Api {
    @SuppressWarnings("unchecked")
    void load() {
        run();
    }
    @GetMapping(value = "/x", produces = "json")
    @Deprecated
    public String fetch(int id) {
        return "x";
    }
    @Test(expected = IOException.class)
    void fails() throws IOException {
        open();
    }
}
@interface Marker {
    String value() default "";
}
"""


def test_a_java_annotation_with_arguments_is_not_read_as_the_method():
    """An annotation with arguments before a method names nothing; the
    method under it is the unit.

    Implements: TC-792
    """
    found = units_of("Api.java", ANNOTATED_JAVA)
    assert sorted(found) == ["Api.fails", "Api.fetch", "Api.load"]
    assert (found["Api.load"].line, found["Api.load"].end_line) == (3, 5)
    assert (found["Api.fetch"].line, found["Api.fetch"].end_line) == (8, 10)


GENERICS = {
    "g.cs": (
        """class C {
    public T First<T>(IEnumerable<T> xs) where T : class, new() {
        return xs.First();
    }
}
""",
        "C.First",
    ),
    "g.java": (
        """class C {
    public <T> List<T> wrap(T item) throws IOException {
        return List.of(item);
    }
}
""",
        "C.wrap",
    ),
    "g.kt": (
        """class C {
    fun <T : Comparable<T>> first(xs: List<T>): T {
        return xs[0]
    }
}
""",
        "C.first",
    ),
    "g.ts": (
        """class C {
  pick<T extends { id: number }>(xs: T[]): T {
    return xs[0];
  }
}
""",
        "C.pick",
    ),
}


@pytest.mark.parametrize("rel", sorted(GENERICS))
def test_a_generic_method_with_constraints_is_read(rel):
    """A generic method with its constraints, in each family that has one.

    Implements: TC-792
    """
    text, name = GENERICS[rel]
    found = units_of(rel, text)
    assert sorted(found) == [name]
    assert (found[name].line, found[name].end_line) == (2, 4)
    assert found[name].is_method


OBJECT = """const api = {
  get(url) { return fetch(url); },
  post: function (url) { return send(url); },
  put: (url) => { return store(url); },
  async del(url) { await drop(url); },
};
"""


def test_object_literal_members_are_units_named_by_their_object():
    """Each object-literal member form is a unit named by its object.

    Implements: TC-792
    """
    found = units_of("o.js", OBJECT)
    assert sorted(found) == ["api.del", "api.get", "api.post", "api.put"]
    assert found["api.post"].features["call:send"] == 1


ARROWS = """const add = async (a: number, b: number = 2): Promise<number> => {
  return a + b;
};
const scale = (x = 1, { factor } = opts) => {
  return x * factor;
};
"""


def test_typed_and_defaulted_arrow_functions_are_units():
    """Typed, async and defaulted arrow functions bound to names.

    Implements: TC-792
    """
    found = units_of("a.ts", ARROWS)
    assert sorted(found) == ["add", "scale"]
    assert (found["add"].line, found["add"].end_line) == (1, 3)
    assert found["add"].features["param:a"] == 1


NO_SEMICOLONS = """class Counter {
  count = 0
  items = make(1)
  [Symbol.iterator]() {
    return this.items.values()
  }
  bump(step) {
    this.count += step
    return this.count
  }
  reset = () => {
    this.count = 0
  }
}
const first = (xs) => {
  const head = xs[0]
  return head
}
let total = first([1]) + 2
if (total) {
  report(total)
}
const third = function (xs) {
  return xs
}
"""


def test_statements_without_semicolons_keep_every_function_apart():
    """Statements without semicolons do not join or split functions: a class
    field ending in a call before a computed method, and a call ending a
    statement before a block.

    Implements: TC-792
    """
    found = sorted(
        (u.qualname, u.line, u.end_line)
        for u in readers.reader_for("n.js").read("n.js", NO_SEMICOLONS)
    )
    assert found == [
        ("Counter.bump", 7, 10),
        ("Counter.reset", 11, 13),
        ("first", 15, 18),
        ("third", 23, 25),
    ]


def test_every_brace_family_blanks_comments_and_keeps_its_lines():
    """Each brace family's rule-scan blanking keeps its lines.

    Implements: TC-792
    """
    for reader in brace_reader.READERS:
        text = "int f() { // gone }\n  /* also\n gone */ return 1; }\n"
        blanked = reader.blank(text)
        assert blanked.count("\n") == text.count("\n")
        assert "gone" not in blanked
        assert "return 1;" in blanked
