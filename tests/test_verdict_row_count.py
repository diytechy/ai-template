"""A verdict part's rows are counted the act's way (WI-1125).

The verdict check trusted a part's `rows=N` counter while the act read the
part's row lines. The thirty-third sitting's first verdict wrote its row lines
`- ACCEPT SR-252` instead of the brief's `- [ACCEPT] SR-252` and ended
`OUTCOME: ACCEPT rows=2`: the check passed it, and the act derived from it
authorized none. These tests pin the one closed rule that replaces that trust:
in each part whose machine line counts its rows, the distinct row ids the act's
own row reader reads must equal the counter, or the verdict check refuses,
naming the part, both counts and, when the reader read none, the brief's tag
form. Each test is tagged with the case it is evidence for.
"""

from pathlib import Path

import pytest
from conftest import load_script

ab = load_script("adjudicate_brief")

# The thirty-third sitting's first verdict, copied byte for byte from its
# record (WI-1123): its row lines carry no brackets.
BRACKETLESS = Path(__file__).parent / "fixtures" / "verdict_rows"
BRACKETLESS = BRACKETLESS / "thirty-third-sitting-001.md"

ACCEPTED = (
    "- [ACCEPT] SR-1 -> its obligation -> its chain -> ready\n"
    "- [ACCEPT] TC-1 -> its obligation -> its chain -> ready\n"
    "- HAT SECURITY -> no finding -> nothing secret\n"
)
AMENDED = (
    "- [MEANING+BLESS] LLR-1 Detail -> before -> after -> moved\n"
    "- [CLARITY] TC-1 Method -> before -> after -> same\n"
)


def _verdict(tmp_path, text):
    path = tmp_path / "v.md"
    path.write_text(text, encoding="utf-8", newline="\n")
    return path


def _combined(amendment_rows, first_rows):
    return (
        "## amendment\n\n" + AMENDED + "\nVERDICT: MEANING rows={}\n\n"
        "## first-acceptance\n\n" + ACCEPTED + "\nOUTCOME: ACCEPT rows={}\n\n"
        "## done-when\n\n- [CLARITY] item 1 -> a -> a -> same\n"
        "- [CLARITY] item 2 -> b -> b -> same\n\n"
        "DONE-WHEN: CLARITY changes=1 digest=sha256:ab\n\n"
        "SITTING: JUDGED kinds=amendment;first-acceptance;done-when\n"
    ).format(amendment_rows, first_rows)


KINDS = ("amendment", "first-acceptance", "done-when")


def test_the_thirty_third_sittings_bracketless_verdict_is_refused():
    """The case as it happened: a complete machine line counting two rows and
    no row line in the tag form, so the act's reader reads none.

    Implements: TC-327
    """
    why = ab.verdict_refusal("first-acceptance", BRACKETLESS)
    assert why, "a verdict whose rows the act cannot read was accepted"
    assert "(first-acceptance)" in why, why
    assert "counts rows=2" in why and "reads 0 distinct rows" in why, why
    assert "no row line is in the brief's tag form" in why, why
    assert "`- [ACCEPT] <row-id>`, `- [RETURN] <row-id>`" in why, why


@pytest.mark.parametrize(
    "brief,text",
    [
        ("first-acceptance", ACCEPTED + "\nOUTCOME: ACCEPT rows=2\n"),
        ("amendment", AMENDED + "\nVERDICT: MEANING rows=2\n"),
    ],
    ids=["first-acceptance", "amendment"],
)
def test_a_verdict_whose_rows_match_its_counter_passes(tmp_path, brief, text):
    """Row lines in the brief's form, one per row, matching the counter: the
    verdict passes as before, a prose bullet beside them counting for nothing.

    Implements: TC-327
    """
    assert ab.verdict_refusal(brief, _verdict(tmp_path, text)) is None


def test_a_counter_one_above_the_rows_read_is_refused(tmp_path):
    """Implements: TC-327"""
    path = _verdict(tmp_path, ACCEPTED + "\nOUTCOME: ACCEPT rows=3\n")
    why = ab.verdict_refusal("first-acceptance", path)
    assert why and "counts rows=3" in why and "reads 2 distinct rows" in why, why
    assert "tag form" not in why, why


def test_a_counter_one_below_the_rows_read_is_refused(tmp_path):
    """Implements: TC-327"""
    path = _verdict(tmp_path, AMENDED + "\nVERDICT: MEANING rows=1\n")
    why = ab.verdict_refusal("amendment", path)
    assert why and "counts rows=1" in why and "reads 2 distinct rows" in why, why
    assert "tag form" not in why, why


def test_a_counter_that_is_no_number_is_refused(tmp_path):
    """A counter naming a row instead of counting rows equals no count.

    Implements: TC-327
    """
    path = _verdict(tmp_path, AMENDED + "\nVERDICT: MEANING rows=LLR-1\n")
    why = ab.verdict_refusal("amendment", path)
    assert why and "counts rows=LLR-1" in why and "reads 2 distinct rows" in why, why


def test_a_row_ruled_on_two_lines_is_counted_once(tmp_path):
    """A row ruled twice is one distinct row, its ruling resolved by the kind's
    fail-toward rule as the act resolves it.

    Implements: TC-327
    """
    twice = ACCEPTED + "- [RETURN] SR-1 -> its obligation -> a gap -> not ready\n"
    path = _verdict(tmp_path, twice + "\nOUTCOME: RETURN rows=2\n")
    assert ab.verdict_refusal("first-acceptance", path) is None


def test_a_combined_verdict_with_one_mismatched_part_is_refused_naming_it(
    tmp_path,
):
    """Each counted part is counted on its own: a matching amendment part
    before a mismatched first-acceptance part refuses the sitting naming the
    second, and the done-when part, which counts changes, is not counted.

    Implements: TC-327
    """
    path = _verdict(tmp_path, _combined(2, 2))
    assert ab.verdict_refusal("combined", path, kinds=KINDS) is None
    path = _verdict(tmp_path, _combined(2, 3))
    why = ab.verdict_refusal("combined", path, kinds=KINDS)
    assert why and "(## first-acceptance)" in why, why
    assert "counts rows=3" in why and "reads 2 distinct rows" in why, why
    assert "(## amendment)" not in why, why
