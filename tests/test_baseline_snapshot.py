"""baseline_snapshot.py — the `last_accepted` snapshot (operator directive
2026-08-15; docs/plans/2026-08-15-baseline-snapshot-design.md).

The mechanism replaces a DERIVED baseline (a git walk for the newest commit at
which a row read `Accepted`) with a copied one. Its whole value rests on five
properties, and each gets a test here driven to fail, then to pass:

  * drift is measured against the copy, over a real tree, and only ACCEPTED
    cells arm it;
  * an acceptance whose snapshot copy does not claim acceptance is UNANCHORED —
    the case that is only decidable because the copy is a WHOLE FILE carrying
    each row's own `Status`;
  * the mirror invariant catches a hand-edited, partial, or copy-then-amend
    snapshot in the commit that does it;
  * the FIRST snapshot cannot be created by accident — not by the mechanical
    flip, and not by any loop module, hook, or `check.py`;
  * a REFRESH carries drifted accepted text only for the rows its act flips or
    re-accepts, never for a row beside them (SR-207, TC-240).

Fixtures are built by copying THIS repo's real registries into a tmp tree
rather than by writing miniature ones: the mechanism's failure modes are about
carriers, whole-file copying and cell classification, and a hand-rolled
two-row fixture would exercise none of them honestly.

Implements: TC-167, TC-218, TC-240
"""

import inspect
import re
import shutil
import subprocess
from pathlib import Path

import pytest

# The tree helpers are shared with the in-process drift corners split out to
# `test_baseline_drift.py`.
from baseline_snapshot_fixtures import _first_row_at, _rewrite, _seeded, _tree
from conftest import (
    ROOT,
    SCRIPTS,
    load_script,
    pin_autocrlf,
    run_py,
    skip_without_env_gates,
)

SNAP = load_script("baseline_snapshot")
CT = load_script("check_trajectory")
AR = load_script("acceptance_record")

SR_REL = "docs/requirements/system-requirements.toml"


def _seeded_with_a_drafted_sr(tmp_path):
    """A standing snapshot with one SR still below acceptance."""
    root = _tree(tmp_path)
    _rewrite(root, SR_REL, 'status = "Accepted"', 'status = "Drafted"')
    SNAP.copy_live(root, seed=True)
    return root


def _append_new_accepted_sr(root, sid):
    """Add a row to the LIVE SR registry that arrives already `Accepted` — the
    shape that authorises a copy of its registry without any `Status` MOVE,
    because there is no snapshot copy of it to move from."""
    path = root / SR_REL
    row = (
        '\n[requirement.{}]\ntitle = "A row that arrives already accepted"\n'
        'requirement = "The fixture shall carry a row with no snapshot copy."\n'
        'rationale = "The new-row arm of the authority question, driven."\n'
        'acceptance_criteria = "The row is present and claims acceptance."\n'
        'priority = "S"\nverification_method = "Test"\nstatus = "Accepted"\nphase = 1\n'
    ).format(sid)
    with path.open("ab") as fh:
        fh.write(row.encode("utf-8"))


def test_accepts_format_and_parse_share_one_multi_registry_syntax():
    accepts = {
        "docs/test/test-cases.toml": "WI-572",
        "docs/requirements/low-level-requirements.toml": "WI-572",
    }
    rendered = SNAP.format_accepts(accepts)
    assert rendered == (
        "docs/requirements/low-level-requirements.toml=WI-572;"
        "docs/test/test-cases.toml=WI-572"
    )
    assert SNAP.parse_accepts(rendered) == accepts


# --- vacuity: the only honest empty state -------------------------------------


def test_with_no_snapshot_every_reader_is_vacuous_by_ABSENCE_not_by_silence(tmp_path):
    # The pre-signing state, which is also every fresh adopter's state. `None`
    # rather than `{}` is the whole point: `{}` claims "the snapshot recorded no
    # rows", which a drift reader would read as "nothing is anchored" and fail
    # the entire spine.
    root = _tree(tmp_path)
    assert SNAP.exists(root) is False
    assert SNAP.load_all(root) is None
    assert SNAP.unanchored_findings(root) == []
    # ...and the None sentinel is collapsed in exactly ONE place, so no caller
    # has to invent its own `or {}`.
    assert SNAP.rows_for(None, SR_REL, "SR-ID") == {}


def test_a_SCAFFOLDED_but_unsigned_snapshot_is_VACUOUS_TOO(tmp_path):
    """THE STATE EVERY FRESH ADOPTER SHIPS IN, and the one a directory-existence
    test gets wrong. `bootstrap.py` scaffolds `docs/archive/last_accepted/` with
    its README and nothing else, deliberately — so a vacuum keyed on the
    DIRECTORY would report all eight tiers missing in every new repo on day one,
    which is precisely the failure of every check that the design defers arming to
    avoid. The vacuum is keyed on "holds no registry" instead. (Found when the
    producer was first wired to trace.py — adversarial round 2, 2026-08-15.)"""
    root = _tree(tmp_path)
    snap = SNAP.snapshot_root(root)
    snap.mkdir(parents=True)
    (snap / "README.md").write_text("# stamp\n", encoding="utf-8")
    assert SNAP.exists(root) is True  # the directory really is there...
    assert SNAP.unanchored_findings(root) == []  # ...and it still claims nothing
    # The pin is only worth having if the bootstrap manifest really ships it.
    manifest = (SCRIPTS / "kitlib" / "bootstrap_manifest.py").read_text(
        encoding="utf-8"
    )
    assert "docs/archive/last_accepted/README.md" in manifest


def test_the_shipped_README_describes_the_writer_that_exists():
    """The README scaffolded into every adopter's snapshot directory says how
    the record is written. The mechanical flip inside `intake.py adjudicate`
    that it once named as a second writer retired, and an amended row that
    still reads `Accepted` is re-copied only when `--reaccepts` names it — so
    a README naming neither sends the adopter to a writer that is gone and a
    command that refuses."""
    tpl = SCRIPTS.parent / "registries" / "last-accepted-README.template.md"
    text = tpl.read_text(encoding="utf-8")
    assert "mechanical flip" not in text
    assert "intake.py snapshot --reaccepts <ROW-ID>" in text
    # ONE writer, and both of its acts: the first acceptance rides a Status move.
    assert "One writer only: `scripts/intake.py snapshot`" in text
    assert "**A first acceptance** — move the row's `Status` to `Accepted`" in text
    # A session on a rung the gate authority released DOES re-accept, so the
    # old blanket prohibition on the loop was false and must not come back.
    assert "unattended loop" not in text


# --- the bootstrap guard ------------------------------------------------------


def test_copy_live_REFUSES_to_create_the_snapshot_without_seed(tmp_path):
    # The first snapshot blesses whatever text it copies, so it must ride the
    # operator's reviewed signing commit and nothing else. Refusal, not creation.
    root = _tree(tmp_path)
    try:
        SNAP.copy_live(root)
    except SystemExit as exc:
        assert "REFUSED" in str(exc) and "--seed" in str(exc)
    else:
        raise AssertionError("copy_live created the snapshot without --seed")
    assert not SNAP.snapshot_root(root).exists()


def test_the_mechanical_flip_TOUCHES_NO_SNAPSHOT_AT_ALL(tmp_path):
    """RE-POINTED 2026-08-20 (the batch review's MINOR-12). This asserted the
    source string `if flipped and baseline_snapshot.exists(root):` — a guard on
    a `copy_live` call that had been UNREACHABLE since the D-9 step-7 refusal
    replaced the silent skip, so the test read as coverage of a path nothing
    could execute. The dead block is deleted; what is pinned now is the property
    that matters, driven rather than grepped: the mechanical path writes no
    snapshot, before OR after the first signing.

    The vacuity half survives with it — `_apply_flips` must not fail for want of
    a snapshot, or the adjudication path dies in every repo that has not signed
    yet, which is every fresh adopter."""
    intake = load_script("intake")
    root = _tree(tmp_path)
    assert SNAP.exists(root) is False
    # An already-blessed row is the ONE state this act tolerates. It returns
    # empty, raises nothing, and creates no record.
    sid, _row = _first_row_at(root, "accepted")
    located, tables = intake._locate_spine_rows(root, {sid})
    assert intake._apply_flips(root, tables, located) == []
    assert not SNAP.snapshot_root(root).exists(), "the mechanical path seeded a record"
    # ...and with a record standing, it still writes nothing into it.
    SNAP.copy_live(root, seed=True)
    stamped = {p: p.read_bytes() for p in SNAP.snapshot_root(root).rglob("*.toml")}
    _rewrite(root, SR_REL, 'title = "', 'title = "amended ')
    located, tables = intake._locate_spine_rows(root, {sid})
    assert intake._apply_flips(root, tables, located) == []
    assert {p: p.read_bytes() for p in SNAP.snapshot_root(root).rglob("*.toml")} == (
        stamped
    ), "the mechanical path re-blessed text"
    # The ONE live `copy_live` caller in intake is the reviewed-commit path, and it is not
    # behind an `exists` guard — the guard belongs to the writer now.
    intake_src = (SCRIPTS / "intake.py").read_text(encoding="utf-8")
    assert intake_src.count("baseline_snapshot.copy_live(") == 1
    assert "root, seed=args.seed, accepts=accepts, reaccepts=reaccepts" in intake_src


# --- the authority gate on a REFRESH (2026-08-20) -----------------------------
# The hole the adversarial round executed end-to-end: `copy_live` refused only to
# CREATE the record, so after the first signing it re-blessed whatever text it was
# pointed at. Three tests for the three authorised paths, one for the laundering
# scenario itself.


def test_a_TRACED_only_refresh_needs_no_authority_at_all(tmp_path):
    """The common case, and the one that must stay free of a flag: the
    WI-482/WI-452 class (a `TestRefs` or other trace-cell re-point) moves no
    accepted text, so the gate never fires. And since WI-571 it also authorises
    NO copy — a traced re-point flips no Status and is named by nothing, so the
    snapshot's whole-file copy of that registry simply lags live until a real
    acceptance rides it. Harmless: traced cells are never drift- or
    unanchored-compared, so a lagging copy of one changes no verdict."""
    root = _seeded(tmp_path)
    llr_rel = "docs/requirements/low-level-requirements.toml"
    before_llr = (SNAP.snapshot_root(root) / llr_rel).read_bytes()
    _rewrite(root, llr_rel, 'test_refs = "', 'test_refs = "renamed_')
    assert SNAP.refresh_refusal(root) == ""  # never refused...
    assert SNAP.copy_live(root) == []  # ...and authorises no copy
    assert (SNAP.snapshot_root(root) / llr_rel).read_bytes() == before_llr


def test_a_ACCEPTED_amendment_with_no_flip_and_no_ref_is_REFUSED(tmp_path):
    """THE LAUNDERING SCENARIO, executed. Rewrite an Accepted requirement's
    accepted text, then refresh: before this gate the copy landed, the drift
    vanished and every check passed with the record rewritten to match."""
    root = _seeded(tmp_path)
    sid, row = _first_row_at(root, "accepted")
    before = (SNAP.snapshot_root(root) / SR_REL).read_bytes()
    _rewrite(root, SR_REL, row["Title"], row["Title"] + " (quietly rewritten)")
    refusal = SNAP.refresh_refusal(root)
    assert "REFUSED" in refusal and sid in refusal and "Title" in refusal, refusal
    try:
        SNAP.copy_live(root)
    except SystemExit as exc:
        assert "REFUSED" in str(exc)
    else:
        raise AssertionError("the unauthorised refresh was written")
    assert (SNAP.snapshot_root(root) / SR_REL).read_bytes() == before


def test_a_FLIP_authorises_ITS_OWN_row_and_no_other(tmp_path):
    """Acceptance is an operator moving a maturity cell in a reviewed commit, and the
    copy rides it — for THE ROW THAT MOVED. The flipped row's text, drafted since
    its copy, rides its flip (WI-806: that text is committed before the act,
    which the commit-time rule enforces, not this refresh); an amended row
    beside it is no longer the act's to refuse (WI-1060): the act keeps its
    recorded text and names it owed, and naming it re-accepts it."""
    root = _seeded_with_a_drafted_sr(tmp_path)
    draft_id, draft = _first_row_at(root, "drafted")
    sid, row = _first_row_at(root, "accepted", {draft_id})
    before = _copy_of(root, SR_REL)
    _rewrite(root, SR_REL, draft["Title"], draft["Title"] + " (amended, then accepted)")
    _rewrite(root, SR_REL, 'status = "Drafted"', 'status = "Accepted"')
    _rewrite(root, SR_REL, row["Title"], row["Title"] + " (amended beside it)")
    assert SNAP.refresh_refusal(root) == ""  # the act writes, so nothing refuses
    assert _act_or_fail(root)
    copy = _copy_of(root, SR_REL)
    assert (row["Title"] + " (amended beside it)").encode() not in copy
    assert (draft["Title"] + " (amended, then accepted)").encode() in copy
    assert copy != before and _last_act(root).get("kept") == [sid]
    assert _act_or_fail(root, reaccepts={sid})
    assert _copy_of(root, SR_REL) == (root / SR_REL).read_bytes()


def test_an_explicit_ACCEPTS_ref_authorises_it_and_is_RECORDED(tmp_path):
    """The escape for the shape the D-9 ladder actually has: a sitting amends an
    Accepted row's text without moving its Status. The ref is not validated —
    it is an operator's citation of the act — but it is NAMED, and it lands in the
    snapshot's prose stamp, which is the difference between a deliberate
    re-blessing and a helper that always said yes."""
    root = _seeded(tmp_path)
    sid, row = _first_row_at(root, "accepted")
    _rewrite(root, SR_REL, row["Title"], row["Title"] + " (amended at the sitting)")
    # The ref NAMES its registry (WI-571) and carries none of its rows (SR-207):
    # the act it scopes keeps the amended row as recorded, and names it owed.
    _act_or_fail(root, accepts={SR_REL: "sitting-4"})
    assert _last_act(root).get("kept") == [sid]
    assert "left owed: " + sid in _last_stamp_line(root)
    SNAP.copy_live(root, accepts={SR_REL: "sitting-4"}, reaccepts={sid})
    stamp = (SNAP.snapshot_root(root) / SNAP.README).read_text(encoding="utf-8")
    assert "sitting-4" in stamp
    assert "system-requirements.toml" in stamp  # the act's scope is recorded
    assert "re-accepted: " + sid in stamp  # ...and the row it re-accepted
    assert "Nothing parses it" in stamp  # still prose, design §F8
    # A second recorded refresh APPENDS rather than replacing the record.
    _rewrite(root, SR_REL, row["Title"], row["Title"] + " (again)")
    SNAP.copy_live(root, accepts={SR_REL: "log 2026-08-20"}, reaccepts={sid})
    stamp2 = (SNAP.snapshot_root(root) / SNAP.README).read_text(encoding="utf-8")
    assert "sitting-4" in stamp2 and "log 2026-08-20" in stamp2


def test_each_act_is_a_typed_ledger_entry_naming_what_it_accepted_and_re_accepted(
    tmp_path,
):
    """The act ledger beside the copies is the machine record of each acceptance
    act (SR-202, LLR-239): which rows it accepted and which it re-accepted, one
    entry per act. The README stays prose that nothing reads. Two acts naming
    the same row in the same words on the same day are two entries, so the
    later act is never mistaken for the earlier one.

    Implements: TC-633
    """
    root = _seeded_with_a_drafted_sr(tmp_path)
    draft_id, _draft = _first_row_at(root, "drafted")
    sid, row = _first_row_at(root, "accepted", {draft_id})
    (seed,) = SNAP.read_acts(root)
    assert sid in seed["accepted"] and draft_id not in seed["accepted"], seed
    assert seed["reaccepted"] == []
    _rewrite(root, SR_REL, 'status = "Drafted"', 'status = "Accepted"')
    _rewrite(root, SR_REL, row["Title"], row["Title"] + " (amended)")
    SNAP.copy_live(root, reaccepts={sid})
    _rewrite(root, SR_REL, row["Title"] + " (amended)", row["Title"] + " (twice)")
    SNAP.copy_live(root, reaccepts={sid})
    acts = SNAP.read_acts(root)
    assert [(a["accepted"], a["reaccepted"]) for a in acts[1:]] == [
        ([draft_id], [sid]),
        ([], [sid]),
    ], acts
    assert len({a["seq"] for a in acts}) == 3, acts
    # Each entry's number is one above the highest already present (LLR-534).
    assert [a["seq"] for a in acts] == [1, 2, 3], acts
    stamp = (SNAP.snapshot_root(root) / SNAP.README).read_text(encoding="utf-8")
    assert "Nothing parses it" in stamp


def test_an_act_that_copies_nothing_adds_no_ledger_entry(tmp_path):
    """An act that copies no registry appends no entry, so a copy set is never
    empty. Adequacy witness: a writer that appended an entry for a no-copy act,
    with `copied = []` or without it, fails the count.

    Implements: TC-400, TC-633
    """
    root = _seeded(tmp_path)
    before = SNAP.read_acts(root)
    SNAP.copy_live(root)  # a traced-only refresh: nothing moved, nothing copied
    acts = SNAP.read_acts(root)
    assert len(acts) == len(before) == 1, acts
    assert all(a.get("copied") != [] for a in acts), acts


def test_a_DRAFTED_rows_amendment_is_not_absorption(tmp_path):
    """The record of what was blessed for a `Drafted` row is *nothing*, so a copy
    that carries its new text re-blesses nothing — the gate never fires. And
    since WI-571 an amendment that flips no Status and is named by nothing
    authorises no copy at all, so ordinary drafting leaves the snapshot alone."""
    root = _tree(tmp_path)
    _rewrite(root, SR_REL, 'status = "Accepted"', 'status = "Drafted"')
    SNAP.copy_live(root, seed=True)
    sid, row = _first_row_at(root, "drafted")
    before_sr = (SNAP.snapshot_root(root) / SR_REL).read_bytes()
    _rewrite(root, SR_REL, row["Title"], row["Title"] + " (still drafting)")
    assert SNAP.refresh_refusal(root) == ""
    assert SNAP.copy_live(root) == []
    assert (SNAP.snapshot_root(root) / SR_REL).read_bytes() == before_sr


# --- the copy is SCOPED to the act (WI-571) -----------------------------------
# `copy_live` used to mirror all seven registries on every refresh, so a spine
# `Status` flip re-sealed whatever off-spine drift was live at that moment and
# silently zeroed the off-spine census (the only rendering of it is computed
# against the snapshot). The copy now moves ONLY the registry the act
# authorises: the one a `Status` moved in, plus every registry `--accepts`
# names. The rest keep their bytes.

IF_REL = "docs/requirements/interfaces.toml"
LLR_REL = "docs/requirements/low-level-requirements.toml"
TC_REL = "docs/test/test-cases.toml"
# A non-`status` cell of the first shipped interface row — off-spine drift that
# authorises nothing, so a spine-only act must leave its snapshot copy alone.
_IF_DRIFT_FROM = "four kinds of line"
_IF_DRIFT_TO = "four KINDS of line"


def test_a_spine_flip_LEAVES_the_offspine_snapshot_bytes_UNTOUCHED(tmp_path):
    """The measured problem, driven: a `Status` flip in a spine registry copies
    THAT registry and no other. An off-spine registry that merely drifted in the
    same tree is NOT re-sealed, so the drift SURVIVES to its own census instead
    of being zeroed by a whole-tree copy riding a spine acceptance. No flag."""
    root = _seeded_with_a_drafted_sr(tmp_path)
    seed_if = (SNAP.snapshot_root(root) / IF_REL).read_bytes()
    _rewrite(root, IF_REL, _IF_DRIFT_FROM, _IF_DRIFT_TO)  # off-spine drift, live
    _rewrite(root, SR_REL, 'status = "Drafted"', 'status = "Accepted"')  # the flip
    written = SNAP.copy_live(root)
    # the flipped registry moved...
    assert (SNAP.snapshot_root(root) / SR_REL).read_bytes() == (
        root / SR_REL
    ).read_bytes()
    assert any("system-requirements" in w for w in written)
    # ...and the off-spine one did NOT: its snapshot is still the seed bytes, and
    # it still differs from live, so the census the snapshot renders is intact.
    assert (SNAP.snapshot_root(root) / IF_REL).read_bytes() == seed_if
    assert (SNAP.snapshot_root(root) / IF_REL).read_bytes() != (
        root / IF_REL
    ).read_bytes()
    assert not any("interfaces" in w for w in written)


def test_a_STATUS_MOVE_refresh_is_STAMPED_as_a_Status_move(tmp_path):
    """WI-571 rework: a refresh authorised by a `Status` move alone (no
    `--accepts` ref) copied its registry but wrote NO stamp, so that acceptance
    act was unauditable in the prose the stamp promises to carry. Now every
    non-seed refresh that copies a registry is recorded — the seed writes no
    stamp, so the record here is written by the flip and names the copied
    registry with `Status move`, not a ref."""
    root = _seeded_with_a_drafted_sr(tmp_path)
    stamp_path = SNAP.snapshot_root(root) / SNAP.README
    assert not stamp_path.is_file(), "the seed must not write an acceptance stamp"
    _rewrite(root, SR_REL, 'status = "Drafted"', 'status = "Accepted"')  # the flip
    written = SNAP.copy_live(root)  # no --accepts: a Status move authorises it
    assert any("system-requirements" in w for w in written)
    stamp = stamp_path.read_text(encoding="utf-8")
    assert "system-requirements.toml" in stamp  # the copied registry is named...
    assert "Status move" in stamp  # ...and its reason is the flip, not a ref
    assert "Nothing parses it" in stamp  # still prose, design §F8


def test_a_DEACCEPTANCE_cannot_authorise_an_unrelated_accepted_amendment(tmp_path):
    """A reverse Status move is not an acceptance act.

    This is the two-row Review-A regression: treating every Status difference
    as a flip copied the whole SR registry, silently absorbing the second row's
    accepted amendment. The one owner predicate now recognises only a transition
    into acceptance, so the amendment remains refused and snapshot bytes stay put.
    """
    root = _seeded(tmp_path)
    before = (SNAP.snapshot_root(root) / SR_REL).read_bytes()
    deaccepted_id, _deaccepted = _first_row_at(root, "accepted")
    amended_id, amended = _first_row_at(root, "accepted", {deaccepted_id})
    _rewrite(root, SR_REL, 'status = "Accepted"', 'status = "Drafted"')
    _rewrite(root, SR_REL, amended["Title"], amended["Title"] + " (amended)")

    ledger = SNAP.refresh_ledger(root)[SR_REL]
    assert deaccepted_id not in ledger["flips"]
    assert amended_id in ledger["absorbed"]
    assert "REFUSED" in SNAP.refresh_refusal(root)
    try:
        SNAP.copy_live(root)
    except SystemExit as exc:
        assert "REFUSED" in str(exc)
    else:
        raise AssertionError("a de-acceptance authorised an unrelated amendment")
    assert (SNAP.snapshot_root(root) / SR_REL).read_bytes() == before


def test_a_named_ref_copies_EXACTLY_its_registry(tmp_path):
    """The `--accepts` half of the scope: a ref names its registry, and the
    copy moves that one and nothing else, even with unrelated off-spine drift in
    the same tree."""
    root = _seeded(tmp_path)
    seed_if = (SNAP.snapshot_root(root) / IF_REL).read_bytes()
    sid, row = _first_row_at(root, "accepted")
    _rewrite(root, SR_REL, row["Title"], row["Title"] + " (amended)")  # no flip
    _rewrite(root, IF_REL, _IF_DRIFT_FROM, _IF_DRIFT_TO)  # off-spine drift, live
    written = SNAP.copy_live(root, accepts={SR_REL: "the sitting"}, reaccepts={sid})
    assert (SNAP.snapshot_root(root) / SR_REL).read_bytes() == (
        root / SR_REL
    ).read_bytes()
    assert (SNAP.snapshot_root(root) / IF_REL).read_bytes() == seed_if
    assert any("system-requirements" in w for w in written)
    assert not any("interfaces" in w for w in written)


def test_a_named_ref_mutes_ONLY_the_registry_it_names(tmp_path):
    """The secondary widening the plan names: a bare `--accepts` used to short-
    circuit the whole gate (`if accepts: return ""`), so one ref for one
    registry silenced all seven. The property that replaced it is about the
    COPY, not the message: a ref cannot move an amended row's bytes, whether it
    names another registry (the act does not write the SR) or the SR itself
    (the act writes it row by row and keeps the amended row, WI-1060)."""
    root = _seeded(tmp_path)
    sid, row = _first_row_at(root, "accepted")
    before_sr = (SNAP.snapshot_root(root) / SR_REL).read_bytes()
    _rewrite(root, SR_REL, row["Title"], row["Title"] + " (amended)")  # SR drifts
    # A ref for a DIFFERENT registry does not carry the SR's amendment...
    written = SNAP.copy_live(root, accepts={LLR_REL: "ref"})
    assert not any("system-requirements" in w for w in written), written
    assert (SNAP.snapshot_root(root) / SR_REL).read_bytes() == before_sr
    assert sid in SNAP.refresh_ledger(root)[SR_REL]["absorbed"]  # drift SURVIVES
    # ...and naming the SR itself does not move it either (SR-207): only naming
    # the ROW re-accepts it.
    _act_or_fail(root, accepts={SR_REL: "ref"})
    assert (SNAP.snapshot_root(root) / SR_REL).read_bytes() == before_sr
    assert sid in SNAP.refresh_ledger(root)[SR_REL]["absorbed"]


# --- the gate is scoped to the act, like the writer (WI-584) -------------------
# WI-571 scoped `copy_live` and left `refresh_refusal` global, so the gate judged
# registries the refresh would never write. The measured cost was that a
# per-registry acceptance could not complete its own act: the refusal listed only
# registries the caller had not ruled on, under a header saying nothing
# authorised it. The gate now judges the act's WRITE SET — with one arm kept
# unscoped, because an act that copies nothing must not exit 0 in silence.


def test_a_SCOPED_single_registry_acceptance_COMPLETES_over_unrelated_drift(tmp_path):
    """THE ACCEPTANCE WI-584 NAMES, driven end to end: a scoped, authorised,
    single-registry acceptance completes while accepted text stands drifted in a
    registry the act does not touch. Before the ruling this exact call was
    REFUSED, and every row in the refusal was one the caller had not judged."""
    root = _seeded(tmp_path)
    sid, row = _first_row_at(root, "accepted")
    _rewrite(
        root, SR_REL, row["Title"], row["Title"] + " (drift the act does not rule)"
    )
    _rewrite(root, LLR_REL, 'detail = "', 'detail = "Amended at the sitting. ')
    before_sr = (SNAP.snapshot_root(root) / SR_REL).read_bytes()
    # The row the sitting ruled, named as a re-acceptance (SR-207): the ref
    # alone scopes the act to the LLR registry and clears none of its rows.
    ruled = set(SNAP.refresh_ledger(root)[LLR_REL]["absorbed"])
    assert len(ruled) == 1, ruled

    assert SNAP.refresh_refusal(root, {LLR_REL: "the sitting"}, reaccepts=ruled) == ""
    written = SNAP.copy_live(root, accepts={LLR_REL: "the sitting"}, reaccepts=ruled)

    # the ruled registry is anchored...
    assert any("low-level-requirements" in w for w in written), written
    assert (SNAP.snapshot_root(root) / LLR_REL).read_bytes() == (
        root / LLR_REL
    ).read_bytes()
    # ...and the unruled one keeps BOTH its stale bytes and its visible drift,
    # which is what makes refusing on its behalf pointless.
    assert (SNAP.snapshot_root(root) / SR_REL).read_bytes() == before_sr
    assert sid in SNAP.refresh_ledger(root)[SR_REL]["absorbed"]


def test_an_unrelated_drift_cannot_block_a_FLIP_authorised_act_either(tmp_path):
    """The same defect on the commoner path, which is why the ruling had to be
    the general one: no `--accepts` at all, just a flip of a drafted, amended
    row in one registry while another carries drift. The global gate refused this too.

    The amendment is the FLIPPED row's own since SR-207. This test used to amend
    a different accepted SR beside the flip and pass, which pinned the removed
    behaviour (any flip authorised its whole registry); the property it exists
    for — drift in registries the act does not write never blocks it — is
    unchanged."""
    root = _seeded_with_a_drafted_sr(tmp_path)
    draft_id, draft = _first_row_at(root, "drafted")
    _rewrite(
        root, IF_REL, _IF_DRIFT_FROM, _IF_DRIFT_TO
    )  # off-spine, authorises nothing
    _rewrite(root, TC_REL, 'method = """', 'method = """Amended, unruled. ')  # drift
    _rewrite(root, SR_REL, draft["Title"], draft["Title"] + " (amended)")
    _rewrite(root, SR_REL, 'status = "Drafted"', 'status = "Accepted"')  # the flip

    assert SNAP.refresh_refusal(root) == ""
    written = SNAP.copy_live(root)
    assert [w for w in written if "system-requirements" in w] and not [
        w for w in written if "test-cases" in w or "interfaces" in w
    ], written


def test_an_act_that_would_copy_NOTHING_is_REFUSED_rather_than_silent(tmp_path):
    """THE ARM THAT SURVIVES THE SCOPING. Scoping the gate to the write set
    would make the laundering scenario a silent no-op — nothing is authorised,
    so nothing is written, so nothing is judged, exit 0. The drift survives
    either way (the writer has been scoped since WI-571), but exit 0 is the
    wrong answer to "you have rewritten blessed text", so an act with an EMPTY
    write set is judged over the whole ledger, as it always was."""
    root = _seeded(tmp_path)
    sid, row = _first_row_at(root, "accepted")
    _rewrite(root, SR_REL, row["Title"], row["Title"] + " (quietly rewritten)")
    refusal = SNAP.refresh_refusal(root)
    assert "REFUSED" in refusal and sid in refusal, refusal
    assert "would copy NOTHING" in refusal, refusal


def test_a_registry_WRITTEN_for_another_reason_keeps_its_unnamed_amendments(tmp_path):
    """The residual case the scoped gate used to catch: a brand-new row arriving
    already `Accepted` puts its registry in the write set — it must, or the row
    strands as `unanchored_findings` — so a whole-file copy carried an unrelated
    accepted amendment in with it. The act now writes the new row and keeps the
    amendment, which moved no `Status` and is named by nothing, at its recorded
    text (WI-1060)."""
    root = _seeded(tmp_path)
    sid, row = _first_row_at(root, "accepted")
    _rewrite(root, SR_REL, row["Title"], row["Title"] + " (amended, unruled)")
    _append_new_accepted_sr(root, "SR-999")
    # the new row DOES put its registry in the act's write set...
    assert SR_REL in SNAP._authorised_registries(root, None, SNAP.load_all(root))
    # ...and the amendment riding beside it is kept, not carried.
    _act_or_fail(root)
    copy = _copy_of(root, SR_REL)
    assert b"SR-999" in copy and b"(amended, unruled)" not in copy
    assert _last_act(root)["accepted"] == ["SR-999"]
    assert _last_act(root).get("kept") == [sid]


def test_a_RESEED_over_a_standing_record_keeps_its_drifted_rows(tmp_path):
    """`--seed` against a standing record writes every registry, so it is an
    act over the whole tree — row by row since WI-1060, like any other act: it
    records the flip and keeps the drifted SR row at its recorded text, so a
    re-seed is no laundering path either."""
    root = _tree(tmp_path)
    _rewrite(root, LLR_REL, 'status = "Accepted"', 'status = "Drafted"')
    SNAP.copy_live(root, seed=True)
    sid, row = _first_row_at(root, "accepted")
    _rewrite(root, SR_REL, row["Title"], row["Title"] + " (amended)")
    _rewrite(root, LLR_REL, 'status = "Drafted"', 'status = "Accepted"')  # a real flip
    assert SNAP.refresh_refusal(root, seed=True) == ""
    _act_or_fail(root, seed=True)
    assert (row["Title"] + " (amended)").encode() not in _copy_of(root, SR_REL)
    assert _copy_of(root, LLR_REL) == (root / LLR_REL).read_bytes()
    assert sid in _last_act(root).get("kept")


def test_the_SEED_still_copies_the_WHOLE_tree(tmp_path):
    """The seed is unchanged: it blesses the whole tree once, on the operator's
    signing commit. Scope is a REFRESH-time property; the first copy is total."""
    root = _tree(tmp_path)
    SNAP.copy_live(root, seed=True)
    for rel in SNAP.SNAPSHOTTED:
        assert (SNAP.snapshot_root(root) / rel).is_file(), rel


def test_the_refusal_reaches_the_CLI_and_the_flag_clears_it(tmp_path):
    """End-to-end over the public path — `intake.py snapshot` is what an operator
    and a worker actually run, and the review's laundering path went through it.
    A bare act that writes nothing over drift is refused naming the row; an act
    naming the registry writes it, keeps the row and prints it as LEFT OWED;
    naming the row re-accepts it."""
    root = _seeded(tmp_path)
    sid, row = _first_row_at(root, "accepted")
    _rewrite(root, SR_REL, row["Title"], row["Title"] + " (laundered)")
    proc = run_py([SCRIPTS / "intake.py", "--root", root, "snapshot"], cwd=root)
    assert proc.returncode != 0, proc.stdout + proc.stderr
    assert "REFUSED" in proc.stderr and sid in proc.stderr, proc.stderr
    accepts = ["--accepts", "system-requirements.toml=sitting-4"]
    proc = _snapshot_cli(root, *accepts)  # the registry alone carries no row
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "LEFT OWED: " + sid in proc.stdout, proc.stdout
    proc = _snapshot_cli(root, *accepts, "--reaccepts", sid)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "ACCEPTED BY: system-requirements.toml=sitting-4" in proc.stdout
    assert "RE-ACCEPTED: " + sid in proc.stdout
    assert "LEFT OWED" not in proc.stdout


def _snapshot_cli(root, *args):
    """`intake.py snapshot` run over `root` the way a person or a session runs it."""
    return run_py([SCRIPTS / "intake.py", "--root", root, "snapshot", *args], cwd=root)


# --- the row rule (SR-207, LLR-245; TC-240) --------------------------------------
# The rule used to be decided per REGISTRY: a `Status` flip anywhere in a
# registry, or an `--accepts` ref naming it, authorised every accepted amendment
# in it, so accepting one row blessed another row's unreviewed edit. It was
# decided per ROW as a refusal (SR-207), and since WI-1060 as the copy itself:
# the act writes the rows it flips and the rows `--reaccepts` names, and keeps
# every other drifted row at its recorded text (the row-by-row cases are at the
# end of this module). Every case is parameterized off `SNAPSHOT_TIERS` itself,
# so a tier added there later runs through these same cases with no edit here.

_SPINE_CARRIER = load_script("spine_carrier")


def _ids(id_col, n):
    """`n` fixture row ids for one tier, far above any live id (`SR-9001`...)."""
    prefix = id_col[: -len("ID")]
    return ["{}9{:03d}".format(prefix, i) for i in range(1, n + 1)]


# The accepted text cell each fixture row carries: `title` where the tier
# declares one, else the tier's own statement cell, since the loader refuses a
# key a requirement tier does not declare (WI-1023).
_TEXT_KEY = {"SN-ID": ("need", "Need"), "TC-ID": ("method", "Method")}


def _text_key(id_col):
    """`(key, column)` of the accepted text cell a fixture row of `id_col` sets."""
    return _TEXT_KEY.get(id_col, ("title", "Title"))


def _block(id_col, rid, status, title):
    """One appended TOML row of tier `id_col`: an accepted text cell (`title`, or
    the tier's own statement cell where it declares no title) and a `status`
    that claims acceptance or not."""
    return '\n[{}.{}]\n{} = "{}"\nstatus = "{}"\n'.format(
        _SPINE_CARRIER.REGISTRY_TABLE[id_col], rid, _text_key(id_col)[0], title, status
    )


def _append(root, rel, text):
    """Append rows to a live registry as bytes (line endings untouched, as in
    `_rewrite`), creating it for a tier whose file this tree does not carry."""
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("ab") as fh:
        fh.write(text.encode("utf-8"))


def _accept(root, rel, id_col, rid, title):
    """The acceptance act's own `Status` move on one appended row."""
    _rewrite(
        root,
        rel,
        _block(id_col, rid, "Drafted", title),
        _block(id_col, rid, "Accepted", title),
    )


def _last_stamp_line(root):
    text = (SNAP.snapshot_root(root) / SNAP.README).read_text(encoding="utf-8")
    return text.strip().splitlines()[-1]


def _shared_file_pairs():
    """`(registry, accepted tier, drifted tier)` for every registry holding more
    than one tier: each tier accepts while the next one round drifts."""
    by_rel = {}
    for rel, col in SNAP.SNAPSHOT_TIERS:
        by_rel.setdefault(rel, []).append(col)
    return [
        pytest.param(rel, cols[i], cols[(i + 1) % len(cols)], id=cols[i])
        for rel, cols in by_rel.items()
        if len(cols) > 1
        for i in range(len(cols))
    ]


_TIERS = [pytest.param(rel, col, id=col) for rel, col in SNAP.SNAPSHOT_TIERS]
_SHARED = _shared_file_pairs()


def test_the_row_rule_is_driven_over_EVERY_compared_tier():
    """The parameter lists ARE `SNAPSHOT_TIERS`, and hold every tier TC-240
    names: the spine's three, interfaces, components, the frame's three, the
    assumptions registry's two (assumptions and surrogates, which share one
    file), and the needs file's two (needs and stakeholders). The cases below take their parameters from the table itself, so
    nothing here can drift from the table that decides which rows are
    compared."""
    assert [tuple(p.values) for p in _TIERS] == list(SNAP.SNAPSHOT_TIERS)
    named = {"SR-ID", "LLR-ID", "TC-ID", "IF-ID", "CMP-ID", "EXT-ID", "B-ID", "REL-ID"}
    named |= {"DA-ID", "SUR-ID", "SN-ID", "STK-ID"}
    assert named <= {col for _rel, col in SNAP.SNAPSHOT_TIERS}
    assert _SHARED, "no registry holds two tiers, so the shared-file case is vacuous"


def test_an_act_with_NO_drift_outside_it_refreshes_as_before(tmp_path):
    """The rule costs an act that carries no unaccepted drift nothing: one row
    accepted in every compared tier at once, no flag, every registry copied."""
    rows = {(rel, col): _ids(col, 1)[0] for rel, col in SNAP.SNAPSHOT_TIERS}

    def prepare(root):
        for (rel, col), rid in rows.items():
            _append(root, rel, _block(col, rid, "Drafted", "Row A"))

    root, _git = _git_tree(tmp_path, prepare)
    for (rel, col), rid in rows.items():
        _accept(root, rel, col, rid, "Row A")
    proc = _snapshot_cli(root)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    for rel, _col in SNAP.SNAPSHOT_TIERS:
        assert (SNAP.snapshot_root(root) / rel).read_bytes() == (
            root / rel
        ).read_bytes(), rel
    assert "Status move" in _last_stamp_line(root)


def test_SEVEN_owed_rows_are_ALL_named_by_an_act_that_writes_nothing(tmp_path):
    """The refusal of an act that would write nothing is the list a person
    works through; a capped list hides the rows past the cap until the first
    ones are dealt with."""
    a, *seven = _ids("SR-ID", 8)
    seeded = _block("SR-ID", a, "Drafted", "Row A") + "".join(
        _block("SR-ID", rid, "Accepted", "Row " + rid) for rid in seven
    )
    root, _git = _git_tree(tmp_path, lambda r: _append(r, SR_REL, seeded))
    for rid in seven:
        _rewrite(root, SR_REL, 'title = "Row {}"'.format(rid), 'title = "Rewritten"')
    lines = ["{} {}: Title".format(SR_REL, rid) for rid in seven]
    refusal = SNAP.refresh_refusal(root)
    assert all(line in refusal for line in lines) and "more row" not in refusal
    proc = _snapshot_cli(root)
    assert proc.returncode != 0, proc.stdout + proc.stderr
    assert [line for line in lines if line not in proc.stderr] == [], proc.stderr


def test_a_drifted_NEED_is_kept_until_the_act_names_it(tmp_path):
    """The needs file's two tiers are compared tiers (SR-207): an act naming the
    needs registry keeps an accepted need whose text moved at its recorded text
    and names it owed; `--reaccepts SN-###` records it from live and the act
    ledger names it."""
    root, _git = _git_tree(tmp_path)
    needs = SNAP.NEEDS_REL
    assert (needs, "SN-ID") in SNAP.SNAPSHOT_TIERS
    assert (needs, "STK-ID") in SNAP.SNAPSHOT_TIERS
    _rewrite(root, needs, 'why = "', 'why = "Amended, unread. ')
    recorded = (SNAP.snapshot_root(root) / needs).read_bytes()
    ref = ["--accepts", Path(needs).name + "=the-sitting"]
    proc = _snapshot_cli(root, *ref)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "LEFT OWED: SN-001" in proc.stdout, proc.stdout
    assert (SNAP.snapshot_root(root) / needs).read_bytes() == recorded
    proc = _snapshot_cli(root, *ref, "--reaccepts", "SN-001")
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert (SNAP.snapshot_root(root) / needs).read_bytes() == (
        root / needs
    ).read_bytes()
    assert "SN-001" in SNAP.read_acts(root)[-1]["reaccepted"]


def test_parse_reaccepts_reads_comma_joined_row_ids_of_compared_tiers():
    assert SNAP.parse_reaccepts(None) == frozenset()
    assert SNAP.parse_reaccepts(" SR-012, LLR-061 ,,B-02, SN-001,STK-01") == {
        "SR-012",
        "LLR-061",
        "B-02",
        "SN-001",
        "STK-01",
    }
    # A work item and the `;` of the `--accepts` idiom each name no row of a
    # compared tier; a refusal beats a re-acceptance that matched nothing
    # while reading as though it had.
    for bad in ("WI-635", "SR-012;LLR-061", "sr-012"):
        with pytest.raises(SystemExit):
            SNAP.parse_reaccepts(bad)


def test_a_reaccepted_id_that_names_NO_row_is_refused(tmp_path):
    """A typo in `--reaccepts` would otherwise put a row nobody read into the
    act's record. Driven through `copy_live`, the writer every act passes."""
    root = _seeded(tmp_path)
    recorded = (SNAP.snapshot_root(root) / SR_REL).read_bytes()
    with pytest.raises(SystemExit) as refused:
        SNAP.copy_live(root, reaccepts={"SR-9999"})
    assert "REFUSED" in str(refused.value) and "SR-9999" in str(refused.value)
    assert (SNAP.snapshot_root(root) / SR_REL).read_bytes() == recorded


@pytest.mark.parametrize("rel,id_col", _TIERS)
def test_a_REMOVED_accepted_row_is_absorbed_like_an_amendment(tmp_path, rel, id_col):
    """Deleting an accepted row changes the record as surely as rewriting it:
    the copy drops the text an operator blessed. The ledger reads the recorded rows
    as well as the live ones, so a removal is absorbed in every compared tier,
    those sharing a file included."""
    (b,) = _ids(id_col, 1)
    block = _block(id_col, b, "Accepted", "Row B")
    root = _tree(tmp_path)
    _append(root, rel, block)
    SNAP.copy_live(root, seed=True)
    _rewrite(root, rel, block, "")
    assert b in SNAP.refresh_ledger(root)[rel]["absorbed"]


def test_a_SEED_takes_no_reaccepts_and_names_no_phantom_row(tmp_path):
    """A first signing blesses the whole tree and writes no stamp, so there is
    nothing to re-accept and nowhere to record it. `--reaccepts` on a seed is
    refused, a nonexistent id first of all, before the directory is created;
    and a re-seed over a standing record refuses it too."""
    root = _tree(tmp_path)
    sid, _row = _first_row_at(root, "accepted")
    for ids in ("SR-9999", sid):
        proc = _snapshot_cli(root, "--seed", "--reaccepts", ids)
        assert proc.returncode != 0, proc.stdout + proc.stderr
        assert "REFUSED" in proc.stderr and ids in proc.stderr, proc.stderr
        assert not SNAP.snapshot_root(root).exists()
    SNAP.copy_live(root, seed=True)
    recorded = (SNAP.snapshot_root(root) / SR_REL).read_bytes()
    proc = _snapshot_cli(root, "--seed", "--reaccepts", sid)
    assert proc.returncode != 0 and "REFUSED" in proc.stderr, proc.stderr
    assert (SNAP.snapshot_root(root) / SR_REL).read_bytes() == recorded


def test_an_UNREADABLE_record_takes_no_reaccepts_either(tmp_path):
    """The repair path copies the whole tree as a first signing, because a
    record that does not parse cannot be compared, and it writes no stamp. So
    `--reaccepts` is refused there too, a nonexistent id included, and the
    repair itself still runs without the flag."""
    root = _seeded(tmp_path)
    snap_sr = SNAP.snapshot_root(root) / SR_REL
    snap_sr.write_text("this is not [ toml", encoding="utf-8")
    sid, _row = _first_row_at(root, "accepted")
    for ids in ("SR-9999", sid):
        proc = _snapshot_cli(root, "--reaccepts", ids)
        assert proc.returncode != 0, proc.stdout + proc.stderr
        assert "REFUSED" in proc.stderr and ids in proc.stderr, proc.stderr
        assert snap_sr.read_text(encoding="utf-8") == "this is not [ toml"
    repair = _snapshot_cli(root)
    assert repair.returncode == 0, repair.stdout + repair.stderr
    assert snap_sr.read_bytes() == (root / SR_REL).read_bytes()


def test_seed_is_unreachable_from_every_loop_module_and_hook():
    """THE SEED PIN (design §F1). `--seed` writes the record that an operator
    blessed the spine. Nothing that runs unattended may be able to reach it —
    not the loop, not the dispatcher, not a hook, not `check.py`. A grep, and
    deliberately a grep: the property is "this token does not appear", which no
    call-graph analysis states more directly."""
    watched = [
        SCRIPTS / name
        for name in (
            "agent_loop.py",
            "agent_brief.py",
            "agent_policy.py",
            "dispatch.py",
            "agent_session.py",
            "session_adapters.py",
            "session_service.py",
            "session_keep.py",
            "agent_route.py",
            "check.py",
            "integrate.py",
            "handback.py",
        )
    ] + sorted((ROOT / "project-trajectory" / "hooks").iterdir())
    offenders = []
    for path in watched:
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        for token in ("--seed", "seed=True"):
            if token in text:
                offenders.append("{}: {}".format(path.name, token))
    assert not offenders, (
        "the snapshot SEED is reachable from an unattended path — the first "
        "snapshot must be the operator's deliberate act: " + ", ".join(offenders)
    )
    # The pin is only worth having if the token really is the reachable one.
    assert "--seed" in (SCRIPTS / "intake.py").read_text(encoding="utf-8")


def test_regenerating_every_view_leaves_the_record_byte_for_byte(scaffold):
    """The generated views read the record and never write it (LLR-173): a
    view that refreshed the record on regeneration would erase the lag between
    the record and live it exists to show. Driven, not grepped: a scaffold
    carrying one accepted requirement is seeded, its live text then drifts from
    the record, and the trunk step regenerates every generated view; the
    record's listing and every byte of it are what the seed wrote.

    Implements: TC-167
    """
    sr = scaffold / SR_REL
    sr.write_text(sr.read_text(encoding="utf-8") + _WORKED_SR, encoding="utf-8")
    assert run_py(["scripts/trace.py", "--bump-ids"], cwd=scaffold).returncode == 0
    seed = run_py(["scripts/intake.py", "snapshot", "--seed"], cwd=scaffold)
    assert seed.returncode == 0, seed.stdout + seed.stderr
    record = scaffold / "docs" / "archive" / "last_accepted"

    def snapshot():
        return {
            str(p.relative_to(record)): p.read_bytes()
            for p in sorted(record.rglob("*"))
            if p.is_file()
        }

    before = snapshot()
    assert any(rel.endswith("system-requirements.toml") for rel in before), before
    # Live drifts from the record: a view that re-copied live would now differ.
    data = sr.read_bytes()
    assert b'title = "The worked row"' in data
    sr.write_bytes(data.replace(b'title = "The worked row"', b'title = "Reworded"', 1))
    # The acceptance brief, a reader of the record, regenerates only where its
    # file exists, as it does on a repository past its first act.
    brief = scaffold / "docs" / "ratify" / "CURRENT.md"
    brief.parent.mkdir(parents=True, exist_ok=True)
    brief.write_text("", encoding="utf-8")
    regen = run_py(["scripts/trunk_step.py", "--regen"], cwd=scaffold)
    assert regen.returncode == 0, regen.stdout + regen.stderr
    said = regen.stdout + regen.stderr
    for step in ("trajectory", "open-items", "acceptance-brief"):
        assert " {} ok.".format(step) in said, said
    assert snapshot() == before


# --- copy_live's own contract -------------------------------------------------


def test_the_copy_is_byte_for_byte_and_preserves_repo_relative_paths(tmp_path):
    root = _seeded(tmp_path)
    base = SNAP.snapshot_root(root)
    for rel in SNAP.SNAPSHOTTED:
        if not (root / rel).is_file():
            continue
        copied = base / rel
        assert copied.is_file(), rel + " was not copied"
        assert copied.read_bytes() == (root / rel).read_bytes(), rel


def test_a_stale_other_carrier_file_is_DELETED_in_the_same_act(tmp_path):
    # Without this, `spine_carrier.resolve` hard-fails with "exists under BOTH
    # carriers" on the very next read of the snapshot — the mechanism bricked by
    # a carrier change it was supposed to survive.
    root = _seeded(tmp_path)
    base = SNAP.snapshot_root(root)
    stale = base / "docs/requirements/system-requirements.csv"
    stale.write_text("SR-ID,Title,Status\nSR-001,x,Accepted\n", encoding="utf-8")
    # Both carriers present: the resolver refuses, which is the state to clear.
    spine_carrier = load_script("spine_carrier")
    try:
        spine_carrier.resolve(base / SR_REL)
    except SystemExit as exc:
        assert "BOTH carriers" in str(exc)
    else:
        raise AssertionError("the dual-carrier state did not refuse")
    SNAP.copy_live(root)
    assert not stale.exists(), "the stale carrier survived a re-copy"
    assert spine_carrier.resolve(base / SR_REL) is not None


# --- drift --------------------------------------------------------------------


# --- the OFF-SPINE tiers, which carry no `Status` at all -----------------------
#
# `SNAPSHOTTED` copies interfaces/external/components precisely because their
# maturity cells move only by the operator's hand. Until adversarial round 2 (2026-08-15)
# `_claims_acceptance` read `Status` alone, so every one of those rows answered
# False, was never drift-compared, and the copies recorded nothing anyone would
# ever look at. These tests are the pin that this cannot silently return.

IF_REL = "docs/requirements/interfaces.toml"
CMP_REL = "docs/requirements/components.toml"


def _accepted_offspine(tmp_path, rel, id_col, cell, live_value):
    """A seeded tree in which the FIRST row of `rel` reads accepted-or-above on
    its own maturity cell, on BOTH sides of the comparison.

    The flip happens BEFORE the seed deliberately, and only where the registry
    still carries a non-claiming row to flip: when this fixture was written
    every shipped IF and CMP row read `Drafted`, so a fixture that accepted
    nothing would have asserted against a predicate that is False for the
    honest reason. The operator accepted all four CMP rows on 2026-08-22, so for
    CMP the live registry ALREADY carries claiming rows and there is nothing
    to flip — the closing `assert claiming` keeps the anti-vacuity teeth
    either way."""
    root = _tree(tmp_path)
    old = '{} = "{}"'.format(cell.lower(), live_value[0])
    if old.encode("utf-8") in (root / rel).read_bytes():
        _rewrite(
            root,
            rel,
            old,
            '{} = "{}"'.format(cell.lower(), live_value[1]),
        )
    SNAP.copy_live(root, seed=True)
    rows = load_script("spine_carrier").load(root / rel, id_col, keep_examples=False)
    claiming = [r for r in rows if SNAP._claims_acceptance(r)]
    assert claiming, "fixture: no row claims acceptance on " + cell
    return root, claiming[0], [r for r in rows if not SNAP._claims_acceptance(r)]


def test_an_ACCEPTANCE_cell_tier_is_drift_compared_like_the_spine(tmp_path):
    # IF (and the depth-0 frame) carry `Status` — the same cell as the spine
    # since 2026-08-17; they used to carry `Approval`, which is why this
    # off-spine drift comparison needed finding at all.
    root, row, unclaimed = _accepted_offspine(
        tmp_path, IF_REL, "IF-ID", "Status", ("Drafted", "Accepted")
    )
    before = SNAP.rows_for(SNAP.load_all(root), IF_REL, "IF-ID")
    assert not SNAP.is_drifted(IF_REL, "IF-ID", row, before)  # passing first
    moved = dict(row, Contract=(row.get("Contract") or "") + " (amended)")
    assert SNAP.is_drifted(IF_REL, "IF-ID", moved, before)
    assert set(SNAP.drifted_cells(IF_REL, "IF-ID", moved, before)) == {"Contract"}
    # ...and a row that has NOT been accepted still cannot drift: it has made no
    # claim to fall from, exactly as a Drafted SR cannot.
    assert unclaimed, "fixture: every row was accepted, so the negative is vacuous"
    still_draft = dict(unclaimed[0], Contract="rewritten entirely")
    assert not SNAP.is_drifted(IF_REL, "IF-ID", still_draft, before)


def test_a_STATE_cell_tier_is_drift_compared_like_the_spine(tmp_path):
    # CMP carries `Status` too, whose ladder semantics are spine_rules's, not a
    # second set written here — `Accepted` and `Founded` are the values that
    # table maps to Accepted-or-above.
    root, row, _unclaimed = _accepted_offspine(
        tmp_path, CMP_REL, "CMP-ID", "Status", ("Drafted", "Founded")
    )
    before = SNAP.rows_for(SNAP.load_all(root), CMP_REL, "CMP-ID")
    assert not SNAP.is_drifted(CMP_REL, "CMP-ID", row, before)  # passing first
    moved = dict(row, Name=(row.get("Name") or "") + " (renamed)")
    assert SNAP.is_drifted(CMP_REL, "CMP-ID", moved, before)


def test_the_claimed_sets_are_DERIVED_from_derive_gates_one_ruled_table():
    """The anti-duplication pin. A hand-written literal set here would be a
    rival answer to "is this row settled", agreeing with `spine_rules` until
    someone edits one of them — and the ladder table is the declared one home."""
    dg = load_script("spine_rules")
    claimed = (dg.ACCEPTED, dg.FOUNDED)
    assert SNAP._ACCEPTANCE_CELL_CLAIMED == frozenset(
        k for k, v in dg.BIF_MATURITY.items() if v in claimed
    )
    assert SNAP._STATE_CELL_CLAIMED == frozenset(
        k for k, v in dg.CMP_MATURITY.items() if v in claimed
    )
    # The values Sol's round-2 repro asked about, stated outright so a table
    # edit that silently drops one has to come through this line. Title-case
    # since the registries speak the one enum; the predicate lower-cases before
    # the lookup, which is what lets the tables stay lowercase-keyed.
    assert SNAP._claims_acceptance({"Status": "Accepted"})
    assert SNAP._claims_acceptance({"Status": "Founded"})
    assert not SNAP._claims_acceptance({"Status": "Drafted"})
    # The RETIRED CMP words claim nothing — `planned`/`verified` left the
    # vocabulary rather than being renamed, and a stray cell still carrying one
    # must read as unsettled rather than resolving through a stale table row.
    assert not SNAP._claims_acceptance({"Status": "verified"})
    assert not SNAP._claims_acceptance({"Status": "built"})


def test_the_needs_files_two_tiers_are_COMPARED_tiers():
    """Needs carry `status` in the spine's words, and so do the stakeholders
    beside them, so both tiers are compared with their recorded copy like
    every other: the drift read, the refresh refusal, `--reaccepts`, the act
    ledger and the unanchored rule all walk `SNAPSHOT_TIERS`, which lists them
    (`NEED_TIERS`)."""
    assert SNAP.NEEDS_REL in SNAP.SNAPSHOTTED
    assert set(SNAP.NEED_TIERS) <= set(SNAP.SNAPSHOT_TIERS)
    assert SNAP._claims_acceptance({"Status": "Accepted"})


# --- unanchored, both directions ----------------------------------------------


def test_an_accepted_row_ABSENT_from_the_snapshot_is_unanchored(tmp_path):
    root = _seeded(tmp_path)
    assert SNAP.unanchored_findings(root) == []  # passing first
    sid, row = _first_row_at(root, "accepted")
    # Delete the row from the SNAPSHOT copy: the live tree still claims it.
    snap_sr = SNAP.snapshot_root(root) / SR_REL
    text = snap_sr.read_text(encoding="utf-8")
    head, sep, _rest = text.partition("[requirement." + sid + "]")
    assert sep, "fixture: the row header was not found in the snapshot copy"
    nxt = _rest_after_row(_rest)
    snap_sr.write_text(head + nxt, encoding="utf-8")
    found = SNAP.unanchored_findings(root)
    assert any(sid in f and "ABSENT" in f for f in found), found


def _rest_after_row(rest):
    """Everything from the NEXT `[requirement.` header onward — a crude but
    honest row delete for a fixture (the module under test never writes TOML)."""
    marker = "\n[requirement."
    at = rest.find(marker)
    return rest[at + 1 :] if at >= 0 else ""


def test_an_acceptance_whose_snapshot_copy_reads_BELOW_acceptance_is_unanchored(
    tmp_path,
):
    """THE CASE THE WHOLE DESIGN EXISTS FOR, and the strongest single argument
    for whole-file copying: the snapshot keeps each row's own `Status`, so a
    live row reading accepted whose copy reads `Drafted` is provably an acceptance
    that never rode a copy. Row extraction would have deleted this evidence."""
    root = _seeded(tmp_path)
    sid, _row = _first_row_at(root, "accepted")
    snap_sr = SNAP.snapshot_root(root) / SR_REL
    text = snap_sr.read_text(encoding="utf-8")
    head, sep, rest = text.partition("[requirement." + sid + "]")
    assert sep
    rest = rest.replace('status = "Accepted"', 'status = "Drafted"', 1)
    snap_sr.write_text(head + sep + rest, encoding="utf-8")
    found = SNAP.unanchored_findings(root)
    assert any(sid in f and "Drafted" in f for f in found), found


def test_an_accepted_NEED_or_STAKEHOLDER_without_its_anchor_is_unanchored(tmp_path):
    """The unanchored rule covers the needs file's two tiers: an accepted need
    the record does not hold, and an accepted stakeholder whose recorded copy
    reads below acceptance, are each an acceptance that never rode a copy."""
    root = _seeded(tmp_path)
    needs = SNAP.NEEDS_REL
    assert SNAP.unanchored_findings(root) == []
    path = root / needs
    with path.open("ab") as fh:
        fh.write(b'\n[need.SN-9001]\nstatus = "Accepted"\nneed = "Unrecorded."\n')
    copy = SNAP.snapshot_root(root) / needs
    text = copy.read_bytes()
    at = text.index(b"[stakeholder.STK-01]")
    head, tail = text[:at], text[at:]
    tail = tail.replace(b'status = "Accepted"', b'status = "Drafted"', 1)
    copy.write_bytes(head + tail)
    findings = SNAP.unanchored_findings(root)
    assert any(
        f.startswith("SN-9001 reads Status=Accepted but is ABSENT") for f in findings
    ), findings
    assert any(
        f.startswith("STK-01 reads Status=Accepted but its") and "Status=Drafted" in f
        for f in findings
    ), findings


def test_a_claiming_row_the_record_does_not_hold_is_unanchored_never_drifted(tmp_path):
    """Drift is asked only of a row the record holds: an accepted row whose
    text moved drifts while its copy holds it, and once the copy no longer
    holds it the same row is not drifted, has no drifted cells, and is
    reported unanchored instead."""
    root = _seeded(tmp_path)
    sid, row = _first_row_at(root, "accepted")
    moved = dict(row, Title=row["Title"] + " (amended)")
    held = SNAP.rows_for(SNAP.load_all(root), SR_REL, "SR-ID")
    assert SNAP.is_drifted(SR_REL, "SR-ID", moved, held)  # passing first
    copy = SNAP.snapshot_root(root) / SR_REL
    head, sep, rest = copy.read_text(encoding="utf-8").partition(
        "[requirement." + sid + "]"
    )
    assert sep, "fixture: the row header was not found in the copy"
    copy.write_text(head + _rest_after_row(rest), encoding="utf-8")
    unheld = SNAP.rows_for(SNAP.load_all(root), SR_REL, "SR-ID")
    assert sid not in unheld
    assert not SNAP.is_drifted(SR_REL, "SR-ID", moved, unheld)
    assert SNAP.drifted_cells(SR_REL, "SR-ID", moved, unheld) == {}
    found = SNAP.unanchored_findings(root)
    assert any(sid in f and "ABSENT" in f for f in found), found


def test_a_registry_missing_from_an_EXISTING_snapshot_is_reported(tmp_path):
    # Vacuity has exactly one state and it is "no directory". Once the directory
    # exists, a hole inside it is a gap in the record, not an empty repo.
    root = _seeded(tmp_path)
    (SNAP.snapshot_root(root) / SR_REL).unlink()
    found = SNAP.unanchored_findings(root)
    assert any("is missing from the" in f and SR_REL in f for f in found), found


@pytest.mark.parametrize(
    "rel,with_live",
    [
        pytest.param(SR_REL, True, id="SR-copy-deleted"),
        pytest.param(SR_REL, False, id="SR-deleted-with-its-copy"),
        pytest.param(IF_REL, True, id="IF-copy-deleted-no-accepted-row"),
        pytest.param(IF_REL, False, id="IF-deleted-with-its-copy"),
    ],
)
def test_an_ESTABLISHED_registry_missing_from_the_record_is_ALWAYS_reported(
    tmp_path, rel, with_live
):
    """The no-copy-before-first-acceptance exception belongs to the registry that
    joined the record after it was first signed, and to it alone. For an
    established registry the hole is reported whatever its live rows claim:
    deleting the registry together with its copy leaves no row claiming
    acceptance, and a rule reading only the claims would let the deletion erase
    its own evidence."""
    assert SNAP.FIRST_COPY_AT_ACCEPTANCE == (ASSUMPTIONS_REL,)
    root = _seeded(tmp_path)
    (SNAP.snapshot_root(root) / rel).unlink()
    if not with_live:
        (root / rel).unlink()
    found = SNAP.unanchored_findings(root)
    assert any("is missing from the" in f and rel in f for f in found), found


def test_an_unparseable_snapshot_REFUSES_rather_than_reading_as_empty(tmp_path):
    """`None` and `{}` are opposite claims. An empty read here means "no row was
    ever accepted", which turns a broken file into a clean bill on every row.
    Unlike git history, a snapshot file is on disk and a person can fix it."""
    root = _seeded(tmp_path)
    (SNAP.snapshot_root(root) / SR_REL).write_text(
        "this is not [ toml", encoding="utf-8"
    )
    try:
        SNAP.load_all(root)
    except SystemExit as exc:
        assert "does not parse" in str(exc)
    else:
        raise AssertionError("an unreadable snapshot was reported as an empty one")


# --- the mirror invariant -----------------------------------------------------


def _git_tree(tmp_path, prepare=None):
    """A real git repo over `_tree`, seeded and committed. `prepare(root)`, when
    given, shapes the live registries BEFORE the seed, so the rows it adds are
    part of what the first signing blessed."""
    skip_without_env_gates("git")
    git = shutil.which("git")
    root = _tree(tmp_path)
    if prepare is not None:
        prepare(root)

    def run_git(*a):
        return subprocess.run(
            [git, "-C", str(root), *a], capture_output=True, text=True
        )

    run_git("init")
    pin_autocrlf(root)  # WI-461/WI-465; see conftest.pin_autocrlf
    run_git("config", "user.email", "t@example.com")
    run_git("config", "user.name", "T")
    SNAP.copy_live(root, seed=True)
    run_git("add", "-A")
    run_git("commit", "-m", "seed")
    return root, run_git


def test_a_clean_copy_satisfies_the_mirror_invariant(tmp_path):
    """Implements: TC-173"""
    # Passing first, and it must pass by CONSTRUCTION: a legitimate copy is
    # byte-for-byte and rides the same commit, so this can never warn.
    root, run_git = _git_tree(tmp_path)
    _rewrite(root, SR_REL, 'status = "Accepted"', 'status = "Accepted"')
    SNAP.copy_live(root)
    run_git("add", "-A")
    assert CT.staged_snapshot_findings(root) == []


def test_a_SCOPED_refresh_leaves_the_UNTOUCHED_offspine_mirror_PASSING(tmp_path):
    """WI-571 against the mirror: a spine flip copies only the spine registry,
    so the off-spine registry it did NOT copy keeps its seed-commit bytes. Both
    mirror rules keep passing with no flag, because each is pinned to the file it
    judges — the untouched file is never in the commit (staged) and still matches
    live at ITS OWN writing commit, the seed (committed). "An untouched file is
    not written." """
    root, run_git = _git_tree(tmp_path)
    seed_if = (SNAP.snapshot_root(root) / IF_REL).read_bytes()
    _rewrite(root, IF_REL, _IF_DRIFT_FROM, _IF_DRIFT_TO)  # off-spine drift, live
    _rewrite(root, SR_REL, 'status = "Accepted"', 'status = "Drafted"')  # the flip
    SNAP.copy_live(root)  # no flag: the flip authorises the SR copy
    run_git("add", "-A")
    # The SR snapshot rode the flip and matches live; the interfaces snapshot was
    # never staged, so the staged rule has nothing to fault.
    assert CT.staged_snapshot_findings(root) == []
    run_git("commit", "-m", "spine flip; off-spine drift left standing")
    # The interfaces snapshot's writing commit is STILL the seed, where it
    # matched live byte-for-byte, so the committed rule passes too.
    assert CT.committed_snapshot_findings(root) == []
    # And the drift survived the act — the census is intact, not zeroed.
    assert (SNAP.snapshot_root(root) / IF_REL).read_bytes() == seed_if
    assert (SNAP.snapshot_root(root) / IF_REL).read_bytes() != (
        root / IF_REL
    ).read_bytes()


def test_a_HAND_EDITED_snapshot_fails_the_mirror_invariant(tmp_path):
    """Implements: TC-173"""
    root, run_git = _git_tree(tmp_path)
    snap_sr = SNAP.snapshot_root(root) / SR_REL
    snap_sr.write_text(
        snap_sr.read_text(encoding="utf-8") + "\n# a human edited the record\n",
        encoding="utf-8",
    )
    run_git("add", "-A")
    found = CT.staged_snapshot_findings(root)
    assert any("byte-identical" in f and SR_REL in f for f in found), found


def test_a_PARTIAL_copy_fails_the_mirror_invariant(tmp_path):
    """Implements: TC-173"""
    # The realistic slip: the live registry is amended and one snapshot file is
    # refreshed by hand while its sibling is forgotten.
    root, run_git = _git_tree(tmp_path)
    # RE-POINTED AT D-9 STEP 5: the first move was Verified->Planned, two live
    # values that FOLDED into one. Any real cell edit serves — this uses the
    # Title cell, which is accepted text and therefore exactly what a snapshot
    # is supposed to record.
    _rewrite(root, SR_REL, 'title = "', 'title = "amended ')
    shutil.copyfile(root / SR_REL, SNAP.snapshot_root(root) / SR_REL)
    # ...and now the live file moves AGAIN before the commit closes.
    _rewrite(root, SR_REL, 'status = "Accepted"', 'status = "Drafted"')
    run_git("add", "-A")
    found = CT.staged_snapshot_findings(root)
    assert any("byte-identical" in f for f in found), found


def test_a_snapshot_file_DELETED_while_the_record_STANDS_fails_the_mirror(tmp_path):
    """The erasure the invariant did not watch (adversarial round 2, 2026-08-15).
    The deletion path exited silently, so the cheapest laundering was not to
    forge the record but to remove the page: `unanchored_findings` reports a row
    whose copy reads below it, and deleting the copy deletes that evidence.

    Implements: TC-173
    """
    root, run_git = _git_tree(tmp_path)
    (SNAP.snapshot_root(root) / SR_REL).unlink()
    run_git("add", "-A")
    found = CT.staged_snapshot_findings(root)
    assert any("DELETED" in f and SR_REL in f for f in found), found


def test_deleting_the_WHOLE_record_is_SILENT(tmp_path):
    """The other side of the same rule, and why it is 'while the rest stands'
    rather than 'never delete': retiring the mechanism, and the wholesale
    replacement §A1 describes, both remove files legitimately and neither leaves
    a hole. A rule that fired here would make its own design undeployable.

    Implements: TC-173
    """
    root, run_git = _git_tree(tmp_path)
    shutil.rmtree(SNAP.snapshot_root(root))
    run_git("add", "-A")
    assert CT.staged_snapshot_findings(root) == []


_WORKED_SR = """
[requirement.SR-001]
title = "The worked row"
requirement = "The system shall record what a human accepted."
rationale = "Without a record of what was blessed, an acceptance cannot be audited."
acceptance_criteria = "A copy of the registry exists under docs/archive/last_accepted/."
priority = "M"
verification_method = "Test"
status = "Accepted"
"""


def test_a_HOLE_in_the_snapshot_REDS_A_REAL_STRICT_INTEGRITY_RUN(scaffold):
    """THE ARMING, DRIVEN THROUGH THE COMMAND (2026-08-20, the batch review's
    CRITICAL-1). The pin below this one reads `trace.py`'s SOURCE for the string
    `findings.integrity += findings.snapshot_findings`, and the review executed
    two plausible routing refactors that keep every such string in place while
    the floor stops firing — the acceptance-record rules disarmed with the whole
    suite passing. A grep cannot tell you what a program does.

    So this runs the real command over a real repo: bootstrap a scaffold, put ONE
    accepted requirement in it, seed the record, and then punch the exact hole the
    rule exists to catch — an accepted row with no copy. `--strict-integrity` is
    what the pre-commit hook and the DevStg-Reqs `registry-integrity` step both
    run.

    THE PASSING BASELINE IS LOAD-BEARING: every step before the hole asserts exit
    0, so the failure at the end can only be the hole. And the summary's own
    `integrity=1` is asserted, not just the exit code — that is what pins the
    finding to the ALWAYS-ON pipe rather than to `--strict-schema`, which runs at
    DevStg-Impl alone and would leave the rule inert for every repo below the top
    checks."""
    sr = scaffold / SR_REL
    sr.write_text(sr.read_text(encoding="utf-8") + _WORKED_SR, encoding="utf-8")
    # A hand-authored id owes the watermark; recording it keeps the baseline passing
    # for the one reason that is not this rule's business.
    assert run_py(["scripts/trace.py", "--bump-ids"], cwd=scaffold).returncode == 0
    green = run_py(["scripts/trace.py", "--strict-integrity"], cwd=scaffold)
    assert green.returncode == 0, green.stdout + green.stderr
    seed = run_py(["scripts/intake.py", "snapshot", "--seed"], cwd=scaffold)
    assert seed.returncode == 0, seed.stdout + seed.stderr
    seeded = run_py(["scripts/trace.py", "--strict-integrity"], cwd=scaffold)
    assert seeded.returncode == 0, seeded.stdout + seeded.stderr
    # ...and now the record loses the row it blessed.
    snap_sr = SNAP.snapshot_root(scaffold) / SR_REL
    text = snap_sr.read_text(encoding="utf-8")
    snap_sr.write_text(text[: text.index("[requirement.SR-001]")], encoding="utf-8")
    holed = run_py(["scripts/trace.py", "--strict-integrity"], cwd=scaffold)
    out = holed.stdout + holed.stderr
    assert holed.returncode == 1, out
    assert "SR-001 reads Status=Accepted but is ABSENT" in out, out
    assert "integrity=1" in out, out


def test_the_snapshot_rules_are_ARMED_on_traces_INTEGRITY_floor():
    """D-9 MIGRATION STEP 7 — the arming, from both ends.

    SECONDARY SINCE 2026-08-20. The behavioural pin above is the one that speaks
    for the floor; these source assertions survive as the cheap statement of
    WHICH pipe each producer joins, which is a wiring fact no execution reports
    as directly. They are not evidence that the floor fires.

    This test used to assert the OPPOSITE and said so: the rule reached the
    advisory printer and was pinned OUT of `exit_code`, "the design arms it at
    migration step 7". This is that step, so the pin inverts.

    BOTH snapshot rules arm together, because they are one property read from
    two directions: UNANCHORED asks "did every acceptance ride a copy" and the
    MIRROR invariant asks "is every copy a copy". Either one alone leaves the
    record forgeable.

    Half source pin, half behavioural, and the split is deliberate: WHICH pipe
    a producer joins is a wiring fact only the source states, while the
    SEVERITY of that pipe is a real behaviour `exit_code` can be driven on.
    """
    trace = load_script("trace")
    text = (SCRIPTS / "trace.py").read_text(encoding="utf-8")
    # WIRING: both producers are called, and both land in the integrity list.
    assert "baseline_snapshot.record_findings(" in text
    assert "unanchored_findings(root)" in inspect.getsource(SNAP.record_findings)
    assert "check_trajectory.staged_snapshot_findings(" in text
    assert "findings.integrity += findings.snapshot_findings" in text
    # ...and NOT in the advisory printer any more, which is the half that
    # would otherwise leave the old severity standing beside the new one.
    printer = text.split("for a in (", 1)[1].split("):", 1)[0]
    assert "snapshot" not in printer, printer

    # SEVERITY, driven rather than read: an integrity finding fails the
    # always-on floor. `--strict-integrity` is the command the pre-commit hook
    # and the DevStg-Reqs `registry-integrity` step both run.
    class _Args:
        strict = False
        strict_integrity = True

    findings = trace.Findings()
    findings.integrity = []
    assert trace.exit_code(findings, _Args()) == 0
    findings.integrity = ["SR-001 reads Status=Accepted but is ABSENT from ..."]
    assert trace.exit_code(findings, _Args()) == 1


# --- the mirror over COMMITTED state (2026-08-20) -----------------------------
# The staged rule is keyed on a snapshot file being IN the commit, so a forgery
# that has LANDED is invisible to every run afterwards. These pin the half that
# closes it — and, just as importantly, the half that must NOT fire.


def test_a_LANDED_forgery_reds_EVERY_LATER_RUN_though_nothing_is_staged(tmp_path):
    """ROUND-OPUS CRITICAL-3 / ROUND-SOL MAJOR-2, driven end to end: commit a
    hand-edited snapshot with the hook bypassed, then ask the always-on floor
    again with a clean index. Before this rule the answer was exit 0, forever."""
    root, run_git = _git_tree(tmp_path)
    # Passing first, over the committed state the seed just made.
    assert CT.committed_snapshot_findings(root) == []
    snap_sr = SNAP.snapshot_root(root) / SR_REL
    snap_sr.write_text(
        snap_sr.read_text(encoding="utf-8")
        + '\n[requirement.SR-999]\nstatus = "Accepted"\n',
        encoding="utf-8",
    )
    run_git("add", "-A")
    # The staged rule DOES see it in the commit that does it...
    staged = CT.staged_snapshot_findings(root)
    assert any("byte-identical" in f for f in staged)
    # ...and prescribes a repair that works: a bare `intake.py snapshot`
    # copies nothing here or refuses the drift, so it names the arguments.
    assert any(_prescribes_a_working_repair(f, SR_REL) for f in staged), staged
    run_git("commit", "-m", "forge")
    # ...and this is the blind spot: with the index clean, it has nothing to say.
    assert CT.staged_snapshot_findings(root) == []
    found = CT.committed_snapshot_findings(root)
    assert any("LANDED" in f and SR_REL in f for f in found), found
    assert any(_prescribes_a_working_repair(f, SR_REL) for f in found), found


def _prescribes_a_working_repair(finding, live_rel):
    """A mirror finding's repair is either restoring the blessed copy or an
    explicit fresh act naming its authority for the registry concerned — and
    that authority is a `--accepts` token the snapshot CLI's own resolver
    accepts for THIS registry, so the prescribed command does not refuse."""
    m = re.search(r'--accepts "([^"]*)"', finding)
    return (
        "restore the copy that was blessed" in finding
        and "--reaccepts <ROW-ID>" in finding
        and m is not None
        and list(SNAP.parse_accepts(m.group(1))) == [SNAP.resolve_registry(live_rel)]
    )


def test_the_mirror_repair_names_a_registry_the_resolver_accepts_per_carrier():
    """`resolve_registry` accepts a registry's canonical rel, filename or stem,
    and a CSV carrier's live path is none of those. The repair clause is
    written for whichever carrier diverged, so its `--accepts` token must
    resolve for both — parsed here through the real resolver, in process."""
    for live_rel in (SR_REL, SR_REL[: -len(".toml")] + ".csv"):
        repair = AR._mirror_repair(live_rel)
        m = re.search(r'--accepts "([^"]*)"', repair)
        assert m, repair
        assert list(SNAP.parse_accepts(m.group(1))) == [SR_REL], repair


def test_a_PENDING_AMENDMENT_leaves_the_committed_mirror_PASSING(tmp_path):
    """THE RULE THAT WOULD HAVE BEEN WRONG, refused deliberately. Comparing the
    snapshot to live in the WORKING TREE fails every pending amendment — and the
    lag between an amendment and its acceptance is the signal the whole
    mechanism exists to render. The comparison is pinned to the commit that
    WROTE each copy, so live moving on afterwards is silent here."""
    root, run_git = _git_tree(tmp_path)
    _rewrite(root, SR_REL, 'title = "', 'title = "amended ')
    run_git("add", "-A")
    run_git("commit", "-m", "an amendment awaiting its sitting")
    assert (SNAP.snapshot_root(root) / SR_REL).read_bytes() != (
        root / SR_REL
    ).read_bytes(), "fixture: the tree and the record must actually differ"
    assert CT.committed_snapshot_findings(root) == []


def test_the_committed_mirror_is_SILENT_off_git_and_before_any_commit(tmp_path):
    # The degrade every scan here takes: an unanswerable question makes no
    # finding. A seeded but uncommitted snapshot has no committed state to judge.
    root = _seeded(tmp_path)
    assert CT.committed_snapshot_findings(root) == []


def test_a_LANDED_forgery_reds_A_REAL_STRICT_INTEGRITY_RUN(scaffold):
    """The same property through the command the hook runs, over a scaffold that
    really commits — the wiring half of 1c, since a producer nothing calls is
    worth nothing."""
    skip_without_env_gates("git")
    git = shutil.which("git")

    def run_git(*a):
        return subprocess.run([git, "-C", str(scaffold), *a], capture_output=True)

    sr = scaffold / SR_REL
    sr.write_text(sr.read_text(encoding="utf-8") + _WORKED_SR, encoding="utf-8")
    assert run_py(["scripts/trace.py", "--bump-ids"], cwd=scaffold).returncode == 0
    assert (
        run_py(["scripts/intake.py", "snapshot", "--seed"], cwd=scaffold).returncode
        == 0
    )
    if not (scaffold / ".git").is_dir():
        run_git("init")
    pin_autocrlf(scaffold)
    run_git("config", "user.email", "t@example.com")
    run_git("config", "user.name", "T")
    run_git("add", "-A")
    run_git("commit", "-m", "seed")
    green = run_py(["scripts/trace.py", "--strict-integrity"], cwd=scaffold)
    assert green.returncode == 0, green.stdout + green.stderr
    snap_sr = SNAP.snapshot_root(scaffold) / SR_REL
    snap_sr.write_text(
        snap_sr.read_text(encoding="utf-8").replace(
            "The worked row", "The row nobody blessed"
        ),
        encoding="utf-8",
    )
    run_git("add", "-A")
    run_git("commit", "-m", "hooks bypassed")
    red = run_py(["scripts/trace.py", "--strict-integrity"], cwd=scaffold)
    out = red.stdout + red.stderr
    assert red.returncode == 1, out
    assert "LANDED" in out and "integrity=1" in out, out


# --- the last acceptance act, read from the act ledger (WI-1040) -------------
# The re-acceptance brief's heading names the last acceptance act: the act
# ledger's newest entry and the commit that added it, found the way the
# accepted-risk anchor finds an act's commit. It used to name the newest commit
# whose diff touched a `status =` line, which a new draft also is. Each state
# of the ledger has its own outcome, and none names a commit that is not the
# act's.

_LEDGER = "`{}/{}`".format(SNAP.SNAPSHOT_DIR, SNAP.ACTS)
_PROVENANCE = "_Acceptance provenance: "


def _head(run_git):
    return run_git("rev-parse", "HEAD").stdout.strip()


def _heading(root):
    """The brief's provenance line, as `trace.reaccept_lines` renders it."""
    trace = load_script("trace")
    reg = trace.load_registries(root / "docs")
    lines = trace.reaccept_lines(root, reg.srs, reg.llrs, reg.tcs)
    (line,) = [line for line in lines if line.startswith(_PROVENANCE)]
    return line


def _add_a_draft(root):
    """A new `Drafted` SR row appended to the live registry: a status line moves
    into existence, and nothing is accepted."""
    path = root / SR_REL
    path.write_bytes(
        path.read_bytes()
        + b'\n[requirement.SR-998]\ntitle = "A new draft"\nsn_refs = ["SN-004"]\n'
        b'requirement = "The kit shall draft a row."\nrationale = "why"\n'
        b'acceptance_criteria = "a row is drafted"\npriority = "C"\n'
        b'verification_method = "Test"\nstatus = "Drafted"\nphase = 1\n'
    )


def test_a_new_draft_after_the_last_act_leaves_the_heading_on_the_act(tmp_path):
    """The defect the history-reader audit found (class (c) site 1): a row
    drafted after the last act moved the heading onto its own commit, which
    accepted nothing. The heading now names the act's commit, before the
    draft and after it. Commits are matched on 7 characters, the shortest
    abbreviation git prints, so the old heading reads the same way."""
    root, run_git = _git_tree(tmp_path)
    act = _head(run_git)
    assert act[:7] in _heading(root)
    _add_a_draft(root)
    run_git("add", "-A")
    run_git("commit", "-m", "a new draft, no act")
    draft = _head(run_git)
    line = _heading(root)
    assert act[:7] in line, line
    assert draft[:7] not in line, line


def test_the_heading_names_the_newest_entry_and_the_commit_that_added_it(tmp_path):
    root, run_git = _git_tree(tmp_path)
    seed = _head(run_git)
    entry, commit, reason = SNAP.last_act(root)
    assert (entry["seq"], commit) == (1, seed)
    assert reason == (
        "the last acceptance act is the act ledger's seq 1, dated {}, added by "
        "commit {}".format(entry["date"], seed[:12])
    )
    assert _heading(root) == _PROVENANCE + reason + "._"


def test_an_act_not_yet_committed_names_no_commit_until_it_lands(tmp_path):
    """The act's own commit regenerates the views before it lands, so the
    newest entry is in the working tree and in no commit yet. The heading
    gives its date and names no commit, never the act before it."""
    root, run_git = _git_tree(tmp_path)
    seed = _head(run_git)
    sid, row = _first_row_at(root, "accepted")
    _rewrite(root, SR_REL, row["Title"], row["Title"] + " (re-accepted)")
    SNAP.copy_live(root, reaccepts={sid})
    entry, commit, reason = SNAP.last_act(root)
    assert (entry["seq"], commit) == (2, None)
    assert reason == (
        "the last acceptance act is the act ledger's seq 2, dated {}; its commit "
        "is not in the available history: no commit adds it yet, so the act is "
        "not committed".format(entry["date"])
    )
    assert seed[:12] not in reason
    run_git("add", "-A")
    run_git("commit", "-m", "the act lands")
    assert SNAP.last_act(root)[:2] == (entry, _head(run_git))


def test_a_shallow_clone_missing_the_acts_commit_says_so_and_names_no_other(
    tmp_path,
):
    """IF-217's limit: a depth-1 clone holds the newest entry but not the
    commit that added it. The heading gives the entry's recorded date and says
    its commit is not in the available history."""
    root, run_git = _git_tree(tmp_path)
    _add_a_draft(root)
    run_git("add", "-A")
    run_git("commit", "-m", "a later commit, no act")
    clone = tmp_path / "shallow"
    proc = subprocess.run(
        ["git", "clone", "-q", "--depth", "1", root.as_uri(), str(clone)],
        capture_output=True,
        text=True,
    )
    assert proc.returncode == 0, proc.stderr
    entry, commit, reason = SNAP.last_act(clone)
    assert (entry["seq"], commit) == (1, None)
    assert reason == (
        "the last acceptance act is the act ledger's seq 1, dated {}; its commit "
        "is not in the available history: this is a shallow clone, and the act "
        "may lie beyond its window".format(entry["date"])
    )


def test_no_ledger_and_an_empty_ledger_record_no_act(tmp_path):
    root = _tree(tmp_path)
    assert SNAP.last_act(root) == (
        None,
        None,
        "no acceptance act is recorded: there is no act ledger {}".format(_LEDGER),
    )
    ledger = SNAP.snapshot_root(root) / SNAP.ACTS
    ledger.parent.mkdir(parents=True)
    for text in ("", SNAP._ACTS_HEADER):
        ledger.write_text(text, encoding="utf-8")
        assert SNAP.last_act(root) == (
            None,
            None,
            "no acceptance act is recorded: the act ledger {} holds no entry".format(
                _LEDGER
            ),
        )


def test_a_ledger_off_git_gives_its_date_and_says_git_cannot_read(tmp_path):
    root = _seeded(tmp_path)
    entry, commit, reason = SNAP.last_act(root)
    assert (entry["seq"], commit) == (1, None)
    assert reason.endswith(
        "its commit is not in the available history: git cannot read this "
        "repository's history"
    ), reason


def test_a_malformed_ledger_reads_no_act_rather_than_raising(tmp_path):
    # Outside the promise (only a hand edit makes one), but the brief still
    # renders: it says no act can be read and names no commit.
    root = _seeded(tmp_path)
    (SNAP.snapshot_root(root) / SNAP.ACTS).write_text("[[act]\n", encoding="utf-8")
    entry, commit, reason = SNAP.last_act(root)
    assert (entry, commit) == (None, None)
    assert reason.startswith(
        "no acceptance act can be read: the act ledger {} is malformed".format(_LEDGER)
    ), reason


def test_an_undecodable_ledger_reads_malformed_rather_than_raising(tmp_path):
    # Review round 1 (Sol): bytes that are not UTF-8 raised UnicodeDecodeError
    # out of the reading, past the malformed outcome. They are a malformed
    # ledger too: no entry, no commit, and the brief still renders.
    root = _seeded(tmp_path)
    ledger = SNAP.snapshot_root(root) / SNAP.ACTS
    ledger.write_bytes(b"\xff\xfe[[act]]\nseq = 1\n" + ledger.read_bytes())
    entry, commit, reason = SNAP.last_act(root)
    assert (entry, commit) == (None, None)
    assert reason.startswith(
        "no acceptance act can be read: the act ledger {} is malformed".format(_LEDGER)
    ), reason


def test_the_README_is_prose_and_is_exempt_from_the_mirror(tmp_path):
    """Implements: TC-173"""
    # Design §F8 / repo-lock D-10's tripwire: the stamp is rendered, never
    # parsed, and has no live counterpart to mirror. If it were not exempt, a
    # signing commit would warn about its own README every time.
    root, run_git = _git_tree(tmp_path)
    (SNAP.snapshot_root(root) / "README.md").write_text("# stamp\n", encoding="utf-8")
    run_git("add", "-A")
    assert CT.staged_snapshot_findings(root) == []


def test_the_act_ledger_is_exempt_from_the_mirror(tmp_path):
    # The ledger is the snapshot's own record of its acts, with no live
    # counterpart, so neither mirror rule compares it with one: the seed commit
    # carrying it and a later act appending to it keep passing.
    root, run_git = _git_tree(tmp_path)
    assert (SNAP.snapshot_root(root) / SNAP.ACTS).is_file()
    assert CT.committed_snapshot_findings(root) == []
    sid, row = _first_row_at(root, "accepted")
    _rewrite(root, SR_REL, row["Title"], row["Title"] + " (re-accepted)")
    SNAP.copy_live(root, reaccepts={sid})
    run_git("add", "-A")
    assert CT.staged_snapshot_findings(root) == []
    run_git("commit", "-m", "an act")
    assert CT.committed_snapshot_findings(root) == []


def test_the_act_ledger_name_has_one_value_in_both_homes():
    # `acceptance_record` restates the name for the reason it restates the
    # directory: the import edge runs the other way.
    assert load_script("acceptance_record").SNAPSHOT_ACTS == SNAP.ACTS


# --- the act ledger fails CLOSED (second review of WI-632) --------------------
# The accepted-risk anchor reads acts by their `seq`, so a ledger whose numbers
# repeat loses the later act exactly as the prose-stamp reader did, and a cell
# of the wrong type can crash the read. Any malformed ledger is refused whole:
# the reader never guesses which entries to keep.

_GOOD_ACT = (
    '[[act]]\nseq = 1\ndate = "2026-09-26"\naccepted = ["SR-001"]\nreaccepted = []\n'
)
_BAD_LEDGERS = {
    "not TOML": "[[act]\nseq = 1\n",
    "act not a list": 'act = "SR-001"\n',
    "entry not a table": "act = [1]\n",
    "duplicate seq": _GOOD_ACT + _GOOD_ACT,
    "decreasing seq": _GOOD_ACT.replace("seq = 1", "seq = 2") + _GOOD_ACT,
    "seq not an integer": _GOOD_ACT.replace("seq = 1", 'seq = "1"'),
    "seq a boolean": _GOOD_ACT.replace("seq = 1", "seq = true"),
    "seq below one": _GOOD_ACT.replace("seq = 1", "seq = 0"),
    "seq missing": _GOOD_ACT.replace("seq = 1\n", ""),
    "date missing": _GOOD_ACT.replace('date = "2026-09-26"\n', ""),
    "date not a date": _GOOD_ACT.replace('"2026-09-26"', '"yesterday"'),
    "date a datetime": _GOOD_ACT.replace('"2026-09-26"', "2026-09-26T10:00:00"),
    "accepted not a list": _GOOD_ACT.replace('["SR-001"]', '"SR-001"'),
    "accepted holds a number": _GOOD_ACT.replace('["SR-001"]', "[1]"),
    "accepted missing": _GOOD_ACT.replace('accepted = ["SR-001"]\n', ""),
    "reaccepted not a list": _GOOD_ACT.replace("reaccepted = []", "reaccepted = 3"),
    "reaccepted missing": _GOOD_ACT.replace("reaccepted = []\n", ""),
    "id not an id": _GOOD_ACT.replace('"SR-001"', '"sr 1"'),
}

# An act's record of the registries it copied: a non-empty, sorted list of
# distinct paths when present, and once one entry carries it every later one
# does. Membership in the snapshot's registry universe is judged only for the
# entries a commit adds (`added_acts_findings` below), so a later change to
# that universe cannot turn committed history malformed.
_RECORDED_ACT = _GOOD_ACT + 'copied = ["{}"]\n'.format(SR_REL)
_COPIED_DEFECTS = {
    "copied not a list": _GOOD_ACT + 'copied = "{}"\n'.format(SR_REL),
    "copied empty": _GOOD_ACT + "copied = []\n",
    "copied holds a number": _GOOD_ACT + "copied = [1]\n",
    "copied unsorted": _GOOD_ACT
    + 'copied = ["docs/test/test-cases.toml", "{}"]\n'.format(SR_REL),
    "copied repeats a path": _GOOD_ACT + 'copied = ["{0}", "{0}"]\n'.format(SR_REL),
    "an entry omits copied after one that carries it": _RECORDED_ACT
    + "\n"
    + _GOOD_ACT.replace("seq = 1", "seq = 2"),
}
_BAD_LEDGERS.update(_COPIED_DEFECTS)


@pytest.mark.parametrize("defect", sorted(_BAD_LEDGERS))
def test_a_malformed_act_ledger_is_refused_whole(defect):
    """Implements: TC-400, TC-633"""
    text = _BAD_LEDGERS[defect]
    assert SNAP.acts_problems(text), defect
    with pytest.raises(SNAP.ActLedgerError):
        SNAP.parse_acts(text)


def test_a_well_formed_act_ledger_parses_in_file_order():
    """Implements: TC-633"""
    second = _GOOD_ACT.replace("seq = 1", "seq = 3").replace(
        'date = "2026-09-26"', "date = 2026-09-27"
    )
    text = _GOOD_ACT + "\n" + second
    assert SNAP.acts_problems(text) == []
    assert SNAP.parse_acts(text) == [
        {"seq": 1, "date": "2026-09-26", "accepted": ["SR-001"], "reaccepted": []},
        {"seq": 3, "date": "2026-09-27", "accepted": ["SR-001"], "reaccepted": []},
    ]
    assert SNAP.acts_problems("") == [] and SNAP.parse_acts(None) == []


def test_each_ledger_entry_carries_the_day_its_act_was_taken(tmp_path, monkeypatch):
    """Implements: TC-633"""
    monkeypatch.setattr(SNAP, "_today", lambda: "2031-02-03")
    root = _tree(tmp_path)
    SNAP.copy_live(root, seed=True)
    assert SNAP.read_acts(root)[-1]["date"] == "2031-02-03"


def test_a_ledger_entry_may_name_the_verdict_that_ruled_it():
    """OI-100 gap 2 (WI-791): an act may name the verdict file that ruled its
    re-accepted rows. The field is optional, so every entry written before it
    still parses in its old shape; when present it is a non-empty path.

    Implements: TC-633
    """
    named = _GOOD_ACT + 'verdict = "docs/reviews/v.md"\n'
    assert SNAP.acts_problems(named) == []
    (entry,) = SNAP.parse_acts(named)
    assert entry["verdict"] == "docs/reviews/v.md"
    assert "verdict" not in SNAP.parse_acts(_GOOD_ACT)[0]
    for bad in ('verdict = ""\n', "verdict = 3\n"):
        problems = SNAP.acts_problems(_GOOD_ACT + bad)
        assert problems and "`verdict`" in problems[0], problems


def test_a_reaccepting_act_records_its_verdict_and_refuses_a_bad_one(tmp_path):
    """`copy_live(..., verdict=)` writes the verdict into the act's ledger entry.
    A verdict needs re-accepted rows to rule, and must name a file in the tree:
    a typo would otherwise land a ruling nobody can open in the record.

    Implements: TC-240
    """
    root, _run_git = _git_tree(tmp_path)
    sid, row = _first_row_at(root, "accepted")
    _rewrite(root, SR_REL, row["Title"], row["Title"] + " (clarified)")
    with pytest.raises(SystemExit) as no_rows:
        SNAP.copy_live(root, accepts={SR_REL: "x"}, verdict="docs/reviews/v.md")
    assert "names no re-accepted row" in str(no_rows.value), no_rows.value
    with pytest.raises(SystemExit) as no_file:
        SNAP.copy_live(root, reaccepts={sid}, verdict="docs/reviews/v.md")
    assert "docs/reviews/v.md" in str(no_file.value), no_file.value
    verdict = root / "docs" / "reviews" / "v.md"
    verdict.parent.mkdir(parents=True, exist_ok=True)
    verdict.write_text(
        "- [CLARITY] {} title -> same\n\nVERDICT: CLARITY rows=1\n".format(sid),
        encoding="utf-8",
    )
    proc = _snapshot_cli(root, "--reaccepts", sid, "--verdict", "docs/reviews/v.md")
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "VERDICT: docs/reviews/v.md" in proc.stdout, proc.stdout
    last = SNAP.read_acts(root)[-1]
    assert last["reaccepted"] == [sid] and last["verdict"] == "docs/reviews/v.md"


def test_a_verdict_path_is_recorded_repo_relative_with_forward_slashes(tmp_path):
    """Sol review 1, MINOR 1 (WI-791): the merge slot reads the recorded verdict
    with `git show <rev>:<path>`, which resolves only the repository's own
    forward-slash spelling. A Windows-spelt or absolute path that names the file
    is recorded in that spelling, so a valid CLARITY act is not refused.

    Implements: TC-240
    """
    root, _run_git = _git_tree(tmp_path)
    sid, row = _first_row_at(root, "accepted")
    verdict = root / "docs" / "reviews" / "v.md"
    verdict.parent.mkdir(parents=True, exist_ok=True)
    verdict.write_text("- [CLARITY] {} title -> same\n".format(sid), "utf-8")
    for spelt in ("docs\\reviews\\v.md", str(verdict), "./docs/reviews/v.md"):
        _rewrite(root, SR_REL, row["Title"], row["Title"] + " +")
        row["Title"] += " +"
        SNAP.copy_live(root, reaccepts={sid}, verdict=spelt)
        assert SNAP.read_acts(root)[-1]["verdict"] == "docs/reviews/v.md", spelt


def test_a_verdict_outside_the_repository_is_refused(tmp_path):
    """LLR-245: the act ledger records a verdict by its repository path, so a
    verdict file outside the repository is refused although it exists, and
    the ledger does not move.

    Implements: TC-240
    """
    root, _run_git = _git_tree(tmp_path)
    sid, row = _first_row_at(root, "accepted")
    _rewrite(root, SR_REL, row["Title"], row["Title"] + " (clarified)")
    outside = tmp_path / "v.md"
    outside.write_text("- [CLARITY] {} title -> same\n".format(sid), "utf-8")
    acts = len(SNAP.read_acts(root))
    with pytest.raises(SystemExit) as refused:
        SNAP.copy_live(root, reaccepts={sid}, verdict=str(outside))
    assert "not a file in the tree" in str(refused.value), refused.value
    assert len(SNAP.read_acts(root)) == acts


def test_a_relative_verdict_path_is_canonicalized_and_confined(tmp_path):
    """Sol final review, MINOR 1 (WI-791): a RELATIVE verdict path is resolved
    against the repository too. One climbing out of it is refused although the
    file exists, leaving the ledger unchanged; one with a `..` inside the tree
    is recorded in its canonical spelling, the one the merge slot can read."""
    root, _run_git = _git_tree(tmp_path)
    sid, row = _first_row_at(root, "accepted")
    _rewrite(root, SR_REL, row["Title"], row["Title"] + " (clarified)")
    (tmp_path / "v.md").write_text("- [CLARITY] {} t -> same\n".format(sid), "utf-8")
    acts = len(SNAP.read_acts(root))
    with pytest.raises(SystemExit) as refused:
        SNAP.copy_live(root, reaccepts={sid}, verdict="../v.md")
    assert "not a file in the tree" in str(refused.value), refused.value
    assert len(SNAP.read_acts(root)) == acts
    verdict = root / "docs" / "reviews" / "v.md"
    verdict.parent.mkdir(parents=True, exist_ok=True)
    verdict.write_text("- [CLARITY] {} t -> same\n".format(sid), "utf-8")
    SNAP.copy_live(root, reaccepts={sid}, verdict="docs/reviews/../reviews/v.md")
    assert SNAP.read_acts(root)[-1]["verdict"] == "docs/reviews/v.md"


def test_a_malformed_ledger_refuses_the_act_before_the_record_moves(tmp_path):
    """The refusal comes before any copy or stamp: a person fixes the ledger
    and re-runs, and the record they fix is the record that stood.

    Implements: TC-633
    """
    root = _seeded_with_a_drafted_sr(tmp_path)
    ledger = SNAP.snapshot_root(root) / SNAP.ACTS
    ledger.write_text(
        ledger.read_text(encoding="utf-8") + "\n" + _GOOD_ACT, encoding="utf-8"
    )
    base = SNAP.snapshot_root(root)
    before = {p: p.read_bytes() for p in base.rglob("*") if p.is_file()}
    _rewrite(root, SR_REL, 'status = "Drafted"', 'status = "Accepted"')
    with pytest.raises(SystemExit) as refused:
        SNAP.copy_live(root)
    assert SNAP.ACTS in str(refused.value), refused.value
    after = {p: p.read_bytes() for p in base.rglob("*") if p.is_file()}
    assert after == before


def test_a_malformed_ledger_REDS_A_REAL_STRICT_INTEGRITY_RUN(scaffold):
    """Reported where the record's other integrity faults are: the always-on
    `--strict-integrity` floor the pre-commit hook runs.

    Implements: TC-633
    """
    sr = scaffold / SR_REL
    sr.write_text(sr.read_text(encoding="utf-8") + _WORKED_SR, encoding="utf-8")
    assert run_py(["scripts/trace.py", "--bump-ids"], cwd=scaffold).returncode == 0
    seed = run_py(["scripts/intake.py", "snapshot", "--seed"], cwd=scaffold)
    assert seed.returncode == 0, seed.stdout + seed.stderr
    green = run_py(["scripts/trace.py", "--strict-integrity"], cwd=scaffold)
    assert green.returncode == 0, green.stdout + green.stderr
    ledger = SNAP.snapshot_root(scaffold) / SNAP.ACTS
    ledger.write_text(
        ledger.read_text(encoding="utf-8").replace("seq = 1", "seq = 0"),
        encoding="utf-8",
    )
    red = run_py(["scripts/trace.py", "--strict-integrity"], cwd=scaffold)
    out = red.stdout + red.stderr
    assert red.returncode == 1, out
    assert SNAP.ACTS in out and "integrity=1" in out, out


def test_the_snapshot_dir_constant_has_one_value_in_both_homes():
    # `check_trajectory` restates the path rather than importing it (the import
    # edge runs the other way). Duplicated PLUMBING is sanctioned; a duplicated
    # constant with no behavioural pin is how the two silently point at
    # different directories.
    assert CT.SNAPSHOT_DIR == SNAP.SNAPSHOT_DIR


# --- the premise, ported from the retired digest suite ------------------------


def test_the_amendment_seam_is_BLIND_to_an_amend_plus_flip(tmp_path):
    """WHY A BASELINE OUTSIDE THE LIVE FILE IS FORCED — ported verbatim in
    substance from `tests/test_attestation_digest.py`, which retired with the
    digest machinery it covered. The reasoning it drives is unchanged and is
    the whole premise of the snapshot.

    `check_trajectory.staged_spine_amendments` — the function that MINTS an
    amendment adjudication — fires only when the row's status is unchanged
    across the two trees. So an amendment that moves its row's status in the
    SAME commit is invisible to it. (Amend-plus-flip is no longer acceptance,
    WI-806: a commit that also writes the record is refused by the
    text-then-act rule, but a status move with no act is still legal.) A
    baseline derived from that seam, or from the git walk that keyed off the
    flip, therefore cannot see the very change a sitting exists to judge. The
    snapshot is a baseline that is provably NOT the text under judgement,
    because the mirror invariant proves it was copied in an acceptance commit.

    Implements: TC-153
    """
    root, run_git = _git_tree(tmp_path)
    sid, row = _first_row_at(root, "accepted")
    # Amend an accepted cell AND flip the row, in one staged change.
    _rewrite(root, SR_REL, row["Title"], row["Title"] + " (amended)")
    _rewrite(root, SR_REL, 'status = "Accepted"', 'status = "Drafted"')
    run_git("add", "-A")
    seam = [a for a in CT.staged_spine_amendments(root) if a["id"] == sid]
    assert seam == [], "the seam saw an amend+flip it is documented to miss"
    # The snapshot, by contrast, still holds the pre-amendment text — which is
    # exactly the baseline the seam cannot supply.
    before = SNAP.rows_for(SNAP.load_all(root), SR_REL, "SR-ID")
    assert before[sid]["Title"] == row["Title"]


# --- the CLI surface ----------------------------------------------------------


def test_intake_snapshot_subcommand_seeds_then_refreshes(tmp_path):
    root = _tree(tmp_path)
    bare = run_py([SCRIPTS / "intake.py", "--root", str(root), "snapshot"], cwd=root)
    assert bare.returncode != 0, bare.stdout + bare.stderr
    assert "REFUSED" in (bare.stdout + bare.stderr)
    seeded = run_py(
        [SCRIPTS / "intake.py", "--root", str(root), "snapshot", "--seed"], cwd=root
    )
    assert seeded.returncode == 0, seeded.stdout + seeded.stderr
    assert "SEEDED" in seeded.stdout
    again = run_py([SCRIPTS / "intake.py", "--root", str(root), "snapshot"], cwd=root)
    assert again.returncode == 0, again.stdout + again.stderr
    assert "SEEDED" not in again.stdout


# --- the assumptions registry inside the acceptance act (SR-191, SR-192, LLR-220;
# TC-218) -----------------------------------------------------------------------
# The registry holds two acceptance tiers, and each is recorded exactly as every
# other accepted row is: a lane may not accept one, the act that does rides its
# own reviewed commit and writes the registry's first copy, and an amendment
# afterwards is drift from that copy. The record here predates the registry, as
# it does in any repository that signed before adopting the tier, so the first
# copy is the acceptance act's.

ASSUMPTIONS_REL = "docs/requirements/assumptions.toml"
_AR = load_script("acceptance_record")

# One real row per tier, in the tier's own cells, and the accepted cell an
# amendment afterwards moves.
_TIER_ROWS = {
    "DA-ID": (
        "DA-9001",
        "assumption",
        '\n[assumption.DA-9001]\neffect_at = ["B-01"]\n'
        'assumption = "Row X"\nholds_when = "Always."\nobstacle = "Never."\n'
        'status = "Drafted"\nstanding = "active"\n',
        "Assumption",
    ),
    "SUR-ID": (
        "SUR-9001",
        "description",
        '\n[surrogate.SUR-9001]\nname = "A stand-in"\nemulates = ["EXT-001"]\n'
        'description = "Row X"\nstatus = "Drafted"\n',
        "Description",
    ),
}
_ASSUMPTION_TIERS = [
    pytest.param(ASSUMPTIONS_REL, col, id=col) for col in ("DA-ID", "SUR-ID")
]


def _without_the_registry(root):
    """`_git_tree`'s prepare hook: the record is signed before the registry
    exists, so the tree it seeds carries none."""
    path = root / ASSUMPTIONS_REL
    if path.is_file():
        path.unlink()


def _head(run_git):
    return run_git("rev-parse", "HEAD").stdout.strip()


@pytest.mark.parametrize("rel,id_col", _ASSUMPTION_TIERS)
def test_an_assumption_tier_row_is_accepted_only_inside_the_acceptance_act(
    tmp_path, rel, id_col
):
    rid, key, block, cell = _TIER_ROWS[id_col]
    assert (rel, id_col) in SNAP.SNAPSHOT_TIERS
    assert (rel, id_col) in _AR.ACCEPTANCE_ACT_CSVS
    root, run_git = _git_tree(tmp_path, _without_the_registry)
    assert not (SNAP.snapshot_root(root) / rel).exists()
    _append(root, rel, block)
    run_git("add", "-A")
    run_git("commit", "-m", "draft the row")
    drafted = _head(run_git)

    # Before the first acceptance the registry has no copy, a refresh then
    # writes none, and the unanchored-record rule reports nothing for it.
    assert SNAP.copy_live(root) == []
    assert not (SNAP.snapshot_root(root) / rel).exists()
    assert [f for f in SNAP.unanchored_findings(root) if rel in f or rid in f] == []

    # A LANE whose delta accepts the row is refused at the merge slot, by name.
    _rewrite(root, rel, 'status = "Drafted"', 'status = "Accepted"')
    run_git("add", "-A")
    run_git("commit", "-m", "a lane accepts the row")
    head = _head(run_git)
    refusal = _AR.merge_acceptance_refusal(root, drafted, head, [], trunk=head)
    assert refusal and rid in refusal and rel in refusal, refusal
    # ...and an acceptance with no copy behind it is the hole the rule reports.
    assert any(rel in f for f in SNAP.unanchored_findings(root))
    run_git("reset", "-q", "--hard", drafted)

    # THE ACCEPTANCE ACT: the flip and the record's refresh in one reviewed
    # commit, which writes the registry's first copy and passes the mirror.
    _rewrite(root, rel, 'status = "Drafted"', 'status = "Accepted"')
    written = SNAP.copy_live(root)
    assert "{}/{}".format(SNAP.SNAPSHOT_DIR, rel) in written, written
    run_git("add", "-A")
    assert CT.staged_snapshot_findings(root) == []
    run_git("commit", "-m", "accept the row")
    assert CT.committed_snapshot_findings(root) == []
    assert SNAP.unanchored_findings(root) == []
    assert (SNAP.snapshot_root(root) / rel).read_bytes() == (root / rel).read_bytes()

    # The accepted row amended afterwards is drift from its copy.
    _rewrite(root, rel, '{} = "Row X"'.format(key), '{} = "Row X, amended"'.format(key))
    record = SNAP.rows_for(SNAP.load_all(root), rel, id_col)
    (live,) = _SPINE_CARRIER.load(root / rel, id_col, keep_examples=False)
    assert SNAP.is_drifted(rel, id_col, live, record)
    assert set(SNAP.drifted_cells(rel, id_col, live, record)) == {cell}
    assert "{} {}: {}".format(rel, rid, cell) in SNAP.refresh_refusal(root)


# --- each act's entry names the registries it copied (SR-178, IF-220) ---------
# A later settlement rule has to know which registries an act re-copied, and a
# row id list cannot say it: a traced re-anchor names no row, a mixed act names
# rows in one registry only, and a re-seed names only what it newly accepted.
# The writer therefore records the files it actually copied. An entry written
# before that record existed keeps its shape, and its copy set is unknown: no
# reader infers one. The commit is the boundary: an entry a commit adds must
# carry the record and name only the snapshot's own registry files.


def _last_act(root):
    acts = SNAP.read_acts(root)
    assert acts, "the act wrote no ledger entry"
    return acts[-1]


def _cli_ok(root, *args):
    proc = _snapshot_cli(root, *args)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    return proc


def test_an_acceptance_act_records_the_registry_it_copied(tmp_path):
    """Implements: TC-400"""
    root = _seeded_with_a_drafted_sr(tmp_path)
    draft_id, _row = _first_row_at(root, "drafted")
    _rewrite(root, SR_REL, 'status = "Drafted"', 'status = "Accepted"')
    _cli_ok(root)
    last = _last_act(root)
    assert draft_id in last["accepted"], last
    assert last.get("copied") == [SR_REL], last


def test_a_reaccepting_act_records_the_registry_it_copied(tmp_path):
    """Implements: TC-400"""
    root = _seeded(tmp_path)
    sid, row = _first_row_at(root, "accepted")
    _rewrite(root, SR_REL, row["Title"], row["Title"] + " (amended)")
    _cli_ok(root, "--reaccepts", sid)
    last = _last_act(root)
    assert last["reaccepted"] == [sid], last
    assert last.get("copied") == [SR_REL], last


def test_a_traced_reanchor_naming_no_row_records_its_registry(tmp_path):
    """The shape whose row lists are both empty: the entry's only evidence
    that the act copied a registry is the record of what it copied.

    Implements: TC-400
    """
    root = _seeded(tmp_path)
    _rewrite(root, IF_REL, _IF_DRIFT_FROM, _IF_DRIFT_TO)
    _cli_ok(root, "--accepts", "interfaces.toml=sitting-9")
    last = _last_act(root)
    assert last["accepted"] == [] and last["reaccepted"] == [], last
    assert last.get("copied") == [IF_REL], last


def test_a_mixed_accepts_and_reaccepts_act_records_both_registries(tmp_path):
    """Implements: TC-400"""
    root = _seeded(tmp_path)
    sid, row = _first_row_at(root, "accepted")
    _rewrite(root, SR_REL, row["Title"], row["Title"] + " (amended)")
    _rewrite(root, IF_REL, _IF_DRIFT_FROM, _IF_DRIFT_TO)
    _cli_ok(root, "--accepts", "interfaces.toml=sitting-9", "--reaccepts", sid)
    last = _last_act(root)
    assert last["reaccepted"] == [sid], last  # the rows still name one registry
    assert last.get("copied") == sorted([IF_REL, SR_REL]), last


def test_a_reseed_records_every_registry_it_copied(tmp_path):
    """A registry with no live carrier is not written, so it is not named.

    Implements: TC-400
    """
    root = _tree(tmp_path)
    _without_the_registry(root)
    expected = sorted(r for r in SNAP.SNAPSHOTTED if r != ASSUMPTIONS_REL)
    _cli_ok(root, "--seed")
    _cli_ok(root, "--seed")
    seed, reseed = SNAP.read_acts(root)
    assert seed.get("copied") == expected, seed
    assert reseed.get("copied") == expected, reseed


_NEEDS_MD = """## Core needs

| SN-ID | Need | Why | Priority | Acceptance |
| --- | --- | --- | --- | --- |
| SN-9001 | A need on the markdown carrier. | A test. | M | It works. |
"""


def test_the_needs_file_is_recorded_by_its_canonical_path(tmp_path):
    """Implements: TC-400"""
    root = _tree(tmp_path)
    (root / SNAP.NEEDS_REL).unlink()
    needs_md = root / "docs" / "requirements" / "stakeholder-needs.md"
    needs_md.write_bytes(_NEEDS_MD.encode("utf-8"))
    _cli_ok(root, "--seed")
    copy = SNAP.snapshot_root(root) / "docs" / "requirements" / "stakeholder-needs.md"
    assert copy.is_file()
    copied = _last_act(root).get("copied")
    assert copied and SNAP.NEEDS_REL in copied, copied
    assert not any(c.endswith(".md") for c in copied), copied


def test_a_needs_copy_on_the_markdown_carrier_reads_as_present(tmp_path):
    """A needs file on the legacy markdown carrier is recorded on that carrier,
    and the unanchored rule reads its copy as present, so no registry is
    reported missing from the record."""
    root = _tree(tmp_path)
    (root / SNAP.NEEDS_REL).unlink()
    needs_md = root / "docs" / "requirements" / "stakeholder-needs.md"
    needs_md.write_bytes(_NEEDS_MD.encode("utf-8"))
    SNAP.copy_live(root, seed=True)
    record = SNAP.snapshot_root(root) / "docs" / "requirements"
    assert (record / "stakeholder-needs.md").is_file()
    assert not (record / "stakeholder-needs.toml").exists()
    found = SNAP.unanchored_findings(root)
    assert not [f for f in found if "stakeholder-needs" in f], found


def test_a_legacy_entry_parses_unchanged_and_names_no_copy_set():
    """Implements: TC-400"""
    assert SNAP.parse_acts(_GOOD_ACT) == [
        {"seq": 1, "date": "2026-09-26", "accepted": ["SR-001"], "reaccepted": []}
    ]
    text = _GOOD_ACT + "\n" + _RECORDED_ACT.replace("seq = 1", "seq = 2")
    assert SNAP.acts_problems(text) == []
    legacy, recorded = SNAP.parse_acts(text)
    assert "copied" not in legacy, legacy
    assert recorded.get("copied") == [SR_REL], recorded


# The commit-bound rule, over real git repositories.

_LEDGER_REL = "{}/{}".format(SNAP.SNAPSHOT_DIR, SNAP.ACTS)


def _legacy_ledger(root, run_git):
    """Rewrite the committed ledger as one written before the copied-registry
    record existed, and commit it: every entry without `copied` (and without
    `kept`, which came later still)."""
    path = root / _LEDGER_REL
    text = path.read_bytes().decode("utf-8")
    legacy = re.sub(r"(?m)^(copied|kept) = \[[^\]]*\]\n", "", text)
    path.write_bytes(legacy.encode("utf-8"))
    run_git("add", "-A")
    run_git("commit", "-q", "--allow-empty", "-m", "a legacy ledger")
    assert all("copied" not in a for a in SNAP.read_acts(root))


def _ledger_entry(seq, copied=None):
    """One appended `[[act]]` entry, carrying `copied` (and `kept`, empty, as
    the current writer records both) only when `copied` is given."""
    text = '\n[[act]]\nseq = {}\ndate = "2026-11-01"\naccepted = []\n'.format(seq)
    text += 'reaccepted = ["SR-001"]\n'
    if copied is not None:
        text += "copied = [{}]\n".format(", ".join('"{}"'.format(c) for c in copied))
        text += "kept = []\n"
    return text


def _stage_entry(root, run_git, seq, copied=None):
    with (root / _LEDGER_REL).open("ab") as fh:
        fh.write(_ledger_entry(seq, copied).encode("utf-8"))
    run_git("add", "-A")


def _naming(findings, needle):
    return [f for f in findings if needle in f]


def test_a_commit_adding_an_entry_without_copied_is_refused(tmp_path):
    """Implements: TC-400"""
    root, run_git = _git_tree(tmp_path)
    _legacy_ledger(root, run_git)
    _stage_entry(root, run_git, 2)
    run_git("commit", "-q", "-m", "a second legacy entry")
    _stage_entry(root, run_git, 3)
    findings = SNAP.added_acts_findings(root)
    assert len(findings) == 1 and _naming(findings, "seq 3"), findings
    assert _naming(findings, "copied"), findings
    assert _naming(SNAP.record_findings(root), "seq 3")


def test_a_commit_adding_an_entry_naming_a_foreign_registry_is_refused(tmp_path):
    """Implements: TC-400"""
    root, run_git = _git_tree(tmp_path)
    _legacy_ledger(root, run_git)
    for foreign in ("docs/notes.toml", "docs/requirements/stakeholder-needs.md"):
        _stage_entry(root, run_git, 2, [foreign])
        assert SNAP.acts_problems((root / _LEDGER_REL).read_text("utf-8")) == []
        findings = SNAP.added_acts_findings(root)
        assert _naming(findings, "seq 2") and _naming(findings, foreign), findings
        run_git("checkout", "HEAD", "--", _LEDGER_REL)
    _stage_entry(root, run_git, 2, [SR_REL])
    assert SNAP.added_acts_findings(root) == []


def test_legacy_entries_a_commit_does_not_add_are_never_refused(tmp_path):
    """A commit that adds no entry is never refused for the legacy entries
    already committed. Adequacy witness: a rule that read every entry in the
    file, rather than only those the commit adds, would refuse the legacy
    history of every ledger written before the copied-registry record.

    Implements: TC-400
    """
    root, run_git = _git_tree(tmp_path)
    _legacy_ledger(root, run_git)
    (root / "notes.txt").write_bytes(b"another file\n")
    run_git("add", "-A")
    assert _naming(SNAP.record_findings(root), SNAP.ACTS) == []
    assert SNAP.added_acts_findings(root) == []


def test_the_writers_own_entry_passes_both_rules(tmp_path):
    """Implements: TC-400"""
    root, run_git = _git_tree(tmp_path)
    _legacy_ledger(root, run_git)
    sid, row = _first_row_at(root, "accepted")
    _rewrite(root, SR_REL, row["Title"], row["Title"] + " (amended)")
    _cli_ok(root, "--reaccepts", sid)
    run_git("add", "-A")
    assert _last_act(root).get("copied") == [SR_REL]
    assert SNAP.acts_problems((root / _LEDGER_REL).read_text("utf-8")) == []
    assert SNAP.added_acts_findings(root) == []


def test_an_old_writers_uncommitted_act_is_recovered_by_abandoning_it(tmp_path):
    """An act an old writer took, not yet committed, leaves an entry without
    `copied`. Taking the act again on top keeps that entry, so the commit is
    still refused; abandoning it, by restoring the record to its committed
    state while keeping the live registry edit, then retaking it with the
    current writer, clears the refusal.

    Implements: TC-400
    """
    root, run_git = _git_tree(tmp_path)
    _legacy_ledger(root, run_git)
    sid, row = _first_row_at(root, "accepted")
    _rewrite(root, SR_REL, row["Title"], row["Title"] + " (amended)")
    amended = (root / SR_REL).read_bytes()
    _cli_ok(root, "--reaccepts", sid)
    # What an old writer leaves: the same entry without `copied`.
    ledger = root / _LEDGER_REL
    old = re.sub(r"(?m)^(copied|kept) = \[[^\]]*\]\n", "", ledger.read_text("utf-8"))
    ledger.write_bytes(old.encode("utf-8"))
    run_git("add", "-A")
    assert _naming(SNAP.added_acts_findings(root), "seq 2")
    # Retaking it on top does not clear the old entry.
    _cli_ok(root, "--reaccepts", sid)
    run_git("add", "-A")
    stuck = SNAP.added_acts_findings(root)
    assert _naming(stuck, "seq 2") and not _naming(stuck, "seq 3"), stuck
    assert _naming(stuck, "git checkout HEAD -- " + SNAP.SNAPSHOT_DIR), stuck
    # The recovery the refusal names: abandon the act, keep the live edit.
    run_git("checkout", "HEAD", "--", SNAP.SNAPSHOT_DIR + "/")
    assert (root / SR_REL).read_bytes() == amended
    _cli_ok(root, "--reaccepts", sid)
    run_git("add", "-A")
    assert SNAP.added_acts_findings(root) == []
    assert _naming(SNAP.record_findings(root), SNAP.ACTS) == []
    last = _last_act(root)
    assert last["seq"] == 2 and last.get("copied") == [SR_REL], last


def test_a_merge_counts_no_entry_its_other_parent_holds_as_added(tmp_path):
    """Implements: TC-400"""
    root, run_git = _git_tree(tmp_path)
    _legacy_ledger(root, run_git)
    run_git("checkout", "-q", "-b", "other")
    _stage_entry(root, run_git, 2)
    run_git("commit", "-q", "-m", "a legacy entry on the other parent")
    run_git("checkout", "-q", "-")
    (root / "notes.txt").write_bytes(b"trunk moves on\n")
    run_git("add", "-A")
    run_git("commit", "-q", "-m", "trunk")
    run_git("merge", "--no-ff", "--no-commit", "other")
    assert run_git("rev-parse", "-q", "--verify", "MERGE_HEAD").returncode == 0
    assert SNAP.added_acts_findings(root) == []
    # An entry neither parent holds is still judged inside the merge.
    _stage_entry(root, run_git, 3)
    findings = SNAP.added_acts_findings(root)
    assert _naming(findings, "seq 3") and not _naming(findings, "seq 2"), findings


def test_readers_carry_copied_without_loss(tmp_path):
    """Implements: TC-400"""
    root, run_git = _git_tree(tmp_path)
    _legacy_ledger(root, run_git)
    base = _head(run_git)
    sid, row = _first_row_at(root, "accepted")
    _rewrite(root, SR_REL, row["Title"], row["Title"] + " (amended)")
    _cli_ok(root, "--reaccepts", sid)
    run_git("add", "-A")
    run_git("commit", "-q", "-m", "an act")
    (added,) = AR._added_acts(root, base, _head(run_git))
    assert added.get("copied") == [SR_REL], added
    entries = load_script("gen_open_items")._ledger_entries(root)
    assert "copied" not in entries[0], entries
    assert entries[-1].get("copied") == [SR_REL], entries


# --- the row-by-row act (WI-1060; SR-207, LLR-245, TC-240) ----------------------
# An act used to copy each registry it wrote whole, so it was refused while any
# row it did not name had drifted, and one unblessed amendment held every
# blessed one in its registry. It now writes the rows it names and the rows that
# follow live, and keeps every other drifted row at its recorded text, naming it
# owed. The record's mirror rules judge the copy at the row (SR-179, LLR-178,
# TC-173).


def _act_or_fail(root, **kwargs):
    """`copy_live`, its refusal read as the failure of a test that expects the
    act to land."""
    try:
        return SNAP.copy_live(root, **kwargs)
    except SystemExit as exc:
        pytest.fail("the act was refused: {}".format(exc))


def _copy_of(root, rel):
    return (SNAP.snapshot_root(root) / rel).read_bytes()


def test_the_drills_case_records_two_rows_and_keeps_the_unblessed_one(tmp_path):
    """The queue drill's case (WI-1060 Done-when 4): one registry holds a
    blessed amendment (A, re-accepted), an unblessed amendment (B) and a row
    ruled ACCEPT (C, its status moved). The act records A and C from live and
    leaves B at its recorded text, drifted and owed, named in the summary and
    the ledger; the mirror rules read the act clean at the commit and after.

    Implements: TC-240
    """
    a, b, c = _ids("LLR-ID", 3)
    seeded = (
        _block("LLR-ID", a, "Accepted", "Row A")
        + _block("LLR-ID", b, "Accepted", "Row B")
        + _block("LLR-ID", c, "Drafted", "Row C")
    )
    root, run_git = _git_tree(tmp_path, lambda r: _append(r, LLR_REL, seeded))
    _rewrite(root, LLR_REL, 'title = "Row A"', 'title = "Row A, amended, blessed"')
    _rewrite(root, LLR_REL, 'title = "Row B"', 'title = "Row B, amended, unblessed"')
    run_git("add", "-A")
    run_git("commit", "-q", "-m", "the amendments, before the act")
    _accept(root, LLR_REL, "LLR-ID", c, "Row C")
    proc = _snapshot_cli(root, "--reaccepts", a)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "LEFT OWED: " + b in proc.stdout, proc.stdout
    live = (root / LLR_REL).read_bytes()
    assert _copy_of(root, LLR_REL) == live.replace(
        b'title = "Row B, amended, unblessed"', b'title = "Row B"'
    )
    last = _last_act(root)
    assert (last["accepted"], last["reaccepted"], last.get("kept")) == (
        [c],
        [a],
        [b],
    ), last
    recorded = SNAP.rows_for(SNAP.load_all(root), LLR_REL, "LLR-ID")
    rows = {r["LLR-ID"]: r for r in _SPINE_CARRIER.load(root / LLR_REL, "LLR-ID")}
    assert [
        SNAP.is_drifted(LLR_REL, "LLR-ID", rows[r], recorded) for r in (a, b, c)
    ] == [
        False,
        True,
        False,
    ]
    run_git("add", "-A")
    assert CT.staged_snapshot_findings(root) == []
    run_git("commit", "-q", "-m", "the act")
    assert CT.committed_snapshot_findings(root) == []


@pytest.mark.parametrize("rel,id_col", _TIERS)
def test_a_drifted_row_outside_the_act_is_KEPT_and_named_owed(tmp_path, rel, id_col):
    """Row A is accepted while row B of the same tier carries drifted accepted
    text. The act completes: it writes A, keeps B's recorded bytes and names B
    as owed, whether the registry is named by a ref or not; naming B with
    `--reaccepts` records it, and the act's stamp names B.

    Implements: TC-240
    """
    a, b = _ids(id_col, 2)
    seeded = _block(id_col, a, "Drafted", "Row A") + _block(
        id_col, b, "Accepted", "Row B"
    )
    root, _git = _git_tree(tmp_path, lambda r: _append(r, rel, seeded))
    _accept(root, rel, id_col, a, "Row A")
    key, _column = _text_key(id_col)
    _rewrite(root, rel, key + ' = "Row B"', key + ' = "Row B, rewritten unread"')
    keeps_b = (root / rel).read_bytes().replace(b"Row B, rewritten unread", b"Row B")
    ref = ["--accepts", Path(rel).name + "=the-sitting"]
    proc = _snapshot_cli(root, *ref)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "LEFT OWED: " + b in proc.stdout, proc.stdout
    assert _copy_of(root, rel) == keeps_b
    assert _last_act(root).get("kept") == [b], _last_act(root)
    proc = _snapshot_cli(root, *ref, "--reaccepts", b)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert _copy_of(root, rel) == (root / rel).read_bytes()
    assert "re-accepted: " + b in _last_stamp_line(root), _last_stamp_line(root)


@pytest.mark.parametrize("rel,accepted_col,drifted_col", _SHARED)
def test_in_a_SHARED_file_one_tiers_drift_is_kept_by_anothers_acceptance(
    tmp_path, rel, accepted_col, drifted_col
):
    """Tiers sharing one file are rows of one copy: an act accepting a row of
    one tier writes it and keeps the other tier's drifted row as recorded.

    Implements: TC-240
    """
    (a,) = _ids(accepted_col, 1)
    (b,) = _ids(drifted_col, 1)
    seeded = _block(accepted_col, a, "Drafted", "Row A") + _block(
        drifted_col, b, "Accepted", "Row B"
    )
    root, _git = _git_tree(tmp_path, lambda r: _append(r, rel, seeded))
    _accept(root, rel, accepted_col, a, "Row A")
    key, _column = _text_key(drifted_col)
    _rewrite(root, rel, key + ' = "Row B"', key + ' = "Row B, rewritten unread"')
    proc = _snapshot_cli(root)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "LEFT OWED: " + b in proc.stdout, proc.stdout
    assert _copy_of(root, rel) == (root / rel).read_bytes().replace(
        b"Row B, rewritten unread", b"Row B"
    )


def test_SEVEN_kept_rows_are_ALL_named_with_none_cut_off(tmp_path):
    """The owed list is the work a person goes through; a capped list hides the
    rows past the cap.

    Implements: TC-240, TC-400
    """
    a, *seven = _ids("SR-ID", 8)
    seeded = _block("SR-ID", a, "Drafted", "Row A") + "".join(
        _block("SR-ID", rid, "Accepted", "Row " + rid) for rid in seven
    )
    root, _git = _git_tree(tmp_path, lambda r: _append(r, SR_REL, seeded))
    for rid in seven:
        _rewrite(root, SR_REL, 'title = "Row {}"'.format(rid), 'title = "Rewritten"')
    _accept(root, SR_REL, "SR-ID", a, "Row A")
    proc = _snapshot_cli(root)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "LEFT OWED: " + ", ".join(seven) in proc.stdout, proc.stdout
    assert _last_act(root).get("kept") == seven


def _sr_block(rid, status, title, sn_refs="SN-001", phase=1):
    """One appended requirement row carrying a routed link (`sn_refs`) and a
    silent trace cell (`phase`)."""
    return (
        '\n[requirement.{}]\ntitle = "{}"\nsn_refs = ["{}"]\nphase = {}\n'
        'status = "{}"\n'.format(rid, title, sn_refs, phase, status)
    )


def test_unclaimed_rows_and_silent_trace_cells_follow_live_but_a_routed_link_waits(
    tmp_path,
):
    """The rule for the rows an act does not name: an accepted row whose routed
    link (`SN-Refs`) moved keeps its recorded bytes; an accepted row whose
    silent trace cell (`Phase`) alone moved takes them from live; a Drafted
    row, a de-accepted row and a new Drafted row take their live text, and a
    Drafted row gone from live leaves.

    Implements: TC-240
    """
    a, routed, silent, drafted, deaccepted, gone, new = _ids("SR-ID", 7)
    seeded = (
        _sr_block(a, "Drafted", "Row A")
        + _sr_block(routed, "Accepted", "Routed")
        + _sr_block(silent, "Accepted", "Silent")
        + _sr_block(drafted, "Drafted", "Drafted")
        + _sr_block(deaccepted, "Accepted", "Deaccepted")
        + _sr_block(gone, "Drafted", "Gone")
    )
    root, _git = _git_tree(tmp_path, lambda r: _append(r, SR_REL, seeded))
    edits = (
        (
            _sr_block(routed, "Accepted", "Routed"),
            _sr_block(routed, "Accepted", "Routed", sn_refs="SN-002"),
        ),
        (
            _sr_block(silent, "Accepted", "Silent"),
            _sr_block(silent, "Accepted", "Silent", phase=2),
        ),
        (
            _sr_block(drafted, "Drafted", "Drafted"),
            _sr_block(drafted, "Drafted", "Drafted, reworded"),
        ),
        (
            _sr_block(deaccepted, "Accepted", "Deaccepted"),
            _sr_block(deaccepted, "Drafted", "Deaccepted, reworded"),
        ),
        (_sr_block(gone, "Drafted", "Gone"), ""),
    )
    for old, new_text in edits:
        _rewrite(root, SR_REL, old, new_text)
    _append(root, SR_REL, _sr_block(new, "Drafted", "New"))
    _rewrite(
        root,
        SR_REL,
        _sr_block(a, "Drafted", "Row A"),
        _sr_block(a, "Accepted", "Row A"),
    )
    _act_or_fail(root)
    live = (root / SR_REL).read_bytes()
    assert _copy_of(root, SR_REL) == live.replace(
        _sr_block(routed, "Accepted", "Routed", sn_refs="SN-002").encode(),
        _sr_block(routed, "Accepted", "Routed").encode(),
    )
    assert _last_act(root).get("kept") == [routed], _last_act(root)


def test_a_REMOVED_accepted_row_is_KEPT_until_an_act_retires_it(tmp_path):
    """Row R, accepted and recorded, is deleted from live while row A is
    accepted. The act keeps R in the copy, after the row it followed, and names
    it owed; naming R with `--reaccepts` retires it, and the copy then equals
    live.

    Implements: TC-240
    """
    a, r = _ids("SR-ID", 2)
    removed = _block("SR-ID", r, "Accepted", "Row R")
    seeded = _block("SR-ID", a, "Drafted", "Row A") + removed
    root, _git = _git_tree(tmp_path, lambda root: _append(root, SR_REL, seeded))
    _accept(root, SR_REL, "SR-ID", a, "Row A")
    _rewrite(root, SR_REL, removed, "")
    proc = _snapshot_cli(root)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "LEFT OWED: " + r in proc.stdout, proc.stdout
    assert _copy_of(root, SR_REL) == (root / SR_REL).read_bytes() + removed.encode()
    proc = _snapshot_cli(root, "--reaccepts", r)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert _copy_of(root, SR_REL) == (root / SR_REL).read_bytes()


def test_an_act_lists_a_recorded_row_live_no_longer_carries_among_its_kept_rows(
    tmp_path,
):
    """Implements: TC-400"""
    a, r = _ids("SR-ID", 2)
    removed = _block("SR-ID", r, "Accepted", "Row R")
    seeded = _block("SR-ID", a, "Drafted", "Row A") + removed
    root, _git = _git_tree(tmp_path, lambda root: _append(root, SR_REL, seeded))
    _accept(root, SR_REL, "SR-ID", a, "Row A")
    _rewrite(root, SR_REL, removed, "")
    _cli_ok(root)
    assert _last_act(root).get("kept") == [r], _last_act(root)


def _linked_block(id_col, rid, status, interface):
    """One appended row of a requirement or design tier whose constrains cell
    names `interface`."""
    return '\n[{}.{}]\ntitle = "Row {}"\nconstrains = ["{}"]\nstatus = "{}"\n'.format(
        _SPINE_CARRIER.REGISTRY_TABLE[id_col], rid, rid, interface, status
    )


@pytest.mark.parametrize("rel,id_col", [(SR_REL, "SR-ID"), (LLR_REL, "LLR-ID")])
def test_a_row_whose_constrains_link_alone_moved_is_KEPT_until_an_act_names_it(
    tmp_path, rel, id_col
):
    """A requirement's or design row's constrains link routes to adjudication
    (WI-1024), so it is held like accepted text (WI-1067): an act accepting row
    A while row B's constrains link alone moved keeps B's recorded bytes,
    prints B as left owed and lists it kept; a later act naming B records it
    from live and keeps nothing.

    Implements: TC-240
    """
    a, b = _ids(id_col, 2)
    recorded_b = _linked_block(id_col, b, "Accepted", "IF-001")
    seeded = _linked_block(id_col, a, "Drafted", "IF-001") + recorded_b
    root, _git = _git_tree(tmp_path, lambda r: _append(r, rel, seeded))
    _rewrite(
        root,
        rel,
        _linked_block(id_col, a, "Drafted", "IF-001"),
        _linked_block(id_col, a, "Accepted", "IF-001"),
    )
    _rewrite(root, rel, recorded_b, _linked_block(id_col, b, "Accepted", "IF-002"))
    proc = _snapshot_cli(root)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "LEFT OWED: " + b in proc.stdout, proc.stdout
    live = (root / rel).read_bytes()
    moved = _linked_block(id_col, b, "Accepted", "IF-002").encode()
    assert _copy_of(root, rel) == live.replace(moved, recorded_b.encode())
    assert _last_act(root).get("kept") == [b], _last_act(root)
    proc = _snapshot_cli(root, "--reaccepts", b)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "LEFT OWED" not in proc.stdout, proc.stdout
    assert _copy_of(root, rel) == (root / rel).read_bytes()
    assert _last_act(root).get("kept") == [], _last_act(root)


@pytest.mark.parametrize("attempt", ["unnamed-drift", "named-edit", "dropped"])
def test_each_laundering_attempt_is_refused_at_the_hook_and_on_the_history(
    tmp_path, attempt
):
    """WI-1060 Done-when 3. A faithful act re-accepts A and keeps B, drifted.
    Each forgery of its copy is refused at the commit (the staged rule the hook
    runs) and, committed with the hook skipped, on every later check of the
    history, the finding naming the row: B's drift carried in, A copied with an
    edit, and B dropped though no act retired it.

    Implements: TC-173
    """
    a, b = _ids("SR-ID", 2)
    seeded = _block("SR-ID", a, "Accepted", "Row A") + _block(
        "SR-ID", b, "Accepted", "Row B"
    )
    root, run_git = _git_tree(tmp_path, lambda r: _append(r, SR_REL, seeded))
    _rewrite(root, SR_REL, 'title = "Row A"', 'title = "Row A, re-accepted"')
    _rewrite(root, SR_REL, 'title = "Row B"', 'title = "Row B, unread"')
    run_git("add", "-A")
    run_git("commit", "-q", "-m", "the text")
    _act_or_fail(root, reaccepts={a})
    record = SNAP.snapshot_root(root)
    if attempt == "unnamed-drift":
        (record / SR_REL).write_bytes((root / SR_REL).read_bytes())
        row, why = b, "did not name"
    elif attempt == "named-edit":
        _rewrite(record, SR_REL, "Row A, re-accepted", "Row A, edited in the record")
        row, why = a, "named by the act"
    else:
        _rewrite(record, SR_REL, _block("SR-ID", b, "Accepted", "Row B"), "")
        row, why = b, "no act retired it"
    run_git("add", "-A")
    staged = CT.staged_snapshot_findings(root)
    assert any(row in f and why in f and "byte-identical" in f for f in staged), staged
    run_git("commit", "-q", "-m", "the forged act")
    assert CT.staged_snapshot_findings(root) == []
    landed = CT.committed_snapshot_findings(root)
    assert any(row in f and why in f and "LANDED" in f for f in landed), landed


def test_a_whole_file_copy_with_no_act_entry_is_refused_in_a_row_by_row_record(
    tmp_path,
):
    """Once the record's ledger holds an entry listing kept rows, every write
    is judged at the row, so a whole-file copy that adds no act entry carries
    an unnamed row's drift and is refused at the commit and on the history.

    Implements: TC-173
    """
    root, run_git = _git_tree(tmp_path)
    assert "kept" in SNAP.read_acts(root)[-1], SNAP.read_acts(root)
    sid, row = _first_row_at(root, "accepted")
    _rewrite(root, SR_REL, row["Title"], row["Title"] + " (unread)")
    run_git("add", "-A")
    run_git("commit", "-q", "-m", "the text")
    (SNAP.snapshot_root(root) / SR_REL).write_bytes((root / SR_REL).read_bytes())
    run_git("add", "-A")
    staged = CT.staged_snapshot_findings(root)
    assert any(sid in f and "did not name" in f for f in staged), staged
    run_git("commit", "-q", "-m", "a copy no act names")
    landed = CT.committed_snapshot_findings(root)
    assert any(sid in f and "LANDED" in f for f in landed), landed


def test_a_record_written_before_its_first_row_by_row_act_reads_as_written(tmp_path):
    """No migration (WI-1060 Done-when 5): a record whose ledger holds no entry
    listing kept rows was written whole, so a write in it is judged as it was
    made — byte-identical to live — including a commit adding no act entry
    that writes a copy equal to live while absorbing drift (the vocabulary
    migrator's record step).

    Implements: TC-173
    """
    root, run_git = _git_tree(tmp_path)
    ledger = root / _LEDGER_REL
    legacy = re.sub(r"(?m)^kept = \[[^\]]*\]\n", "", ledger.read_text("utf-8"))
    ledger.write_bytes(legacy.encode("utf-8"))
    run_git("add", "-A")
    run_git("commit", "-q", "--allow-empty", "-m", "a record from the old writer")
    sid, row = _first_row_at(root, "accepted")
    _rewrite(root, SR_REL, row["Title"], row["Title"] + " (reworded)")
    run_git("add", "-A")
    run_git("commit", "-q", "-m", "the rewording")
    (SNAP.snapshot_root(root) / SR_REL).write_bytes((root / SR_REL).read_bytes())
    run_git("add", "-A")
    assert CT.staged_snapshot_findings(root) == []
    run_git("commit", "-q", "-m", "the copies absorb the rewording")
    assert CT.committed_snapshot_findings(root) == []


def test_the_act_ledger_DELETED_while_the_record_stands_is_refused(tmp_path):
    """The ledger says which acts were taken and where the row-by-row judgement
    begins, so removing it while the record stands is refused like removing a
    copy.

    Implements: TC-173
    """
    root, run_git = _git_tree(tmp_path)
    (SNAP.snapshot_root(root) / SNAP.ACTS).unlink()
    run_git("add", "-A")
    found = CT.staged_snapshot_findings(root)
    assert any("DELETED" in f and SNAP.ACTS in f for f in found), found


def test_a_commit_adding_an_entry_without_kept_is_refused(tmp_path):
    """An entry a commit adds must carry `kept`, which the current writer
    records on every act: refused by the added-entry rule over a ledger whose
    entries predate it, and by the whole-ledger rule after one carrying it.
    `kept` holding a non-id is refused too.

    Implements: TC-400
    """
    root, run_git = _git_tree(tmp_path)
    assert SNAP.read_acts(root)[-1].get("kept") == []  # the writer records it
    entry = '\n[[act]]\nseq = 2\ndate = "2026-11-23"\naccepted = []\n'
    entry += 'reaccepted = ["SR-001"]\ncopied = ["{}"]\n'.format(SR_REL)
    ledger = root / _LEDGER_REL
    with ledger.open("ab") as fh:
        fh.write(entry.encode("utf-8"))
    run_git("add", "-A")
    whole = SNAP.record_findings(root)
    assert _naming(whole, "act entry 2: `kept` is missing"), whole
    run_git("checkout", "HEAD", "--", _LEDGER_REL)
    _legacy_ledger(root, run_git)
    with ledger.open("ab") as fh:
        fh.write(entry.encode("utf-8"))
    run_git("add", "-A")
    added = SNAP.added_acts_findings(root)
    assert _naming(added, "seq 2") and _naming(added, "`kept`"), added
    assert not _naming(added, "`copied`, the"), added
    bad = ledger.read_text("utf-8") + 'kept = ["not an id"]\n'
    assert _naming(SNAP.acts_problems(bad), "`kept` holds non-ids")


def test_the_added_entry_rule_judges_nothing_over_a_malformed_parent_ledger():
    """An entry the commit adds without its copy set is refused over a
    well-formed parent ledger; over a parent ledger that does not parse, which
    the whole-ledger rule refuses, the added-entry rule judges nothing.

    Implements: TC-400"""
    text = _GOOD_ACT + "\n" + _GOOD_ACT.replace("seq = 1", "seq = 2")
    malformed = "[[act]\nseq = 1\n"
    assert SNAP.added_acts_problems(text, [_GOOD_ACT])  # passing first
    assert SNAP.acts_problems(malformed)
    assert SNAP.added_acts_problems(text, [malformed]) == []


def test_an_act_whose_copy_does_not_read_as_the_rule_writes_NOTHING(
    tmp_path, monkeypatch
):
    """WI-1060 Done-when 2: the writer re-reads every composed copy by parsing
    it, independent of the composition, and writes nothing unless each reads as
    the previous copy with exactly the named rows replaced and the other rows
    placed by the rule. A composition that carries an unnamed row's drift is
    refused, and the copy, the stamp and the ledger stay as they were.

    Implements: TC-240
    """
    a, b = _ids("SR-ID", 2)
    seeded = _block("SR-ID", a, "Accepted", "Row A") + _block(
        "SR-ID", b, "Accepted", "Row B"
    )
    root, _git = _git_tree(tmp_path, lambda r: _append(r, SR_REL, seeded))
    _rewrite(root, SR_REL, 'title = "Row A"', 'title = "Row A, re-accepted"')
    _rewrite(root, SR_REL, 'title = "Row B"', 'title = "Row B, unread"')
    record = SNAP.snapshot_root(root)
    before = {p: p.read_bytes() for p in record.rglob("*") if p.is_file()}
    rows = SNAP.record_rows
    monkeypatch.setattr(rows, "_compose", lambda prev, live, sources: live)
    with pytest.raises(SystemExit) as refused:
        SNAP.copy_live(root, reaccepts={a})
    assert "REFUSED" in str(refused.value) and b in str(refused.value)
    assert "did not name" in str(refused.value), refused.value
    assert {p: p.read_bytes() for p in record.rglob("*") if p.is_file()} == before


def test_the_commit_that_wrote_a_copy_is_read_from_git_with_its_author(tmp_path):
    """SR-140's two record fields that are no cell: the commit that last wrote a
    registry's copy, read from git and empty off a checkout, and its author,
    who is the act's.

    Implements: TC-167
    """
    assert SNAP.stamp(_seeded(tmp_path / "off"), SR_REL) == ("", "")
    root, run_git = _git_tree(tmp_path / "on")
    sid, row = _first_row_at(root, "accepted")
    _rewrite(root, SR_REL, row["Title"], row["Title"] + " (amended)")
    run_git("add", "-A")
    run_git("commit", "-q", "-m", "the text")
    _act_or_fail(root, reaccepts={sid})
    run_git("add", "-A")
    run_git("-c", "user.name=The Adjudicator", "commit", "-q", "-m", "the act")
    rev, _date = SNAP.stamp(root, SR_REL)
    assert rev and rev == _head(run_git)[: len(rev)]
    author = run_git("log", "-1", "--format=%an", rev).stdout.strip()
    assert author == "The Adjudicator"


def _author(run_git, rev):
    assert rev, "no commit read"
    return run_git("log", "-1", "--format=%an", rev).stdout.strip()


def _retitle(root, rid, old, new):
    _rewrite(root, SR_REL, '"Row {}{}"'.format(rid, old), '"Row {}{}"'.format(rid, new))


def _commit_as(run_git, who, message):
    run_git("add", "-A")
    run_git("-c", "user.name=" + who, "commit", "-q", "-m", message)


def _two_rows(tmp_path, n=2):
    ids = _ids("SR-ID", n)
    rows = "".join(_block("SR-ID", r, "Accepted", "Row " + r) for r in ids)
    return ids, *_git_tree(tmp_path, lambda r: _append(r, SR_REL, rows))


def test_each_row_reads_the_reviewer_whose_act_named_it(tmp_path):
    """SR-140's acting reviewer, read at the row: two reviewers take separate
    acts on one registry, and each row reads the author of the latest act that
    named it, the row the later act kept included; a row no act has named
    since the seed reads the seed's author, and the registry's copy reads the
    later act.

    Implements: TC-167
    """
    (a, b, c), root, run_git = _two_rows(tmp_path, 3)
    _retitle(root, a, "", ", amended")
    _commit_as(run_git, "T", "A's text")
    _act_or_fail(root, reaccepts={a})
    _commit_as(run_git, "Reviewer One", "the first act")
    _retitle(root, a, ", amended", ", unblessed")
    _retitle(root, b, "", ", amended")
    _commit_as(run_git, "T", "A's and B's text")
    _act_or_fail(root, reaccepts={b})
    _commit_as(run_git, "Reviewer Two", "the second act")
    assert SNAP.read_acts(root)[-1]["kept"] == [a]
    who = {r: _author(run_git, SNAP.stamp(root, SR_REL, r)[0]) for r in (a, b, c)}
    assert who == {a: "Reviewer One", b: "Reviewer Two", c: "T"}
    assert _author(run_git, SNAP.stamp(root, SR_REL)[0]) == "Reviewer Two"


def test_a_row_no_act_names_reads_the_last_write_of_its_copy(tmp_path):
    """A row no act-ledger entry has ever named (a record seeded before acts
    named their rows) reads the commit that last wrote its registry's copy: at
    the tip while no act has recorded the rows it keeps, and once one has, the
    last write before it, since that act only carried the row.

    Implements: TC-167
    """
    (a, b), root, run_git = _two_rows(tmp_path)
    ledger = root / _LEDGER_REL
    text = re.sub(r"(?m)^(copied|kept) = \[[^\]]*\]\n", "", ledger.read_text("utf-8"))
    text = re.sub(r"(?ms)^accepted = \[.*?\]", "accepted = []", text)
    ledger.write_bytes(text.encode("utf-8"))
    run_git("commit", "-q", "-a", "--amend", "--no-edit")  # a seed naming no row
    _retitle(root, a, "", ", amended")
    shutil.copyfile(root / SR_REL, SNAP.snapshot_root(root) / SR_REL)
    _commit_as(run_git, "Old Writer", "a whole-file write")
    assert _author(run_git, SNAP.stamp(root, SR_REL, a)[0]) == "Old Writer"
    _retitle(root, b, "", ", amended")
    _commit_as(run_git, "T", "B's text")
    _act_or_fail(root, reaccepts={b})
    _commit_as(run_git, "Reviewer Two", "a row-by-row act")
    assert SNAP.read_acts(root)[-1]["kept"] == []
    assert _author(run_git, SNAP.stamp(root, SR_REL, a)[0]) == "Old Writer"
    assert _author(run_git, SNAP.stamp(root, SR_REL, b)[0]) == "Reviewer Two"


def test_a_merge_carrying_an_act_is_not_that_acts_reviewer(tmp_path):
    """A merge whose act ledger differs from both parents brings the other
    side's entry in without adding it: the row reads the act's own commit, not
    the merge's author.

    Implements: TC-167
    """
    (a, _b), root, run_git = _two_rows(tmp_path)
    run_git("checkout", "-q", "-b", "other")
    _retitle(root, a, "", ", amended")
    _commit_as(run_git, "T", "A's text")
    _act_or_fail(root, reaccepts={a})
    _commit_as(run_git, "Reviewer Two", "the act")
    run_git("checkout", "-q", "-")
    ledger = root / _LEDGER_REL
    ledger.write_bytes(b"# trunk's note\n" + ledger.read_bytes())
    _commit_as(run_git, "T", "trunk touches the ledger")
    run_git(
        "-c", "user.name=The Coordinator", "merge", "-q", "--no-ff", "-m", "m", "other"
    )
    merge = _head(run_git)
    assert merge in run_git("log", "--format=%H", "--", _LEDGER_REL).stdout.split()
    assert _author(run_git, merge) == "The Coordinator"
    assert _author(run_git, SNAP.stamp(root, SR_REL, a)[0]) == "Reviewer Two"


def test_a_merge_carries_the_rows_its_other_side_acted_on(tmp_path):
    """At a merge the hook judges the index against HEAD, and the act-ledger
    entries the merge brings in name their rows: a branch that re-accepted a
    row in a row-by-row act merges with its copy carried, not refused; a row
    the merge itself copies with no act behind it is still refused.

    Implements: TC-173
    """
    a, b = _ids("SR-ID", 2)
    seeded = _block("SR-ID", a, "Accepted", "Row A") + _block(
        "SR-ID", b, "Accepted", "Row B"
    )
    root, run_git = _git_tree(tmp_path, lambda r: _append(r, SR_REL, seeded))
    run_git("checkout", "-q", "-b", "other")
    _rewrite(root, SR_REL, 'title = "Row A"', 'title = "Row A, re-accepted"')
    run_git("add", "-A")
    run_git("commit", "-q", "-m", "the text")
    _act_or_fail(root, reaccepts={a})
    run_git("add", "-A")
    run_git("commit", "-q", "-m", "the act")
    run_git("checkout", "-q", "-")
    (root / "notes.txt").write_bytes(b"trunk moves on\n")
    run_git("add", "-A")
    run_git("commit", "-q", "-m", "trunk")
    run_git("merge", "--no-ff", "--no-commit", "other")
    assert run_git("rev-parse", "-q", "--verify", "MERGE_HEAD").returncode == 0
    assert CT.staged_snapshot_findings(root) == []
    _rewrite(root, SR_REL, 'title = "Row B"', 'title = "Row B, unread"')
    (SNAP.snapshot_root(root) / SR_REL).write_bytes((root / SR_REL).read_bytes())
    run_git("add", "-A")
    found = CT.staged_snapshot_findings(root)
    assert any(b in f and "did not name" in f for f in found), found
