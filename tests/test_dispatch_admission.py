"""dispatch.py admission — the spine barrier + the §A8 policy table (WI-381).

The dispatcher's ONE scheduling decision, pinned as a pure function so the
barrier semantics are driven without a git repo or a subprocess in sight (the
loop around it is tests/test_dispatch.py's, on real repos):

  * an exclusive-kind row on the frontier STOPS new admission — with lanes
    busy the answer is WAIT, never a parallel claim slipped past the barrier;
  * lanes back in the station -> the first spine row admits ALONE, exclusive
    (one work item per lane); later spine rows wait for later exclusive turns;
  * the §A8 kind x gate-policy table exactly as ruled: ordinary/critique
    parallel at every level, high-risk/protected exclusive at every level,
    spine dispatches at every level (building a scope change is WORK, not an
    acceptance), acceptance/gate does NOT dispatch on an operator-held tier
    (drain, surface the cards, exit 0; with `keep_nondependent` other work
    keeps running and the held rows surface once nothing else remains), and
    dispatches one at a time, exclusive, on a loop-held tier (a recorded
    fresh-context reviewer verdict approves);
  * the lanes dial resolves on the established ladder (CLI > AGENT_LANES >
    stack.ini [agent-loop] > code default) and an ABSENT key means 1 — the
    template seeds 2, but no long-adopted repo is upgraded into concurrency
    silently (docs/stack.ini is adopter-owned; §A4.3).

`schedule.kind_of` is pinned beside it because the admission table is keyed by
KIND: the resolution must agree with `classify` (one home, not a re-parse of
reason codes).

Implements: TC-143
"""

import argparse

import pytest
from conftest import load_script

pytestmark = pytest.mark.smoke

dsp = load_script("dispatch")
sched = load_script("schedule")


def _wi(wid, safety, planmode="", critique=False):
    return {
        "id": wid,
        "safetyclass": safety,
        "planmode": planmode,
        "critique": critique,
    }


# --- schedule.kind_of agrees with classify (one resolution home) --------------


def test_kind_of_resolves_the_same_kind_classify_keys_its_tables_by():
    assert sched.kind_of(_wi("WI-1", "ordinary")) == "ordinary"
    assert sched.kind_of(_wi("WI-1", "spine")) == "spine"
    assert sched.kind_of(_wi("WI-1", "gate")) == "gate"
    assert sched.kind_of(_wi("WI-1", "", planmode="dual")) == "high-risk"
    assert sched.kind_of(_wi("WI-1", "ordinary", critique=True)) == "critique"
    # A declared exclusive kind wins over the critique flag (classify step 4).
    assert sched.kind_of(_wi("WI-1", "spine", critique=True)) == "spine"


def test_kind_of_fails_closed_exactly_where_classify_quarantines():
    quarantined = [
        _wi("WI-1", ""),  # missing
        _wi("WI-1", "bogus"),  # unknown value
        _wi("WI-1", "spine", planmode="dual"),  # contradicts the derivation
    ]
    for wi in quarantined:
        assert sched.kind_of(wi) is None
        assert sched.classify(wi)[0] == sched.CONCURRENCY_UNCLASSIFIED
    # ...and the structural contradiction quarantines through the same keyword.
    assert sched.kind_of(_wi("WI-1", "ordinary"), structural="spine") is None


# --- the §A8 policy table, verbatim ------------------------------------------


def test_the_kind_action_table_is_a8_verbatim():
    """The §A8 table, both columns. SN-029 replaced the three-value gate-policy
    enum with ONE BOOL — is the tier the spine is currently in process at still
    the operator's to accept — so the table is two columns wide, not three. The
    column that went (`single-approve`) was never a third ANSWER to this
    question: it differed only in whether OTHER work kept running, which is an
    orthogonal dial and now lives in `_admission`, where it belongs."""
    for kind in ("ordinary", "critique"):
        for held in (True, False):
            assert dsp._kind_action(kind, held) == "parallel", (kind, held)
    for kind in ("high-risk", "protected", "adjudication", "spine"):
        for held in (True, False):
            assert dsp._kind_action(kind, held) == "exclusive", (kind, held)
    # The one arm the level decides: a window-CLOSING row is the operator's act
    # while the tier is operator-held, and dispatches once it is not.
    for kind in ("acceptance", "gate"):
        assert dsp._kind_action(kind, True) == "surface", kind
        assert dsp._kind_action(kind, False) == "exclusive", kind


def test_an_exclusive_row_with_a_busy_lane_does_not_admit():
    # THE BARRIER. A spine row on the frontier stops the dispatcher admitting
    # new work — including the ordinary rows behind it — while a lane is busy.
    ready = [("WI-500", "spine"), ("WI-401", "ordinary")]
    verb, payload = dsp._admission(ready, False, busy=True, free=1)
    assert verb == "wait"
    # ...and the same frontier with NO exclusive row keeps filling lanes.
    verb, payload = dsp._admission(
        [("WI-401", "ordinary")], "autonomous", busy=True, free=1
    )
    assert verb == "admit" and payload == [["WI-401"]]


def test_lanes_back_in_the_station_the_first_spine_row_admits_alone():
    # One work item per lane: the first spine row on the frontier admits
    # alone, exclusive, ahead of the ordinary work behind it; the second spine
    # row waits for a later exclusive turn rather than riding the same lane.
    ready = [("WI-500", "spine"), ("WI-501", "spine"), ("WI-401", "ordinary")]
    verb, payload = dsp._admission(ready, True, busy=False, free=2)
    assert verb == "admit-exclusive"
    assert payload == ["WI-500"]


def test_no_kind_maps_to_a_batch_arm():
    # The admission table's domain holds no multi-row arm: every declared
    # kind, under either tier hold, maps to parallel, exclusive or surface,
    # and a spine row takes the exclusive arm.
    for kind in sched._KIND_CONCURRENCY:
        for held in (True, False):
            assert dsp._kind_action(kind, held) != "batch", (kind, held)
    for held in (True, False):
        assert dsp._kind_action("spine", held) == "exclusive", held


def test_high_risk_rows_admit_alone_one_per_turn():
    ready = [("WI-500", "high-risk"), ("WI-501", "high-risk")]
    verb, payload = dsp._admission(ready, False, busy=False, free=2)
    assert verb == "admit-exclusive"
    assert payload == ["WI-500"]


def test_parallel_rows_fill_free_lanes_in_frontier_order():
    ready = [("WI-401", "ordinary"), ("WI-402", "ordinary"), ("WI-403", "critique")]
    verb, payload = dsp._admission(ready, False, busy=True, free=2)
    assert verb == "admit"
    assert payload == [["WI-401"], ["WI-402"]]


def test_an_operator_held_tier_surfaces_an_acceptance_row_instead_of_dispatching():
    # §A8 attended row: do not dispatch — drain the lanes, surface the cards,
    # exit 0 into the operator's queue. Ordinary rows behind it do NOT slip past:
    # today's behaviour the operator confirmed must keep working is "no work can
    # be taken" once an acceptance is pending.
    ready = [("WI-600", "gate"), ("WI-401", "ordinary")]
    verb, payload = dsp._admission(ready, True, busy=False, free=1)
    assert verb == "surface"
    assert payload == ["WI-600"]


def test_keep_nondependent_keeps_non_dependent_work_running():
    # SN-029 split the retired `single-approve` level into its two independent
    # bits. This is the second one: the tier is OPERATOR-HELD (so an acceptance
    # row surfaces rather than dispatching), and the `keep_nondependent` dial
    # says other work keeps going around it; the held rows surface at the
    # close, when nothing else remains. Under the enum these two facts
    # could only be expressed together, which is why a repo that wanted one
    # had to take the other.
    ready = [("WI-600", "acceptance"), ("WI-401", "ordinary")]
    verb, payload = dsp._admission(
        ready, True, busy=False, free=1, keep_nondependent=True
    )
    assert verb == "admit" and payload == [["WI-401"]]
    # THE CLOSE: the non-dependent work has drained and only the acceptance
    # rows remain — and they SURFACE, they are not admitted.
    #
    # This arm used to admit them, inherited from the retired `single-approve`
    # word ("dispatches only as the queued batch once nothing else remains").
    # Under the ordinal that is a contradiction: `operator_held=True` IS the
    # statement that this tier is the operator's to accept, and
    # `keep_nondependent` answers a different question entirely — may other
    # lanes keep running meanwhile. Letting the second dial override the first
    # is a machine accepting what an operator declared theirs, reached by a
    # combination the enum could not even express (level 4 + keep_nondependent,
    # the fourth cell).
    verb, payload = dsp._admission(
        [("WI-600", "acceptance"), ("WI-601", "gate")],
        True,
        busy=False,
        free=1,
        keep_nondependent=True,
    )
    assert verb == "surface" and payload == ["WI-600", "WI-601"]
    # ...but not while a lane is still out.
    verb, _payload = dsp._admission(
        [("WI-600", "acceptance")], True, busy=True, free=1, keep_nondependent=True
    )
    assert verb == "wait"


def test_a_loop_held_tier_dispatches_gate_rows_exclusive():
    ready = [("WI-600", "gate"), ("WI-401", "ordinary")]
    verb, payload = dsp._admission(ready, False, busy=False, free=1)
    assert verb == "admit-exclusive" and payload == ["WI-600"]


def test_an_empty_frontier_answers_empty():
    assert dsp._admission([], True, busy=False, free=1) == ("empty", [])


# --- the empty-frontier gap census (the WI-388 handoff seam) ------------------


def test_gap_census_names_the_three_gap_classes_mechanically(tmp_path):
    """Implements: TC-183"""
    # Ladder rung 1 (§A4 amendment, 2026-08-01): the census is DERIVED from
    # what trace.py already names — unverified in-scope SRs, orphan rows,
    # draft SNs — with no model anywhere near it. WI-388's intake mint helper
    # consumes this seam to mint concrete gap-closure rows; until it lands the
    # dispatcher only reports.
    req = tmp_path / "docs" / "requirements"
    req.mkdir(parents=True)
    (req / "stakeholder-needs.md").write_text(
        "# Needs\n\nSN-001: The product does a thing.\n\n"
        "## Draft needs (unaccepted)\n\nSN-002: A thought still forming.\n",
        encoding="utf-8",
        newline="\n",
    )
    (req / "system-requirements.csv").write_text(
        "SR-ID,Title,SN-Refs,Requirement,Rationale,AcceptanceCriteria,"
        "Permutations,Priority,VerificationMethod,Status,Phase,Area,SupersededBy\n"
        "SR-001,Widget,SN-001,Shall widget.,Because.,Widgets.,,1,Test,"
        "Accepted,,,\n",
        encoding="utf-8",
        newline="\n",
    )
    census = dsp.gap_census(tmp_path)
    joined = "\n".join(census)
    assert "SR-001" in joined  # unverified in-scope SR (and its orphan rows)
    assert "SN-002" in joined  # draft SN
    assert any("draft" in line.lower() for line in census)


def test_gap_census_is_empty_on_a_repo_with_no_registries(tmp_path):
    """Implements: TC-183"""
    (tmp_path / "docs").mkdir()
    assert dsp.gap_census(tmp_path) == []


# --- the lanes dial ladder (§A4.3) -------------------------------------------


def _args(lanes=None):
    return argparse.Namespace(lanes=lanes)


def test_lanes_absent_key_means_one(tmp_path, monkeypatch):
    # The ruled split: the TEMPLATE seeds lanes = 2, but an absent key means 1
    # — docs/stack.ini is adopter-owned, so a re-sync never writes the key and
    # a code default of 2 would upgrade a long-adopted repo into concurrency
    # silently. Nobody is upgraded into concurrency they did not ask for.
    monkeypatch.delenv("AGENT_LANES", raising=False)
    assert dsp._lane_count(_args(), tmp_path) == 1


def test_the_template_seeds_two_lanes():
    """The shipped stack profile seeds the lanes dial at 2, while an absent
    key reads as 1 (the test above).

    Implements: TC-143
    """
    import configparser

    from conftest import KIT

    cp = configparser.ConfigParser(interpolation=None)
    cp.read(KIT / "stack.ini.template", encoding="utf-8")
    assert cp["agent-loop"]["lanes"].strip() == "2"


def test_lanes_ladder_cli_over_env_over_stack_ini(tmp_path, monkeypatch):
    ini = tmp_path / "docs" / "stack.ini"
    ini.parent.mkdir(parents=True, exist_ok=True)
    ini.write_text("[agent-loop]\nlanes = 3\n", encoding="utf-8", newline="\n")
    monkeypatch.delenv("AGENT_LANES", raising=False)
    assert dsp._lane_count(_args(), tmp_path) == 3
    monkeypatch.setenv("AGENT_LANES", "4")
    assert dsp._lane_count(_args(), tmp_path) == 4
    assert dsp._lane_count(_args(lanes=5), tmp_path) == 5


def test_lanes_malformed_or_sub_one_values_fall_to_serial(tmp_path, monkeypatch):
    monkeypatch.setenv("AGENT_LANES", "many")
    assert dsp._lane_count(_args(), tmp_path) == 1
    monkeypatch.setenv("AGENT_LANES", "0")
    assert dsp._lane_count(_args(), tmp_path) == 1
