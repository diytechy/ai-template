"""Verifies SR-261 (TC-856 to TC-861): the import-contract checker.

In-process, over small trees written under `tmp_path`: the declaration's
ruling and the exit codes through `main`, Python and JS/TS resolution through
the graph readers, each contract kind and the ignore list through `run`, and
the kit's own ratchet reading its graph from the checker.

Implements: TC-856, TC-857, TC-858, TC-859, TC-860, TC-861
"""

import textwrap

import pytest
from conftest import SCRIPTS, load_script

pytestmark = pytest.mark.smoke

ci = load_script("check_imports")


def tree(root, files):
    """Write `{relative path: text}` under `root` and return it."""
    for rel, text in files.items():
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        if isinstance(text, bytes):
            path.write_bytes(text)
        else:
            path.write_text(textwrap.dedent(text), encoding="utf-8")
    return root


def declare(root, text):
    return tree(root, {"docs/import-contracts.toml": text})


def report(root):
    """`(findings, unread)` with the declaration at its default path."""
    return ci.run(root, ci.read_declaration(root / ci.DECLARATION))


CYCLE = {"a.py": "import b\n", "b.py": "import a\n"}


# --- TC-856: the declaration's ruling -----------------------------------------


def test_with_no_declaration_only_cycles_are_checked(tmp_path, capsys):
    """Implements: TC-856"""
    tree(tmp_path, dict(CYCLE, **{"low/x.py": "import high.y\n", "high/y.py": ""}))
    assert ci.main(["--root", str(tmp_path)]) == 0
    out = capsys.readouterr().out
    assert "checking cycles only" in out
    assert "python: CYCLE: a.py -> b.py -> a.py" in out
    assert "LAYER" not in out


def test_a_valid_declaration_checks_every_declared_contract(tmp_path, capsys):
    """Implements: TC-856"""
    tree(tmp_path, {"low/x.py": "import high.y\nimport numpy\n", "high/y.py": ""})
    declare(
        tmp_path,
        """
        [python]
        roots = ["."]
        layers = [{name = "low", modules = ["low/**"]}, {name = "high", modules = ["high/**"]}]
        light = [{modules = ["low/x.py"], forbid = ["numpy"]}]
        forbidden = [{name = "no-high", from = ["low/**"], to = ["high/**"]}]
        independence = [{name = "apart", groups = [["low/**"], ["high/**"]]}]
        """,
    )
    assert ci.main(["--root", str(tmp_path)]) == 0
    out = capsys.readouterr().out
    for kind in ("LAYER:", "LIGHT:", "FORBIDDEN (no-high):", "INDEPENDENCE (apart):"):
        assert kind in out, kind
    assert "checking cycles only" not in out


@pytest.mark.parametrize(
    "text, named",
    [
        ("[python\nlayers = 1", "does not parse"),
        ("[ruby]\n", "unknown table or key 'ruby'"),
        ("[python]\nlayer = []\n", "python.layer: unknown kind or key"),
        ("[js]\nroots = ['src']\n", "js.roots: unknown kind or key"),
        (
            "[python]\nlayers = [{name = 'a', modlues = ['x']}]\n",
            "python.layers[1]: unknown key 'modlues'",
        ),
        (
            "[python]\nfunction_body_imports = 'yes'\n",
            "python.function_body_imports must be true or false",
        ),
        (
            "[python]\nlight = [{modules = ['x']}]\n",
            "python.light[1]: required key 'forbid' is missing",
        ),
        (
            "[python]\nforbidden = [{name = 'f', from = ['x']}]\n",
            "one of 'to' or 'to_external'",
        ),
        (
            "[python]\nindependence = [{name = 'i', groups = [['x']]}]\n",
            "two or more lists",
        ),
        (
            "[python]\nignore = [['a.py']]\n",
            "python.ignore must be a list of [from, to] pairs",
        ),
        ("exclude = 'build/**'\n", "exclude must be a list"),
    ],
)
def test_a_malformed_or_unknown_declaration_is_refused_with_exit_2(
    tmp_path, capsys, text, named
):
    """Implements: TC-856"""
    tree(tmp_path, CYCLE)
    declare(tmp_path, text)
    assert ci.main(["--root", str(tmp_path)]) == 2
    captured = capsys.readouterr()
    assert named in captured.err
    assert "CYCLE" not in captured.out


def test_exclude_drops_files_and_contracts_name_another_path(tmp_path, capsys):
    """Implements: TC-856"""
    tree(tmp_path, dict(CYCLE, **{"conf/c.toml": "exclude = ['b.py']\n"}))
    assert (
        ci.main(["--root", str(tmp_path), "--contracts", "conf/c.toml", "--strict"])
        == 0
    )
    assert "0 finding(s)" in capsys.readouterr().out


@pytest.mark.parametrize("named", ["conf/typo.toml", ci.DECLARATION])
def test_contracts_naming_a_missing_file_is_refused_with_exit_2(
    tmp_path, capsys, named
):
    """Implements: TC-856"""
    tree(tmp_path, CYCLE)
    assert ci.main(["--root", str(tmp_path), "--contracts", named]) == 2
    captured = capsys.readouterr()
    assert named in captured.err and "no such file" in captured.err
    assert "CYCLE" not in captured.out and "checking cycles only" not in captured.out


def test_a_declaration_with_a_byte_order_mark_is_read(tmp_path, capsys):
    """Implements: TC-856"""
    tree(tmp_path, {"low/x.py": "import high.y\n", "high/y.py": ""})
    layers = '[python]\nroots = ["."]\nlayers = [{name = "low", modules = ["low/**"]}, {name = "high", modules = ["high/**"]}]\n'
    tree(tmp_path, {ci.DECLARATION: b"\xef\xbb\xbf" + layers.encode("utf-8")})
    assert ci.main(["--root", str(tmp_path)]) == 0
    assert "LAYER: low/x.py (low) imports high/y.py (high)" in capsys.readouterr().out


# --- TC-857: the exit codes and files not read --------------------------------


def test_a_report_exits_0_and_strict_exits_1_on_a_finding(tmp_path):
    """Implements: TC-857"""
    tree(tmp_path, CYCLE)
    assert ci.main(["--root", str(tmp_path)]) == 0
    assert ci.main(["--root", str(tmp_path), "--strict"]) == 1


def test_strict_exits_0_on_a_clean_tree(tmp_path):
    """Implements: TC-857"""
    tree(tmp_path, {"a.py": "import b\n", "b.py": "import json\n"})
    assert ci.main(["--root", str(tmp_path), "--strict"]) == 0


@pytest.mark.parametrize(
    "rel, body",
    [
        ("bad.py", "def (:\n"),
        ("latin.py", b"x = '\xe9'\n"),
        ("bad.ts", b"import a from '\xff';\n"),
        ("tsconfig.json", "{ not json"),
        (
            "open_template.js",
            "import a from './a';\nconst s = `never closed\nimport b from './b';\n",
        ),
        (
            "open_comment.js",
            "import a from './a';\n/* never closed\nimport b from './b';\n",
        ),
        ("open_string.ts", "import a from './a';\nconst s = 'never closed"),
    ],
)
def test_a_file_not_read_is_a_notice_and_fails_strict(tmp_path, capsys, rel, body):
    """Implements: TC-857"""
    tree(tmp_path, {"a.py": "import json\n", rel: body})
    assert ci.main(["--root", str(tmp_path)]) == 0
    out = capsys.readouterr().out
    assert "NOTICE: not read: {}:".format(rel) in out
    assert ci.main(["--root", str(tmp_path), "--strict"]) == 1


def test_a_root_that_is_no_folder_is_exit_2(tmp_path):
    """Implements: TC-857"""
    assert ci.main(["--root", str(tmp_path / "missing")]) == 2


# --- TC-858: Python resolution ------------------------------------------------


def test_inside_a_package_import_json_is_the_stdlib(tmp_path):
    """Implements: TC-858"""
    tree(
        tmp_path,
        {
            "pkg/__init__.py": "",
            "pkg/json.py": "",
            "pkg/mod.py": "import json\n",
            "tool/json.py": "",
            "tool/script.py": "import json\n",
        },
    )
    graph = ci.python_graph(tmp_path)
    assert graph.edges["pkg/mod.py"] == {}
    assert graph.external["pkg/mod.py"] == {"json": "module"}
    assert graph.edges["tool/script.py"] == {"tool/json.py": "module"}


def test_a_python_file_opening_with_a_byte_order_mark_keeps_its_first_import(
    tmp_path,
):
    """Implements: TC-858"""
    tree(tmp_path, {"a.py": b"\xef\xbb\xbfimport b\n", "b.py": ""})
    graph = ci.python_graph(tmp_path)
    assert graph.edges["a.py"] == {"b.py": "module"}
    assert graph.unread == []


def test_an_ancestor_init_an_import_loads_is_an_edge(tmp_path):
    """Implements: TC-858"""
    tree(
        tmp_path,
        {
            "main.py": "import pkg.sub.leaf\n",
            "pkg/__init__.py": "",
            "pkg/sub/__init__.py": "",
            "pkg/sub/leaf.py": "from pkg.sub import other\n",
            "pkg/sub/other.py": "",
        },
    )
    graph = ci.python_graph(tmp_path)
    assert set(graph.edges["main.py"]) == {
        "pkg/__init__.py",
        "pkg/sub/__init__.py",
        "pkg/sub/leaf.py",
    }
    # The packages enclosing `leaf` ran before it: only the named package and
    # the module are its edges.
    assert set(graph.edges["pkg/sub/leaf.py"]) == {
        "pkg/sub/__init__.py",
        "pkg/sub/other.py",
    }


def test_relative_imports_and_declared_roots_resolve(tmp_path):
    """Implements: TC-858"""
    tree(
        tmp_path,
        {
            "src/app/__init__.py": "",
            "src/app/a.py": "from . import b\nfrom .. import top\nimport lib\n",
            "src/app/b.py": "",
            "src/top.py": "",
            "vendor/lib.py": "",
        },
    )
    graph = ci.python_graph(tmp_path, roots=["vendor"])
    assert set(graph.edges["src/app/a.py"]) == {
        "src/app/__init__.py",
        "src/app/b.py",
        "src/top.py",
        "vendor/lib.py",
    }
    assert ci.python_graph(tmp_path).external["src/app/a.py"] == {"lib": "module"}


def test_a_light_module_leaking_through_an_ancestor_init_is_found(tmp_path):
    """Implements: TC-858"""
    tree(
        tmp_path,
        {
            "light.py": "import pkg.tool\n",
            "pkg/__init__.py": "import numpy\n",
            "pkg/tool.py": "",
        },
    )
    declare(
        tmp_path, "[python]\nlight = [{modules = ['light.py'], forbid = ['numpy']}]\n"
    )
    found, _ = report(tmp_path)
    assert found == [
        "python: LIGHT: light.py reaches numpy: light.py -> pkg/__init__.py -> numpy"
    ]


def test_function_body_imports_count_only_when_declared(tmp_path):
    """Implements: TC-858"""
    tree(tmp_path, {"a.py": "import b\n", "b.py": "def f():\n    import a\n"})
    assert ci.python_graph(tmp_path).edges["b.py"] == {"a.py": "function"}
    found, _ = report(tmp_path)
    assert found == []
    declare(tmp_path, "[python]\nfunction_body_imports = true\n")
    found, _ = report(tmp_path)
    assert found == ["python: CYCLE: a.py -> b.py -> a.py"]


# --- TC-859: JS/TS reading and resolution -------------------------------------


def js_edges(root, rel):
    graph = ci.js_graph(root)
    return graph.edges[rel], graph.external[rel]


def test_an_import_inside_a_string_comment_template_or_regex_is_no_edge(tmp_path):
    """Implements: TC-859"""
    tree(
        tmp_path,
        {
            "a.js": """
                const s = "import x from './b'";
                // import './b'
                /* require('./b') */
                const t = `import './b' ${"require('./b')"}`;
                const r = /['"]import/g;
                const q = x.require('./b');
                import real from './c';
            """,
            "b.js": "",
            "c.js": "",
        },
    )
    assert js_edges(tmp_path, "a.js") == ({"c.js": "module"}, {})


def test_a_regex_after_a_block_is_a_regex_and_a_slash_after_an_object_divides(tmp_path):
    """Implements: TC-859"""
    tree(
        tmp_path,
        {
            "a.js": """
                function f() { return 1; }
                /[`'"]/.test(s);
                import c from './c';
                const z = {} / 2; import d from './d';
            """,
            "c.js": "",
            "d.js": "",
        },
    )
    graph = ci.js_graph(tmp_path)
    assert graph.edges["a.js"] == {"c.js": "module", "d.js": "module"}
    assert graph.unread == []


def test_a_byte_order_mark_hides_no_import_and_breaks_no_tsconfig(tmp_path):
    """Implements: TC-859"""
    bom = b"\xef\xbb\xbf"
    tree(
        tmp_path,
        {
            "tsconfig.json": bom
            + b'{"compilerOptions": {"baseUrl": ".", "paths": {"@app/*": ["app/*"]}}}',
            "app/x.ts": "",
            "b.ts": "",
            "main.ts": bom + b"import b from './b';\nimport x from '@app/x';\n",
        },
    )
    graph = ci.js_graph(tmp_path)
    assert graph.edges["main.ts"] == {"b.ts": "module", "app/x.ts": "module"}
    assert graph.unread == []


def test_type_only_lists_and_dynamic_import_are_not_edges(tmp_path):
    """Implements: TC-859"""
    tree(
        tmp_path,
        {
            "a.ts": """
                import type { A } from './t1';
                import { type B, type C } from './t2';
                export type { D } from './t3';
                export type * from './t4';
                const lazy = import('./t5');
                import { type E, f } from './v1';
                import type from './v2';
                import './v3';
                export * from './v4';
                const g = require('./v5');
            """,
            **{"t{}.ts".format(n): "" for n in range(1, 6)},
            **{"v{}.ts".format(n): "" for n in range(1, 6)},
        },
    )
    edges, _ = js_edges(tmp_path, "a.ts")
    assert sorted(edges) == ["v1.ts", "v2.ts", "v3.ts", "v4.ts", "v5.ts"]


def test_tsconfig_paths_resolve_with_baseurl(tmp_path):
    """Implements: TC-859"""
    tree(
        tmp_path,
        {
            "tsconfig.json": """
                {
                  // a comment, and trailing commas
                  "compilerOptions": {
                    "baseUrl": "src", /* block */
                    "paths": {"@app/*": ["app/*",],},
                  },
                }
            """,
            "src/app/x.ts": "",
            "src/util.ts": "",
            "src/main.ts": "import x from '@app/x';\nimport u from 'util';\nimport r from 'react';\n",
        },
    )
    edges, external = js_edges(tmp_path, "src/main.ts")
    assert edges == {"src/app/x.ts": "module", "src/util.ts": "module"}
    assert external == {"react": "module"}


def test_tsconfig_paths_resolve_without_baseurl_and_an_exact_key_matches_exactly(
    tmp_path,
):
    """Implements: TC-859"""
    tree(
        tmp_path,
        {
            "jsconfig.json": '{"compilerOptions": {"paths": {"@lib/*": ["./lib/*"], "config": ["./cfg/main.js"]}}}',
            "lib/y.js": "",
            "cfg/main.js": "",
            "react.js": "",
            "app.js": (
                "import y from '@lib/y';\nimport c from 'config';\n"
                "import d from 'config/deep';\nimport r from 'react';\nimport s from '@scope/pkg/sub';\n"
            ),
        },
    )
    edges, external = js_edges(tmp_path, "app.js")
    assert edges == {"lib/y.js": "module", "cfg/main.js": "module"}
    # No baseUrl: a bare name never resolves to a root file (react.js).
    assert external == {"config": "module", "react": "module", "@scope/pkg": "module"}


def test_relative_specifiers_try_extensions_index_and_the_ts_twin(tmp_path):
    """Implements: TC-859"""
    tree(
        tmp_path,
        {
            "src/a.ts": "import b from './b.js';\nimport c from './c';\nimport d from '../outside/d';\n",
            "src/b.ts": "",
            "src/c/index.tsx": "",
            "types.d.ts": "import x from './src/a';\n",
        },
    )
    graph = ci.js_graph(tmp_path / "src")
    assert graph.edges["a.ts"] == {"b.ts": "module", "c/index.tsx": "module"}
    assert graph.external["a.ts"] == {"../outside/d": "module"}
    assert "types.d.ts" not in ci.js_graph(tmp_path).edges


# --- TC-860: each contract kind and the ignore list ---------------------------


def contracts_tree(root):
    return tree(
        root,
        {
            "a.py": "import b\n",
            "b.py": "import a\n",
            "low/x.py": "import high.y\nimport high.z\n",
            "high/__init__.py": "",
            "high/y.py": "",
            "high/z.py": "",
            "light.py": "import numpy\n",
            "light2.py": "import helper\n",
            "helper.py": "import numpy\n",
            "app/a.py": "import db.b\nimport requests\n",
            "app/c.py": "import db.b\n",
            "db/b.py": "",
            "g1/x.py": "import g2.y\n",
            "g1/w.py": "import g2.y\n",
            "g2/y.py": "",
        },
    )


DECL = """
[python]
roots = ["."]
layers = [{{name = "low", modules = ["low/**"]}}, {{name = "high", modules = ["high/**"]}}]
light = [{{modules = ["light*.py"], forbid = ["numpy"]}}]
forbidden = [{{name = "no-db", from = ["app/**"], to = ["db/**"], to_external = ["requests"]}}]
independence = [{{name = "apart", groups = [["g1/**"], ["g2/**"]]}}]
ignore = [{}]
"""

ALL = {
    "python: CYCLE: a.py -> b.py -> a.py",
    "python: LAYER: low/x.py (low) imports high/__init__.py (high), a higher layer",
    "python: LAYER: low/x.py (low) imports high/y.py (high), a higher layer",
    "python: LAYER: low/x.py (low) imports high/z.py (high), a higher layer",
    "python: LIGHT: light.py reaches numpy: light.py -> numpy",
    "python: LIGHT: light2.py reaches numpy: light2.py -> helper.py -> numpy",
    "python: FORBIDDEN (no-db): app/a.py imports db/b.py",
    "python: FORBIDDEN (no-db): app/a.py imports requests",
    "python: FORBIDDEN (no-db): app/c.py imports db/b.py",
    "python: INDEPENDENCE (apart): g1/w.py imports g2/y.py",
    "python: INDEPENDENCE (apart): g1/x.py imports g2/y.py",
}


def test_each_contract_kind_finds_its_violation(tmp_path):
    """Implements: TC-860"""
    contracts_tree(tmp_path)
    declare(tmp_path, DECL.format(""))
    found, unread = report(tmp_path)
    assert set(found) == ALL and len(found) == len(ALL)
    assert unread == []


@pytest.mark.parametrize(
    "pair, silenced",
    [
        ('["a.py", "b.py"]', "python: CYCLE: a.py -> b.py -> a.py"),
        (
            '["low/x.py", "high/y.py"]',
            "python: LAYER: low/x.py (low) imports high/y.py (high), a higher layer",
        ),
        (
            '["light.py", "numpy"]',
            "python: LIGHT: light.py reaches numpy: light.py -> numpy",
        ),
        (
            '["app/a.py", "requests"]',
            "python: FORBIDDEN (no-db): app/a.py imports requests",
        ),
        (
            '["app/a.py", "db/b.py"]',
            "python: FORBIDDEN (no-db): app/a.py imports db/b.py",
        ),
        (
            '["g1/x.py", "g2/y.py"]',
            "python: INDEPENDENCE (apart): g1/x.py imports g2/y.py",
        ),
    ],
)
def test_an_ignore_pair_silences_exactly_that_pair(tmp_path, pair, silenced):
    """Implements: TC-860"""
    contracts_tree(tmp_path)
    declare(tmp_path, DECL.format(pair))
    found, _ = report(tmp_path)
    assert set(found) == ALL - {silenced}
    assert len(found) == len(ALL) - 1


def test_a_js_contract_is_checked_with_its_own_table(tmp_path):
    """Implements: TC-860"""
    tree(
        tmp_path,
        {
            "ui/a.ts": "import d from '../data/d';\nimport ax from 'axios';\n",
            "data/d.ts": "import a from '../ui/a';\n",
        },
    )
    declare(
        tmp_path,
        """
        [js]
        forbidden = [{name = "no-http", from = ["ui/**"], to_external = ["axios"]}]
        ignore = [["data/d.ts", "ui/a.ts"]]
        """,
    )
    found, _ = report(tmp_path)
    assert found == ["js: FORBIDDEN (no-http): ui/a.ts imports axios"]


# --- TC-861: the kit's own ratchet reads the checker's graph ------------------


def test_the_kit_ratchet_reads_its_graph_from_the_checker():
    """Implements: TC-861"""
    import test_import_layers as ratchet

    graph = ci.python_graph(SCRIPTS)
    assert graph.unread == []
    expected = {
        ratchet.dotted(src): {ratchet.dotted(dst): kind for dst, kind in row.items()}
        for src, row in graph.edges.items()
    }
    assert ratchet.import_graph() == expected
    assert ratchet.strongly_connected is ratchet.check_imports.strongly_connected
    assert ratchet.check_imports.__file__ == ci.__file__
    deferred = [
        kind for row in expected.values() for kind in row.values() if kind == "function"
    ]
    assert expected["integrate"]["intake"] == "function" and deferred
