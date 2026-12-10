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
from conftest import ROOT, load_script, reserved_watermark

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


# One cited requirement, SR-1, constrains IF-1, the first component's, as does
# its design row LLR-1, which also constrains IF-2, the same component's; LLR-1's
# child LLR-2 is verified by TC-2, which names IF-2; SR-1's second design row
# LLR-3 constrains IF-3, the second component's; LLR-9, of another requirement,
# constrains IF-1 too.
HOLD_ROWS = _rows(
    srs=[_sr("SR-1", "IF-1"), _sr("SR-2")],
    llrs=[
        _llr("LLR-1", srs="SR-1", constrains="IF-1; IF-2"),
        _llr("LLR-2", parent="LLR-1"),
        _llr("LLR-3", srs="SR-1", constrains="IF-3"),
        _llr("LLR-9", srs="SR-2", constrains="IF-1"),
    ],
    tcs=[_tc("TC-2", "LLR-2; IF-2")],
    ifs=[_if("IF-1", "CMP-1"), _if("IF-2", "CMP-1"), _if("IF-3", "CMP-2")],
    cmps=[_cmp("CMP-1", "first"), _cmp("CMP-2", "second")],
)


def test_a_component_holds_each_requirement_at_its_interfaces_once_in_its_own_right():
    """Implements: TC-755"""
    ctx = cc.component_context(HOLD_ROWS, srs=["SR-1"])
    first, second = _entry(ctx, "CMP-1"), _entry(ctx, "CMP-2")
    assert [(i.id, i.rows) for i in first.interfaces] == [
        ("IF-1", ["LLR-1", "LLR-9", "SR-1"]),
        ("IF-2", ["LLR-1", "LLR-2"]),
    ]
    # SR-1, LLR-1 (once, though it constrains both) and LLR-2, each counted as
    # the row it is; LLR-9 is another requirement's.
    assert (first.held, second.held) == (3, 1)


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


# SR-7 itself, and SR-8 through its one design row LLR-81, constrain only IF-7,
# whose owner CMP-77 has no row: neither reaches an interface a live component
# owns.
UNKNOWN_OWNER_ROWS = _rows(
    srs=[_sr("SR-7", "IF-7"), _sr("SR-8")],
    llrs=[_llr("LLR-81", srs="SR-8", constrains="IF-7")],
    ifs=[_if("IF-7", "CMP-77")],
    cmps=[_cmp("CMP-1", "first")],
)


def test_a_requirement_reaching_only_an_unknown_owner_is_unplaced():
    """Implements: TC-756"""
    ctx = cc.component_context(UNKNOWN_OWNER_ROWS, srs=["SR-7", "SR-8"])
    assert ctx.components == []
    assert ctx.unplaced == ["SR-7", "SR-8", "LLR-81"]
    assert ctx.unknown == ["CMP-77"]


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


# --- TC-755's forms: read through the effective-contract reader --------------


def _write(root, rel, text):
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(text.encode("utf-8"))


def _mod(component, contracts=""):
    return '"""A module.\n\nComponent: {}\n\n{}"""\nX = 1\n'.format(
        component, contracts
    )


def _if_row(iid, owner, far, data):
    return (
        '[interface.{}]\nowner = "{}"\nrequestors = ["{}"]\nchannel = "call"\n'
        "data = {}\n\n".format(iid, owner, far, kspine.toml_text(data))
    )


def _llr_row(lid, srs, constrains):
    return '[design.{}]\nsr_refs = ["{}"]\nconstrains = ["{}"]\n\n'.format(
        lid, srs, constrains
    )


def _repo(root, files, ifs, llrs, srs=("SR-001",)):
    """A repository whose source root is `scripts`, with two components, the
    requirement, design and interface rows given and the files `files`."""
    _write(root, "docs/stack.ini", "[paths]\nsrc = scripts\n")
    _write(
        root,
        "docs/requirements/components.toml",
        "".join(
            '[component.{}]\nname = "{}"\ncategory = "software"\n'
            'status = "Accepted"\n\n'.format(cid, name)
            for cid, name in (("CMP-001", "the first"), ("CMP-002", "the second"))
        ),
    )
    _write(
        root,
        "docs/requirements/system-requirements.toml",
        "".join('[requirement.{}]\ntitle = "a need"\n\n'.format(s) for s in srs),
    )
    _write(root, "docs/requirements/low-level-requirements.toml", llrs)
    _write(root, "docs/requirements/interfaces.toml", ifs)
    for rel, text in files.items():
        _write(root, rel, text)
    return root


def _form_repo(root):
    """The first component owns IF-999 and IF-1000: IF-999's body is stated in
    `scripts/a.py`, a file of its owner, beside a stale data cell; IF-1000's
    form is its data cell."""
    return _repo(
        root,
        {
            "scripts/a.py": _mod(
                "CMP-001",
                "Contracts: IF-999 — the seam.\n\n"
                "Contract IF-999: the body form,\n    on two lines.\n",
            ),
            "scripts/b.py": _mod("CMP-002"),
        },
        _if_row("IF-999", "CMP-001", "CMP-002", "the stale cell form")
        + _if_row("IF-1000", "CMP-001", "CMP-002", "the cell form"),
        _llr_row("LLR-001", "SR-001", "IF-999")
        + _llr_row("LLR-002", "SR-001", "IF-1000"),
    )


def test_each_form_is_read_through_the_effective_contract_reader(tmp_path):
    """Implements: TC-755"""
    root = _form_repo(tmp_path)
    block = cc.component_context_block(root, "WI-1", ["SR-001"])
    lines = block.splitlines()
    assert (
        lines[0] == "Component context of WI-1, derived from its requirements SR-001:"
    )
    # The stale data cell never stands where the body's form belongs.
    assert "the stale cell form" not in block
    one = lines.index(
        "  IF-999 (call), form read from scripts/a.py; "
        "constrained or observed by: LLR-001"
    )
    assert lines[one + 1 : one + 3] == ["    the body form,", "    on two lines."]
    two = lines.index(
        "  IF-1000 (call), form read from its row; constrained or observed by: LLR-002"
    )
    assert lines[two + 1] == "    the cell form"
    # One component's interfaces come in id order: 999 before 1000.
    assert one < two
    assert "  Files (1): scripts/a.py" in lines


# --- TC-758: the block's order, bound and opening (LLR-638) -------------------

# Each ordering key decides against the keys after it: CMP-40 holds three of
# the work item's requirements, is numbered above every other component and
# owns one reached interface, fewer than CMP-30's two; CMP-30 is numbered above
# nine and ten. Ordering by number alone puts CMP-40 last, and ordering by
# reached interfaces before requirements held puts CMP-30 first.
ORDER_ROWS = _rows(
    srs=[_sr("SR-1")],
    llrs=[
        _llr("LLR-1", srs="SR-1", constrains="IF-40"),
        _llr("LLR-2", srs="SR-1", constrains="IF-40"),
        _llr("LLR-3", srs="SR-1", constrains="IF-40"),
        _llr("LLR-4", srs="SR-1", constrains="IF-31; IF-32"),
        _llr("LLR-5", srs="SR-1", constrains="IF-9"),
        _llr("LLR-6", srs="SR-1", constrains="IF-10"),
    ],
    ifs=[
        _if("IF-40", "CMP-40"),
        _if("IF-31", "CMP-30"),
        _if("IF-32", "CMP-30"),
        _if("IF-9", "CMP-9"),
        _if("IF-10", "CMP-10"),
    ],
    cmps=[_cmp(c, c.lower()) for c in ("CMP-9", "CMP-10", "CMP-30", "CMP-40")],
)


def test_components_order_by_held_then_interfaces_then_number():
    """Implements: TC-758"""
    ctx = cc.component_context(ORDER_ROWS, srs=["SR-1"])
    assert [(c.id, c.held, len(c.interfaces)) for c in ctx.components] == [
        ("CMP-40", 3, 1),
        ("CMP-30", 1, 2),
        ("CMP-9", 1, 1),
        ("CMP-10", 1, 1),
    ]
    block = cc.render_block("WI-1", ctx, True)
    heads = [ln.split(" ")[0] for ln in block.splitlines() if ln.startswith("CMP-")]
    assert heads == ["CMP-40", "CMP-30", "CMP-9", "CMP-10"]


def test_the_opening_line_names_what_the_context_was_derived_from():
    """Implements: TC-758"""
    by_srs = cc.component_context(ORDER_ROWS, srs=["SR-1"])
    assert cc.render_block("WI-1", by_srs, True).splitlines()[0] == (
        "Component context of WI-1, derived from its requirements SR-1:"
    )
    tokens = kregistry.spec_interface_tokens(TOKEN_SPEC)
    by_tokens = cc.component_context(TOKEN_ROWS, tokens=tokens)
    assert cc.render_block("WI-9", by_tokens, False).splitlines()[0] == (
        "Component context of WI-9, derived from the interfaces its specification "
        "cites IF-1, IF-2:"
    )


def _ctx(components, unplaced=(), unknown=()):
    return cc.ComponentContext(
        ["SR-1"], list(components), list(unplaced), list(unknown)
    )


def _component(cid, name, form, held=1):
    face = cc.ContextInterface("IF-" + cid[4:], "call", form, None, ["LLR-1"])
    return cc.ContextComponent(cid, name, [], held, [face], ["src/{}.py".format(name)])


def _padded(target):
    """Three components whose whole block measures `target` characters, the
    last one padded through its interface's form."""
    base = [_component("CMP-1", "one", "a form", 3), _component("CMP-2", "two", "b", 2)]
    short = base + [_component("CMP-3", "three", "x")]
    whole = cc.render_block("WI-1", _ctx(short, ["LLR-9"]), True, bound=10**9)
    pad = "x" * (1 + target - len(whole))
    return base + [_component("CMP-3", "three", pad)]


SUMMARY_THREE = (
    "CMP-3 three: summarized past the bound; reached interfaces: 1; files: 1"
)
# The opening line's tail for a work item whose context was derived from no
# live requirement and no live interface.
CITES_NEITHER = (
    "cites no live requirement and no live interface, so it has no component context."
)


@pytest.mark.parametrize("target", [11999, 12000, 12001])
def test_the_bound_keeps_the_block_whole_at_and_under_12000_and_summarizes_over(
    target,
):
    """Implements: TC-758"""
    ctx = _ctx(_padded(target), ["LLR-9"])
    whole = cc.render_block("WI-1", ctx, True, bound=10**9)
    assert len(whole) == target
    block = cc.render_block("WI-1", ctx, True)
    assert len(block) <= 12000
    if target <= 12000:
        assert block == whole
    else:
        before = whole[: whole.index("CMP-3 three:")]
        assert (
            block
            == before + SUMMARY_THREE + "\nUnplaced (no placement interface): LLR-9"
        )


def test_past_the_bound_every_later_component_is_one_line():
    """Implements: TC-758"""
    big = _component("CMP-1", "big", "y" * 13000, held=2)
    small = _component("CMP-2", "small", "z")
    block = cc.render_block("WI-1", _ctx([big, small]), True)
    assert block.splitlines() == [
        "Component context of WI-1, derived from its requirements SR-1:",
        "CMP-1 big: summarized past the bound; reached interfaces: 1; files: 1",
        "CMP-2 small: summarized past the bound; reached interfaces: 1; files: 1",
    ]


def test_a_block_whose_lists_pass_the_bound_ends_with_a_left_out_line():
    """Implements: TC-758"""
    unknown = ["SR-{}".format(1000 + n) for n in range(3000)]
    block = cc.render_block("WI-1", cc.ComponentContext([], [], [], unknown), True)
    assert len(block) <= 12000
    lines = block.splitlines()
    assert lines[0] == "WI-1 " + CITES_NEITHER
    listed = lines[1:-1]
    assert listed and all(ln.startswith("Unknown (no live row): ") for ln in listed)
    assert all(len(ln.split(": ", 1)[1].split(", ")) == 10 for ln in listed)
    left = 300 - len(listed)
    assert lines[-1] == (
        "({} of the block's lines left out past the 12,000-character bound)".format(
            left
        )
    )


# A work item citing no requirement whose specification cites only IF-3, which
# an external party owns (REACH_ROWS).
EXTERNAL_SPEC = """+++
id = "WI-3"
sr_refs = []
+++

## Context

Acts on IF-3 alone.

## Done-when

- [ ] IF-3 holds.
"""


def test_a_work_item_citing_neither_says_so_in_one_line():
    """Implements: TC-758"""
    nothing = cc.component_context(_rows(), tokens=[])
    assert cc.render_block("WI-1", nothing, False) == "WI-1 " + CITES_NEITHER
    # Identifiers naming no live row give the context nothing to derive from:
    # the same line, then the unknown list.
    dead_srs = cc.component_context(_rows(), srs=["SR-9"])
    assert cc.render_block("WI-1", dead_srs, True).splitlines() == [
        "WI-1 " + CITES_NEITHER,
        "Unknown (no live row): SR-9",
    ]
    dead_ifs = cc.component_context(_rows(), tokens=["IF-404"])
    assert cc.render_block("WI-1", dead_ifs, False).splitlines() == [
        "WI-1 " + CITES_NEITHER,
        "Unknown (no live row): IF-404",
    ]


def test_cited_requirements_reaching_no_component_are_named_in_one_line():
    """The requirement and the twenty-two design rows below it reach no
    component: the opening line names the requirement, and the twenty-three
    unplaced identifiers follow ten to a line, each line naming them unplaced.

    Implements: TC-758"""
    below = ["LLR-{}".format(n) for n in range(1, 23)]
    loose = cc.component_context(
        _rows(srs=[_sr("SR-1")], llrs=[_llr(lid, srs="SR-1") for lid in below]),
        srs=["SR-1"],
    )
    unplaced = ["SR-1"] + below
    lines = [unplaced[:10], unplaced[10:20], unplaced[20:]]
    assert [len(ids) for ids in lines] == [10, 10, 3]
    assert cc.render_block("WI-2", loose, True).splitlines() == [
        "Component context of WI-2, derived from its requirements SR-1: "
        "they reach no component.",
    ] + ["Unplaced (no placement interface): " + ", ".join(ids) for ids in lines]


def test_cited_interfaces_reaching_no_component_are_named_in_one_line():
    """Implements: TC-758"""
    tokens = kregistry.spec_interface_tokens(EXTERNAL_SPEC)
    assert tokens == ["IF-3"]
    external = cc.component_context(REACH_ROWS, tokens=tokens)
    assert (external.components, external.unplaced, external.unknown) == ([], [], [])
    assert cc.render_block("WI-3", external, False) == (
        "Component context of WI-3, derived from the interfaces its specification "
        "cites IF-3: they reach no component."
    )


def test_the_citing_neither_line_differs_from_each_reached_none_line():
    """Implements: TC-758"""
    neither = cc.render_block("WI-1", cc.component_context(_rows(), tokens=[]), False)
    by_srs = cc.component_context(_rows(srs=[_sr("SR-1")]), srs=["SR-1"])
    by_ifs = cc.component_context(REACH_ROWS, tokens=["IF-3"])
    for ctx, by_requirements in ((by_srs, True), (by_ifs, False)):
        assert ctx.components == []
        opening = cc.render_block("WI-1", ctx, by_requirements).splitlines()[0]
        assert opening != neither


# --- TC-759: the build and plan briefs carry the block (LLR-639) --------------

agent_brief = load_script("agent_brief")
review_brief = load_script("review_brief")
plan_runner = load_script("plan_runner")
plan_briefs = load_script("plan_briefs")
prompts = load_script("prompts")

WI = "WI-950"
SPEC_REL = "docs/work/active/wi-950/WI-950-plan-first.md"
BRIEF_SPEC = """+++
id = "WI-950"
title = "A row that plans first"
sr_refs = ["SR-001"]
planmode = "single"
+++

## Context

Acts on the first component.

## Done-when

- The gate holds the build.
"""
PRECEDENT = """+++
id = "WI-002"
title = "refuted"
sr_refs = ["SR-001"]
+++

## Deliverable

cancelled: REFUTED - no driving necessity
"""
ROW = {
    "WI-ID": WI,
    "Title": "A row that plans first",
    "SR-Refs": "SR-001",
    "Predecessors": "",
    "SpecRef": SPEC_REL,
    "Workstream": "",
    "SafetyClass": "",
}


def _brief_repo(root):
    """A repository whose work item cites SR-001, whose one design row reaches
    the first component through IF-001, beside a cancelled precedent on SR-001,
    the plan rubric and the id watermark a dual-plan round raises."""
    _repo(
        root,
        {"scripts/a.py": _mod("CMP-001"), "scripts/b.py": _mod("CMP-002")},
        _if_row("IF-001", "CMP-001", "CMP-002", "the cell form"),
        _llr_row("LLR-001", "SR-001", "IF-001"),
    )
    _write(root, SPEC_REL, BRIEF_SPEC)
    _write(root, "docs/work/cancelled/WI-002-refuted.md", PRECEDENT)
    _write(root, plan_runner.PLAN_RUBRIC, "# Rubric\n")
    _write(root, "docs/id-watermark", reserved_watermark({}))
    return root


def _fake_git(_root, *args):
    """The branch's log and changed files since its base, as git answers them."""
    return (0, "abc1234 earlier work") if args[0] == "log" else (0, "A\tearlier.txt")


def _worker(root, monkeypatch):
    monkeypatch.setattr(agent_brief, "git", _fake_git)
    return agent_brief.worker_prompt(root, {WI: ROW}, WI, "wi-950", "0" * 7)


def test_the_worker_brief_carries_the_block_between_the_joins_and_the_diff(
    tmp_path, monkeypatch
):
    """Implements: TC-759"""
    root = _brief_repo(tmp_path)
    prompt = _worker(root, monkeypatch)
    block = cc.component_context_block(root, WI, ["SR-001"])
    assert block.startswith(
        "Component context of WI-950, derived from its requirements SR-001:"
    )
    joins = prompt.index("- Context (advisory registry joins;")
    at = prompt.index("\n" + block + "\n")
    diff = prompt.index("- Current branch diff")
    assert joins < at < diff


def test_the_single_plan_brief_carries_the_block_after_its_inputs(tmp_path):
    """Implements: TC-759"""
    root = _brief_repo(tmp_path)
    text = review_brief.render_plan(root, WI, "p.md")
    block = cc.component_context_block(root, WI, ["SR-001"])
    inputs = text.index("- the runtime flows: `docs/runtime-flows.md`")
    heading = text.index("THE WORK ITEM'S COMPONENT CONTEXT")
    at = text.index("\n" + block + "\n")
    assert inputs < heading < at < text.index("THE PLAN CONTRACT")


def _round(root, monkeypatch, prompt_map=None, row=ROW):
    """The first planner prompt of a dual-plan round, its session refused so
    the round pages there."""
    seen = []

    def session(_template, _model, prompt, *_a, **_k):
        seen.append(prompt)
        return False, ""

    monkeypatch.setattr(plan_runner, "_dp_session", session)
    outcome, detail = plan_runner.run_dual_plan_round(
        root, WI, row, "unused", "unused", 1, prompt_map
    )
    assert outcome == "PAGE" and "session failed at PLAN" in detail, detail
    return seen[0]


PLANNER_SECTION = "### The work item's component context\n\n{{COMPONENT_CONTEXT}}\n\n"


def test_the_planner_brief_carries_the_block_and_an_older_override_composes(
    tmp_path, monkeypatch
):
    """Implements: TC-759"""
    root = _brief_repo(tmp_path)
    prompt = _round(root, monkeypatch)
    block = cc.component_context_block(root, WI, ["SR-001"])
    seams = prompt.index("### Declared interface seams")
    at = prompt.index("### The work item's component context\n\n" + block + "\n")
    assert seams < at < prompt.index("### Declared perspectives")
    # An operator's override written before the slot composes, with no block.
    shipped = plan_briefs.load_template(plan_briefs.HAT_PLANNER)
    assert PLANNER_SECTION in shipped
    older = tmp_path / "older-planner.md"
    older.write_text(shipped.replace(PLANNER_SECTION, ""), encoding="utf-8")
    prompt = _round(root, monkeypatch, {plan_briefs.HAT_PLANNER: str(older)})
    assert "Component context of WI-950" not in prompt
    assert "### Declared interface seams" in prompt


def test_no_judge_brief_declares_the_slot():
    """Implements: TC-759"""
    for hat in (plan_briefs.HAT_CRITIC, plan_briefs.HAT_ARBITER):
        text = plan_briefs.load_template(hat)
        assert not plan_briefs.declares_slot(text, plan_runner.COMPONENT_CONTEXT_SLOT)
    for key in (prompts.CRITIQUE, prompts.REVIEWER):
        assert "component_context" not in prompts.slots(prompts.load(key)), key


# The five registries the block reads, each made unparseable in turn.
REGISTRIES = [
    "docs/requirements/system-requirements.toml",
    "docs/requirements/low-level-requirements.toml",
    "docs/test/test-cases.toml",
    "docs/requirements/interfaces.toml",
    "docs/requirements/components.toml",
]
UNPARSEABLE = "[broken\nkey =\n"


@pytest.mark.parametrize("rel", REGISTRIES)
def test_an_unreadable_registry_renders_one_line_and_the_brief(
    tmp_path, monkeypatch, rel
):
    """Implements: TC-759"""
    root = _brief_repo(tmp_path)
    _write(root, rel, UNPARSEABLE)
    _both_render_one_line(root, monkeypatch, rel)


def _both_render_one_line(root, monkeypatch, naming):
    """The worker and single-plan briefs both render, each carrying the block
    as the one line naming `naming`."""
    worker = _worker(root, monkeypatch)
    plan = review_brief.render_plan(root, WI, "p.md")
    assert "Rules (the branch discipline):" in worker
    assert "THE PLAN CONTRACT" in plan
    for brief in (worker, plan):
        found = [
            line
            for line in brief.splitlines()
            if line.startswith("The component context of WI-950 could not be derived:")
        ]
        assert len(found) == 1, brief
        assert naming in found[0]
        assert "Component context of WI-950, derived" not in brief


def _refuse(*_args):
    raise OSError("scripts/a.py: the read failed")


def test_a_failing_contract_reader_renders_one_line_and_the_briefs(
    tmp_path, monkeypatch
):
    """Implements: TC-759"""
    root = _brief_repo(tmp_path)
    monkeypatch.setattr(
        agent_brief.component_context.contract_home, "effective_contracts", _refuse
    )
    _both_render_one_line(root, monkeypatch, "the contract bodies could not be read")


def test_a_failing_header_census_renders_one_line_and_the_briefs(tmp_path, monkeypatch):
    """Implements: TC-759"""
    root = _brief_repo(tmp_path)
    monkeypatch.setattr(
        agent_brief.component_context.arch_inputs, "component_headers", _refuse
    )
    _both_render_one_line(root, monkeypatch, "the component headers could not be read")


@pytest.mark.parametrize(
    "module, name, naming",
    [
        (
            "contract_home",
            "effective_contracts",
            "the contract bodies could not be read",
        ),
        ("arch_inputs", "component_headers", "the component headers could not be read"),
    ],
    ids=["bodies", "headers"],
)
def test_the_planner_brief_composes_with_one_line_when_bodies_or_headers_fail(
    tmp_path, monkeypatch, module, name, naming
):
    """Implements: TC-759"""
    root = _brief_repo(tmp_path)
    monkeypatch.setattr(getattr(agent_brief.component_context, module), name, _refuse)
    prompt = _round(root, monkeypatch)
    found = [
        line
        for line in prompt.splitlines()
        if line.startswith("The component context of WI-950 could not be derived:")
    ]
    assert len(found) == 1, prompt
    assert naming in found[0]
    assert "Component context of WI-950, derived" not in prompt
    at = prompt.index("### The work item's component context\n\n" + found[0] + "\n")
    assert prompt.index("### Declared interface seams") < at


@pytest.mark.parametrize("rel", REGISTRIES)
def test_an_unreadable_registry_stops_the_planner_round_before_its_brief(
    tmp_path, monkeypatch, rel
):
    """Implements: TC-759"""
    root = _brief_repo(tmp_path)
    _write(root, rel, UNPARSEABLE)
    seen = []

    def session(_template, _model, prompt, *_a, **_k):
        seen.append(prompt)
        return False, ""

    monkeypatch.setattr(plan_runner, "_dp_session", session)
    try:
        plan_runner.run_dual_plan_round(root, WI, ROW, "unused", "unused", 1)
    except SystemExit:
        # How the round stops is its own rows' to state, not this case's: the
        # exit some registries raise here is a filed defect, not an obligation.
        pass
    assert seen == []


def test_the_rest_of_the_brief_is_never_cut(tmp_path, monkeypatch):
    """Implements: TC-758"""
    root = _brief_repo(tmp_path)
    goal = "C1: the goal.\n" + "g" * (13000 - len("C1: the goal.\n"))
    assert len(goal) == 13000
    _write(root, "docs/goal.md", goal)
    bound = "b" * cc.COMPONENT_CONTEXT_BOUND
    monkeypatch.setattr(plan_runner.agent_brief, "work_item_context", lambda *a: bound)
    prompt = _round(root, monkeypatch, row=dict(ROW, SpecRef="docs/goal.md"))
    assert goal in prompt
    assert "\n" + bound + "\n" in prompt


# --- TC-760: the attended launcher's context command (LLR-640) -----------------


def test_the_context_command_writes_the_block_and_exits_0(tmp_path, capsys):
    """Implements: TC-760"""
    root = _brief_repo(tmp_path / "repo")
    out = tmp_path / "scratch" / "component-context.md"
    argv = ["context", "--wi", WI, "--out", str(out), "--root", str(root)]
    assert review_brief.main(argv) == 0
    block = cc.component_context_block(root, WI, ["SR-001"])
    assert out.read_text(encoding="utf-8") == block + "\n"
    assert "\n" + block + "\n" in review_brief.render_plan(root, WI, "p.md")
    assert str(out) in capsys.readouterr().out


def test_the_context_command_refuses_a_work_item_with_no_spec(tmp_path, capsys):
    """Implements: TC-760"""
    root = _brief_repo(tmp_path / "repo")
    out = tmp_path / "scratch" / "none.md"
    argv = ["context", "--wi", "WI-951", "--out", str(out), "--root", str(root)]
    assert review_brief.main(argv) == 2
    assert "WI-951" in capsys.readouterr().err
    assert not out.exists()


# --- this repository's attended builder (its own agent definition, no case) ----


def test_the_builder_agent_reads_its_component_context_first():
    # The coordinator's attended builder starts from a hand-written prompt, so
    # its agent definition tells it to write its work item's component context
    # with the launcher's command and read it before the code. The stale row
    # rule (a design row's module and code-symbol cells, retired) is gone.
    text = " ".join(
        (ROOT / ".claude" / "agents" / "kit-builder.md")
        .read_text(encoding="utf-8")
        .split()
    )
    assert (
        "review_brief.py context --wi <its work item> --out <your "
        "scratch>/component-context.md" in text
    )
    assert "code_symbol" not in text and "`module` names the file" not in text
