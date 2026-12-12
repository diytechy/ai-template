#!/usr/bin/env python3
"""check_imports.py — the stdlib import-contract checker for Python and JS/TS.

Reads a project's import graph and checks the contracts it declares: import
cycles always, and, where a declaration names them, layers, light modules,
forbidden imports and independent groups (the contract kinds import-linter
defines). Stdlib only, so an adopter installs nothing to run it.

THE DECLARATION. One TOML file, `docs/import-contracts.toml` by default
(`--contracts PATH`, relative to `--root`, names another). A person writes it;
the kit writes none and scaffolds none. Its schema is closed:

    exclude = ["globs"]                      # top level, both languages
    [python]                                 # and [js], the same keys but roots
    roots = ["folders"]                      # Python only: extra import roots
    function_body_imports = false            # imports inside a def are edges
    layers = [{name, modules = [globs]}]     # ordered, lowest first
    light = [{modules = [globs], forbid = [library names]}]
    forbidden = [{name, from = [globs], to = [globs], to_external = [names]}]
    independence = [{name, groups = [[globs], [globs], ...]}]
    ignore = [["from glob", "to glob or library"]]

THE RULING. No file at the default path: cycles only. A `--contracts` path
naming no file is refused with exit 2, so a typo in a gate's path cannot disarm
it. A valid file: every declared contract is checked. A file that does not
parse, or names an unknown table, kind or key, or holds a wrong type, or lacks
a required key, is refused with exit 2 naming the error, never read as empty,
so a typo cannot disarm a contract. A report exits 0 whatever it finds;
`--strict` exits 1 on any finding, or on any source file it could not read.
Every file is read as UTF-8, a leading byte-order mark dropped; a file that
fails to decode or parse is skipped with a notice. The kit wires no `--strict`
step: an adopter that wants a gate adds one.

THE GRAPH. A module is named by its path under `--root`, an external by its
first name (`numpy`) or package (`lodash`, `@scope/pkg`). A glob matches either:
`**` crosses folders, `*` and `?` do not. Folders starting with `.`, and
`__pycache__` and `node_modules`, are never read.

- Python is read with `ast`. An absolute import is searched in the module's own
  folder when it is not a package, else in the folder holding its outermost
  package, then in each declared root: the first holding the import's first
  name wins, so `import json` inside a package is the stdlib. Each package
  `__init__.py` an import passes through is an edge, save one enclosing the
  importer, which ran before it. An import inside a `def` body is a function
  edge; a module-level edge outranks one between the same pair.
- JS/TS is read by tokens, so a string, comment, template or regular
  expression never imports anything. A `/` after a `}` that closes a block
  starts a regular expression; after one that closes an object literal it
  divides. A string, template or block comment still open at end of file makes
  the file one not read, since what follows it was never scanned.
  `import ... from`, `import "x"`, `export ... from` and `require("x")` are
  edges; `import()`, `import type`, `export type` and an all-`type` brace list
  are not. Relative specifiers try the extensions, `index`, and a `.js`
  suffix's TypeScript twin. A bare one tries the root `tsconfig.json` (else
  `jsconfig.json`) `paths`, an exact key before wildcard keys, against
  `baseUrl` or the config's folder, then `baseUrl`; it is otherwise external.
  With no `baseUrl` a bare name never resolves to a root file. `.d.ts` files
  carry types only and are not read.

THE FINDINGS. Cycles (Tarjan, one cycle path each); layer breaks (a lower layer
importing a higher one); light-module leaks (a light module reaching a forbidden
library directly or through the modules it imports, with the chain); forbidden
imports (direct); independence breaks (an edge between two declared groups).
`ignore` pairs drop the matching edges before every kind, cycles included.

Usage:
    python scripts/check_imports.py [--root .] [--contracts PATH] [--strict]

Component: CMP-007

Implements: SR-261
"""

import argparse
import ast
import json
import os
import posixpath
import re
import sys
import tomllib
from collections import deque
from functools import lru_cache
from pathlib import Path

from kitlib.config import utf8_console

DECLARATION = "docs/import-contracts.toml"
SKIPPED_DIRS = ("__pycache__", "node_modules")
JS_SUFFIXES = (".ts", ".tsx", ".mts", ".cts", ".js", ".jsx", ".mjs", ".cjs")
JS_TYPES_ONLY = re.compile(r"\.d\.[mc]?ts\Z")
TS_TWINS = {
    ".js": (".ts", ".tsx"),
    ".jsx": (".tsx",),
    ".mjs": (".mts",),
    ".cjs": (".cts",),
}
JS_CONFIGS = ("tsconfig.json", "jsconfig.json")

# --- the declaration --------------------------------------------------------

KINDS = {
    "layers": {"name": "str", "modules": "globs"},
    "light": {"modules": "globs", "forbid": "globs"},
    "forbidden": {
        "name": "str",
        "from": "globs",
        "to": "globs",
        "to_external": "globs",
    },
    "independence": {"name": "str", "groups": "groups"},
}
REQUIRED = {
    "layers": ("name", "modules"),
    "light": ("modules", "forbid"),
    "forbidden": ("name", "from"),
    "independence": ("name", "groups"),
}
TABLE_KEYS = {"function_body_imports": "bool", "ignore": "pairs"}
LANGUAGES = {"python": dict(TABLE_KEYS, roots="globs"), "js": dict(TABLE_KEYS)}


class DeclarationError(ValueError):
    """A declaration the checker refuses (exit 2); its text names the error."""


def _is_globs(value):
    return isinstance(value, list) and all(isinstance(v, str) and v for v in value)


def _is_pairs(value):
    return isinstance(value, list) and all(
        isinstance(p, list) and len(p) == 2 and _is_globs(p) for p in value
    )


def _is_groups(value):
    return (
        isinstance(value, list) and len(value) >= 2 and all(_is_globs(g) for g in value)
    )


SHAPES = {
    "str": (lambda v: isinstance(v, str) and bool(v), "a non-empty string"),
    "bool": (lambda v: isinstance(v, bool), "true or false"),
    "globs": (_is_globs, "a list of non-empty strings"),
    "pairs": (_is_pairs, "a list of [from, to] pairs of strings"),
    "groups": (_is_groups, "a list of two or more lists of strings"),
}


def _check_shape(where, value, shape):
    test, wanted = SHAPES[shape]
    if not test(value):
        raise DeclarationError("{} must be {}".format(where, wanted))


def _check_entry(where, kind, entry):
    if not isinstance(entry, dict):
        raise DeclarationError("{} must be a table".format(where))
    for key in sorted(entry):
        if key not in KINDS[kind]:
            raise DeclarationError("{}: unknown key {!r}".format(where, key))
        _check_shape("{}.{}".format(where, key), entry[key], KINDS[kind][key])
    for key in REQUIRED[kind]:
        if key not in entry:
            raise DeclarationError(
                "{}: required key {!r} is missing".format(where, key)
            )
    if kind == "forbidden" and "to" not in entry and "to_external" not in entry:
        raise DeclarationError(
            "{}: one of 'to' or 'to_external' is required".format(where)
        )


def _check_table(label, table):
    if not isinstance(table, dict):
        raise DeclarationError("[{}] must be a table".format(label))
    for key in sorted(table):
        where = "{}.{}".format(label, key)
        if key in KINDS:
            if not isinstance(table[key], list):
                raise DeclarationError("{} must be a list of tables".format(where))
            for n, entry in enumerate(table[key], start=1):
                _check_entry("{}[{}]".format(where, n), key, entry)
        elif key in LANGUAGES[label]:
            _check_shape(where, table[key], LANGUAGES[label][key])
        else:
            raise DeclarationError("{}: unknown kind or key".format(where))


def validate(data):
    """Raise `DeclarationError` unless `data` (a parsed declaration) fits the
    closed schema: the tables, kinds, keys and shapes in this module's
    docstring, and each kind's required keys.

    Implements: LLR-719
    """
    for key in sorted(data):
        if key == "exclude":
            _check_shape("exclude", data[key], "globs")
        elif key in LANGUAGES:
            _check_table(key, data[key])
        else:
            raise DeclarationError("unknown table or key {!r}".format(key))
    return data


def read_declaration(path):
    """The validated declaration at `path`, or None when there is no file.

    A file that cannot be read, decoded or parsed, or that `validate` refuses,
    raises `DeclarationError`: a declaration is never read as empty.

    Implements: LLR-719
    """
    path = Path(path)
    if not path.is_file():
        return None
    try:
        data = tomllib.loads(path.read_bytes().decode("utf-8-sig"))
    except (OSError, UnicodeDecodeError, tomllib.TOMLDecodeError) as err:
        raise DeclarationError("does not parse: {}".format(err)) from err
    return validate(data)


# --- globs and the source set -------------------------------------------------


@lru_cache(maxsize=None)
def glob_regex(pattern):
    """A compiled regex for one glob: `**` crosses folders, `*` and `?` stay in
    one, everything else is literal."""
    out, i = [], 0
    while i < len(pattern):
        if pattern.startswith("**/", i):
            out.append("(?:.*/)?")
            i += 3
        elif pattern.startswith("**", i):
            out.append(".*")
            i += 2
        elif pattern[i] in "*?":
            out.append("[^/]*" if pattern[i] == "*" else "[^/]")
            i += 1
        else:
            out.append(re.escape(pattern[i]))
            i += 1
    return re.compile("".join(out) + r"\Z")


def matches(patterns, name):
    """Whether `name` (a module's path or an external's name) matches a glob."""
    return any(glob_regex(p).match(name) for p in patterns)


def _skipped_dir(name):
    return name.startswith(".") or name in SKIPPED_DIRS


def source_files(root, suffixes, exclude=()):
    """Root-relative POSIX paths of the files ending in `suffixes`, sorted,
    without skipped folders, `.d.ts` files or excluded paths."""
    found = []
    for folder, dirs, files in os.walk(root):
        dirs[:] = sorted(d for d in dirs if not _skipped_dir(d))
        base = Path(folder).relative_to(root).as_posix()
        for name in files:
            rel = name if base == "." else base + "/" + name
            if name.endswith(suffixes) and not JS_TYPES_ONLY.search(name):
                found.append(rel)
    return sorted(rel for rel in found if not matches(exclude, rel))


class Graph:
    """One language's import graph: `edges` maps each module read to
    `{internal module: kind}`, `external` to `{external name: kind}`, a kind
    being 'module' or 'function'; `unread` lists `(path, why)`."""

    def __init__(self, modules=()):
        self.edges = {m: {} for m in modules}
        self.external = {m: {} for m in modules}
        self.unread = []

    def add(self, src, dst, kind, external=False):
        row = (self.external if external else self.edges)[src]
        if dst != src and row.get(dst) != "module":
            row[dst] = kind


def _join(base, parts):
    return posixpath.normpath(posixpath.join(base, *parts))


# --- Python --------------------------------------------------------------------


def _import_names(node, kind):
    """`(dotted, level, kind)` for each module one import statement names:
    `from X import a` names `X` and `X.a`, as the kit's ratchet always has."""
    if isinstance(node, ast.Import):
        return [(alias.name, 0, kind) for alias in node.names]
    if not isinstance(node, ast.ImportFrom):
        return []
    base = node.module or ""
    names = [base] if base or node.level else []
    prefix = base + "." if base else ""
    names += [prefix + a.name for a in node.names if a.name != "*"]
    return [(name, node.level, kind) for name in names]


def python_imports(tree):
    """Every import in a module, with 'function' for one inside a def body."""
    found = []

    def walk(node, depth):
        for child in ast.iter_child_nodes(node):
            if isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef)):
                walk(child, depth + 1)
                continue
            found.extend(_import_names(child, "function" if depth else "module"))
            walk(child, depth)

    walk(tree, 0)
    return found


class _PyResolver:
    """Resolves one module's imports against the tree's known modules."""

    def __init__(self, root, known, folders, roots):
        self.root, self.known, self.folders, self.roots = root, known, folders, roots

    def _is_package(self, folder):
        return _join(folder, ["__init__.py"]) in self.known

    def search_roots(self, importer):
        folder = posixpath.dirname(importer) or "."
        while folder != "." and self._is_package(folder):
            folder = posixpath.dirname(folder) or "."
        out = [folder]
        out += [
            posixpath.normpath(r) for r in self.roots if posixpath.normpath(r) != folder
        ]
        return out

    def _holds(self, base, name):
        stem = _join(base, [name])
        return stem + ".py" in self.known or stem in self.folders

    def descend(self, importer, base, parts):
        """The modules `parts` loads under `base`: each package `__init__.py`
        passed, save one enclosing the importer, then the deepest module."""
        passed, deepest = [], None
        for i in range(1, len(parts) + 1):
            stem = _join(base, parts[:i])
            if stem + "/__init__.py" in self.known:
                deepest = stem + "/__init__.py"
                passed.append((stem, deepest))
            elif stem + ".py" in self.known:
                deepest = stem + ".py"
                break
            elif stem not in self.folders:
                break
        hits = [init for stem, init in passed if not importer.startswith(stem + "/")]
        if deepest and deepest not in hits:
            hits.append(deepest)
        return hits

    def resolve(self, importer, dotted, level):
        """`(internal paths, external name or None)` for one named module.

        Implements: LLR-720
        """
        parts = [p for p in dotted.split(".") if p]
        if level:
            base = posixpath.dirname(importer) or "."
            base = _join(base, [".."] * (level - 1))
            if base.startswith(".."):
                return [], None
            if not parts:
                init = _join(base, ["__init__.py"])
                return ([init] if init in self.known else []), None
            return self.descend(importer, base, parts), None
        for base in self.search_roots(importer):
            if self._holds(base, parts[0]):
                return self.descend(importer, base, parts), None
        return [], parts[0]


def _parse_python(path):
    try:
        return ast.parse(path.read_bytes()), None
    except (OSError, SyntaxError, ValueError, UnicodeDecodeError) as err:
        return None, "{}: {}".format(type(err).__name__, err)


def _folders(known):
    out = set()
    for rel in known:
        parent = posixpath.dirname(rel)
        while parent and parent not in out:
            out.add(parent)
            parent = posixpath.dirname(parent)
    return out


def python_graph(root, roots=(), exclude=()):
    """The Python import graph under `root`, function edges included.

    Implements: LLR-720
    """
    root = Path(root)
    files = source_files(root, (".py",), exclude)
    known = frozenset(files)
    graph = Graph(files)
    resolver = _PyResolver(root, known, _folders(known), tuple(roots))
    for rel in files:
        tree, why = _parse_python(root / rel)
        if tree is None:
            graph.unread.append((rel, why))
            continue
        for dotted, level, kind in python_imports(tree):
            hits, external = resolver.resolve(rel, dotted, level)
            for hit in hits:
                graph.add(rel, hit, kind)
            if external:
                graph.add(rel, external, kind, external=True)
    return graph


# --- JS/TS tokens --------------------------------------------------------------

_IDENT = re.compile(r"[A-Za-z_$\u0080-\uffff][\w$\u0080-\uffff]*")
_NUMBER = re.compile(r"\d[\w.]*")
_REGEX_AFTER_WORDS = frozenset(
    "return typeof instanceof in of new delete void throw case do else yield await".split()
)
_EXPRESSION_WORDS = _REGEX_AFTER_WORDS - {"else", "do"}
_BLOCK_AFTER = frozenset(("p", c) for c in "){};>")


class UnclosedLiteral(ValueError):
    """A string, template or block comment still open at end of file: what
    follows it was never read, so the file counts as not read."""


def _unclosed(text, start, what):
    line = text.count("\n", 0, start) + 1
    return UnclosedLiteral(
        "{} opened on line {} is still open at end of file".format(what, line)
    )


def _find_end(text, marker, start):
    at = text.find(marker, start)
    return len(text) if at < 0 else at + len(marker)


def _closes_block(tokens):
    """Whether the `}` ending `tokens` closes a block, after which a `/` starts
    a regular expression, rather than an object literal, after which it
    divides. A `{` after `)`, `{`, `}`, `;`, `=>`, a name (`else`, `class X`)
    or nothing opens a block; after an operator or `return` it is a literal."""
    depth = 0
    for k in range(len(tokens) - 1, -1, -1):
        depth += {("p", "}"): 1, ("p", "{"): -1}.get(tokens[k], 0)
        if depth == 0:
            before = _tok(tokens, k - 1)
            if before[0] == "id":
                return before[1] not in _EXPRESSION_WORDS
            return before[0] == "" or before in _BLOCK_AFTER
    return True


def _regex_allowed(tokens):
    if not tokens:
        return True
    kind, value = tokens[-1]
    if (kind, value) == ("p", "}"):
        return _closes_block(tokens)
    if kind == "p":
        return value not in ")]"
    return kind == "id" and value in _REGEX_AFTER_WORDS


def _skip_regex(text, i, tokens):
    j, in_class = i + 1, False
    while j < len(text) and text[j] != "\n":
        ch = text[j]
        if ch == "\\":
            j += 2
            continue
        if ch == "/" and not in_class:
            break
        in_class = (in_class or ch == "[") and ch != "]"
        j += 1
    tokens.append(("re", ""))
    match = _IDENT.match(text, j + 1)
    return match.end() if match else j + 1


def _skip_template_expr(text, j):
    """Past one `${...}` inside a template literal; its tokens are dropped."""
    inner, depth = [], 0
    while j < len(text):
        if text[j] == "}" and depth == 0:
            return j + 1
        j = _scan(text, j, inner)
        if inner and inner[-1][0] == "p" and inner[-1][1] in "{}":
            depth += 1 if inner.pop()[1] == "{" else -1
    return j


def _scan_string(text, i, tokens):
    quote, j, chars = text[i], i + 1, []
    while j < len(text) and text[j] != quote:
        if text[j] == "\\":
            chars.append(text[j + 1 : j + 2])
            j += 2
        elif quote == "`" and text.startswith("${", j):
            j = _skip_template_expr(text, j + 2)
        elif text[j] == "\n" and quote != "`":
            break
        else:
            chars.append(text[j])
            j += 1
    if j >= len(text):
        raise _unclosed(text, i, "a template" if quote == "`" else "a string")
    tokens.append(("tpl" if quote == "`" else "str", "".join(chars)))
    return j + 1


def _scan_word(text, i, tokens):
    for kind, pattern in (("id", _IDENT), ("num", _NUMBER)):
        match = pattern.match(text, i)
        if match:
            tokens.append((kind, match.group()))
            return match.end()
    tokens.append(("p", text[i]))
    return i + 1


def _scan(text, i, tokens):
    ch = text[i]
    if ch.isspace():
        return i + 1
    if text.startswith("//", i):
        return _find_end(text, "\n", i)
    if text.startswith("/*", i):
        if text.find("*/", i + 2) < 0:
            raise _unclosed(text, i, "a block comment")
        return _find_end(text, "*/", i + 2)
    if ch in "'\"`":
        return _scan_string(text, i, tokens)
    if ch == "/" and _regex_allowed(tokens):
        return _skip_regex(text, i, tokens)
    return _scan_word(text, i, tokens)


def js_tokens(text):
    """`(kind, value)` tokens: 'id', 'num', 'str', 'tpl', 're' or 'p' (one
    punctuation character). Comments are dropped; a string's value is its text.
    A string, template or block comment still open at end of file raises
    `UnclosedLiteral`.

    Implements: LLR-721
    """
    tokens, i = [], 0
    while i < len(text):
        i = _scan(text, i, tokens)
    return tokens


# --- JS/TS imports -------------------------------------------------------------

_CLAUSE_STOPS = (("p", ";"), ("p", "("), ("p", "="), ("id", "import"), ("id", "export"))


def _tok(tokens, k):
    return tokens[k] if 0 <= k < len(tokens) else ("", "")


def _clause(tokens, start):
    """The tokens from `start` up to `from "x"`, and "x"; `(tokens, None)` when
    a statement boundary comes first."""
    k = start
    while k < len(tokens) and tokens[k] not in _CLAUSE_STOPS:
        if tokens[k] == ("id", "from") and _tok(tokens, k + 1)[0] == "str":
            return tokens[start:k], tokens[k + 1][1]
        k += 1
    return tokens[start:k], None


def _brace_groups(clause):
    inner = clause[1 : clause.index(("p", "}"))] if ("p", "}") in clause else clause[1:]
    groups, current = [], []
    for tok in inner + [("p", ",")]:
        if tok == ("p", ","):
            groups += [current] if current else []
            current = []
        else:
            current.append(tok)
    return groups


def type_only(clause):
    """Whether an import or export clause binds types alone: `type X`,
    `type {...}`, `type * as n`, or a brace list whose every name is `type`."""
    if clause[:1] == [("id", "type")] and len(clause) > 1:
        return True
    if clause[:1] != [("p", "{")]:
        return False
    groups = _brace_groups(clause)
    return bool(groups) and all(g[0] == ("id", "type") and len(g) > 1 for g in groups)


def _import_spec(tokens, k):
    nxt = _tok(tokens, k + 1)
    if nxt[0] == "str":
        return nxt[1]
    clause, spec = _clause(tokens, k + 1)
    return None if spec is None or type_only(clause) else spec


def _require_spec(tokens, k):
    window = [_tok(tokens, k + n) for n in (1, 2, 3)]
    if window[0] == ("p", "(") and window[1][0] == "str" and window[2] == ("p", ")"):
        return window[1][1]
    return None


def js_specifiers(tokens):
    """The module specifiers a token stream imports, in order.

    Implements: LLR-721
    """
    found = []
    for k, (kind, value) in enumerate(tokens):
        if kind != "id" or _tok(tokens, k - 1) == ("p", "."):
            continue
        if value == "require":
            spec = _require_spec(tokens, k)
        elif value in ("import", "export"):
            spec = _import_spec(tokens, k)
        else:
            continue
        if spec is not None:
            found.append(spec)
    return found


# --- JS/TS resolution ----------------------------------------------------------


def strip_jsonc(text):
    """JSON text from a tsconfig: comments and trailing commas removed, strings
    kept byte for byte."""
    out, i = [], 0
    while i < len(text):
        if text[i] == '"':
            end = _string_end(text, i)
            out.append(text[i:end])
            i = end
        elif text.startswith("//", i) or text.startswith("/*", i):
            i = _find_end(text, "\n" if text[i + 1] == "/" else "*/", i + 2)
        elif text[i] == "," and _closes_next(text, i + 1):
            i += 1
        else:
            out.append(text[i])
            i += 1
    return "".join(out)


def _string_end(text, i):
    j = i + 1
    while j < len(text) and text[j] != '"':
        j += 2 if text[j] == "\\" else 1
    return j + 1


def _closes_next(text, i):
    rest = re.match(r"(?:\s|//[^\n]*|/\*.*?\*/)*", text[i:], re.S)
    return text[i + rest.end() : i + rest.end() + 1] in ("}", "]")


def read_js_config(root):
    """`(base_url or None, paths, problem or None)` from the root's
    `tsconfig.json`, else its `jsconfig.json`.

    Implements: LLR-721
    """
    for name in JS_CONFIGS:
        path = Path(root) / name
        if path.is_file():
            break
    else:
        return None, {}, None
    try:
        data = json.loads(strip_jsonc(path.read_bytes().decode("utf-8-sig")))
        options = data.get("compilerOptions") or {}
        base, paths = options.get("baseUrl"), options.get("paths") or {}
        if not isinstance(paths, dict) or not isinstance(base, (str, type(None))):
            raise ValueError("compilerOptions.paths or baseUrl has the wrong type")
    except (OSError, ValueError, AttributeError) as err:
        return None, {}, (name, "{}: {}".format(type(err).__name__, err))
    return (None if base is None else posixpath.normpath(base)), paths, None


def package_name(spec):
    """The external package a bare specifier names."""
    parts = spec.split("/")
    return "/".join(parts[:2]) if spec.startswith("@") and len(parts) > 1 else parts[0]


class _JsResolver:
    def __init__(self, known, base_url, paths):
        self.known, self.base_url, self.paths = known, base_url, paths

    def file(self, path):
        """The known source file `path` names, trying extensions, a `.js`
        suffix's TypeScript twin and `index`."""
        stem, suffix = posixpath.splitext(path)
        candidates = [path] + [path + s for s in JS_SUFFIXES]
        candidates += [stem + twin for twin in TS_TWINS.get(suffix, ())]
        candidates += [_join(path, ["index" + s]) for s in JS_SUFFIXES]
        return next((c for c in candidates if c in self.known), None)

    def _mapped(self, spec):
        exact = [(key, "") for key in self.paths if key == spec]
        wild = sorted(
            (
                key
                for key in self.paths
                if "*" in key and _star_match(key, spec) is not None
            ),
            key=lambda key: -len(key.split("*", 1)[0]),
        )
        base = self.base_url or "."
        for key, star in exact + [(key, _star_match(key, spec)) for key in wild]:
            targets = self.paths[key] if isinstance(self.paths[key], list) else []
            for target in targets:
                hit = self.file(_join(base, [str(target).replace("*", star, 1)]))
                if hit:
                    return hit
        return None

    def resolve(self, importer, spec):
        """`(internal path or None, external name or None)` for a specifier.

        Implements: LLR-721
        """
        if spec.startswith(("./", "../")) or spec in (".", ".."):
            path = _join(posixpath.dirname(importer) or ".", [spec])
            if path.startswith(".."):
                return None, spec
            return self.file(path), None
        hit = self._mapped(spec)
        if hit is None and self.base_url is not None:
            hit = self.file(_join(self.base_url, [spec]))
        return (hit, None) if hit else (None, package_name(spec))


def _star_match(key, spec):
    head, tail = key.split("*", 1)
    fits = (
        spec.startswith(head)
        and spec.endswith(tail)
        and len(spec) >= len(head) + len(tail)
    )
    return spec[len(head) : len(spec) - len(tail)] if fits else None


def js_graph(root, exclude=()):
    """The JS/TS import graph under `root`.

    Implements: LLR-721
    """
    root = Path(root)
    files = source_files(root, JS_SUFFIXES, exclude)
    graph = Graph(files)
    base_url, paths, problem = read_js_config(root)
    if problem:
        graph.unread.append(problem)
    resolver = _JsResolver(frozenset(files), base_url, paths)
    for rel in files:
        try:
            tokens = js_tokens((root / rel).read_bytes().decode("utf-8-sig"))
        except (OSError, UnicodeDecodeError, UnclosedLiteral) as err:
            graph.unread.append((rel, "{}: {}".format(type(err).__name__, err)))
            continue
        for spec in js_specifiers(tokens):
            hit, external = resolver.resolve(rel, spec)
            if hit:
                graph.add(rel, hit, "module")
            elif external:
                graph.add(rel, external, "module", external=True)
    return graph


# --- the contracts -------------------------------------------------------------


class _Tarjan:
    def __init__(self, graph):
        self.graph, self.index, self.low = graph, {}, {}
        self.stack, self.on_stack, self.found = [], set(), []

    def _open(self, node, work):
        self.index[node] = self.low[node] = len(self.index)
        self.stack.append(node)
        self.on_stack.add(node)
        work.append(
            (node, iter(sorted(n for n in self.graph.get(node, ()) if n in self.graph)))
        )

    def _close(self, node):
        if self.low[node] != self.index[node]:
            return
        component = []
        while not component or component[-1] != node:
            component.append(self.stack.pop())
            self.on_stack.discard(component[-1])
        if len(component) > 1:
            self.found.append(tuple(sorted(component)))

    def _visit(self, root):
        work = []
        self._open(root, work)
        while work:
            node, successors = work[-1]
            nxt = next(successors, None)
            if nxt is None:
                work.pop()
                self._close(node)
                if work:
                    parent = work[-1][0]
                    self.low[parent] = min(self.low[parent], self.low[node])
            elif nxt not in self.index:
                self._open(nxt, work)
            elif nxt in self.on_stack:
                self.low[node] = min(self.low[node], self.index[nxt])

    def run(self):
        for node in sorted(self.graph):
            if node not in self.index:
                self._visit(node)
        return sorted(self.found)


def strongly_connected(graph):
    """Every strongly connected component of two or more nodes in `graph`
    (`{node: successors}`), as sorted tuples, sorted. Iterative Tarjan.

    Implements: LLR-722
    """
    return _Tarjan(graph).run()


def _chain(previous, node):
    """The breadth-first path from the search's start to `node`."""
    path = [node]
    while previous[path[-1]] is not None:
        path.append(previous[path[-1]])
    return path[::-1]


def _cycle_path(edges, members):
    """One cycle through the smallest member, by breadth-first search."""
    start, inside = members[0], set(members)
    previous, queue = {start: None}, deque([start])
    while queue:
        node = queue.popleft()
        for nxt in sorted(edges.get(node, ())):
            if nxt == start:
                return _chain(previous, node) + [start]
            if nxt in inside and nxt not in previous:
                previous[nxt] = node
                queue.append(nxt)
    return list(members)


def _kept(row, src, table):
    keep_function = table.get("function_body_imports", False)
    ignore = table.get("ignore", [])
    return {
        dst: kind
        for dst, kind in row.items()
        if (keep_function or kind == "module")
        and not any(matches([a], src) and matches([b], dst) for a, b in ignore)
    }


def effective(graph, table):
    """`(edges, external)` with function edges dropped unless the table keeps
    them, and every `ignore` pair's edges dropped."""
    edges = {src: _kept(row, src, table) for src, row in graph.edges.items()}
    external = {src: _kept(row, src, table) for src, row in graph.external.items()}
    return edges, external


def cycle_findings(edges, _external, _table):
    return [
        "CYCLE: " + " -> ".join(_cycle_path(edges, members))
        for members in strongly_connected(edges)
    ]


def _first_match(sets, module):
    return next((i for i, globs in enumerate(sets) if matches(globs, module)), None)


def layer_findings(edges, _external, table):
    layers = table.get("layers", [])
    sets = [layer["modules"] for layer in layers]
    out = []
    for src, row in sorted(edges.items()):
        low = _first_match(sets, src)
        for dst in sorted(row) if low is not None else ():
            high = _first_match(sets, dst)
            if high is not None and high > low:
                out.append(
                    "LAYER: {} ({}) imports {} ({}), a higher layer".format(
                        src, layers[low]["name"], dst, layers[high]["name"]
                    )
                )
    return out


def _leaks(edges, external, start, forbid):
    previous, queue, out, seen = {start: None}, deque([start]), [], set()
    while queue:
        node = queue.popleft()
        for name in sorted(n for n in external.get(node, ()) if matches(forbid, n)):
            if name not in seen:
                seen.add(name)
                out.append((name, _chain(previous, node) + [name]))
        for nxt in sorted(n for n in edges.get(node, ()) if n not in previous):
            previous[nxt] = node
            queue.append(nxt)
    return out


def light_findings(edges, external, table):
    out = []
    for rule in table.get("light", []):
        for module in sorted(m for m in edges if matches(rule["modules"], m)):
            out += [
                "LIGHT: {} reaches {}: {}".format(module, name, " -> ".join(chain))
                for name, chain in _leaks(edges, external, module, rule["forbid"])
            ]
    return out


def forbidden_findings(edges, external, table):
    out = []
    for rule in table.get("forbidden", []):
        for src in sorted(m for m in edges if matches(rule["from"], m)):
            hits = [d for d in edges[src] if matches(rule.get("to", []), d)]
            hits += [
                d
                for d in external.get(src, ())
                if matches(rule.get("to_external", []), d)
            ]
            out += [
                "FORBIDDEN ({}): {} imports {}".format(rule["name"], src, d)
                for d in sorted(hits)
            ]
    return out


def independence_findings(edges, _external, table):
    out = []
    for rule in table.get("independence", []):
        for src, row in sorted(edges.items()):
            mine = _first_match(rule["groups"], src)
            theirs = [
                d
                for d in sorted(row)
                if _first_match(rule["groups"], d) not in (None, mine)
            ]
            out += [
                "INDEPENDENCE ({}): {} imports {}".format(rule["name"], src, d)
                for d in (theirs if mine is not None else [])
            ]
    return out


KIND_CHECKS = (
    cycle_findings,
    layer_findings,
    light_findings,
    forbidden_findings,
    independence_findings,
)


def findings(graph, table):
    """Every finding one language's graph draws from its declared table: cycles
    always, then each declared contract kind.

    Implements: LLR-722
    """
    edges, external = effective(graph, table)
    out = []
    for check in KIND_CHECKS:
        out += check(edges, external, table)
    return out


def run(root, declaration):
    """`(findings, unread)` over both languages under `root`.

    Implements: LLR-723
    """
    declaration = declaration or {}
    exclude = declaration.get("exclude", [])
    found, unread = [], []
    for label in ("python", "js"):
        table = declaration.get(label, {})
        if label == "python":
            graph = python_graph(root, table.get("roots", []), exclude)
        else:
            graph = js_graph(root, exclude)
        found += ["{}: {}".format(label, line) for line in findings(graph, table)]
        unread += graph.unread
    return found, unread


def _parser():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--root", default=".", help="the tree to read (default: .)")
    parser.add_argument(
        "--contracts",
        help="the declaration, relative to --root; a named file must exist "
        "(default: docs/import-contracts.toml, cycles only when absent)",
    )
    parser.add_argument(
        "--strict", action="store_true", help="exit 1 on any finding or file not read"
    )
    return parser


def main(argv=None):
    """Report, or under `--strict` gate; exit 2 on a refused declaration.

    Implements: LLR-723
    """
    utf8_console()
    args = _parser().parse_args(argv)
    root = Path(args.root)
    if not root.is_dir():
        print(
            "check_imports: refused: --root {} is not a folder".format(root),
            file=sys.stderr,
        )
        return 2
    path = root / (args.contracts or DECLARATION)
    if args.contracts is not None and not path.is_file():
        msg = "check_imports: refused: --contracts {}: no such file under {}"
        print(msg.format(args.contracts, root), file=sys.stderr)
        return 2
    try:
        declaration = read_declaration(path)
    except DeclarationError as err:
        print("check_imports: refused {}: {}".format(path, err), file=sys.stderr)
        return 2
    if declaration is None:
        print("check_imports: no declaration at {}: checking cycles only".format(path))
    found, unread = run(root, declaration)
    for line in found:
        print(line)
    for rel, why in unread:
        print("NOTICE: not read: {}: {}".format(rel, why))
    print(
        "check_imports: {} finding(s), {} file(s) not read".format(
            len(found), len(unread)
        )
    )
    return 1 if args.strict and (found or unread) else 0


if __name__ == "__main__":
    sys.exit(main())
