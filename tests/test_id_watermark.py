"""The id watermark: an id is allocated once, for the life of the repo.

Duplicate ids already error (trace.integrity_findings, sn_integrity_findings,
check_trajectory.load_wis). REUSE does not — every one of those reads only the
LIVE tree, so an id freed by deleting its row is invisible and can be minted
again, silently re-pointing every commit message and archived document that
cites it. These tests pin the guard AND its fail-open edges, because a mark that
degrades to "no constraint" is worse than no mark at all: it looks like cover.

The one case that bootstraps a real repository (`bootstrap --force` keeps the
marks) lives in test_id_watermark_driven.py, outside the per-commit smoke tier.
"""

import subprocess
import sys

import pytest
from conftest import (
    fixture_commit,
    fixture_git,
    load_script,
    pin_autocrlf,
    reservation_records,
    reserved_watermark,
)

TRACE = load_script("trace")


# The authorizing ruling a recorded correction cites, in the shape the real one
# has — INCLUDING the census noise that makes the binding non-trivial: OI-47's
# live text mentions `SR=999` and `WI=4010` as illustrative figures, so a rule
# that only asked "does the ruling mention this space?" would have authorized
# the review's forged `SR 180 -> 500`. The fixture keeps that trap.
_RULED_OI = """[open_item.OI-47]
title = "The mis-seeded B/REL watermark"
status = "ruled"
raised = "2026-08-20"
one_line = "the one-time correction lands B=8/REL=4"
decision = \"\"\"B-08 and REL-004 were allocated and cut before external.toml
existed. An unscoped census would read B=99/SR=999/WI=4010, which is why no
standing census ships.\"\"\"
"""


def _repo(tmp_path, marks=None, srs=("SR-001",), ruling=False):
    """A minimal tree: one spine CSV and (optionally) a watermark file.

    `ruling=True` also lays down the open-items registry carrying the RULED
    row a recorded correction has to cite — the authority arm resolves against
    that file, so a correction test without it is testing the absent-registry
    refusal instead."""
    reg = tmp_path / "docs" / "requirements"
    reg.mkdir(parents=True)
    (reg / "system-requirements.csv").write_text(
        "SR-ID,Title\n" + "".join("{},t\n".format(s) for s in srs), encoding="utf-8"
    )
    if ruling:
        (reg / "open-items.toml").write_text(_RULED_OI, encoding="utf-8")
        if marks is not None:
            # OI-47 is now a LIVE id in this tree; leaving the OI mark at 0
            # would fail rule 2 and mask what the test is about.
            marks = dict(marks)
            marks["OI"] = max(marks.get("OI", 0), 47)
    if marks is not None:
        (tmp_path / TRACE.WATERMARK).write_text(
            TRACE.render_watermark(marks), encoding="utf-8"
        )
    return tmp_path


def _forged_watermark(root, marks, corrections=()):
    """Write `docs/id-watermark` BY HAND, the way the review's attacks did.

    Deliberately not `render_watermark`: these tests model an author editing the
    file in an editor, and routing them through the writer would test the writer
    (which refuses them) instead of the CHECKER (which is where the authority
    has to live)."""
    head = ["# ID WATERMARK — hand-written by this test."]
    head += ["# correction: {} {} -> {} ({})".format(*c) for c in corrections]
    body = ["{} = {}".format(s, marks.get(s, 0)) for s in TRACE.WATERMARK_SPACES]
    (root / TRACE.WATERMARK).write_text("\n".join(head + body) + "\n", encoding="utf-8")


def test_every_id_space_is_covered_by_the_mark_file():
    # An ABSOLUTE pin, not the derivation restated. `WATERMARK_SPACES` is built
    # as `set(ID_PATTERNS) | {SN,WI,OI,DP}`, so asserting exactly that is a
    # tautology: adding a bogus space to ID_PATTERNS would leave it PASSING,
    # which is the one scenario it is supposed to catch. Name the spaces.
    assert set(TRACE.WATERMARK_SPACES) == {
        "SR",
        "LLR",
        "TC",
        "PB",
        "REPO",
        "MOD",
        "PART",
        "ASSET",
        "CMP",
        "IF",
        "SN",
        "WI",
        "OI",
        "DP",
        # The depth-0 frame tiers (external.toml), added by the sitting-3
        # item-17 ruling: the 2026-08-16q cut spent B-06/B-07/EXT-004, and an
        # unguarded space would let a later session re-mint them silently.
        "B",
        "EXT",
        "REL",
        # The stakeholder list (the needs file's second tier, SR-189): its ids
        # are hand-authored like the frame's, so a mint past the mark is the
        # only signal a spent one is being handed out again.
        "STK",
        # The assumptions registry's two tiers (SR-191, SR-192): assumptions
        # and surrogates, hand-authored like the frame's rows.
        "DA",
        "SUR",
    }
    # ...and hold the derivation to it, so a registry added to ID_PATTERNS
    # without a mark row fails HERE rather than going silently unguarded.
    assert set(TRACE.ID_PATTERNS) <= set(TRACE.WATERMARK_SPACES)


def test_a_clean_tree_has_no_finding(tmp_path):
    root = _repo(tmp_path, marks={s: 0 for s in TRACE.WATERMARK_SPACES} | {"SR": 1})
    assert TRACE.watermark_findings(root) == []


def test_an_id_above_the_mark_is_a_finding(tmp_path):
    # The rule that guards the tiers with NO mint at all: SR/LLR/TC ids are hand
    # authored, so "you allocated past the mark" is the only thing standing
    # between a deleted id and its silent re-use.
    root = _repo(
        tmp_path,
        marks={s: 0 for s in TRACE.WATERMARK_SPACES} | {"SR": 1},
        srs=("SR-001", "SR-009"),
    )
    (finding,) = TRACE.watermark_findings(root)
    assert "SR-009" in finding and "stands at 1" in finding


def test_a_missing_space_is_a_finding_not_a_free_pass(tmp_path):
    # The writer always emits every space, so this is the HAND-EDIT case: a line
    # deleted from the file must not read as "that space is unconstrained".
    root = _repo(tmp_path, marks={s: 0 for s in TRACE.WATERMARK_SPACES})
    path = root / TRACE.WATERMARK
    path.write_text(
        "\n".join(
            ln
            for ln in path.read_text(encoding="utf-8").splitlines()
            if not ln.startswith("CMP")
        )
        + "\n",
        encoding="utf-8",
    )
    assert any("no mark for CMP" in f for f in TRACE.watermark_findings(root))


def test_an_absent_mark_file_is_an_ERROR_not_an_empty_set(tmp_path):
    """Implements: TC-624"""
    # THE fail-open this guard exists to dodge. Every other declared-file reader
    # in the kit returns empty for a missing file, which is right for a floor or
    # an allowlist — absence means "nothing declared". Here absence would mean
    # "no id is taken", freeing every space at once. So it must fail LOUD.
    root = _repo(tmp_path, marks=None)
    (finding,) = TRACE.watermark_findings(root)
    assert "is missing" in finding


def test_a_malformed_line_is_refused_rather_than_skipped(tmp_path):
    """Implements: TC-624"""
    # Skipping an unparseable line silently un-marks that one space — the same
    # hole as a missing row, but harder to see.
    root = _repo(tmp_path, marks={s: 0 for s in TRACE.WATERMARK_SPACES})
    path = root / TRACE.WATERMARK
    path.write_text(
        path.read_text(encoding="utf-8").replace("CMP = 0", "CMP: nought"),
        encoding="utf-8",
    )
    (finding,) = TRACE.watermark_findings(root)
    assert "not a `<SPACE> = <int>` line" in finding


def test_a_lowered_mark_is_a_finding(tmp_path):
    # Monotonicity: the one rule that cannot be read from the working tree,
    # because a lowered mark looks exactly like a correct one.
    root = _repo(tmp_path, marks={s: 0 for s in TRACE.WATERMARK_SPACES} | {"SR": 1})
    previous = {s: 0 for s in TRACE.WATERMARK_SPACES} | {"SR": 7}
    assert any(
        "moved DOWN 7 -> 1" in f for f in TRACE.watermark_findings(root, previous)
    )


def test_the_mark_counts_ids_no_loader_joins(tmp_path):
    # Broader than any loader ON PURPOSE: a registry this script never joins, a
    # legacy work-items.csv nothing reads, and a `-000` placeholder all still
    # HOLD their number. Counting extra can only raise the floor; missing
    # something lowers it and frees an id.
    root = _repo(tmp_path)
    (root / "docs" / "requirements" / "work-items.csv").write_text(
        "WI-ID,Title\nWI-777,legacy\n", encoding="utf-8"
    )
    (root / "docs" / "requirements" / "nobody-reads-this.csv").write_text(
        "IF-ID,Contract\nIF-000,placeholder\nIF-042,x\n", encoding="utf-8"
    )
    live = TRACE.live_max_ids(root)
    assert live["WI"] == 777
    assert live["IF"] == 42


def _toml_repo(tmp_path, marks, rows=(("requirement", "SR-ID", ("SR-001",)),)):
    """The same minimal tree over the TOML carrier — the LIVE one for SR/LLR/TC
    since the D-5 cutover. `rows` is `(table, id_col, ids)` per registry."""
    paths = {
        "SR-ID": "docs/requirements/system-requirements.toml",
        "LLR-ID": "docs/requirements/low-level-requirements.toml",
        "TC-ID": "docs/test/test-cases.toml",
    }
    for table, id_col, ids in rows:
        path = tmp_path / paths[id_col]
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(
            "".join('[{}.{}]\ntitle = "t"\n\n'.format(table, i) for i in ids),
            encoding="utf-8",
        )
    (tmp_path / TRACE.WATERMARK).parent.mkdir(parents=True, exist_ok=True)
    (tmp_path / TRACE.WATERMARK).write_text(
        TRACE.render_watermark(marks), encoding="utf-8"
    )
    return tmp_path


def test_an_id_above_the_mark_is_a_finding_ON_THE_TOML_CARRIER(tmp_path):
    # THE ELEVENTH UNWIRED READER. `live_max_ids` swept `docs/requirements/*.csv`
    # and `docs/test/*.csv` by LOCATION, so the D-5 carrier cutover moved
    # SR/LLR/TC out from under it and rule 2 ("no live id exceeds its mark")
    # went VACUOUS on three of the four spine tiers — silently, and already
    # false-pass in this repo (LLR-167 and TC-161 stood above their marks with
    # zero findings). These are the tiers with NO minter at all, so this rule is
    # the only thing standing between a deleted id and its silent re-use.
    root = _toml_repo(
        tmp_path,
        marks={s: 0 for s in TRACE.WATERMARK_SPACES} | {"SR": 1, "LLR": 1, "TC": 1},
        rows=(
            ("requirement", "SR-ID", ("SR-001", "SR-009")),
            ("design", "LLR-ID", ("LLR-001", "LLR-007")),
            ("test", "TC-ID", ("TC-001", "TC-005")),
        ),
    )
    findings = TRACE.watermark_findings(root)
    assert any("SR-009" in f and "stands at 1" in f for f in findings), findings
    assert any("LLR-007" in f and "stands at 1" in f for f in findings), findings
    assert any("TC-005" in f and "stands at 1" in f for f in findings), findings


def test_an_OI_above_the_mark_is_a_finding_ON_THE_TOML_CARRIER(tmp_path):
    # THE SAME HOLE, ONE CARRIER BATCH LATER. WI-431 moved `open-items` off CSV,
    # so `_csv_ids`' `requirements/*.csv` glob stopped matching it and rule 2
    # went vacuous for the `OI` space too — found the way the spine one was, by
    # minting past the mark and getting NO finding (OI-26 live against a mark of
    # 14, `--strict` silent). `OI` has no minter either, so this rule is again
    # the only thing between a deleted id and its silent re-use.
    root = tmp_path
    reg = root / "docs" / "requirements"
    reg.mkdir(parents=True)
    (reg / "open-items.toml").write_text(
        '[open_item.OI-3]\ntitle = "t"\n\n[open_item.OI-9]\ntitle = "t"\n',
        encoding="utf-8",
    )
    (root / TRACE.WATERMARK).write_text(
        TRACE.render_watermark({s: 0 for s in TRACE.WATERMARK_SPACES} | {"OI": 4}),
        encoding="utf-8",
    )
    findings = TRACE.watermark_findings(root)
    assert any("OI-009" in f and "stands at 4" in f for f in findings), findings
    # ...and the repair path sees it too, or the finding names a fix that fails.
    marks, raised = TRACE.bump_watermark(root)
    assert marks["OI"] == 9 and raised["OI"] == (4, 9)


def test_a_frame_id_above_the_mark_is_a_finding_ON_ALL_THREE_TIERS(tmp_path):
    # THE SAME HOLE, RULED CLOSED AT SITTING-3 ITEM 17. The 2026-08-16q cut
    # deleted B-06/B-07/EXT-004 and the frame tiers were not watermark spaces,
    # so nothing mechanical stood between a spent crossing id and its silent
    # re-mint — the exact vacuous-space class the IF-121/122 mint hit. The
    # frame is LOCKED and has no minter, so a hand-authored id past the mark
    # is again the only signal there is.
    root = tmp_path
    reg = root / "docs" / "requirements"
    reg.mkdir(parents=True)
    (reg / "external.toml").write_text(
        '[entity.EXT-006]\nname = "x"\n\n'
        '[boundary.B-08]\nentity = "EXT-006"\n\n'
        '[relationship.REL-004]\nfrom = "EXT-006"\n',
        encoding="utf-8",
    )
    (root / TRACE.WATERMARK).write_text(
        TRACE.render_watermark(
            {s: 0 for s in TRACE.WATERMARK_SPACES} | {"B": 7, "EXT": 5, "REL": 3}
        ),
        encoding="utf-8",
    )
    findings = TRACE.watermark_findings(root)
    assert any("B-008" in f and "stands at 7" in f for f in findings), findings
    assert any("EXT-006" in f and "stands at 5" in f for f in findings), findings
    assert any("REL-004" in f and "stands at 3" in f for f in findings), findings
    # ...and the repair path sees all three, or the finding names a fix that fails.
    marks, _raised = TRACE.bump_watermark(root)
    assert (marks["B"], marks["EXT"], marks["REL"]) == (8, 6, 4)


def test_a_new_spaces_first_mark_may_seed_above_live(tmp_path):
    # The B = 7 seed: B-06/B-07 were cut BEFORE B became a watermark space, so
    # the space's FIRST committed mark must be able to stand above max(live) —
    # `--bump-ids` derives from live rows and cannot know about pre-watermark
    # deletions. `previous` lacking the space entirely is what "first" means:
    # rule 4 has no committed baseline to defend there, and refusing the seed
    # would force the mark down to max(live), handing the cut ids back out.
    root = _repo(
        tmp_path, marks={s: 0 for s in TRACE.WATERMARK_SPACES} | {"SR": 1, "B": 7}
    )
    previous = {s: 0 for s in TRACE.WATERMARK_SPACES if s != "B"} | {"SR": 1}
    assert TRACE.watermark_findings(root, previous) == []


def test_the_agents_registry_holds_no_watermark_space(tmp_path):
    # The deliberate asymmetry beside the test above: `agents` also moved to
    # TOML in the same batch, and is deliberately NOT scanned — its ids are
    # NAMES, not numbers, so it has no space to go vacuous. Pinned so a later
    # reader does not "fix" the omission by adding a scanner that yields
    # nothing, or worse, one that parses a family name as a number.
    root = tmp_path
    reg = root / "docs" / "requirements"
    reg.mkdir(parents=True)
    (root / "docs" / "agents.toml").write_text(
        '[agent.ANTHROPIC-FABLE]\nfamily = "ANTHROPIC"\n', encoding="utf-8"
    )
    (root / TRACE.WATERMARK).write_text(
        TRACE.render_watermark({s: 0 for s in TRACE.WATERMARK_SPACES}),
        encoding="utf-8",
    )
    assert TRACE.watermark_findings(root) == []


def test_bump_ids_covers_all_four_spine_tiers_over_the_toml_carrier(tmp_path):
    """Implements: TC-624"""
    # `--bump-ids` is the documented repair path, and it reads the same
    # `live_max_ids`: if the scan cannot see a tier, the repair cannot fix it.
    root = _toml_repo(
        tmp_path,
        marks={s: 0 for s in TRACE.WATERMARK_SPACES},
        rows=(
            ("requirement", "SR-ID", ("SR-012",)),
            ("design", "LLR-ID", ("LLR-034",)),
            ("test", "TC-ID", ("TC-056",)),
        ),
    )
    (root / "docs" / "requirements" / "stakeholder-needs.toml").write_text(
        '[need.SN-078]\ntitle = "t"\n', encoding="utf-8"
    )
    marks, raised = TRACE.bump_watermark(root)
    assert (marks["SR"], marks["LLR"], marks["TC"], marks["SN"]) == (12, 34, 56, 78)
    assert raised["LLR"] == (0, 34) and raised["TC"] == (0, 56)


def test_bump_only_ever_raises(tmp_path):
    """Implements: TC-624"""
    root = _repo(tmp_path, marks={s: 0 for s in TRACE.WATERMARK_SPACES} | {"SR": 9})
    marks, raised = TRACE.bump_watermark(root)
    # Live max is SR-001, well under the mark of 9 — a bump must not pull it down.
    assert marks["SR"] == 9
    assert raised == {}


def test_bump_raises_to_the_live_maximum(tmp_path):
    """Implements: TC-624"""
    root = _repo(
        tmp_path, marks={s: 0 for s in TRACE.WATERMARK_SPACES}, srs=("SR-001", "SR-055")
    )
    marks, raised = TRACE.bump_watermark(root)
    assert marks["SR"] == 55 and raised["SR"] == (0, 55)
    # And the written file round-trips through the reader it is written for.
    assert TRACE.read_watermark(root)["SR"] == 55


def test_a_blank_line_is_skipped_and_a_space_the_file_lacks_starts_from_zero(
    tmp_path,
):
    """The reader skips a blank line as it skips a comment; a bump over an
    existing watermark that holds no line for a space starts that space from
    zero, raises it to its highest live id and writes every space.

    Implements: TC-624"""
    marks = {s: 0 for s in TRACE.WATERMARK_SPACES if s not in ("SR", "TC")} | {"LLR": 4}
    root = _repo(tmp_path, srs=("SR-001", "SR-007"))
    lines = ["# hand-written, a blank line and two spaces missing", ""]
    lines += ["{} = {}".format(s, v) for s, v in marks.items()]
    (root / TRACE.WATERMARK).write_text("\n".join(lines) + "\n", encoding="utf-8")
    read = TRACE.read_watermark(root)
    assert read == marks and "SR" not in read and "TC" not in read
    written, raised = TRACE.bump_watermark(root)
    assert written["SR"] == 7 and raised["SR"] == (0, 7)
    assert written["TC"] == 0 and "TC" not in raised
    assert written["LLR"] == 4
    reread = TRACE.read_watermark(root)
    assert set(reread) == set(TRACE.WATERMARK_SPACES)
    assert reread["SR"] == 7 and reread["TC"] == 0


def test_the_live_repos_own_mark_covers_its_live_ids():
    # The dogfood arm: this repo's committed mark must actually hold.
    from conftest import ROOT

    assert TRACE.watermark_findings(ROOT) == []


def _wi_repo(tmp_path, existing=(), mark=None):
    work = tmp_path / "docs" / "work" / "queued"
    work.mkdir(parents=True)
    for n in existing:
        (work / "WI-{:03d}-x.md".format(n)).write_text(
            '+++\nid = "WI-{:03d}"\n+++\n'.format(n), encoding="utf-8"
        )
    (tmp_path / "docs" / "requirements").mkdir(parents=True, exist_ok=True)
    TRACE.bump_watermark(tmp_path)
    if mark is not None:
        path = tmp_path / TRACE.WATERMARK
        marks = TRACE.read_watermark(tmp_path)
        marks["WI"] = mark
        path.write_text(TRACE.render_watermark(marks), encoding="utf-8")
    return tmp_path


def test_the_mint_does_not_reissue_a_deleted_id(tmp_path):
    """Implements: TC-158, TC-624, TC-147"""
    # THE POINT OF THE WHOLE MECHANISM. Under D-4 a superseded row is DELETED,
    # so `max(live) + 1` hands its number straight back out — and a reused id
    # silently re-points every commit message and archived document citing it.
    INTAKE = load_script("intake")
    root = _wi_repo(tmp_path, existing=(5,))
    assert INTAKE.next_wi_id(root) == "WI-006"
    # D-4: WI-005 is superseded and its spec removed.
    (root / "docs" / "work" / "queued" / "WI-005-x.md").unlink()
    assert TRACE.live_max_ids(root).get("WI", 0) == 0  # the live tree forgot it
    assert TRACE.read_watermark(root)["WI"] == 5  # the mark did not
    assert INTAKE.next_wi_id(root) == "WI-006"  # NOT WI-005


def test_live_wi_ids_are_counted_under_the_archive_sibling_too(tmp_path):
    """WI-511's own commit-check hazard, driven: WI-504 relocated terminal WI
    history one directory deeper, to `docs/archive/work/<disposition>/`, and
    `docs/work/README.md`'s own rule is that both roots are ONE registry. A
    spec minted and closed to the archive in the SAME commit (the pattern
    `docs/log.d/2026-08-23-wi511-hats-optional-keys.md` records) must be
    counted as a live id, or the watermark-raise integrity check refuses a
    perfectly justified mark with no way to satisfy it short of a second
    commit."""
    root = _wi_repo(tmp_path, existing=(5,))
    archive = root / "docs" / "archive" / "work" / "complete"
    archive.mkdir(parents=True)
    (archive / "WI-006-y.md").write_text('+++\nid = "WI-006"\n+++\n', encoding="utf-8")
    assert TRACE.live_max_ids(root)["WI"] == 6
    # And the integrity rule this unblocks: a mark raised to exactly that
    # live id, with nothing under the ACTIVE workspace to justify it, passes.
    marks = TRACE.read_watermark(root)
    marks["WI"] = 6
    (root / TRACE.WATERMARK).write_text(TRACE.render_watermark(marks), encoding="utf-8")
    findings = TRACE.watermark_findings(root, previous={"WI": 5})
    assert findings == []


def _marked(tmp_path):
    """A bare tree carrying only the watermark every real repo ships."""
    (tmp_path / "docs").mkdir(parents=True, exist_ok=True)
    (tmp_path / TRACE.WATERMARK).write_text(
        TRACE.render_watermark({s: 0 for s in TRACE.WATERMARK_SPACES}),
        encoding="utf-8",
    )
    return tmp_path


# The two mints that still counted from `max(live) + 1` after `intake` moved to
# the mark. Same defect, same proof: delete the current maximum and mint again.


def test_the_DP_mint_does_not_reissue_a_deleted_round(tmp_path):
    import shutil

    PA = load_script("plan_artifacts")
    root = _marked(tmp_path)
    first = PA.allocate_round_dir(root, "first")
    assert first.name == "DP-001-first"
    assert TRACE.read_watermark(root)["DP"] == 1  # the mint RAISED the mark
    shutil.rmtree(first)  # D-4: the round is superseded, so it is deleted
    assert TRACE.live_max_ids(root).get("DP", 0) == 0  # the tree forgot it
    assert PA.allocate_round_dir(root, "second").name == "DP-002-second"  # not 001


def test_the_plan_filer_does_not_reissue_a_deleted_wi_id(tmp_path):
    PA = load_script("plan_artifacts")
    root = _marked(tmp_path)
    plan = (
        "| Plan-WI | Title | Covers | Interfaces | Predecessors |\n"
        "|---|---|---|---|---|\n"
        "| P1 | Only slice | C1 | | |\n"
    )
    kw = dict(spec_ref="docs/plans/DP-001-x/plan.md", workstream="unattended")
    assert PA.file_selected_wis(root, plan, predecessor_wi="", **kw) == {"P1": "WI-001"}
    assert TRACE.read_watermark(root)["WI"] == 1
    queued = root / "docs" / "work" / "queued"
    next(queued.glob("WI-001-*.md")).unlink()  # D-4: superseded, so deleted
    assert TRACE.live_max_ids(root).get("WI", 0) == 0
    assert PA.file_selected_wis(root, plan, predecessor_wi="", **kw) == {"P1": "WI-002"}


def test_the_mint_still_respects_a_live_id_above_the_mark(tmp_path):
    # The mark is a FLOOR, not an override: a spec present but somehow above the
    # mark must still not be re-issued while the mark catches up.
    INTAKE = load_script("intake")
    root = _wi_repo(tmp_path, existing=(9,), mark=3)
    assert INTAKE.next_wi_id(root) == "WI-010"


def test_the_mint_refuses_when_the_mark_is_missing(tmp_path):
    """Implements: TC-624, TC-147"""
    # A mint with no record of what has been allocated is the one operation that
    # must not proceed on a guess, so the reader's refusal is NOT caught.
    import pytest

    INTAKE = load_script("intake")
    root = _wi_repo(tmp_path, existing=(5,))
    (root / TRACE.WATERMARK).unlink()
    with pytest.raises(ValueError, match="is missing"):
        INTAKE.next_wi_id(root)


def test_the_rules_are_actually_WIRED_INTO_the_integrity_floor(tmp_path):
    """Implements: TC-158, TC-002"""
    # THE GAP THE REVIEW FOUND. Every other test here calls `watermark_findings`
    # directly, so deleting the one line in `main()` that appends it to
    # `findings.integrity` left all of them passing — and the whole argument for
    # this design is that the rules run in trace.py's always-on
    # `--strict-integrity` floor rather than behind a toggle or a DevStg-Impl gate.
    # So drive the CLI and assert the finding reaches the EXIT CODE.
    from conftest import SCRIPTS, run_py

    reg = tmp_path / "docs" / "requirements"
    reg.mkdir(parents=True)
    (reg / "system-requirements.csv").write_text(
        "SR-ID,Title\nSR-009,t\n", encoding="utf-8"
    )
    marks = {s: 0 for s in TRACE.WATERMARK_SPACES}
    (tmp_path / TRACE.WATERMARK).write_text(
        TRACE.render_watermark(marks), encoding="utf-8"
    )
    proc = run_py(
        [SCRIPTS / "trace.py", "--root", str(tmp_path), "--strict-integrity"],
        cwd=tmp_path,
    )
    assert proc.returncode == 1, proc.stdout + proc.stderr
    assert "id watermark stands at 0" in (proc.stdout + proc.stderr)
    # And the finding names the command that fixes it — an unfollowable
    # instruction on an every-commit check is how a check earns the ignore.
    assert "--bump-ids" in (proc.stdout + proc.stderr)


def test_a_malformed_file_does_not_let_the_writer_discard_the_record(tmp_path):
    """Implements: TC-624"""
    # The blocker: `bump_watermark` used to catch read_watermark's refusal and
    # start from `{}`, so the documented remediation (`--bump-ids`, named in the
    # reader's own error text) DESTROYED every mark for an already-deleted id —
    # the one thing in this repo that cannot be recomputed.
    import pytest

    root = _repo(tmp_path, marks={s: 0 for s in TRACE.WATERMARK_SPACES} | {"SR": 300})
    path = root / TRACE.WATERMARK
    path.write_text(
        path.read_text(encoding="utf-8") + "<<<<<<< HEAD\n", encoding="utf-8"
    )
    with pytest.raises(ValueError):
        TRACE.bump_watermark(root)
    # The file is untouched — the record survives the failed write.
    assert "SR = 300" in path.read_text(encoding="utf-8")


def test_a_hand_raised_mark_is_a_finding(tmp_path):
    """Implements: TC-401"""
    # Nothing else bounds a mark upward, so one edited digit would retire that
    # space's guard forever while passing every other rule.
    root = _repo(tmp_path, marks={s: 0 for s in TRACE.WATERMARK_SPACES} | {"SR": 5000})
    previous = {s: 0 for s in TRACE.WATERMARK_SPACES}
    assert any(
        "nothing justifies more than 1" in f
        for f in TRACE.watermark_findings(root, previous)
    )


def test_headroom_left_by_a_deleted_row_stays_legal(tmp_path):
    # The upper bound must not punish the mechanism's whole purpose: a mark
    # ABOVE the live max is exactly what a deleted id looks like.
    root = _repo(tmp_path, marks={s: 0 for s in TRACE.WATERMARK_SPACES} | {"SR": 9})
    previous = {s: 0 for s in TRACE.WATERMARK_SPACES} | {"SR": 9}
    assert TRACE.watermark_findings(root, previous) == []


def test_a_ragged_csv_row_does_not_crash_the_scan(tmp_path):
    # Surplus cells land under DictReader's `None` key as a LIST; reading
    # row.values() exploded on it and took the whole trace run down with it,
    # including structure_findings — the check built for exactly this input.
    root = _repo(tmp_path, marks={s: 0 for s in TRACE.WATERMARK_SPACES})
    (root / "docs" / "requirements" / "system-requirements.csv").write_text(
        "SR-ID,Title\nSR-001,ok\n,note,EXTRA\n", encoding="utf-8"
    )
    assert TRACE.live_max_ids(root)["SR"] == 1


def test_a_reference_column_before_the_id_column_does_not_hide_the_id(tmp_path):
    # `live_max_ids` used to take the first id-SHAPED cell, so a registry whose
    # first column is a reference yielded the CITATION and never the row's own
    # id — leaving that number unmarked and therefore free. Under-counting is
    # the one direction this scan must not fail in.
    root = _repo(tmp_path, marks={s: 0 for s in TRACE.WATERMARK_SPACES})
    (root / "docs" / "requirements" / "interfaces.csv").write_text(
        "IF-ID,Req-Refs,Contract\nIF-900,SR-001,x\n", encoding="utf-8"
    )
    assert TRACE.live_max_ids(root)["IF"] == 900


def test_a_recorded_correction_raises_the_mark_and_the_next_mint_moves(tmp_path):
    # OI-47 (e): the correction verb raises a NAMED mark to a NAMED value on a
    # NAMED ruling's authority — the mechanism this WI's B=8/REL=4 fix runs on.
    # The corrected mark IS the protection from here on: B-08 can never
    # re-issue because the next mint (mark + 1) moves past it, to B-09.
    root = _repo(
        tmp_path,
        marks={s: 0 for s in TRACE.WATERMARK_SPACES} | {"B": 7},
        ruling=True,
    )
    marks, corrections = TRACE.correct_watermark(root, "B", 8, "OI-47")
    assert marks["B"] == 8
    assert corrections["B"] == [(7, 8, "OI-47")]
    assert marks["B"] + 1 == 9  # the next mint is B-09, never the spent B-08
    # The record survives `read_watermark`'s parse — it is a comment line, and
    # comments are skipped there — and round-trips through both readers.
    assert TRACE.read_watermark(root)["B"] == 8
    assert TRACE.read_corrections(root)["B"] == [(7, 8, "OI-47")]


def _attack_repo(tmp_path, marks, corrections):
    """A tree with the ruled OI row and a HAND-FORGED watermark file."""
    root = _repo(tmp_path, ruling=True)
    marks = dict(marks)
    marks["OI"] = max(marks.get("OI", 0), 47)  # OI-47 is live in this tree
    marks["SR"] = max(marks.get("SR", 0), 1)  # so is SR-001
    _forged_watermark(root, marks, corrections)
    return root


# ── The four attacks the 2026-08-21 adversarial round executed against the
# first cut of the correction verb. Each was ACCEPTED with no findings then;
# each is a finding now. They are written against `watermark_findings(root,
# previous)` — the same two-argument call the pre-fix code exposed — so the failure
# is the behaviour changing, not the signature.


def test_a_hand_typed_record_for_an_unauthorized_space_is_refused(tmp_path):
    # ATTACK 1: raise SR 180 -> 500 and type a record citing OI-47. The ruling
    # exists and is ruled — but it authorized B=8/REL=4, and the only reason it
    # mentions SR at all is a census figure of 999. Two lines used to burn 320
    # SR ids with `--strict-integrity` clean.
    root = _attack_repo(
        tmp_path,
        {"SR": 500},
        [("SR", 180, 500, "OI-47")],
    )
    previous = {s: 0 for s in TRACE.WATERMARK_SPACES} | {"SR": 180, "OI": 47}
    findings = TRACE.watermark_findings(root, previous)
    assert any("never names SR at 500" in f for f in findings), findings


def test_a_chained_second_correction_is_refused(tmp_path):
    # ATTACK 2: a space that already carries a ruled correction gets a second
    # one appended, citing the same ruling. The one-shot property lived only in
    # the writer, so the checker accepted an unbounded hand-driven climb.
    root = _attack_repo(
        tmp_path,
        {"B": 40},
        [("B", 7, 8, "OI-47"), ("B", 8, 40, "OI-47")],
    )
    previous = {s: 0 for s in TRACE.WATERMARK_SPACES} | {"B": 8, "OI": 47}
    findings = TRACE.watermark_findings(root, previous)
    assert any("ONE-SHOT per space" in f for f in findings), findings
    assert any("nothing justifies more than 8" in f for f in findings), findings


def test_a_record_citing_a_ruling_that_does_not_exist_is_refused(tmp_path):
    # ATTACK 3: cite OI-999. Nothing resolved the id, so the fabricated ruling
    # was as good as the real one.
    root = _attack_repo(tmp_path, {"B": 40}, [("B", 8, 40, "OI-999")])
    previous = {s: 0 for s in TRACE.WATERMARK_SPACES} | {"B": 8, "OI": 47}
    findings = TRACE.watermark_findings(root, previous)
    assert any("names no RULED row" in f for f in findings), findings


def test_a_second_record_no_longer_erases_the_first_from_the_parse(tmp_path):
    # ATTACK 4, and the nastiest: the reader was a dict keyed by space, so the
    # forged second line DELETED the ruled first line from every rule's view of
    # the file. The audit trail the mechanism exists to leave was overwritable
    # by the act it exists to catch.
    root = _attack_repo(
        tmp_path,
        {"B": 40},
        [("B", 7, 8, "OI-47"), ("B", 8, 40, "OI-47")],
    )
    assert TRACE.read_corrections(root)["B"] == [
        (7, 8, "OI-47"),
        (8, 40, "OI-47"),
    ]


def test_replacing_a_committed_record_is_refused(tmp_path):
    # SOL'S HALF OF THE SAME FINDING: appending is not the only forgery — the
    # committed record can be REWRITTEN in place, which leaves one well-formed
    # line and a mark that self-justifies from the next commit. The committed
    # records are read from git for the same reason the committed marks are.
    root = _attack_repo(tmp_path, {"B": 40}, [("B", 8, 40, "OI-47")])
    previous = {s: 0 for s in TRACE.WATERMARK_SPACES} | {"B": 8, "OI": 47}
    findings = TRACE.watermark_findings(root, previous, {"B": [(7, 8, "OI-47")]})
    assert any("COMMITTED correction record was altered" in f for f in findings), (
        findings
    )


def test_the_sanctioned_correction_still_passes_every_arm(tmp_path):
    """Implements: TC-401"""
    # The other direction, and the one that matters most: the REAL act — the
    # B 7 -> 8 correction OI-47 authorized — stays clean through all four arms.
    # A guard that refuses the forgery and the ruling alike has just retired the
    # verb.
    root = _attack_repo(tmp_path, {"B": 8}, [("B", 7, 8, "OI-47")])
    previous = {s: 0 for s in TRACE.WATERMARK_SPACES} | {"B": 7, "OI": 47}
    assert TRACE.watermark_findings(root, previous, {}) == []
    # And once it is committed, the record keeps being checked rather than
    # going quiet: the raise self-justifies from here, so the STANDING arms are
    # the only thing still looking at it.
    assert (
        TRACE.watermark_findings(root, previous | {"B": 8}, {"B": [(7, 8, "OI-47")]})
        == []
    )


def test_the_writer_refuses_a_ruling_that_does_not_authorize_the_value(tmp_path):
    import pytest

    root = _repo(tmp_path, marks={s: 0 for s in TRACE.WATERMARK_SPACES} | {"B": 7})
    with pytest.raises(ValueError, match="carries no open-items registry"):
        TRACE.correct_watermark(root, "B", 8, "OI-47")
    root = _repo(
        tmp_path / "two",
        marks={s: 0 for s in TRACE.WATERMARK_SPACES} | {"B": 7},
        ruling=True,
    )
    with pytest.raises(ValueError, match="names no RULED row"):
        TRACE.correct_watermark(root, "B", 8, "OI-999")
    with pytest.raises(ValueError, match="never names B at 40"):
        TRACE.correct_watermark(root, "B", 40, "OI-47")


def test_the_correction_verb_is_one_shot_and_refuses_to_replay(tmp_path):
    # THE POINT OF THE WHOLE VERB: a ruling authorizes ONE correction, not a
    # standing licence to keep raising the space by citing it again.
    import pytest

    root = _repo(
        tmp_path,
        marks={s: 0 for s in TRACE.WATERMARK_SPACES} | {"B": 7},
        ruling=True,
    )
    TRACE.correct_watermark(root, "B", 8, "OI-47")
    with pytest.raises(ValueError, match="ONE-SHOT"):
        TRACE.correct_watermark(root, "B", 9, "OI-47")
    # The first correction's record is untouched by the refused replay.
    assert TRACE.read_watermark(root)["B"] == 8
    assert TRACE.read_corrections(root)["B"] == [(7, 8, "OI-47")]


def test_an_unrecorded_raise_past_the_mark_is_still_refused(tmp_path):
    # A correction record for a DIFFERENT transition (or none at all) must not
    # excuse this one — matching the exact (was, now) pair is the whole guard
    # against a correction record being stretched to cover an unrelated raise.
    root = _repo(tmp_path, marks={s: 0 for s in TRACE.WATERMARK_SPACES} | {"B": 9})
    previous = {s: 0 for s in TRACE.WATERMARK_SPACES} | {"B": 7}
    corrections = {"B": [(7, 8, "OI-47")]}  # recorded transition is 7->8, not 7->9
    findings = TRACE._mark_history_findings(
        TRACE.read_watermark(root), TRACE.live_max_ids(root), previous, corrections
    )
    assert any("nothing justifies more than 7" in f for f in findings), findings
    # And with no correction recorded at all, the plain hand-raise finding fires.
    assert any(
        "nothing justifies more than 7" in f
        for f in TRACE._mark_history_findings(
            TRACE.read_watermark(root), TRACE.live_max_ids(root), previous, {}
        )
    )


def test_a_lowered_mark_is_still_refused_even_with_a_correction_record(tmp_path):
    # Lowering is checked BEFORE corrections are ever consulted, so a
    # correction record cannot be read as cover for a fall — a correction only
    # ever authorizes a RAISE, and the rule enforces that by ordering, not by
    # trusting the record's shape.
    root = _repo(tmp_path, marks={s: 0 for s in TRACE.WATERMARK_SPACES} | {"B": 3})
    previous = {s: 0 for s in TRACE.WATERMARK_SPACES} | {"B": 7}
    corrections = {"B": [(7, 3, "OI-47")]}  # a bogus "correction" naming this fall
    findings = TRACE._mark_history_findings(
        TRACE.read_watermark(root), TRACE.live_max_ids(root), previous, corrections
    )
    assert any("moved DOWN 7 -> 3" in f for f in findings), findings


def test_correction_verb_refuses_a_non_raising_value(tmp_path):
    root = _repo(
        tmp_path,
        marks={s: 0 for s in TRACE.WATERMARK_SPACES} | {"B": 7},
        ruling=True,
    )
    import pytest

    with pytest.raises(ValueError, match="must RAISE"):
        TRACE.correct_watermark(root, "B", 7, "OI-47")  # equal, not a raise
    with pytest.raises(ValueError, match="must RAISE"):
        TRACE.correct_watermark(root, "B", 5, "OI-47")  # a fall


def test_bump_watermark_preserves_a_recorded_correction(tmp_path):
    """Implements: TC-624"""
    # An ordinary regeneration (`--bump-ids`) must carry a ruled correction
    # forward unchanged — its only writer is `correct_watermark`, and a bump
    # silently dropping the record would re-open the space it corrected.
    root = _repo(
        tmp_path,
        marks={s: 0 for s in TRACE.WATERMARK_SPACES} | {"B": 7, "SR": 1},
        srs=("SR-001", "SR-002"),
        ruling=True,
    )
    TRACE.correct_watermark(root, "B", 8, "OI-47")
    marks, raised = TRACE.bump_watermark(root)
    assert marks["B"] == 8  # untouched — no live B rows to raise it further
    assert "B" not in raised  # the bump itself did not move it; the correction did
    assert TRACE.read_corrections(root)["B"] == [(7, 8, "OI-47")]


# --- The reservation record (the id carrier) ---------------------------------
#
# A mark may now also rise because a reservation record in the file covers the
# raise; every writer carries the records verbatim, and a committed record is
# append-only across every parent. The history rules read git, so these cases
# commit a real baseline and drive `--strict-integrity` through the CLI, in
# process, asserting on the EXIT CODE, the way the wiring test above does.

RECORDS = [("SR", 2, 3, "WI-001"), ("TC", 1, 1, "WI-001")]


def _write_wm(root, text):
    (root / TRACE.WATERMARK).write_text(text, encoding="utf-8", newline="\n")


def _committed(tmp_path, marks, reservations=()):
    """A git repository holding SR-001 and a committed watermark carrying
    `marks` and `reservations`: the baseline the history rules read."""
    reg = tmp_path / "docs" / "requirements"
    reg.mkdir(parents=True)
    (reg / "system-requirements.csv").write_text(
        "SR-ID,Title,Status\nSR-001,t,Drafted\n", encoding="utf-8", newline="\n"
    )
    _write_wm(tmp_path, reserved_watermark(marks, reservations))
    fixture_git(tmp_path, "init", "-q")
    pin_autocrlf(tmp_path)
    fixture_git(tmp_path, "symbolic-ref", "HEAD", "refs/heads/main")
    fixture_commit(tmp_path, "seed: the baseline watermark")
    return tmp_path


def _strict_integrity(monkeypatch, capsys, root):
    """`trace.py --root <root> --strict-integrity`, in process: (code, output)."""
    monkeypatch.setattr(
        sys, "argv", ["trace.py", "--root", str(root), "--strict-integrity"]
    )
    try:
        TRACE.main()
        code = 0
    except SystemExit as exc:
        code = exc.code if isinstance(exc.code, int) else 1
    out, err = capsys.readouterr()
    return code, out + err


def test_an_unchanged_committed_baseline_passes_the_floor(
    tmp_path, monkeypatch, capsys
):
    """Implements: TC-158"""
    # The control for the cases below: the fixture tree is clean on the floor,
    # so each case's exit code is its own rule's, not the tree's. Adequacy
    # witness: a fixture missing a file the floor requires would fail here
    # first, instead of passing or failing every case below for that reason.
    root = _committed(tmp_path, {"SR": 1})
    code, out = _strict_integrity(monkeypatch, capsys, root)
    assert code == 0, out


def test_bump_ids_keeps_every_reservation_record(tmp_path):
    """Implements: TC-158, TC-624, TC-401"""
    root = _repo(tmp_path, srs=("SR-001", "SR-004"))
    _write_wm(root, reserved_watermark({"SR": 3, "TC": 1}, RECORDS))
    TRACE.bump_watermark(root)
    text = (root / TRACE.WATERMARK).read_text(encoding="utf-8")
    assert reservation_records(text) == RECORDS
    assert TRACE.read_watermark(root)["SR"] == 4


def test_correct_mark_keeps_every_reservation_record(tmp_path):
    """Implements: TC-158, TC-401"""
    root = _repo(tmp_path, ruling=True)
    _write_wm(root, reserved_watermark({"SR": 3, "TC": 1, "B": 7, "OI": 47}, RECORDS))
    TRACE.correct_watermark(root, "B", 8, "OI-47")
    text = (root / TRACE.WATERMARK).read_text(encoding="utf-8")
    assert reservation_records(text) == RECORDS
    assert TRACE.read_corrections(root)["B"] == [(7, 8, "OI-47")]


def test_a_rise_covered_by_a_reservation_record_passes(tmp_path, monkeypatch, capsys):
    """Implements: TC-158, TC-401"""
    root = _committed(tmp_path, {"SR": 1})
    _write_wm(root, reserved_watermark({"SR": 3, "TC": 1}, RECORDS))
    code, out = _strict_integrity(monkeypatch, capsys, root)
    assert code == 0, out


def test_a_rise_above_every_record_is_refused(tmp_path, monkeypatch, capsys):
    """Implements: TC-158, TC-002, TC-401"""
    # Adequacy witness: an implementation that lets any well-formed record
    # excuse any rise in its space (rather than only up to the record's high
    # end) would pass this mark of 9 on a record ending at 3.
    root = _committed(tmp_path, {"SR": 1})
    _write_wm(root, reserved_watermark({"SR": 9, "TC": 1}, RECORDS))
    code, out = _strict_integrity(monkeypatch, capsys, root)
    assert code == 1, out
    assert "id watermark for SR stands at 9" in out, out


def test_an_altered_committed_record_is_refused(tmp_path, monkeypatch, capsys):
    """Implements: TC-158, TC-401"""
    root = _committed(tmp_path, {"SR": 3, "TC": 1}, RECORDS)
    altered = [("SR", 2, 4, "WI-001"), RECORDS[1]]
    _write_wm(root, reserved_watermark({"SR": 3, "TC": 1}, altered))
    code, out = _strict_integrity(monkeypatch, capsys, root)
    assert code == 1, out
    assert "SR 2-3 (WI-001)" in out, out


def test_a_deleted_committed_record_is_refused(tmp_path, monkeypatch, capsys):
    """Implements: TC-158, TC-401"""
    root = _committed(tmp_path, {"SR": 3, "TC": 1}, RECORDS)
    _write_wm(root, reserved_watermark({"SR": 3, "TC": 1}, RECORDS[1:]))
    code, out = _strict_integrity(monkeypatch, capsys, root)
    assert code == 1, out
    assert "SR 2-3 (WI-001)" in out, out


def test_a_merge_dropping_one_parents_record_is_refused(tmp_path, monkeypatch, capsys):
    """Implements: TC-158, TC-401"""
    # Two branches each take their own record; the merge's resolution keeps
    # only one side's. A longest-wins read across parents would miss it: the
    # committed records are a UNION over every parent.
    root = _committed(tmp_path, {"SR": 1})
    ours, theirs = ("SR", 2, 3, "WI-001"), ("SR", 4, 5, "WI-002")
    fixture_git(root, "checkout", "-q", "-b", "other")
    _write_wm(root, reserved_watermark({"SR": 5}, [theirs]))
    fixture_commit(root, "other: its own reservation")
    fixture_git(root, "checkout", "-q", "main")
    _write_wm(root, reserved_watermark({"SR": 3}, [ours]))
    fixture_commit(root, "main: its own reservation")
    merge = subprocess.run(
        ["git", "-C", str(root), "merge", "-q", "--no-commit", "other"],
        capture_output=True,
        text=True,
    )
    assert merge.returncode != 0, "the fixture's merge was meant to conflict"
    _write_wm(root, reserved_watermark({"SR": 5}, [theirs]))
    fixture_git(root, "add", TRACE.WATERMARK)
    code, out = _strict_integrity(monkeypatch, capsys, root)
    assert code == 1, out
    assert "SR 2-3 (WI-001)" in out, out


def test_a_reservation_line_never_reads_as_a_correction():
    """Implements: TC-158"""
    # Adequacy witness: a correction grammar loosened to any `# <word>:` line
    # carrying a range would read the record as a correction, and the one-shot
    # and authority arms would then judge a reservation as a ruling.
    text = reserved_watermark({"SR": 3, "TC": 1}, RECORDS)
    assert TRACE.parse_corrections(text) == {}


@pytest.mark.parametrize(
    "line",
    [
        "# reservation: SR 3-2 (WI-001)",
        "# reservation: SR 2-3 WI-001",
        "# reservation: SR 2-3 (WI-001) extra",
    ],
    ids=["reversed", "no-parens", "trailing"],
)
def test_a_malformed_reservation_line_justifies_nothing(
    tmp_path, monkeypatch, capsys, line
):
    """Implements: TC-158"""
    # Adequacy witness: a record reader that searched rather than matched the
    # whole stripped line, or that did not hold low <= high, would read this
    # line as a record and let it justify the rise to 3.
    root = _committed(tmp_path, {"SR": 1})
    text = reserved_watermark({"SR": 3}).replace("SR = 3", line + "\nSR = 3")
    _write_wm(root, text)
    code, out = _strict_integrity(monkeypatch, capsys, root)
    assert code == 1, out
    assert "id watermark for SR stands at 3" in out, out


def test_the_live_id_finding_points_a_lane_at_the_reserve_verb(tmp_path):
    """Implements: TC-158"""
    root = _repo(
        tmp_path,
        marks={s: 0 for s in TRACE.WATERMARK_SPACES} | {"SR": 1},
        srs=("SR-001", "SR-009"),
    )
    (finding,) = TRACE.watermark_findings(root)
    assert "--reserve-ids" in finding, finding
