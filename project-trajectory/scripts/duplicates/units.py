"""The duplicate finder's unit record and its language-reader seam (WI-1152).

A UNIT is one function, method or nested function, named by qualified name.
Every mode reads units alone: the identical key, the token stream, the
behaviour features and the direct calls. So a language is one READER, a
`Reader` subclass with `family`, `extensions`, `read(rel, text)` returning
the file's units (raising `ReadError` when the file cannot be read as that
language, too deeply nested included, or `NotRead` when a tool the reader
needs is missing or failed), `blank(text)` returning the text with
comments and docstrings blanked and its line count kept, for the rule mode,
and `is_test(rel)`, whether a path of its language is a test (the default
knows `tests`/`test` directories and `test_*`/`*_test` file names). An
optional `prepare(root, rels)` runs once before any `read` with every path
the reader claims in the run (the PowerShell reader runs `pwsh` there, once;
WI-1153). The rule scan blanks a file whether or not its units could be
read. `readers.READERS` lists them. Units compare only within one family.

What a reader must fill on each `Unit`, for the wrapper filter:

  * `calls` — a frozenset of the unit's direct calls, each a tuple:
    `("name", name, origin)` for a call by bare name, `name` the callee's
    own name (an import alias undone) and `origin` "" when the file imports
    no such name (the callee is defined in the caller's own file), else the
    module it is imported from as a `/`-separated path without extension:
    anchored at the root with a leading `/` when the reader resolved it (a
    relative import), else matched as a whole-segment suffix of the callee's
    path; and `("self", name, cls)` for a call through the unit's own
    instance or class receiver, `cls` the qualified name of the class that
    holds the caller. A call through any other receiver is not listed.
  * `is_method` — the unit is defined directly in a class body, its class
    being its qualified name less the last part.

And, for a family whose redefinition is reported (`modes.REDEFINED`):

  * `scope` — the block the definition stands in, as a tuple a reader
    builds: two definitions of one name are one redefinition only when their
    scopes are equal (WI-1153).

The walk skips only `__pycache__` and dot directories, so a vendored tree a
new language brings (`node_modules`, `vendor`) is read unless the rules
file's `exclude` globs cover it; a reader never skips paths itself.

Implements: SR-182, LLR-709, LLR-676

Component: CMP-007
"""

from dataclasses import dataclass, field
from pathlib import PurePosixPath

# A unit with fewer code lines than this is not compared: below it every
# one-line getter would pair with every other.
MIN_CODE_LINES = 3


class ReadError(Exception):
    """A file a reader claims but cannot read (it does not parse or decode)."""


class NotRead(ReadError):
    """A file its reader could not read for a reason outside the file (a
    missing or failing tool); the message is the whole notice."""


class Reader:
    """The seam a language implements; `is_test` has a default."""

    family = ""
    extensions = ()

    def prepare(self, root, rels):
        """Called once per run, before any `read`, with every path of the
        run this reader claims; a no-op unless the reader reads in bulk."""

    def read(self, rel, text):
        raise NotImplementedError

    def blank(self, text):
        raise NotImplementedError

    def is_test(self, rel):
        """A path with a `tests` or `test` directory part, or a file named
        `test_*` or `*_test.<ext>`."""
        parts = PurePosixPath(rel).parts
        if any(p in ("tests", "test") for p in parts[:-1]):
            return True
        name = parts[-1] if parts else ""
        return name.startswith("test_") or name.rsplit(".", 1)[0].endswith("_test")


@dataclass
class Unit:
    """One function, method or nested function, as every mode reads it."""

    path: str
    qualname: str
    family: str
    line: int
    end_line: int
    code_lines: int
    digest: str
    key: str
    tokens: list = field(default_factory=list)
    features: dict = field(default_factory=dict)
    calls: frozenset = frozenset()
    is_method: bool = False
    member: str = ""
    test: bool = False
    scope: tuple = ()

    @property
    def name(self):
        """The unit's own simple name."""
        return self.qualname.rsplit(".", 1)[-1]

    @property
    def compared(self):
        return self.code_lines >= MIN_CODE_LINES


def name_members(units):
    """Give each unit its member id, `<path>::<qualname>`, a repeated
    qualified name in one file suffixed `#2`, `#3`."""
    seen = {}
    for unit in units:
        base = "{}::{}".format(unit.path, unit.qualname)
        seen[base] = seen.get(base, 0) + 1
        unit.member = base if seen[base] == 1 else "{}#{}".format(base, seen[base])
    return units
