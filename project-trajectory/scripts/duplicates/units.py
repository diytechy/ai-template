"""The duplicate finder's unit record and its language-reader seam (WI-1152).

A UNIT is one function, method or nested function, named by qualified name.
Every mode reads units alone: the identical key, the token stream, the
behaviour features and the direct calls. So a language is one READER: an
object with `family`, `extensions`, `read(rel, text)` returning the file's
units (raising `ReadError` when the file cannot be read as that language), and
`blank(text)` returning the text with comments and docstrings blanked and its
line count kept, for the rule mode. `readers.READERS` lists them. Units
compare only within one family.

Implements: SR-182, LLR-709

Component: CMP-007
"""

from dataclasses import dataclass, field

# A unit with fewer code lines than this is not compared: below it every
# one-line getter would pair with every other.
MIN_CODE_LINES = 3


class ReadError(Exception):
    """A file a reader claims but cannot read (it does not parse or decode)."""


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
