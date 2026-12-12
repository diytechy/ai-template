"""What each row the amendment brief shows is read against (WI-1149).

The amendment brief judges whether a MEANING row's new text is one to bless
by the questions for its tier, which read upward, sideways and downward, so
after the rows its moved links name it shows, as context outside every
identity, what each row shown for judgement is read against: a requirement
its own chain and the needs it names, a design row or test case the chain of
each requirement holding it, and a need each requirement naming it, whole.
Each item is shown once, a row shown for judgement is listed by id, a chain
the sitting's first-acceptance section shows is named, each row carries its
state, and a chain over the bound is compacted without cutting anything
judged.

In process over `tests/amendment_context_fixtures.py`'s three chains.
"""

import re

import pytest
import amendment_context_fixtures as cx
from conftest import ROOT, load_script

pytestmark = pytest.mark.smoke

ab = load_script("adjudicate_brief")
amendment_brief = ab.amendment_brief

HEAD = (
    "--- WHAT EACH SHOWN ROW IS READ AGAINST (context for the questions for its "
    "tier: not under judgement, and in no JUDGED-TEXT identity) ---"
)
IDENTITY_HEAD = "--- JUDGED TEXT ("
NOTHING = "nothing to be read against: "
NO_CHAIN = "an assumption or surrogate is shown without a chain"
REMOVAL = "its removal is judged against its recorded copy, shown above"
UNNAMED = "no requirement names it"
NO_CONTEXT = "(no row shown above has a chain or a parent row to be read against)"
SHOWN_ABOVE = ": shown above for judgement"
BESIDE = ": shown in the first-acceptance section of this sitting"
IN_CHAIN = ": shown whole in its chain above"
ACCEPTED = " [accepted]"
AMENDED = " [accepted, amended since and not yet re-accepted]"
DRAFTED = " [awaiting a first acceptance]"
BOUND = 60_000
_JUDGED = re.compile(r"^JUDGED-TEXT: (\S+) \S+$", re.M)


def _row(scope, brief="amendment"):
    return {"WI-ID": "WI-301", "Brief": brief, "Adjudicates": ";".join(scope)}


def _project(tmp_path, moved=(), removed=(), pad=0, name="repo"):
    return cx.build(tmp_path / name, moved, removed, pad)


def _values(root, scope):
    values, why = amendment_brief.amendment_values(root, _row(scope))
    assert why is None, why
    # Every brief's identity lines name the rows it shows for judgement alone.
    assert set(_JUDGED.findall(values["identity"])) == set(scope), values["identity"]
    return values


def _context(root, scope):
    return _values(root, scope)["context"]


def _combined(root, scope, first=()):
    tokens = ["amendment:" + r for r in scope] + [
        "first-acceptance:" + r for r in first
    ]
    text, why = ab.compose(
        root, _row(tokens, brief="combined"), root / "docs/reviews/v.md"
    )
    assert why is None, why
    assert set(ab.requested_identities(text)) == set(scope), text
    return text


def _section_context(text):
    """The context slot's text in a composed brief."""
    after = text.split(HEAD + "\n", 1)[1]
    return after.split("\n" + IDENTITY_HEAD, 1)[0]


def _opening(context):
    """The context's opening lines: those before its first blank line."""
    return context.split("\n\n", 1)[0].splitlines()


def _item(context, head):
    """The item whose head line starts with `head`, after the opening
    lines: that line and the indented lines under it."""
    lines = context.splitlines()
    start = next(
        i
        for i, ln in enumerate(lines)
        if ln.startswith(head) and i >= len(_opening(context))
    )
    end = next(
        (i for i in range(start + 1, len(lines)) if not lines[i].startswith(" ")),
        len(lines),
    )
    return lines[start:end]


def _chain(context, sid):
    return _item(context, "- chain of {} ".format(sid))


def _rows_of(chain):
    """A chain's row lines, its heads alone."""
    return [ln for ln in chain if ln.startswith("  - ")]


def _chain_row(lines, rid):
    """One chain row's lines in `lines`: its head and its cell lines."""
    start = next(
        i
        for i, ln in enumerate(lines)
        if ln.startswith("  - ") and " {} ".format(rid) in ln + " "
    )
    end = next(
        (i for i in range(start + 1, len(lines)) if not lines[i].startswith("    ")),
        len(lines),
    )
    return lines[start:end]


def test_each_shown_row_opens_the_section_with_what_it_is_read_against(tmp_path):
    """Implements: TC-761"""
    shown = ["SR-001", "LLR-002", "TC-004", "SN-001", "SN-003", "DA-001", "SUR-001"]
    root = _project(tmp_path, moved=shown, removed=["LLR-005"])
    expected = [
        "- SR SR-001: its own chain, and its needs SN-001, SN-002",
        "- LLR LLR-002: the chain of SR-001",
        "- TC TC-004: the chains of SR-002, SR-003",
        "- SN SN-001: each requirement naming it: SR-001, SR-002, SR-003",
        "- SN SN-003: " + NOTHING + UNNAMED,
        "- DA DA-001: " + NOTHING + NO_CHAIN,
        "- SUR SUR-001: " + NOTHING + NO_CHAIN,
        "- LLR LLR-005: " + NOTHING + REMOVAL,
    ]
    context = _context(root, shown + ["LLR-005"])
    assert _opening(context) == expected, context
    assert NO_CONTEXT not in context
    # A combined sitting's amendment section opens the same way.
    combined = _section_context(_combined(root, shown + ["LLR-005"]))
    assert _opening(combined) == expected, combined


def test_a_brief_with_nothing_to_read_against_says_so(tmp_path):
    """Implements: TC-761"""
    root = _project(tmp_path, moved=["DA-001", "LLR-003"])
    assert _context(root, ["DA-001"]).splitlines() == [
        "- DA DA-001: " + NOTHING + NO_CHAIN,
        NO_CONTEXT,
    ]
    assert NO_CONTEXT not in _context(root, ["DA-001", "LLR-003"])


def test_a_requirement_is_read_against_its_chain_and_needs(tmp_path):
    """Implements: TC-761"""
    root = _project(tmp_path, moved=["SR-001"])
    context = _context(root, ["SR-001"])
    chain = _chain(context, "SR-001")
    assert chain[0] == "- chain of SR-001 — Requirement 1", chain
    assert _rows_of(chain) == [
        "  - SR SR-001" + SHOWN_ABOVE,
        "  - LLR LLR-001" + ACCEPTED,
        "  - LLR LLR-002" + ACCEPTED,
        "  - LLR LLR-006" + ACCEPTED,
        "  - TC TC-001" + ACCEPTED,
        "  - TC TC-002" + ACCEPTED,
    ], chain
    for nid in ("SN-001", "SN-002"):
        assert "- SN {}".format(nid) + ACCEPTED in context.splitlines(), context
        need = _item(context, "- SN {} ".format(nid))
        assert need[0] == "- SN {}".format(nid) + ACCEPTED, need
        assert "  - Need: " + cx.NEEDS[nid] in need, need
    assert "SN-003" not in context, context


def test_a_design_row_and_a_case_are_read_against_each_chain_holding_them(tmp_path):
    """Implements: TC-761"""
    root = _project(tmp_path, moved=["LLR-002", "TC-004"])
    context = _context(root, ["LLR-002", "TC-004"])
    assert _opening(context) == [
        "- LLR LLR-002: the chain of SR-001",
        "- TC TC-004: the chains of SR-002, SR-003",
    ], context
    heads = [ln for ln in context.splitlines() if ln.startswith("- chain of ")]
    assert heads == [
        "- chain of SR-001 — Requirement 1",
        "- chain of SR-002 — Requirement 2",
        "- chain of SR-003 — Requirement 3",
    ], context
    rows = _rows_of(_chain(context, "SR-001"))
    # The child is read below its parent, in its requirement's chain.
    child = rows.index("  - LLR LLR-002" + SHOWN_ABOVE)
    assert rows.index("  - LLR LLR-001" + ACCEPTED) < child, rows


def test_a_need_is_read_against_each_requirement_naming_it(tmp_path):
    """Implements: TC-761"""
    root = _project(tmp_path, moved=["SN-001", "SR-001", "LLR-003"])
    context = _context(root, ["SN-001", "SR-001", "LLR-003"])
    lines = context.splitlines()
    assert "- SN SN-001: each requirement naming it: SR-001, SR-002, SR-003" in lines
    assert "- SN SN-001" + SHOWN_ABOVE in lines, context
    assert "- SR SR-001" + SHOWN_ABOVE in lines, context
    assert "- SR SR-002" + IN_CHAIN in lines, context
    naming = _item(context, "- SR SR-003 ")
    assert naming[0] == "- SR SR-003" + ACCEPTED, naming
    assert "  - Requirement: The system shall do thing 3." in naming, naming
    # Whole, without its chain.
    assert not [ln for ln in lines if ln.startswith("- chain of SR-003")], context


def test_a_chain_two_rows_share_is_shown_once(tmp_path):
    """Implements: TC-761"""
    root = _project(tmp_path, moved=["LLR-001", "LLR-006", "SN-001", "SN-002"])
    context = _context(root, ["LLR-001", "LLR-006"])
    heads = [ln for ln in context.splitlines() if ln.startswith("- chain of ")]
    assert heads == ["- chain of SR-001 — Requirement 1"], context
    # A need two shown requirements name, and a requirement two shown needs
    # name, are each shown once.
    root = _project(tmp_path, moved=["SR-001", "SR-002"], name="needs")
    lines = _context(root, ["SR-001", "SR-002"]).splitlines()
    assert lines.count("- SN SN-001" + ACCEPTED) == 1, lines
    root = _project(tmp_path, moved=["SN-001", "SN-002"], name="namers")
    lines = _context(root, ["SN-001", "SN-002"]).splitlines()
    assert lines.count("- SR SR-001" + ACCEPTED) == 1, lines


def test_a_row_shown_for_judgement_is_listed_by_id_in_its_chain(tmp_path):
    """Implements: TC-761"""
    root = _project(tmp_path, moved=["LLR-003", "TC-004"])
    chain = _chain(_context(root, ["LLR-003", "TC-004"]), "SR-002")
    assert "  - LLR LLR-003" + SHOWN_ABOVE in chain, chain
    assert "  - TC TC-004" + SHOWN_ABOVE in chain, chain
    assert not [ln for ln in chain if "Design row 3" in ln or "case 4" in ln], chain


def test_a_chain_row_reads_as_the_first_acceptance_brief_shows_it(tmp_path):
    """Implements: TC-761"""
    root = _project(tmp_path, moved=["LLR-003"])
    ours = _chain(_context(root, ["LLR-003"]), "SR-002")
    values, why = ab.first_acceptance_values(
        root, _row(["TC-006"], brief="first-acceptance")
    )
    assert why is None, why
    theirs = values["chain"].splitlines()
    for rid in ("SR-002", "TC-003", "TC-004"):
        mine, first = _chain_row(ours, rid), _chain_row(theirs, rid)
        assert mine[1:] == first[1:], (mine, first)
        assert mine[0].split(" [")[0] == first[0].split(" [")[0], (mine, first)
    assert "    - Status: Accepted" in _chain_row(ours, "TC-003"), ours


def test_each_row_carries_its_state(tmp_path):
    """Implements: TC-761"""
    moved = ["TC-005", "LLR-004", "LLR-005", "SR-001", "SN-002"]
    root = _project(tmp_path, moved=moved)
    context = _context(root, ["TC-005", "SR-001"])
    rows = _rows_of(_chain(context, "SR-003"))
    assert "  - TC TC-004" + ACCEPTED in rows, rows
    # An accepted cell, and an adjudicated link, moved outside the scope.
    assert "  - LLR LLR-004" + AMENDED in rows, rows
    assert "  - LLR LLR-005" + AMENDED in rows, rows
    assert "  - TC TC-007" + DRAFTED in rows, rows
    lines = context.splitlines()
    assert "- SN SN-001" + ACCEPTED in lines, context
    assert "- SN SN-002" + AMENDED in lines, context


def test_a_chain_the_first_acceptance_section_shows_is_named_not_repeated(tmp_path):
    """Implements: TC-761"""
    root = _project(tmp_path, moved=["LLR-003", "SN-001"])
    text = _combined(root, ["LLR-003", "SN-001"], first=["TC-006"])
    lines = _section_context(text).splitlines()
    assert "- chain of SR-002" + BESIDE in lines, lines
    assert "- SR SR-002" + BESIDE in lines, lines
    assert not [ln for ln in lines if ln.startswith("- chain of SR-002 —")], lines
    first = text.split("=== SECTION `## first-acceptance` ===", 1)[1]
    assert first.count("- chain of SR-002 — Requirement 2") == 1, first
    # A sitting whose first-acceptance case sits in another chain: shown here.
    other = _section_context(_combined(root, ["LLR-003", "SN-001"], first=["TC-007"]))
    lines = other.splitlines()
    assert "- chain of SR-002 — Requirement 2" in lines, other
    assert "- SR SR-002" + IN_CHAIN in lines, other


def test_only_a_combined_sitting_hands_over_a_first_acceptance_scope(tmp_path):
    """A row composed on its own has no first-acceptance section beside it: a
    hand-over key it carries is dropped, so its context names no chain as shown
    in such a section and shows the chain itself.

    Implements: TC-761
    """
    root = _project(tmp_path, moved=["LLR-003", "SN-001"])
    row = _row(["LLR-003", "SN-001"])
    row[amendment_brief.FIRST_ACCEPTANCE_BESIDE] = "TC-006"
    text, why = ab.compose(root, row, root / "docs/reviews/v.md")
    assert why is None, why
    lines = _section_context(text).splitlines()
    assert "- chain of SR-002 — Requirement 2" in lines, lines
    assert not [ln for ln in lines if BESIDE in ln], lines


def _chain_length(root, scope, sid):
    return len("\n".join(_chain(_context(root, scope), sid)))


def _padded(tmp_path, target, name):
    """The project with TC-002, a case verifying the child design row,
    amended, and SR-001's chain `target` characters long in its context."""
    probe = _project(tmp_path, moved=["TC-002"], pad=2, name=name + "-probe")
    pad = 2 + target - _chain_length(probe, ["TC-002"], "SR-001")
    return _project(tmp_path, moved=["TC-002"], pad=pad, name=name)


def _compacted(length):
    return (
        "- chain of SR-001 — Requirement 1 (compacted: its length is {:,} "
        "characters, over the {:,}-character bound; the requirement and the rows "
        "above each row shown for judgement are whole, every other row is on one "
        "line)".format(length, BOUND)
    )


def test_a_chain_at_the_bound_is_whole_and_one_over_is_compact(tmp_path):
    """Implements: TC-761"""
    assert amendment_brief.CONTEXT_BOUND == BOUND
    for target in (BOUND - 1, BOUND):
        root = _padded(tmp_path, target, str(target))
        chain = _chain(_context(root, ["TC-002"]), "SR-001")
        assert len("\n".join(chain)) == target, len("\n".join(chain))
        assert chain[0] == "- chain of SR-001 — Requirement 1", chain[0]
    root = _padded(tmp_path, BOUND + 1, "over")
    chain = _chain(_context(root, ["TC-002"]), "SR-001")
    assert chain[0] == _compacted(BOUND + 1), chain[0]


def test_a_compact_chain_keeps_what_its_judged_rows_derive_from(tmp_path):
    """Implements: TC-761"""
    root = _padded(tmp_path, BOUND + 1, "over")
    chain = _chain(_context(root, ["TC-002"]), "SR-001")
    assert chain[0] == _compacted(BOUND + 1), chain[0]
    assert _rows_of(chain) == [
        "  - SR SR-001" + ACCEPTED,
        "  - LLR LLR-001" + ACCEPTED,
        "  - LLR LLR-002" + ACCEPTED,
        "  - LLR LLR-006" + ACCEPTED + ": Design 6",
        "  - TC TC-001" + ACCEPTED + ": verifies LLR-001",
        "  - TC TC-002" + SHOWN_ABOVE,
    ], chain
    # The requirement, the child design row and its parent are whole.
    for rid, cell in (
        ("SR-001", "    - Requirement: The system shall do thing 1."),
        ("LLR-001", "    - Detail: Design row 1 adds."),
        ("LLR-002", "    - Detail: Design row 2 adds."),
    ):
        assert cell in _chain_row(chain, rid), (rid, chain)
    # The child design row shown for judgement in place of the case: its
    # parent stays whole, and the case verifying it takes one line.
    root = _project(tmp_path, moved=["LLR-002"], pad=BOUND, name="child")
    chain = _chain(_context(root, ["LLR-002"]), "SR-001")
    assert "(compacted: " in chain[0], chain[0]
    assert _rows_of(chain) == [
        "  - SR SR-001" + ACCEPTED,
        "  - LLR LLR-001" + ACCEPTED,
        "  - LLR LLR-002" + SHOWN_ABOVE,
        "  - LLR LLR-006" + ACCEPTED + ": Design 6",
        "  - TC TC-001" + ACCEPTED + ": verifies LLR-001",
        "  - TC TC-002" + ACCEPTED + ": verifies LLR-002",
    ], chain
    assert "    - Detail: Design row 1 adds." in _chain_row(chain, "LLR-001"), chain


def test_compaction_cuts_nothing_judged(tmp_path):
    """Implements: TC-761"""
    whole = _values(_padded(tmp_path, BOUND, "whole"), ["TC-002"])
    compact = _values(_padded(tmp_path, BOUND + 1, "compact"), ["TC-002"])
    assert "(compacted: " not in whole["context"], whole["context"][:200]
    assert _chain(compact["context"], "SR-001")[0] == _compacted(BOUND + 1)
    for slot in ("rows", "linked", "identity"):
        assert whole[slot] == compact[slot], slot
    # The compact chain still lists the row shown for judgement by its id.
    for values in (whole, compact):
        rows = _rows_of(_chain(values["context"], "SR-001"))
        assert "  - TC TC-002" + SHOWN_ABOVE in rows, rows


def test_no_context_row_gets_an_identity_line(tmp_path):
    """Implements: TC-761"""
    scope = ["SR-001", "LLR-003", "SN-001"]
    root = _project(tmp_path, moved=scope)
    text, why = ab.compose(root, _row(scope), root / "docs/reviews/v.md")
    assert why is None, why
    assert "- chain of SR-002 — Requirement 2" in _section_context(text)
    assert set(ab.requested_identities(text)) == set(scope), text
    combined = _combined(root, scope, first=["TC-007"])
    assert set(ab.requested_identities(combined)) == set(scope)


def test_the_template_labels_the_context_and_asks_no_verdict_on_it():
    """Implements: TC-761"""
    template = (
        ROOT / "project-trajectory/prompts/adjudicate-amendment.template.md"
    ).read_text(encoding="utf-8")
    notes, body = template.split("-->", 1)
    order = [
        body.index(mark) for mark in ("{linked}", HEAD, "{context}", IDENTITY_HEAD)
    ]
    assert order == sorted(order), order
    flat = " ".join(body.split())
    assert "write no verdict line for a row it shows" in flat, flat
    assert "{context}" in notes
