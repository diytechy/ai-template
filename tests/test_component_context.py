"""A work item's component context, derived from the rows (SR-254).

The derivation (`component_context.component_context`) is pure: it takes the
five tiers' rows, the work item's cited requirements or, when it cites none,
the interface identifiers its specification's context and done-when sections
cite (`kitlib.registry.spec_interface_tokens`), each interface's form and home
as the effective-contract reader answers, and each file's component
declaration. It answers the components the work item's requirements reach,
each with its ancestry, its reached interfaces, their forms and constraining
rows, and its files; the requirements reaching no component as unplaced; and
each identifier naming no live row as unknown (LLR-635 to LLR-637).

The derivation's cases build their rows in memory.
"""

import pytest
from conftest import load_script

from kitlib import registry as kregistry
from kitlib import spine as kspine

pytestmark = pytest.mark.smoke

cc = load_script("component_context")


def _rows(srs=(), llrs=(), tcs=(), ifs=(), cmps=()):
    return cc.SpineRows(list(srs), list(llrs), list(tcs), list(ifs), list(cmps))


def _sr(rid, constrains=""):
    return {"SR-ID": rid, "Constrains": constrains}


def _llr(rid, srs="", parent="", constrains=""):
    return {"LLR-ID": rid, "SR-Refs": srs, "Parent": parent, "Constrains": constrains}


def _tc(rid, verifies):
    return {"TC-ID": rid, "Verifies": verifies}


def _if(rid, owner, channel="call", data=""):
    return {"IF-ID": rid, "Owner": owner, "Channel": channel, "Data": data}


def _cmp(rid, name, part_of=""):
    return {"CMP-ID": rid, "Name": name, "PartOf": part_of}


def _ids(ctx):
    return [c.id for c in ctx.components]


def _entry(ctx, cid):
    return next(c for c in ctx.components if c.id == cid)


# --- TC-755: the requirements reach their components (LLR-635) ---------------

# One cited requirement, SR-1. Its top-level design row LLR-1 constrains IF-1,
# which the first component owns; LLR-2 is LLR-1's child, verified by TC-2,
# which names IF-2, the second component's; LLR-3 constrains IF-3, an external
# party's; LLR-4, of another requirement, constrains IF-1 too. Every tier has
# an example row, the example case naming IF-4, which the third component
# owns. The second component's parent is the third, the third's the fourth and
# the fourth's the third again; the first component's parent is the fifth,
# whose parent is the first.
REACH_ROWS = _rows(
    srs=[_sr("SR-1"), _sr("SR-2"), _sr("SR-000")],
    llrs=[
        _llr("LLR-1", srs="SR-1", constrains="IF-1"),
        _llr("LLR-2", parent="LLR-1"),
        _llr("LLR-3", srs="SR-1", constrains="IF-3"),
        _llr("LLR-4", srs="SR-2", constrains="IF-1"),
        _llr("LLR-000", srs="SR-1", constrains="IF-000"),
    ],
    tcs=[_tc("TC-2", "LLR-2; IF-2"), _tc("TC-000", "LLR-1; IF-4")],
    ifs=[
        _if("IF-1", "CMP-1", data="form one"),
        _if("IF-2", "CMP-2", channel="file", data="form two"),
        _if("IF-3", "external:git", channel="git"),
        _if("IF-4", "CMP-3"),
        _if("IF-000", "CMP-1"),
    ],
    cmps=[
        _cmp("CMP-1", "first", "CMP-5"),
        _cmp("CMP-2", "second", "CMP-3"),
        _cmp("CMP-3", "third", "CMP-4"),
        _cmp("CMP-4", "fourth", "CMP-3"),
        _cmp("CMP-5", "fifth", "CMP-1"),
        _cmp("CMP-000", "example", ""),
    ],
)
DECLARED = {
    "src/a.py": "CMP-1",
    "src/c.py": "CMP-1",
    "src/b.py": "CMP-2",
    "src/d.py": "CMP-3",
    "src/x.py": "CMP-000",
}


def test_the_requirements_reach_their_components_interfaces_rows_and_files():
    """Implements: TC-755"""
    ctx = cc.component_context(REACH_ROWS, srs=["SR-1"], declared=DECLARED)
    assert ctx.cited == ["SR-1"]
    assert _ids(ctx) == ["CMP-1", "CMP-2"]
    first, second = _entry(ctx, "CMP-1"), _entry(ctx, "CMP-2")
    assert first.name == "first" and second.name == "second"
    # Every row constraining or observed at a reached interface, whichever
    # work item cites it: the other requirement's LLR-4 beside LLR-1.
    assert [(i.id, i.channel, i.rows) for i in first.interfaces] == [
        ("IF-1", "call", ["LLR-1", "LLR-4"])
    ]
    # The child, below LLR-1 in the requirement tree, is observed at IF-2.
    assert [(i.id, i.channel, i.rows) for i in second.interfaces] == [
        ("IF-2", "file", ["LLR-2"])
    ]
    assert (first.held, second.held) == (1, 1)
    assert first.files == ["src/a.py", "src/c.py"]
    assert second.files == ["src/b.py"]
    # No example row appears: not LLR-000, not TC-000's IF-4 and its owner.
    flat = repr(ctx)
    assert "-000" not in flat and "IF-4" not in flat


def test_an_external_owner_reaches_no_component():
    """Implements: TC-755"""
    ctx = cc.component_context(REACH_ROWS, srs=["SR-1"], declared=DECLARED)
    reached = [i.id for c in ctx.components for i in c.interfaces]
    assert "IF-3" not in reached
    assert not [c for c in _ids(ctx) if not c.startswith("CMP-")]
    assert ctx.unknown == []


class _Bounded(dict):
    """A component mapping that refuses past a fixed number of lookups: the
    guard that turns a walk that never ends into a failure."""

    def __init__(self, rows, limit=200):
        super().__init__(rows)
        self.left = limit

    def __getitem__(self, key):
        self.left -= 1
        if self.left < 0:
            raise RuntimeError("the ancestor walk did not end")
        return super().__getitem__(key)


def test_ancestors_run_nearest_first_each_once_through_a_cycle():
    """Implements: TC-755"""
    cmps = _Bounded({r["CMP-ID"]: r for r in REACH_ROWS.cmps})
    unknown = []
    assert cc.component_ancestors("CMP-2", cmps, unknown) == ["CMP-3", "CMP-4"]
    assert cc.component_ancestors("CMP-1", cmps, unknown) == ["CMP-5"]
    assert unknown == []
    ctx = cc.component_context(REACH_ROWS, srs=["SR-1"], declared=DECLARED)
    assert _entry(ctx, "CMP-2").ancestors == ["CMP-3", "CMP-4"]
    assert _entry(ctx, "CMP-1").ancestors == ["CMP-5"]


# --- TC-756: unplaced and unknown (LLR-636) -----------------------------------

# Four cited requirements and SR-999, which names no row. SR-1's design row
# LLR-11 reaches the first component through IF-1 and names IF-99, which has no
# row; its child LLR-12 constrains nothing. SR-2 has no design row and
# constrains nothing. SR-3's only design row LLR-31 constrains IF-3, an
# external party's. SR-4 itself constrains IF-4, the fourth component's, IF-99
# again, and IF-5, whose owner CMP-55 has no row. The fourth component's
# parent CMP-66 has no row.
LOOSE_ROWS = _rows(
    srs=[_sr("SR-1"), _sr("SR-2"), _sr("SR-3"), _sr("SR-4", "IF-4; IF-99; IF-5")],
    llrs=[
        _llr("LLR-11", srs="SR-1", constrains="IF-1; IF-99"),
        _llr("LLR-12", parent="LLR-11"),
        _llr("LLR-31", srs="SR-3", constrains="IF-3"),
    ],
    ifs=[
        _if("IF-1", "CMP-1"),
        _if("IF-3", "external:git", channel="git"),
        _if("IF-4", "CMP-4"),
        _if("IF-5", "CMP-55"),
    ],
    cmps=[_cmp("CMP-1", "first"), _cmp("CMP-4", "fourth", "CMP-66")],
)
LOOSE_SRS = ["SR-1", "SR-2", "SR-3", "SR-4", "SR-999"]


def test_unreached_requirements_are_unplaced():
    """Implements: TC-756"""
    ctx = cc.component_context(LOOSE_ROWS, srs=LOOSE_SRS)
    assert ctx.unplaced == ["SR-2", "SR-3", "LLR-12", "LLR-31"]
    assert "SR-1" not in ctx.unplaced and "SR-4" not in ctx.unplaced


def test_dangling_identifiers_are_unknown_and_followed_no_further():
    """Implements: TC-756"""
    ctx = cc.component_context(LOOSE_ROWS, srs=LOOSE_SRS)
    assert ctx.cited == ["SR-1", "SR-2", "SR-3", "SR-4"]
    # IF-5's owner has no row, so IF-5 reaches no component.
    assert _ids(ctx) == ["CMP-1", "CMP-4"]
    reached = [i.id for c in ctx.components for i in c.interfaces]
    assert reached == ["IF-1", "IF-4"]
    assert ctx.unknown == ["SR-999", "IF-99", "CMP-55", "CMP-66"]
    assert _entry(ctx, "CMP-4").ancestors == []


# --- TC-757: a work item citing no requirement (LLR-637) ----------------------

TOKEN_SPEC = """+++
id = "WI-9"
title = "A row naming IF-4 in its title"
sr_refs = []
+++

## Context

Acts on IF-1, and on IF-1 again, beside SUBIF-5.

## Scope answers

- **S1.** Mentions IF-3 in passing.

## Done-when

- [ ] IF-2 holds, and so does IF-404.
"""
TOKEN_ROWS = _rows(
    srs=[_sr("SR-1")],
    llrs=[
        _llr("LLR-1", srs="SR-7", constrains="IF-1"),
        _llr("LLR-2", srs="SR-7", constrains="IF-2"),
        _llr("LLR-9", srs="SR-1", constrains="IF-9"),
    ],
    ifs=[_if("IF-{}".format(n), "CMP-{}".format(n)) for n in (1, 2, 3, 4, 5, 9)],
    cmps=[_cmp("CMP-{}".format(n), "c{}".format(n)) for n in (1, 2, 3, 4, 5, 9)],
)
TOKEN_FORMS = {"IF-1": kspine.Contract("form one", None)}


def test_with_no_requirements_the_context_and_done_when_tokens_are_read():
    """Implements: TC-757"""
    tokens = kregistry.spec_interface_tokens(TOKEN_SPEC)
    assert tokens == ["IF-1", "IF-2", "IF-404"]
    ctx = cc.component_context(TOKEN_ROWS, tokens=tokens, forms=TOKEN_FORMS)
    assert ctx.cited == ["IF-1", "IF-2"]
    assert _ids(ctx) == ["CMP-1", "CMP-2"]
    one = _entry(ctx, "CMP-1").interfaces[0]
    assert (one.id, one.form, one.home, one.rows) == (
        "IF-1",
        "form one",
        None,
        ["LLR-1"],
    )
    assert _entry(ctx, "CMP-2").interfaces[0].rows == ["LLR-2"]
    assert ctx.unknown == ["IF-404"]
    assert ctx.unplaced == []


def test_with_requirements_no_spec_token_is_read():
    """Implements: TC-757"""
    tokens = kregistry.spec_interface_tokens(TOKEN_SPEC)
    ctx = cc.component_context(TOKEN_ROWS, srs=["SR-1"], tokens=tokens)
    assert ctx.cited == ["SR-1"]
    assert _ids(ctx) == ["CMP-9"]
    assert ctx.unknown == []
