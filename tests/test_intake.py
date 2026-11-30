"""intake.py — the unified trunk-side intake mint (WI-388, concurrency-v2 §A5.2).

The invariant under test is R1 + R3 (log.md Decisions, 2026-08-01): a WI id is
created ONLY by a trunk commit or this helper — lanes never mint. The
helper has three triggers, all trunk-side, serial by construction, plus the
drafts-not-mints arm:

  (a) an accepted-cell (or routed traced-cell) diff on the merged commit, via
      `check_trajectory.staged_spine_amendments(root, before, after)` — mints
      ONE adjudication row whose title + `## Context` list each changed row,
      cell and before/after;
  (b) a merged spec carrying `## Handback` — mints the DISPOSITION row (same
      adjudication kind; outcomes cancel / defer / re-queue with drafted
      follow-up / surface an open item), and NEVER for a handed-back
      adjudication row (the no-recursion invariant, enforced at both ends);
  (c) the dispatcher's empty-frontier gap census — concrete gap-closure rows
      with derived descriptions, deduped against open rows so the ladder can
      not mint the same gap forever;
  (d) drafts-not-mints: a merged adjudication spec's `## Dispositions` section
      (fenced TOML blocks) is parsed HERE and its follow-ups minted at ITS
      merge — an in-lane mint would trip WI-397's R1 rung at the row's own
      merge slot.

Every trigger below is driven to fail, then to pass, against the real git plumbing and
the real spec folder — no seam is stubbed.

Implements: TC-147, TC-156, TC-248
"""

import pathlib
import re
import subprocess
import tomllib

import pytest
from conftest import (
    env_gate_skipif,
    hooks_on,
    load_script,
    pin_autocrlf,
    set_process_key,
    skip_without_env_gates,
)

pytestmark = env_gate_skipif("git")

intake = load_script("intake")
ac = load_script("agent_common")
wi_convert = load_script("wi_convert")
plan_briefs = load_script("plan_briefs")
# The stage carrier's ONE home since WI-498 slice 1 — imported as a package (not
# via `load_script`, which loads a single `scripts/*.py`); `scripts/` is already
# on sys.path by here, because `load_script` puts it there.
import kitlib.ladder as kit_ladder  # noqa: E402  (after the loads above)
import kitlib.stage as kit_stage  # noqa: E402  (after the loads above)

T_BASE = 1_000_000
T_CODE = 1_000_100
T_LATER = 1_000_200


# --- fixtures (the tests/test_integrate.py shapes, copied per the suite idiom
# that no test module imports another) -----------------------------------------


def _git(root, *args, env=None):
    proc = subprocess.run(
        ["git", "-C", str(root), *args],
        capture_output=True,
        encoding="utf-8",
        errors="replace",
        env=env,
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr
    return proc.stdout


def _commit(root, message, when=None):
    import os

    env = dict(os.environ)
    if when is not None:
        stamp = "@{} +0000".format(when)
        env["GIT_AUTHOR_DATE"] = stamp
        env["GIT_COMMITTER_DATE"] = stamp
    _git(root, "add", "-A", env=env)
    _git(root, "commit", "-qm", message, env=env)


def git_repo(root, branch="main"):
    skip_without_env_gates("git")
    _git(root, "init", "-q")
    pin_autocrlf(root)  # WI-461/WI-465; see conftest.pin_autocrlf
    hooks_on(root)  # every route refuses a checkout without hooks
    _git(root, "config", "user.email", "t@example.com")
    _git(root, "config", "user.name", "T")
    _git(root, "config", "commit.gpgsign", "false")
    _git(root, "symbolic-ref", "HEAD", "refs/heads/" + branch)
    (root / "seed.txt").write_text("seed\n", encoding="utf-8", newline="\n")
    (root / "docs").mkdir(exist_ok=True)
    (root / "docs" / "stack.ini").write_text(
        "[generated]\nPROJECT_STATE.html = trajectory\n",
        encoding="utf-8",
        newline="\n",
    )
    # Every repo carries an id watermark: `intake.next_wi_id` mints from it, and
    # its reader REFUSES a missing mark rather than degrading to zero (a mint
    # with no record of what has been allocated must not proceed on a guess).
    # Seeded at all-zeros, which is what a repo that has allocated nothing says
    # — the mint's `max(live, mark) + 1` then behaves exactly as it always did
    # for these fixtures, whose ids come from spec FILENAMES. Rendered through
    # trace's own writer so the fixture cannot drift from the reader.
    trace = load_script("trace")
    (root / trace.WATERMARK).write_text(
        trace.render_watermark({s: 0 for s in trace.WATERMARK_SPACES}),
        encoding="utf-8",
        newline="\n",
    )
    _commit(root, "seed", when=T_BASE)
    return root


def _rev(root, ref="HEAD"):
    return _git(root, "rev-parse", ref).strip()


SR_HEADER = (
    "SR-ID,Title,SN-Refs,Requirement,Rationale,AcceptanceCriteria,"
    "Permutations,Priority,VerificationMethod,Status\n"
)
LLR_HEADER = (
    "LLR-ID,SR-Refs,Title,Module,CodeSymbol,Detail,Rationale,TestRefs,"
    "Status,Component,Phase\n"
)


def write_sr(root, requirement="the original text", status="Accepted"):
    req = root / "docs" / "requirements"
    req.mkdir(parents=True, exist_ok=True)
    (req / "system-requirements.csv").write_text(
        SR_HEADER
        + 'SR-001,Adder,SN-001,"{}","why","ac",,C,Test,{}\n'.format(
            requirement, status
        ),
        encoding="utf-8",
        newline="\n",
    )


def write_sn(root, status="Drafted"):
    """The need tier's own carrier row — the tier `ACCEPTANCE_ACT_CSVS` added at
    WI-572 REVIEW-A round 028, and the one the operator-acceptance dial holds.
    Written under a carrier the need tier HAS (`.toml`; its legacy one is
    `.md`): a `stakeholder-needs.csv` was read only while the acceptance-act
    reader wrongly gave the needs file the row carriers (WI-841 round 6)."""
    req = root / "docs" / "requirements"
    req.mkdir(parents=True, exist_ok=True)
    (req / "stakeholder-needs.toml").write_text(
        '[need.SN-001]\nstatus = "{}"\nneed = "the need"\nwhy = "why"\n'
        'priority = "M"\nacceptance = "ac"\n'.format(status),
        encoding="utf-8",
        newline="\n",
    )


def write_llr(root, sr_refs="SR-001", module="src/d.py"):
    req = root / "docs" / "requirements"
    req.mkdir(parents=True, exist_ok=True)
    (req / "low-level-requirements.csv").write_text(
        LLR_HEADER
        + 'LLR-001,{},Core,{},f,"the detail","why",TC-001,Accepted,CMP-001,1\n'.format(
            sr_refs, module
        ),
        encoding="utf-8",
        newline="\n",
    )


def spec_text(wid, title="Thing", body="", **frontmatter):
    lines = ['id = "{}"'.format(wid), 'title = "{}"'.format(title)]
    for key, value in frontmatter.items():
        if isinstance(value, list):
            lines.append(
                "{} = [{}]".format(key, ", ".join('"{}"'.format(v) for v in value))
            )
        else:
            lines.append('{} = "{}"'.format(key, value))
    return "+++\n" + "".join(ln + "\n" for ln in lines) + "+++\n" + body


def write_spec(root, where, wid, slug="thing", **kw):
    path = root / "docs" / "work" / where / "{}-{}.md".format(wid, slug)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(spec_text(wid, **kw), encoding="utf-8", newline="\n")
    return path


def queued_rows(root):
    """{WI-ID: row} of every queued spec, read back through the real loader."""
    acommon = load_script("agent_common")
    return {
        r["WI-ID"]: r
        for r in acommon.read_spec_rows(root / "docs" / "work")
        if r["Status"] == "queued"
    }


def amended_repo(tmp_path, amend, seed=None):
    """A repo whose second commit amends the accepted spine per `amend`;
    returns `(root, before_sha, after_sha)`. `seed`, when given, writes extra
    rows into the BASE side, so `amend` reads as a change to an existing row
    rather than as a born one."""
    root = git_repo(tmp_path)
    write_sr(root)
    write_llr(root)
    if seed is not None:
        seed(root)
    write_spec(root, "queued", "WI-003", specref="seed.txt")
    _commit(root, "accepted baseline", when=T_CODE)
    before = _rev(root)
    amend(root)
    _commit(root, "the merged branch's delta", when=T_CODE + 100)
    return root, before, _rev(root)


# --- trigger (a): the accepted-cell diff on the merged commit ------------------


def test_a_accepted_cell_diff_mints_one_adjudication_row(tmp_path):
    root, before, after = amended_repo(
        tmp_path, lambda r: write_sr(r, requirement="the AMENDED text")
    )
    minted, refusal = intake.intake_after_merge(root, before, after, {}, "wi-003")
    assert refusal is None, refusal
    assert len(minted) == 1
    wid, relpath = minted[0]
    assert wid == "WI-004"  # max existing (WI-003) + 1
    row = queued_rows(root)[wid]
    assert row["SafetyClass"] == "adjudication"
    assert row["SR-Refs"] == "SR-001"
    assert "adjudicate" in row["Title"] and "SR-001" in row["Title"]
    # The derived listing: each changed row, cell, and before/after, in the
    # advisory Context section (R-A forbids a filled Deliverable on an open
    # row, so the derived description's long form lives there).
    text = (root / relpath).read_text(encoding="utf-8")
    assert "## Context" in text
    assert "Requirement" in text
    assert "the original text" in text and "the AMENDED text" in text
    # ...and the mint is a trunk COMMIT (bookkeeping): the tree moved.
    assert relpath.replace("\\", "/") in _git(
        root, "ls-tree", "-r", "--name-only", "HEAD"
    )


def test_a_routed_traced_repoint_mints_and_a_silent_traced_edit_does_not(tmp_path):
    # The WI-388 cell ruling, live: LLR SR-Refs routes to adjudication like
    # SN-Refs/Verifies; a Module-only move is silent by ruling — no mint.
    root, before, after = amended_repo(
        tmp_path, lambda r: write_llr(r, sr_refs="SR-002")
    )
    minted, refusal = intake.intake_after_merge(root, before, after, {}, "b")
    assert refusal is None, refusal
    assert len(minted) == 1
    assert "LLR-001" in queued_rows(root)[minted[0][0]]["Title"]

    (tmp_path / "silent").mkdir()
    root2, before2, after2 = amended_repo(
        tmp_path / "silent", lambda r: write_llr(r, module="src/moved/d.py")
    )
    minted2, refusal2 = intake.intake_after_merge(root2, before2, after2, {}, "b")
    assert refusal2 is None, refusal2
    assert minted2 == []


def test_the_amendment_mint_is_idempotent_across_a_rerun(tmp_path):
    # The recovery path re-runs intake for a landed merge (the CLI); the
    # derived title carries the sha pair, so a re-run finds it and mints
    # nothing — no second row for one event.
    root, before, after = amended_repo(
        tmp_path, lambda r: write_sr(r, requirement="the AMENDED text")
    )
    first, _ = intake.intake_after_merge(root, before, after, {}, "b")
    assert len(first) == 1
    again, refusal = intake.intake_after_merge(root, before, after, {}, "b")
    assert refusal is None, refusal
    assert again == []


# --- trigger (a2): the Drafted rows a lane hands over -------------------------
#
# Operator ruling 2026-09-01. A work lane authors `Drafted` spine rows and its merge
# is REFUSED if it accepts them, so every merge that adds or amends one leaves
# text waiting on an acceptance nobody gave. The mirror of trigger (a), off the
# same two-tree walk.


def _released(root):
    """Release every spine rung to the loop — the dial state this trigger needs.
    The fixture declares `DevStg-Needs`: the operator holds Needs and nothing
    above it. (This repository's own value is docs/process.toml's to state.)"""
    set_process_key(
        root, "authority", "operator_accepts_through", kit_ladder.STAGE_NEEDS
    )


def test_a_drafted_row_mints_one_first_acceptance_adjudication(tmp_path):
    root, before, after = amended_repo(
        tmp_path, lambda r: write_sr(r, requirement="fresh draft", status="Drafted")
    )
    _released(root)
    minted, refusal = intake.intake_after_merge(root, before, after, {}, "wi-003")
    assert refusal is None, refusal
    assert len(minted) == 1
    wid, relpath = minted[0]
    row = queued_rows(root)[wid]
    assert row["SafetyClass"] == "adjudication"
    # The BRIEF cell is what routes the session (adjudicate_brief.BRIEF_PROMPTS);
    # deriving it from the SpecRef would be ambiguous, so it is typed.
    assert row["Brief"] == "first-acceptance"
    # ...and the SCOPE cell beside it, which is what stops the brief's live
    # re-derivation from asking a wider question than this merge asked
    # (WI-572 REVIEW-A). Typed for the same reason `Brief` is: the ids are in
    # the Title too, and prose carrying control flow is the WI-417 fold.
    assert row["Adjudicates"] == "SR-001"
    assert "FIRST ACCEPTANCE" in row["Title"] and "SR-001" in row["Title"]
    text = (root / relpath).read_text(encoding="utf-8")
    assert "## Context" in text
    assert "SR-001 amended" in text
    assert "read each row's WHOLE CHAIN" in text  # the outcomes, not just the list
    # ...and the AMENDMENT trigger stayed silent on the same delta: the row left
    # `Accepted`, so no accepted text moved behind anyone's back.
    assert "meaning-or-clarity" not in text


def test_a_status_only_withdrawal_mints_first_acceptance_adjudication(tmp_path):
    # Accepted -> Drafted refuses no merge because it blesses nothing, but the
    # resulting row is awaiting acceptance again. The same two-tree reader must
    # therefore hand it to trigger (a2), even when no content cell moved.
    root, before, after = amended_repo(
        tmp_path, lambda r: write_sr(r, status="Drafted")
    )
    _released(root)
    minted, refusal = intake.intake_after_merge(root, before, after, {}, "wi-003")
    assert refusal is None, refusal
    assert len(minted) == 1
    wid, relpath = minted[0]
    assert queued_rows(root)[wid]["Brief"] == "first-acceptance"
    text = (root / relpath).read_text(encoding="utf-8")
    assert "SR-001 amended" in text


def test_a_lane_flipping_a_STAKEHOLDER_NEED_is_refused_and_mints_nothing(tmp_path):
    """SN is a SPINE tier, so a WORK LANE flipping `SN-001` Drafted -> Accepted
    is refused BY NAME (WI-572 REVIEW-A round 028).

    Until this round the refusal walked `SPINE_CSVS` — SR/LLR/TC — only, so the
    one tier the operator-acceptance dial holds for the operator (`DevStg-Needs`, the
    rung the fixture declares held) was the one a lane could bless on its way
    past.
    That is the worst case of the act the operator's 2026-09-01 ruling moved to the
    adjudicator, not an exempt one, so `ACCEPTANCE_ACT_CSVS` now adds the need
    registry. The three OFF-SPINE registries stay out — their acceptance cells are
    OI-30 D3's, not this rung's — and the exhaustiveness pin in
    `tests/test_acceptance_record.py` keeps that boundary a deliberate edit.

    THE REFUSAL IS KEYED TO A WORK LANE'S MERGE, NOT TO THE COMMIT. It is read
    at `integrate._acceptance_act_refusal` over the merge delta of a branch the
    station is landing, and an adjudication lane is exempted within its recorded
    scope. The operator's own sitting — flipping an SN row by hand in a reviewed
    commit ON TRUNK — never reaches that slot and is unaffected: there is no
    lane merge to refuse. This test therefore drives the reader directly, which
    is the same reading the slot performs, and asserts nothing about a trunk
    commit's admissibility.

    The second half is the dial's: even released of the refusal, no adjudication
    is minted over the flip. Two independent reasons, both intended — the rung
    is HELD in the fixture (`operator_accepts_through = DevStg-Needs`, so the
    loop may not accept needs at all), and the first-acceptance mint's universe
    was left at
    `SPINE_CSVS` on purpose, because widening the MINT is a separate decision
    from widening the REFUSAL and this round made only the second.

    Implements: TC-153
    """
    acceptance_record = load_script("acceptance_record")
    root, before, after = amended_repo(
        tmp_path, lambda r: write_sn(r, status="Accepted")
    )
    # The base side must carry the Drafted row for this to be a FLIP rather than
    # a born row; `amended_repo` commits its baseline before calling `amend`.
    assert "stakeholder-needs" in "".join(
        p for p, _ in acceptance_record.ACCEPTANCE_ACT_CSVS
    )

    acts = acceptance_record.staged_acceptance_acts(root, before, after)
    assert [(a["id"], a["act"]) for a in acts] == [("SN-001", "born")], acts
    refusal = acceptance_record.lane_acceptance_refusal(root, before, after)
    assert refusal and "SN-001" in refusal, refusal
    assert "stakeholder-needs" in refusal
    assert "SN/SR/LLR/TC" in refusal

    # ...and the same flip made on a row that EXISTED Drafted reads as a flip.
    (tmp_path / "flip").mkdir()
    root2, before2, after2 = amended_repo(
        tmp_path / "flip",
        lambda r: write_sn(r, status="Accepted"),
        seed=lambda r: write_sn(r, status="Drafted"),
    )
    acts2 = acceptance_record.staged_acceptance_acts(root2, before2, after2)
    assert [(a["id"], a["act"], a["before"], a["after"]) for a in acts2] == [
        ("SN-001", "flip", "Drafted", "Accepted")
    ], acts2
    assert "SN-001" in (
        acceptance_record.lane_acceptance_refusal(root2, before2, after2) or ""
    )

    # The mint half: held rung, nothing minted. Then released, still nothing —
    # the first-acceptance mint's universe is `SPINE_CSVS`, unchanged by this
    # round, and a moved Status is no amendment even though the amendment walk
    # covers the need tier since WI-791.
    set_process_key(
        root2, "authority", "operator_accepts_through", kit_ladder.STAGE_NEEDS
    )
    minted, mint_refusal = intake.intake_after_merge(root2, before2, after2, {}, "b")
    assert mint_refusal is None, mint_refusal
    assert minted == []


NEED_TOML = (
    "[need.SN-001]\n"
    'status = "Accepted"\n'
    'need = "{}"\n'
    'why = "why"\n'
    'priority = "M"\n'
    'acceptance = "ac"\n'
)

ASSUMPTION_TOML = (
    "[assumption.DA-001]\n"
    'effect_at = ["B-001"]\n'
    'assumption = "{}"\n'
    'holds_when = "always"\n'
    'obstacle = "never"\n'
    'status = "Accepted"\n'
    "\n[surrogate.SUR-001]\n"
    'name = "the stand-in"\n'
    'emulates = ["EXT-001"]\n'
    'description = "{}"\n'
    'status = "Accepted"\n'
)


def _write_toml(root, name, text):
    req = root / "docs" / "requirements"
    req.mkdir(parents=True, exist_ok=True)
    (req / name).write_text(text, encoding="utf-8", newline="\n")


def test_an_amended_accepted_need_mints_one_amendment_row(tmp_path):
    """OI-100 gap 1 (WI-791): an accepted need's text moving on merged trunk
    reaches the meaning-or-clarity adjudication, as one `amendment` row scoped
    to the need. Until WI-791 the walk covered SR/LLR/TC only, so WI-616's need
    edits merged and minted nothing — the need reached the operator's brief with
    no meaning judgement. The dial does not filter this mint: a held rung's
    amendment is still judged, and the verdict's aftermath is where the hold
    decides who signs.

    Implements: TC-153
    """
    root, before, after = amended_repo(
        tmp_path,
        lambda r: _write_toml(
            r, "stakeholder-needs.toml", NEED_TOML.format("the AMENDED need")
        ),
        seed=lambda r: _write_toml(
            r, "stakeholder-needs.toml", NEED_TOML.format("the need")
        ),
    )
    set_process_key(
        root, "authority", "operator_accepts_through", kit_ladder.STAGE_NEEDS
    )
    minted, refusal = intake.intake_after_merge(root, before, after, {}, "wi-003")
    assert refusal is None, refusal
    assert len(minted) == 1, minted
    wid, relpath = minted[0]
    row = queued_rows(root)[wid]
    assert row["Brief"] == "amendment"
    assert row["Adjudicates"] == "SN-001"
    assert row["SpecRef"] == "docs/requirements/stakeholder-needs.toml"
    text = (root / relpath).read_text(encoding="utf-8")
    assert "the need" in text and "the AMENDED need" in text
    # A STATUS move is still exempt, on the need tier as on every other: the
    # need withdrawn to Drafted is the first-acceptance question, not this one.
    (tmp_path / "moved").mkdir()
    root2, before2, after2 = amended_repo(
        tmp_path / "moved",
        lambda r: _write_toml(
            r,
            "stakeholder-needs.toml",
            NEED_TOML.format("the need").replace("Accepted", "Drafted"),
        ),
        seed=lambda r: _write_toml(
            r, "stakeholder-needs.toml", NEED_TOML.format("the need")
        ),
    )
    assert intake._amendment_drafts(root2, before2, after2) == ([], None)


def test_amended_accepted_assumption_and_surrogate_mint_one_row(tmp_path):
    """The assumption registry's two tiers join the amendment walk with the need
    tier (OI-100 gap 1): an accepted assumption and an accepted surrogate whose
    statements move on one merge are one `amendment` row naming both.

    Implements: TC-153
    """
    root, before, after = amended_repo(
        tmp_path,
        lambda r: _write_toml(
            r, "assumptions.toml", ASSUMPTION_TOML.format("it holds, mostly", "new")
        ),
        seed=lambda r: _write_toml(
            r, "assumptions.toml", ASSUMPTION_TOML.format("it holds", "old")
        ),
    )
    drafts, refusal = intake._amendment_drafts(root, before, after)
    assert refusal is None, refusal
    assert len(drafts) == 1, drafts
    assert drafts[0]["adjudicates"] == ["DA-001", "SUR-001"]
    assert drafts[0]["brief"] == "amendment"


def test_a_held_rung_mints_no_first_acceptance_row(tmp_path):
    # The ruling's own boundary, and the half that keeps this from pre-empting a
    # signature the operator owes: the adjudicator acts only on rungs the dial
    # RELEASES. A held tier still surfaces through the acceptance brief, exactly
    # as it does today, and minting here would either duplicate that surface or
    # invite a session to accept past the operator.
    root, before, after = amended_repo(
        tmp_path, lambda r: write_sr(r, requirement="fresh draft", status="Drafted")
    )
    set_process_key(
        root, "authority", "operator_accepts_through", kit_ladder.STAGE_RELEASE
    )
    minted, refusal = intake.intake_after_merge(root, before, after, {}, "wi-003")
    assert refusal is None, refusal
    assert minted == []
    # ...and the SAME delta on a released dial does mint, so the silence above
    # is the dial and not an inert trigger.
    _released(root)
    again, refusal2 = intake.intake_after_merge(root, before, after, {}, "wi-003")
    assert refusal2 is None, refusal2
    assert len(again) == 1


def test_the_first_acceptance_mint_is_one_row_and_idempotent(tmp_path):
    # ONE row per merge however many rows it hands over (the trigger-(a) shape),
    # and the derived title carries the sha pair, so the CLI recovery re-run
    # finds it by exact-title dedup and mints nothing twice.
    def amend(r):
        # The two shapes a lane produces: an existing row amended below
        # acceptance, and a brand-new decomposition row AUTHORED `Drafted`.
        write_sr(r, requirement="fresh draft", status="Drafted")
        (r / "docs" / "requirements" / "low-level-requirements.csv").write_text(
            LLR_HEADER
            + 'LLR-001,SR-001,Core,src/d.py,f,"the detail","why",TC-001,Accepted,'
            "CMP-001,1\n"
            + 'LLR-002,SR-001,Extra,src/e.py,g,"the new detail","why",TC-002,'
            "Drafted,CMP-001,1\n",
            encoding="utf-8",
            newline="\n",
        )

    root, before, after = amended_repo(tmp_path, amend)
    _released(root)
    minted, refusal = intake.intake_after_merge(root, before, after, {}, "b")
    assert refusal is None, refusal
    assert len(minted) == 1
    title = queued_rows(root)[minted[0][0]]["Title"]
    assert "SR-001" in title and "LLR-002" in title

    again, refusal2 = intake.intake_after_merge(root, before, after, {}, "b")
    assert refusal2 is None, refusal2
    assert again == []


# --- the deterministic id: max+1 over EVERY declared status directory ----------


def test_the_id_is_max_plus_one_over_every_status_directory(tmp_path):
    root = git_repo(tmp_path)
    write_sr(root)
    write_spec(root, "draft", "WI-003")
    write_spec(root, "queued", "WI-007", specref="seed.txt")
    write_spec(root, "deferred", "WI-004")
    write_spec(root, "cancelled", "WI-009", body="\n## Deliverable\n\nnever\n")
    write_spec(root, "complete", "WI-002", body="\n## Deliverable\n\nshipped\n")
    write_spec(root, "active/wi-012", "WI-012", specref="seed.txt")
    assert intake.next_wi_id(root) == "WI-013"


# --- trigger (b): a merged handback mints the disposition row ------------------


def close_repo(tmp_path, safety="ordinary", tier="strong", branch="wi-005"):
    """A trunk where WI-005 closed EARLY: the spec is terminal in `partial/` and
    its immutable per-close report sits under docs/handbacks/.

    The report — not the spec — is the event's identity (SR-144). The old
    fixture wrote a `## Handback` section into the spec and let the merge sha
    stand in for the event, which is the shape five successive dedup mechanisms
    leaked through."""
    root = git_repo(tmp_path)
    write_sr(root)
    write_spec(
        root,
        "partial",
        "WI-005",
        slug="returned",
        specref="seed.txt",
        safety_class=safety,
    )
    write_close_report(root, "WI-005", branch, tier=tier)
    _commit(root, "the early close landed", when=T_CODE)
    return root


def write_close_report(root, wi, branch, tier="strong", reason="stopped early"):
    """One per-close report, the shape `handback.close_partial` writes."""
    path = root / "docs" / "handbacks" / "{}-{}.md".format(wi, branch)
    path.parent.mkdir(parents=True, exist_ok=True)
    text = (
        "\n".join(
            [
                "+++",
                'wi = "{wi}"',
                'branch = "{branch}"',
                'claimed_outcome = "partial"',
                'reason = "{reason}"',
                'commit_range = "aaa..bbb"',
                'suggested_tier = "{tier}"',
                'keep_commits = ["aaa"]',
                "discard_commits = []",
                "+++",
            ]
        ).format(wi=wi, branch=branch, reason=reason, tier=tier)
        + "\n"
    )
    with path.open("w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    return path


def test_a_merged_handback_mints_the_disposition_row(tmp_path):
    root = close_repo(tmp_path)
    before = after = _rev(root)
    minted, refusal = intake.intake_after_merge(
        root, before, after, {"WI-005": "partial"}, "wi-005"
    )
    assert refusal is None, refusal
    assert len(minted) == 1
    row = queued_rows(root)[minted[0][0]]
    assert row["SafetyClass"] == "adjudication"
    assert "dispose" in row["Title"] and "WI-005" in row["Title"]
    # The four outcomes are in the row's face, and closing early is NOT one of
    # them. SR-145 retired R3's `re-queue`: a terminal row is never put back on
    # the frontier, so continuing means DRAFTING A SUCCESSOR.
    for outcome in ("cancel", "defer", "draft a successor", "open item"):
        assert outcome in row["Title"]
    assert "re-queue" not in row["Title"]
    # The title keys on the REPORT PATH and nothing else — every token in it is
    # part of the dedup key, and the report is the only one that cannot move.
    assert "docs/handbacks/WI-005-wi-005.md" in row["Title"]
    assert "partial" not in row["Title"], (
        "a MUTABLE field in the title re-mints on an edit (F1/F2)"
    )
    # The tier is the report's TYPED `suggested_tier` field — not a
    # case-folded substring search of a free-prose reason, which is what a typo
    # used to downgrade silently.
    assert row["BuildTier"] == "strong"
    # The spec-of-record is the closed spec itself, terminal in partial/.
    assert row["SpecRef"] == "docs/work/partial/WI-005-returned.md"
    # ...and the row's Context names the REPORT and does not quote the lane.
    body = (root / minted[0][1]).read_text(encoding="utf-8")
    assert "docs/handbacks/WI-005-wi-005.md" in body
    assert "READ IT FIRST" in body
    assert "stopped early" not in body, (
        "a judge's brief must not open with the defendant's own words"
    )


def test_a_merged_handback_mints_from_the_archive_home_too(tmp_path):
    """WI-504 (OI-55 ruled (a)): the closed spec `_closed_spec` finds may now
    be under `docs/archive/work/partial/` — one directory deeper than the
    pre-migration `docs/work/partial/` `close_repo` fixture writes to — and
    the disposition mint must find it there exactly the same way."""
    root = git_repo(tmp_path)
    write_sr(root)
    path = root / "docs" / "archive" / "work" / "partial" / "WI-005-returned.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        spec_text("WI-005", specref="seed.txt", safety_class="ordinary"),
        encoding="utf-8",
        newline="\n",
    )
    write_close_report(root, "WI-005", "wi-005", tier="strong")
    _commit(root, "the early close landed", when=T_CODE)
    before = after = _rev(root)
    minted, refusal = intake.intake_after_merge(
        root, before, after, {"WI-005": "partial"}, "wi-005"
    )
    assert refusal is None, refusal
    assert len(minted) == 1
    row = queued_rows(root)[minted[0][0]]
    assert row["SpecRef"] == "docs/archive/work/partial/WI-005-returned.md"


def test_a_handed_back_adjudication_row_mints_no_second_disposition(tmp_path):
    # The no-recursion invariant at the INTAKE end: a disposition row that
    # somehow lands handed back must not spawn another disposition row.
    root = close_repo(tmp_path, safety="adjudication")
    before = after = _rev(root)
    minted, refusal = intake.intake_after_merge(
        root, before, after, {"WI-005": "partial"}, "wi-005"
    )
    assert refusal is None, refusal
    assert minted == []


def test_a_second_close_of_the_same_row_mints_a_second_disposition(tmp_path):
    # THE STARVATION CLASS, closed structurally. A second close is a SECOND
    # REPORT — a new file with its own path — so the derived title differs and
    # the mint is owed. The five mechanisms this replaces all tried to
    # reconstruct "was this event judged?" from the mutable spec (a merge sha
    # the bare sweep read as symbolic HEAD, the spec's last-touch commit, a
    # digest of a note, an open-disposition state read, field co-occurrence)
    # and every one could silently drop an owed judgement.
    root = close_repo(tmp_path)
    sha1 = _rev(root)
    first, refusal = intake.intake_after_merge(
        root, sha1, sha1, {"WI-005": "partial"}, "wi-005"
    )
    assert refusal is None, refusal
    assert len(first) == 1

    # A genuinely SECOND close of the same row: a new branch, so a new report.
    write_close_report(root, "WI-005", "wi-005-second", tier="medium")
    _commit(root, "a second close of WI-005", when=T_LATER)
    sha2 = _rev(root)
    second, refusal = intake.intake_after_merge(
        root, sha2, sha2, {"WI-005": "partial"}, "wi-005-second"
    )
    assert refusal is None, refusal
    assert len(second) == 1, "the second CLOSE event owes its own disposition"
    titles = {queued_rows(root)[wid]["Title"] for wid, _rel in first + second}
    assert len(titles) == 2, titles


def test_a_second_intake_for_the_same_handback_is_deduped(tmp_path):
    root = close_repo(tmp_path)
    before = after = _rev(root)
    first, _ = intake.intake_after_merge(
        root, before, after, {"WI-005": "partial"}, "wi-005"
    )
    assert len(first) == 1
    again, refusal = intake.intake_after_merge(
        root, before, after, {"WI-005": "partial"}, "wi-005"
    )
    assert refusal is None, refusal
    assert again == []


# --- drafts-not-mints: the ## Dispositions section -----------------------------

DISPOSITIONS = """
## Deliverable

Adjudicated: SR-001's amendment moved scope; follow-up drafted.

## Dispositions

```toml
title = "Re-verify SR-001 against the amended text"
workstream = "scripts"
buildtier = "medium"
planmode = "dual"
specref = "seed.txt"
```

    Scope: only the amended clause; the untouched acceptance arm is excluded.
- a list item the successor must keep as a list item
"""


def merged_adjudication_repo(tmp_path, body=DISPOSITIONS):
    root = git_repo(tmp_path)
    write_sr(root)
    write_spec(
        root,
        "complete",
        "WI-008",
        slug="adjudicate",
        safety_class="adjudication",
        body=body,
    )
    _commit(root, "the adjudication row's merge landed", when=T_CODE)
    return root


def test_a_merged_adjudication_rows_dispositions_are_minted_at_its_merge(tmp_path):
    root = merged_adjudication_repo(tmp_path)
    before = after = _rev(root)
    minted, refusal = intake.intake_after_merge(
        root, before, after, {"WI-008": "merged"}, "wi-008"
    )
    assert refusal is None, refusal
    assert len(minted) == 1
    row = queued_rows(root)[minted[0][0]]
    assert row["Title"] == "Re-verify SR-001 against the amended text"
    assert row["BuildTier"] == "medium"
    assert row["SpecRef"] == "seed.txt"
    # planmode = dual IS the deeper-review route — and the kind stays DERIVED
    # from it (single-source): no second hand-set SafetyClass cell.
    assert row["PlanMode"] == "dual"
    assert row["SafetyClass"] == ""
    # The adjudicator's scope prose after the block rides into the minted
    # Context verbatim: the cells alone carry no boundary or exclusion, and a
    # successor whose Context is only the provenance line silently widens or
    # narrows the adjudicated work (WI-544 review round 2, 2026-08-30).
    spec = (root / minted[0][1]).read_text(encoding="utf-8")
    assert "Drafted by WI-008" in spec
    # Verbatim means verbatim: Markdown-significant whitespace (an indented
    # first line, a list item) survives — only the fence-delimiting newlines go
    # (WI-544 review round 3).
    assert (
        "\n    Scope: only the amended clause; the untouched acceptance arm is "
        "excluded.\n- a list item the successor must keep as a list item\n"
    ) in spec


def test_a_drafted_successor_keeps_its_supersedes_lineage_at_the_mint():
    # LLR-161: `supersedes` is the one cell that keeps partial work's thread
    # across the id change. `_draft_row` accepted the key (via `_DRAFT_KEYS`)
    # and the row schema has the column, yet the writer dropped it — WI-545,
    # minted from WI-542's draft on 2026-08-30, carried no lineage at all.
    row = intake._draft_row(
        "WI-999",
        {"title": "successor", "supersedes": "WI-521", "kind": "ordinary"},
    )
    assert row["Supersedes"] == "WI-521"
    assert (
        intake._draft_row("WI-998", {"title": "fresh", "kind": "ordinary"})[
            "Supersedes"
        ]
        == ""
    )


_SUPERSEDING = """
## Deliverable

Adjudicated: WI-005 stopped early; a successor continues the work by another route.

## Dispositions

```toml
title = "Continue the WI-005 work by another route"
workstream = "scripts"
buildtier = "medium"
supersedes = "WI-005"
```
"""


def test_the_mint_replaces_inbound_edges_of_the_superseded_row(tmp_path):
    # OI-73 arm 4: minting a successor carrying `supersedes` REPLACES the
    # superseded row's inbound hard `needs` edges, in the same commit — the
    # WI-541 -> WI-540 strand (a live dependent left waiting on a terminal row)
    # becomes unrepresentable rather than a hand repair.
    root = git_repo(tmp_path)
    write_sr(root)
    write_spec(
        root, "partial", "WI-005", slug="returned", body="\n## Deliverable\n\nstopped\n"
    )
    write_spec(
        root, "queued", "WI-006", slug="dependent", specref="seed.txt", needs=["WI-005"]
    )
    # A soft edge and an unrelated dependent must be left ALONE.
    write_spec(
        root, "queued", "WI-007", slug="soft-dep", specref="seed.txt", needs=["~WI-005"]
    )
    write_spec(
        root,
        "complete",
        "WI-008",
        slug="adjudicate",
        safety_class="adjudication",
        body=_SUPERSEDING,
    )
    _commit(root, "setup", when=T_CODE)
    before = after = _rev(root)
    minted, refusal = intake.intake_after_merge(
        root, before, after, {"WI-008": "merged"}, "wi-008"
    )
    assert refusal is None, refusal
    assert len(minted) == 1
    successor = minted[0][0]
    rows = queued_rows(root)
    # the HARD edge is re-pointed at the successor...
    assert rows["WI-006"]["Predecessors"] == successor
    # ...the SOFT edge is advisory ordering and is left on the terminal row...
    assert rows["WI-007"]["Predecessors"] == "~WI-005"
    # ...and the successor carries the lineage.
    assert rows[successor]["Supersedes"] == "WI-005"


def test_the_mint_repoints_a_multiline_crlf_needs_value_surgically(tmp_path):
    """OI-77: parsed TOML decides the edge even when its source spans lines.

    The source locator must ignore a convincing assignment inside a quoted
    value, retain the comment after the real array, and leave every byte outside
    that one value alone. CRLF is part of that preservation contract.
    """
    root = git_repo(tmp_path)
    write_sr(root)
    write_spec(
        root, "partial", "WI-005", slug="returned", body="\n## Deliverable\n\nstopped\n"
    )
    dependent = write_spec(
        root, "queued", "WI-006", slug="dependent", specref="seed.txt", needs=["WI-005"]
    )
    before = (
        '+++\r\nid = "WI-006"\r\ntitle = "dependent"\r\n'
        'note = """quoted source text:\r\nneeds = ["WI-404"]\r\nend"""\r\n'
        '# the real dependency follows\r\nneeds = [\r\n  "WI-005",\r\n]'
        ' # retain this inline comment\r\nspecref = "seed.txt"\r\n+++\r\n'
        "\r\n## Context\r\n\r\nretain the body exactly\r\n"
    )
    dependent.write_text(before, encoding="utf-8", newline="")
    write_spec(
        root,
        "complete",
        "WI-008",
        slug="adjudicate",
        safety_class="adjudication",
        body=_SUPERSEDING,
    )
    _commit(root, "setup", when=T_CODE)

    minted, refusal = intake.intake_after_merge(
        root, _rev(root), _rev(root), {"WI-008": "merged"}, "wi-008"
    )

    assert refusal is None, refusal
    successor = minted[0][0]
    after = dependent.read_bytes()
    old_value = b'[\r\n  "WI-005",\r\n]'
    expected = before.encode().replace(old_value, '["{}"]'.format(successor).encode())
    assert after == expected
    assert b"\n" not in after.replace(b"\r\n", b"")
    assert queued_rows(root)["WI-006"]["Predecessors"] == successor


def test_parsed_semantics_select_the_quoted_root_key_over_a_nested_key(tmp_path):
    """Quoted keys are valid TOML; a nested namesake is not the root cell."""
    dependent = write_spec(tmp_path, "queued", "WI-006", slug="dependent")
    before = (
        '+++\nid = "WI-006"\ntitle = "dependent"\n"needs" = ["WI-005"]\n'
        '[metadata]\nneeds = ["WI-404"]\n+++\n'
    )
    dependent.write_text(before, encoding="utf-8", newline="")

    changed = intake._replace_inbound_edges(tmp_path, ["WI-005"], ["WI-101"])

    assert changed == [("queued/WI-006-dependent.md", ["WI-005"], [])]
    assert dependent.read_text(encoding="utf-8") == before.replace(
        '"needs" = ["WI-005"]', '"needs" = ["WI-101"]'
    )


def test_a_cr_only_dependency_edit_refuses_before_any_mint_effect(tmp_path):
    """An unlocatable parsed edge refuses without cleaning unrelated work."""
    root = git_repo(tmp_path)
    write_sr(root)
    write_spec(
        root, "partial", "WI-005", slug="returned", body="\n## Deliverable\n\nstopped\n"
    )
    dependent = write_spec(
        root, "queued", "WI-006", slug="dependent", specref="seed.txt", needs=["WI-005"]
    )
    cr_only = dependent.read_text(encoding="utf-8").replace("\n", "\r")
    dependent.write_text(cr_only, encoding="utf-8", newline="")
    write_spec(
        root,
        "complete",
        "WI-008",
        slug="adjudicate",
        safety_class="adjudication",
        body=_SUPERSEDING,
    )
    _commit(root, "setup", when=T_CODE)
    local = root / "unrelated-local-work.txt"
    local.write_text("keep\n", encoding="utf-8")

    minted, refusal = intake.intake_after_merge(
        root, _rev(root), _rev(root), {"WI-008": "merged"}, "wi-008"
    )

    assert minted == []
    assert "CR-only line endings are unsupported" in refusal
    assert local.read_text(encoding="utf-8") == "keep\n"
    assert dependent.read_bytes() == cr_only.encode()
    assert not list((root / "docs/work/queued").glob("WI-009-*.md"))


_CONSOLIDATING = """
## Deliverable

Adjudicated: WI-005, WI-006 and WI-007 overlap; one successor carries all three.

## Dispositions

```toml
title = "One row for the three overlapping scopes"
workstream = "scripts"
buildtier = "medium"
supersedes = ["WI-005", "WI-006", "WI-007"]
```
"""


def test_a_consolidation_re_points_every_dependent_of_every_absorbed_row(tmp_path):
    """The list-valued `supersedes` (2026-09-02 restructure plan §1.5): three
    absorbed rows, two dependents each, ONE successor. Every hard edge lands on
    the successor exactly once, and a dependent that named TWO of the absorbed
    rows carries the successor a single time — the de-duplication is the point,
    because a `needs` list with a repeated token is a malformed row the mint
    would have written itself."""
    root = git_repo(tmp_path)
    write_sr(root)
    for absorbed in ("WI-005", "WI-006", "WI-007"):
        write_spec(
            root, "queued", absorbed, slug="absorbed", specref="seed.txt", needs=[]
        )
    dependents = {
        "WI-010": ["WI-005"],
        "WI-011": ["WI-005"],
        "WI-012": ["WI-006"],
        "WI-013": ["WI-006"],
        "WI-014": ["WI-007"],
        # The sixth names TWO of the absorbed rows at once.
        "WI-015": ["WI-007", "WI-005"],
    }
    for dep, needs in dependents.items():
        write_spec(
            root, "queued", dep, slug="dependent", specref="seed.txt", needs=needs
        )
    # Left ALONE: a soft edge, and a dependent of a row nobody absorbed.
    write_spec(
        root, "queued", "WI-016", slug="soft", specref="seed.txt", needs=["~WI-005"]
    )
    write_spec(
        root, "queued", "WI-017", slug="elsewhere", specref="seed.txt", needs=["WI-016"]
    )
    write_spec(
        root,
        "complete",
        "WI-020",
        slug="consolidate",
        safety_class="adjudication",
        body=_CONSOLIDATING,
    )
    _commit(root, "setup", when=T_CODE)
    before = after = _rev(root)
    minted, refusal = intake.intake_after_merge(
        root, before, after, {"WI-020": "merged"}, "wi-020"
    )
    assert refusal is None, refusal
    assert len(minted) == 1
    successor = minted[0][0]
    rows = queued_rows(root)
    for dep in ("WI-010", "WI-011", "WI-012", "WI-013", "WI-014"):
        assert rows[dep]["Predecessors"] == successor, dep
    # Two absorbed predecessors, ONE successor token — not two.
    assert rows["WI-015"]["Predecessors"] == successor
    assert rows["WI-016"]["Predecessors"] == "~WI-005"
    assert rows["WI-017"]["Predecessors"] == "WI-016"
    # The lineage cell is the `;`-joined list, in the verdict's own order.
    assert rows[successor]["Supersedes"] == "WI-005;WI-006;WI-007"


def test_one_row_split_across_three_successors_repoints_to_all_three(tmp_path, capsys):
    """The topology the live 2026-09-02 restructure actually minted, which the
    one-successor guard above cannot see: ONE absorbed row split across THREE
    successors.

    The dependent must end holding the UNION — the work it was waiting for now
    lives in three places, so waiting on one of them is waiting on a third of
    the contract while the rest sits unblocked. The verdict is therefore
    resolved set-against-set, ONE write per dependent, and the message names
    every successor rather than announcing three separate re-points.

    Three controls make that assertion mean something. A dependent of a row
    nobody absorbed is untouched. A SUCCESSOR is not a dependent even when its
    own `needs` hard-names the absorbed row — re-pointing that edge would hand
    the row a wait on ITSELF that nothing can ever clear and no validator
    reports. And a row that names a successor for its OWN reasons gains
    nothing: "names a sibling" is not evidence of a rewritten edge."""
    root = tmp_path
    write_spec(root, "queued", "WI-005", slug="absorbed", specref="seed.txt", needs=[])
    write_spec(
        root, "queued", "WI-010", slug="dependent", specref="seed.txt", needs=["WI-005"]
    )
    write_spec(
        root, "queued", "WI-011", slug="elsewhere", specref="seed.txt", needs=["WI-010"]
    )
    # Names successor 1 on PURPOSE — it never held an edge on the absorbed row.
    write_spec(
        root, "queued", "WI-012", slug="onpurpose", specref="seed.txt", needs=["WI-101"]
    )
    for successor in ("WI-101", "WI-102", "WI-103"):
        write_spec(
            root,
            "queued",
            successor,
            slug="successor",
            specref="seed.txt",
            # The successor itself still hard-names what it absorbed, and
            # WI-103 additionally names an earlier SIBLING.
            needs=["WI-005"] if successor != "WI-103" else ["WI-005", "WI-101"],
            supersedes="WI-005",
        )
    intake._apply_supersedes(
        root, [(succ, ["WI-005"]) for succ in ("WI-101", "WI-102", "WI-103")]
    )
    rows = queued_rows(root)
    assert rows["WI-010"]["Predecessors"] == "WI-101;WI-102;WI-103"
    assert rows["WI-011"]["Predecessors"] == "WI-010"
    assert rows["WI-012"]["Predecessors"] == "WI-101"
    # A successor never waits on the row it absorbs: the token is DROPPED, not
    # kept (a hard edge onto a row this close archives is a wait nothing clears)
    # and not replaced (that would be an edge onto itself). WI-103's edge onto
    # its sibling WI-101 is ordering it declared, and stays.
    assert rows["WI-101"]["Predecessors"] == ""
    assert rows["WI-102"]["Predecessors"] == ""
    assert rows["WI-103"]["Predecessors"] == "WI-101"
    # ONE message, naming the whole verdict.
    said = [
        line for line in capsys.readouterr().out.splitlines() if "re-pointed" in line
    ]
    assert said == [
        "intake: re-pointed queued/WI-010-dependent.md's edge(s) "
        "WI-005 -> WI-101;WI-102;WI-103"
    ]


def test_a_dependent_of_two_absorbed_rows_ends_with_the_union(tmp_path):
    """Overlapping verdicts: WI-005 goes to WI-101+WI-102, WI-006 to
    WI-102+WI-103, and one dependent names BOTH absorbed rows.

    The two verdicts are different, so they are two writes — and the second
    reads the first one's file. Each replaces only its OWN absorbed tokens, so
    the dependent ends holding the union of the two successor sets with WI-102,
    which is in both, appearing exactly once."""
    root = tmp_path
    for absorbed in ("WI-005", "WI-006"):
        write_spec(
            root, "queued", absorbed, slug="absorbed", specref="seed.txt", needs=[]
        )
    write_spec(
        root,
        "queued",
        "WI-010",
        slug="dependent",
        specref="seed.txt",
        needs=["WI-005", "WI-006"],
    )
    for successor, absorbed in (
        ("WI-101", ["WI-005"]),
        ("WI-102", ["WI-005", "WI-006"]),
        ("WI-103", ["WI-006"]),
    ):
        write_spec(
            root,
            "queued",
            successor,
            slug="successor",
            specref="seed.txt",
            needs=[],
            supersedes=";".join(absorbed),
        )
    intake._apply_supersedes(
        root,
        [
            ("WI-101", ["WI-005"]),
            ("WI-102", ["WI-005", "WI-006"]),
            ("WI-103", ["WI-006"]),
        ],
    )
    assert queued_rows(root)["WI-010"]["Predecessors"] == "WI-101;WI-102;WI-103"


def test_the_mint_handles_new_successors_across_multiple_repoint_groups(tmp_path):
    """Preflight and apply agree when apply also sees canonical new rows."""
    root = git_repo(tmp_path)
    write_sr(root)
    for absorbed in ("WI-005", "WI-006"):
        write_spec(root, "partial", absorbed, slug="returned")
    write_spec(
        root,
        "queued",
        "WI-010",
        slug="dependent",
        specref="seed.txt",
        needs=["WI-005", "WI-006"],
    )
    dispositions = """
## Deliverable

Adjudicated: two returned rows continue across three successors.

## Dispositions

```toml
title = "First WI-005 successor"
supersedes = "WI-005"
needs = ["WI-005"]
```

```toml
title = "Shared successor"
supersedes = ["WI-005", "WI-006"]
needs = ["WI-005", "WI-006"]
```

```toml
title = "Last WI-006 successor"
supersedes = "WI-006"
needs = ["WI-006"]
```
"""
    write_spec(
        root,
        "complete",
        "WI-020",
        slug="adjudicate",
        safety_class="adjudication",
        body=dispositions,
    )
    _commit(root, "setup", when=T_CODE)

    minted, refusal = intake.intake_after_merge(
        root, _rev(root), _rev(root), {"WI-020": "merged"}, "wi-020"
    )

    assert refusal is None, refusal
    successors = [wi_id for wi_id, _rel in minted]
    assert successors == ["WI-021", "WI-022", "WI-023"]
    rows = queued_rows(root)
    assert rows["WI-010"]["Predecessors"] == ";".join(successors)
    assert [rows[wi_id]["Predecessors"] for wi_id in successors] == ["", "", ""]


def test_a_one_id_supersedes_string_is_unchanged_by_the_list_form():
    """The string spelling every disposition writes keeps its exact behaviour —
    one id in, one id in the cell, no list bracket anywhere. The two shapes meet
    in `supersedes_ids` and are indistinguishable after it."""
    one = intake._draft_row(
        "WI-999", {"title": "s", "supersedes": "WI-521", "kind": "ordinary"}
    )
    listed = intake._draft_row(
        "WI-999", {"title": "s", "supersedes": ["WI-521"], "kind": "ordinary"}
    )
    assert one["Supersedes"] == listed["Supersedes"] == "WI-521"
    assert intake.supersedes_ids("WI-521") == ["WI-521"]
    # The WRITER's own form round-trips through the reader: `_draft_row` joins
    # the ids with `;`, and a reader that took that cell back as ONE token would
    # hand `_supersedes_refusal` a value it must reject as "not a WI-### id".
    joined = intake._draft_row(
        "WI-997",
        {"title": "s", "supersedes": ["WI-558", "WI-559"], "kind": "ordinary"},
    )["Supersedes"]
    assert joined == "WI-558;WI-559"
    assert intake.supersedes_ids(joined) == ["WI-558", "WI-559"]
    assert intake._supersedes_refusal(joined, "at", {"WI-558", "WI-559"}) is None
    assert intake.supersedes_ids(["WI-1", "WI-2", "WI-1"]) == ["WI-1", "WI-2"]
    assert intake.supersedes_ids(None) == intake.supersedes_ids("") == []
    assert (
        intake._draft_row("WI-998", {"title": "fresh", "kind": "ordinary"})[
            "Supersedes"
        ]
        == ""
    )


def test_a_supersedes_naming_a_non_wi_token_or_a_dead_row_refuses(tmp_path):
    """Both halves of the lineage refusal. A token that is not a `WI-###` id
    matches no dependent's `needs`, so the re-point is a silent no-op; an id
    that is no live row means the verdict named a row that does not exist, and
    for a CONSOLIDATION that leaves one of the rows it meant to absorb queued
    beside its own successor. Shape is refused where the block is parsed;
    liveness at the mint, which is the rung that holds the registry."""
    at = "docs/work/complete/WI-020-x.md: ## Dispositions block 1"
    shape = intake._draft_refusal(
        {"title": "s", "supersedes": ["WI-005", "the other one"]}, at.split(":")[0], 1
    )
    assert shape is not None and "WI-### id" in shape and "the other one" in shape
    # The same list, all WI-shaped, passes the shape rung...
    assert (
        intake._draft_refusal(
            {"title": "s", "supersedes": ["WI-005", "WI-6"]}, at.split(":")[0], 1
        )
        is None
    )
    # ...and is refused at the mint when one of them is no live row.
    live = intake._mint_shape_refusal(
        {"title": "s", "supersedes": ["WI-005", "WI-006"]},
        "intake at merge of wi-020",
        {"WI-005"},
    )
    assert live is not None and "WI-006" in live and "no live registry row" in live
    assert (
        intake._mint_shape_refusal(
            {"title": "s", "supersedes": ["WI-005", "WI-006"]},
            "intake at merge of wi-020",
            {"WI-005", "WI-006"},
        )
        is None
    )
    # With no registry to read, liveness is not asserted — shape still is.
    assert (
        intake._mint_shape_refusal({"title": "s", "supersedes": ["WI-005"]}, "x")
        is None
    )
    assert intake._mint_shape_refusal({"title": "s", "supersedes": ["nope"]}, "x")


def test_the_authoring_boundary_refuses_a_joined_supersedes_string():
    """The hand-authored `## Dispositions` grammar is the DOCUMENTED one: a
    string names exactly one id, several ids are a TOML list.

    `supersedes_ids` splits on `;` so the cell `_draft_row` WRITES round-trips
    through the reader that refuses it — a machine tolerance. Read at the
    authoring boundary it would silently bless a third spelling beside the two
    `prompts/adjudicate-disposition.template.md` documents, and a grammar with
    an undocumented form is one nobody can check a block against."""
    where = "docs/work/complete/WI-020-x.md"
    joined = intake._draft_refusal(
        {"title": "s", "supersedes": "WI-558;WI-559"}, where, 1
    )
    assert joined is not None and "exactly ONE" in joined and "TOML list" in joined
    comma = intake._draft_refusal({"title": "s", "supersedes": "WI-1, WI-2"}, where, 1)
    assert comma is not None and "exactly ONE" in comma
    # The two documented spellings are untouched.
    assert (
        intake._draft_refusal({"title": "s", "supersedes": "WI-558"}, where, 1) is None
    )
    assert (
        intake._draft_refusal(
            {"title": "s", "supersedes": ["WI-558", "WI-559"]}, where, 1
        )
        is None
    )
    # And a whole block goes the same way, through the real parser.
    _drafts, refusal = intake.parse_dispositions(
        'x\n## Dispositions\n\n```toml\ntitle = "s"\nsupersedes = "WI-558;WI-559"\n```\n',
        where,
    )
    assert refusal is not None and "exactly ONE" in refusal


def test_superseding_an_already_restructured_row_refuses_at_the_mint():
    """Lineage does not CHAIN. A row that is already `restructured` was absorbed
    by somebody else, and continuing it would build A -> B -> C: a reader
    following A's permanent record lands on a second archived row instead of on
    the live thread. The validator refuses to RECORD that shape
    (`_restructured_lineage_findings`); this is the same rule at the authoring
    boundary, where the mint holds the registry that can tell."""
    absorbed = {"WI-005"}
    chained = intake._mint_shape_refusal(
        {"title": "s", "supersedes": ["WI-005"]},
        "intake at merge of wi-020",
        {"WI-005", "WI-006"},
        absorbed,
    )
    assert chained is not None and "ALREADY restructured" in chained
    # A live row, and every other terminal, still passes.
    assert (
        intake._mint_shape_refusal(
            {"title": "s", "supersedes": ["WI-006"]},
            "intake at merge of wi-020",
            {"WI-005", "WI-006"},
            absorbed,
        )
        is None
    )


def test_a_frontmatter_supersedes_list_reads_back_as_the_joined_cell(tmp_path):
    """The read side of the two spellings (restructure plan §1.5): a spec whose
    frontmatter writes `supersedes` as a TOML LIST reads as the `;`-joined cell,
    through the shipped loader AND through the converter — one cell shape, so no
    reader downstream learns a second one. A bare string still reads verbatim."""
    write_spec(
        root := git_repo(tmp_path),
        "queued",
        "WI-030",
        slug="listed",
        supersedes=["WI-005", "WI-006"],
    )
    write_spec(root, "queued", "WI-031", slug="stringy", supersedes="WI-007")
    acommon = load_script("agent_common")
    rows = {r["WI-ID"]: r for r in acommon.read_spec_rows(root / "docs" / "work")}
    assert rows["WI-030"]["Supersedes"] == "WI-005;WI-006"
    assert rows["WI-031"]["Supersedes"] == "WI-007"
    listed = (root / "docs/work/queued/WI-030-listed.md").read_text(encoding="utf-8")
    parsed, _order = wi_convert.parse_spec(listed, "queued/WI-030-listed.md")
    assert parsed["Supersedes"] == "WI-005;WI-006"
    # And a list of NON-strings is still refused, the same as a bare non-string:
    # the tolerance is for the shape, never for what is inside it.
    with pytest.raises(wi_convert.ConvertError):
        wi_convert.parse_spec(
            listed.replace('supersedes = ["WI-005", "WI-006"]', "supersedes = [1, 2]"),
            "queued/WI-030-listed.md",
        )


def _adjudicated_early_close(root, outcome, brief):
    """A merged adjudication row judging an `outcome` (partial/cancelled) close
    that queued NO successor. It models the SELF-close reality: specref is
    CLEARED (the row already moved itself to complete/ following the close
    ritual), so the durable "dispose:" title prefix — not `brief`, not specref —
    is what the refusal invariant reads. `brief=""` models the cancelled arm,
    which is brief-LESS by design and which the old `brief`-only guard missed."""
    write_sr(root)
    kw = {
        "safety_class": "adjudication",
        "title": "dispose: the {} close of WI-005".format(outcome),
        "specref": "",  # the self-close CLEARS specref — the title is the signal
    }
    if brief:
        kw["brief"] = brief
    write_spec(
        root,
        "complete",
        "WI-008",
        slug="adjudicate",
        body="\n## Deliverable\n\nOUTCOME: {} successors=0\n".format(outcome.upper()),
        **kw,
    )
    _commit(root, "merged with no successor", when=T_CODE)


def test_a_disposition_row_with_no_successor_is_refused(tmp_path):
    # OI-70/OI-73 refusal invariant: an adjudication row judging a partial/
    # cancelled close that queues NO successor is refused at the close — an OI
    # alone no longer discharges it, and there is no third exit. The merge
    # stands; the mint refuses and the run stops for an operator.
    root = git_repo(tmp_path)
    _adjudicated_early_close(root, "partial", brief="disposition")
    before = after = _rev(root)
    minted, refusal = intake.intake_after_merge(
        root, before, after, {"WI-008": "merged"}, "wi-008"
    )
    assert minted == []
    assert refusal is not None and "successor" in refusal


def test_a_cancelled_close_with_no_successor_is_refused_at_merge(tmp_path):
    # The gap REVIEW-A found: a CANCELLED close mints a brief-LESS adjudication
    # row, so the old `brief == "disposition"` merge guard never fired and it
    # merged silently. The outcome its specref names (`cancelled`) is the signal.
    root = git_repo(tmp_path)
    _adjudicated_early_close(root, "cancelled", brief="")
    before = after = _rev(root)
    minted, refusal = intake.intake_after_merge(
        root, before, after, {"WI-008": "merged"}, "wi-008"
    )
    assert minted == []
    assert refusal is not None and "successor" in refusal


# --- WI-969: the mint's lineage corrections, and the sweep trusting the record --
#
# The sweep cases write the merged disposition spec, its `adopted` record
# included, by hand on the fixture: what they judge is what the sweep does
# with a record, and the close that writes one is test_handback's.

_ADOPTING_TITLE = "dispose: the close recorded at docs/handbacks/WI-005-wi-005.md - x"

_DRAFTED_TITLE = "Continue WI-005 by another route"
_DRAFTED = (
    '```toml\ntitle = "{}"\n'
    'workstream = "scripts"\nbuildtier = "medium"\nsupersedes = "WI-005"\n```\n\n'
).format(_DRAFTED_TITLE)
_ADOPTS = '```toml\nadopts = "WI-020"\n```\n'


def _adopted_lineage(
    root, adopted_state="queued", drafts="", adopts=True, record=True, land=True
):
    """WI-005 closed partial, WI-020 filed by hand superseding it, and WI-021
    hard-needing WI-005, committed as `before`; then the disposition row
    WI-008 lands in `complete/` adopting WI-020 (beside any `drafts`; with
    `adopts=False`, the drafts alone), its `adopted` record `record` (True:
    `["WI-020"]` when it adopts, none otherwise; None: no record; else the
    cell's value as written), committed as `after` (with `land=False`,
    written but never committed). Returns `(before, after)`."""
    write_sr(root)
    write_spec(
        root, "partial", "WI-005", slug="returned", body="\n## Deliverable\n\nx\n"
    )
    write_spec(root, adopted_state, "WI-020", slug="successor", supersedes="WI-005")
    write_spec(
        root, "queued", "WI-021", slug="waiter", specref="seed.txt", needs=["WI-005"]
    )
    _commit(root, "the successor is filed by hand", when=T_CODE)
    before = _rev(root)
    if record is True:
        record = ["WI-020"] if adopts else None
    cells = {} if record is None else {"adopted": record}
    write_spec(
        root,
        "complete",
        "WI-008",
        slug="adjudicate",
        safety_class="adjudication",
        title=_ADOPTING_TITLE,
        specref="",
        body="\n## Deliverable\n\nRuled.\n\n## Dispositions\n\n"
        + drafts
        + (_ADOPTS if adopts else ""),
        **cells,
    )
    if land:
        _commit(root, "the disposition merges, adopting WI-020", when=T_CODE)
    return before, _rev(root)


def _merge_sweep(root, before, after):
    return intake.intake_after_merge(
        root, before, after, {"WI-008": "merged"}, "wi-008"
    )


@pytest.mark.parametrize(
    "adopts",
    [
        pytest.param(True, id="mixed"),
        pytest.param(False, id="drafts-only"),
    ],
)
def test_a_replay_re_points_a_late_dependent_to_the_full_successor_set(
    tmp_path, adopts
):
    """Implements: TC-147"""
    # The first sweep consumes the disposition; a dependent filed AFTER it
    # still needs the disposed WI-005; a bare sweep replays the disposition
    # and must re-point that dependent to the WHOLE successor set - the draft
    # the first sweep minted (title dedup skips only its allocation) beside
    # any adoption - never to a subset of it.
    root = git_repo(tmp_path)
    before, after = _adopted_lineage(root, drafts=_DRAFTED, adopts=adopts)
    minted, refusal = _merge_sweep(root, before, after)
    assert refusal is None, refusal
    assert len(minted) == 1
    full = ";".join([minted[0][0]] + (["WI-020"] if adopts else []))
    assert queued_rows(root)["WI-021"]["Predecessors"] == full
    write_spec(
        root, "queued", "WI-030", slug="late", specref="seed.txt", needs=["WI-005"]
    )
    _commit(root, "a late dependent of WI-005 is filed", when=T_CODE)
    assert _sweep(root) == 0
    assert queued_rows(root)["WI-030"]["Predecessors"] == full
    assert _git(root, "status", "--porcelain").strip() == ""  # committed
    # ...and the replay is idempotent on a dependent it already re-pointed.
    head = _rev(root)
    assert _sweep(root) == 0
    assert _rev(root) == head
    assert queued_rows(root)["WI-030"]["Predecessors"] == full


def _title_collision(root, *colliders):
    """`_adopted_lineage`'s drafts-only disposition (drafting `_DRAFTED_TITLE`
    with `supersedes = "WI-005"`), where `before` already holds each collider
    row `(id, supersedes)` under that exact title, plus WI-042 also
    superseding WI-009 and WI-041 needing WI-009. Returns `(before, after)`."""
    write_spec(root, "partial", "WI-009", slug="other", body="\n## Deliverable\n\nx\n")
    for wid, supersedes in colliders:
        write_spec(
            root,
            "queued",
            wid,
            slug="collide",
            supersedes=supersedes,
            title=_DRAFTED_TITLE,
        )
    write_spec(root, "queued", "WI-042", slug="sibling", supersedes="WI-009")
    write_spec(
        root, "queued", "WI-041", slug="waiter9", specref="seed.txt", needs=["WI-009"]
    )
    return _adopted_lineage(root, drafts=_DRAFTED, adopts=False)


@pytest.mark.parametrize(
    "colliders",
    [[("WI-040", "WI-009")], [("WI-040", "WI-005"), ("WI-043", "WI-005")]],
    ids=["other-lineage", "duplicate-title"],
)
def test_a_title_match_off_the_drafts_lineage_refuses_the_mint(tmp_path, colliders):
    """Implements: TC-147"""
    # A registry row is the draft's earlier mint only when it is the ONE row
    # with that title AND records the draft's own `supersedes`. A same-title
    # row of another lineage, or two rows with the title, refuses the whole
    # mint before any write, naming the rows; the unrelated waiter WI-041 and
    # the disposed row's waiter WI-021 are untouched.
    root = git_repo(tmp_path)
    before, after = _title_collision(root, *colliders)
    minted, refusal = _merge_sweep(root, before, after)
    assert minted == []
    assert refusal is not None, "a title collision must refuse the mint"
    for wid, _sup in colliders:
        assert wid in refusal, refusal
    assert "nothing minted" in refusal, refusal
    rows = queued_rows(root)
    assert rows["WI-041"]["Predecessors"] == "WI-009"
    assert rows["WI-021"]["Predecessors"] == "WI-005"
    assert _rev(root) == after  # no dependency write committed
    assert _git(root, "status", "--porcelain").strip() == ""


def test_a_drafts_title_match_on_its_own_lineage_stays_standing(tmp_path):
    """Implements: TC-147"""
    # ...while the ONE same-title row recording the draft's `supersedes` is its
    # earlier mint: no id is allocated, and it is the successor the disposed
    # row's dependents are re-pointed to.
    root = git_repo(tmp_path)
    before, after = _title_collision(root, ("WI-040", "WI-005"))
    minted, refusal = _merge_sweep(root, before, after)
    assert refusal is None, refusal
    assert minted == []
    rows = queued_rows(root)
    assert rows["WI-021"]["Predecessors"] == "WI-040"
    assert rows["WI-041"]["Predecessors"] == "WI-009"


def test_a_replay_with_nothing_left_to_re_point_commits_nothing(tmp_path):
    """A replay whose re-point has nothing left to change writes nothing and
    commits nothing: the pin P8's adoption-only replays lean on.

    A characterization (passing at trunk for drafts). Adequacy witness: a
    replay that committed its bookkeeping, or rewrote an already re-pointed
    `needs` line, whether or not anything changed would move HEAD here.

    Implements: TC-147
    """
    root = git_repo(tmp_path)
    before, after = _adopted_lineage(root, drafts=_DRAFTED, adopts=False)
    minted, refusal = _merge_sweep(root, before, after)
    assert refusal is None, refusal
    assert len(minted) == 1
    head = _rev(root)
    assert _sweep(root) == 0
    assert _rev(root) == head
    assert _git(root, "status", "--porcelain").strip() == ""


def test_a_recorded_adoption_re_points_a_dependents_needs(tmp_path):
    """Implements: TC-147, TC-360"""
    # The record joins the one lineage operation, so WI-021's hard edge on the
    # partial WI-005 moves to the adopted WI-020, as for a drafted successor.
    root = git_repo(tmp_path)
    before, after = _adopted_lineage(root)
    minted, refusal = _merge_sweep(root, before, after)
    assert refusal is None, refusal
    assert minted == []  # re-pointed without allocating an id
    assert queued_rows(root)["WI-021"]["Predecessors"] == "WI-020"
    assert _git(root, "status", "--porcelain").strip() == ""  # committed


def test_drafts_and_adoptions_together_hold_the_full_successor_set(tmp_path):
    """Implements: TC-147"""
    root = git_repo(tmp_path)
    before, after = _adopted_lineage(root, drafts=_DRAFTED)
    minted, refusal = _merge_sweep(root, before, after)
    assert refusal is None, refusal
    assert len(minted) == 1
    rows = queued_rows(root)
    assert rows["WI-021"]["Predecessors"] == "{};WI-020".format(minted[0][0])


def _move_spec(root, wi_id, slug, src, dst):
    """Move `wi_id`'s spec from state folder `src` to `dst`, bytes intact."""
    old = root / "docs" / "work" / src / "{}-{}.md".format(wi_id, slug)
    new = root / "docs" / "work" / dst / "{}-{}.md".format(wi_id, slug)
    new.parent.mkdir(parents=True, exist_ok=True)
    new.write_bytes(old.read_bytes())
    old.unlink()


def _all_wi_ids(root):
    """Every spec row's WI id, in any state folder."""
    acommon = load_script("agent_common")
    return {r["WI-ID"] for r in acommon.read_spec_rows(root / "docs" / "work")}


def test_a_consumed_adoption_replays_after_its_successor_completes(tmp_path):
    """Implements: TC-360"""
    # The merge's sweep consumes the adoption while WI-020 is open; WI-020 then
    # completes, and only AFTER that does a dependent of the disposed WI-005
    # appear (WI-030). A bare sweep must still replay the record and re-point
    # WI-030 to WI-020, minting nothing: the record binds to the close, and
    # the successor's later state is never re-read.
    root = git_repo(tmp_path)
    before, after = _adopted_lineage(root)
    minted, refusal = _merge_sweep(root, before, after)
    assert refusal is None, refusal
    assert minted == []
    assert queued_rows(root)["WI-021"]["Predecessors"] == "WI-020"
    _move_spec(root, "WI-020", "successor", "queued", "complete")
    _commit(root, "WI-020 completes", when=T_LATER)
    write_spec(
        root, "queued", "WI-030", slug="late", specref="seed.txt", needs=["WI-005"]
    )
    _commit(root, "a late dependent of WI-005 is filed", when=T_LATER)
    ids = _all_wi_ids(root)
    head = _rev(root)
    assert _sweep(root) == 0
    rows = queued_rows(root)
    assert rows["WI-030"]["Predecessors"] == "WI-020"
    assert rows["WI-021"]["Predecessors"] == "WI-020"
    # Nothing is minted for the disposed lineage: the only new row is the
    # clean-close spot check WI-020's own completion draws (a separate trigger).
    new = _all_wi_ids(root) - ids
    assert all(
        rows[n]["Title"].startswith("spot-check the clean close of WI-020") for n in new
    ), [rows[n]["Title"] for n in new]
    assert _rev(root) != head  # the re-point is committed...
    assert _git(root, "status", "--porcelain").strip() == ""
    head = _rev(root)
    assert _sweep(root) == 0  # ...and a second replay has nothing left to do
    assert _rev(root) == head


def test_a_shallow_clone_sweeps_a_recorded_adoption(tmp_path):
    """Implements: TC-360"""
    # The sweep reads the record and no git history, so a depth-1 clone of the
    # landed fixture re-points the dependent exactly as the full history does.
    (tmp_path / "src").mkdir()
    src = git_repo(tmp_path / "src")
    _adopted_lineage(src)
    clone = tmp_path / "clone"
    _git(
        tmp_path,
        "clone",
        "-q",
        "-c",
        "core.autocrlf=false",
        "--depth",
        "1",
        src.as_uri(),
        str(clone),
    )
    assert _git(clone, "rev-parse", "--is-shallow-repository").strip() == "true"
    pin_autocrlf(clone)
    hooks_on(clone)
    _git(clone, "config", "user.email", "t@example.com")
    _git(clone, "config", "user.name", "T")
    _git(clone, "config", "commit.gpgsign", "false")
    assert _sweep(clone) == 0
    assert queued_rows(clone)["WI-021"]["Predecessors"] == "WI-020"
    assert _git(clone, "status", "--porcelain").strip() == ""


@pytest.mark.parametrize(
    "drafts,adopts,record",
    [
        ("", True, None),
        (_DRAFTED, False, ["WI-020"]),
        ("", True, ["WI-022"]),
        ("", True, "WI-020"),
    ],
    ids=["request-no-record", "record-no-request", "differing", "malformed-record"],
)
def test_the_sweep_refuses_a_request_and_record_mismatch(
    tmp_path, drafts, adopts, record
):
    """Implements: TC-360"""
    root = git_repo(tmp_path)
    before, after = _adopted_lineage(root, drafts=drafts, adopts=adopts, record=record)
    minted, refusal = _merge_sweep(root, before, after)
    assert refusal is not None and "adopted" in refusal, refusal
    assert minted == []
    assert _rev(root) == after  # no bookkeeping commit
    assert queued_rows(root)["WI-021"]["Predecessors"] == "WI-005"
    assert _git(root, "status", "--porcelain").strip() == ""


def test_an_unreadable_merged_adjudication_spec_refuses_the_sweep(tmp_path):
    """Implements: TC-360"""
    # It used to be skipped, and a skipped early close vanishes without a
    # successor: the merge stands and the sweep says why.
    root = git_repo(tmp_path)
    write_sr(root)
    path = root / "docs" / "work" / "complete" / "WI-008-adjudicate.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("+++\nid = \n+++\n", encoding="utf-8", newline="\n")
    _commit(root, "merged an unreadable spec", when=T_CODE)
    before = after = _rev(root)
    minted, refusal = _merge_sweep(root, before, after)
    assert minted == []
    assert refusal is not None and "cannot be read" in refusal, refusal


@pytest.mark.parametrize(
    "drafts,adopts,tail",
    [
        ("", True, '```toml\nadopts = "WI-021"\n\nprose\n'),
        (_DRAFTED, False, '```toml\ntitle = "the lost draft"\n\nprose\n'),
    ],
    ids=["adoption", "draft"],
)
def test_a_valid_block_then_an_unclosed_one_refuses_the_sweep(
    tmp_path, drafts, adopts, tail
):
    """Implements: TC-360"""
    root = git_repo(tmp_path)
    before, _after = _adopted_lineage(root, drafts=drafts, adopts=adopts, land=False)
    spec = root / "docs" / "work" / "complete" / "WI-008-adjudicate.md"
    spec.write_text(
        spec.read_text(encoding="utf-8") + "\n" + tail, encoding="utf-8", newline="\n"
    )
    _commit(root, "the disposition merges with an unclosed block", when=T_CODE)
    after = _rev(root)
    minted, refusal = _merge_sweep(root, before, after)
    assert refusal is not None and "fence" in refusal.lower(), refusal
    assert minted == []
    assert queued_rows(root)["WI-021"]["Predecessors"] == "WI-005"


@pytest.mark.parametrize(
    "tail",
    [
        ' ```toml\nadopts = "WI-031"\n\nunfinished successor\n',
        '- also:\n  ```toml\n  adopts = "WI-031"\n  ```\n',
    ],
    ids=["indented-unclosed", "indented-complete"],
)
def test_a_valid_adoption_then_an_indented_block_refuses_the_sweep(tmp_path, tail):
    """Implements: TC-360"""
    # The recorded adoption is valid; a second block off column zero is a
    # fence the section refuses by name, so nothing re-points to a subset.
    root = git_repo(tmp_path)
    before, _after = _adopted_lineage(root, land=False)
    spec = root / "docs" / "work" / "complete" / "WI-008-adjudicate.md"
    spec.write_text(
        spec.read_text(encoding="utf-8") + "\n" + tail, encoding="utf-8", newline="\n"
    )
    _commit(root, "the disposition merges with an indented block", when=T_CODE)
    minted, refusal = _merge_sweep(root, before, _rev(root))
    assert refusal is not None and "not start at column zero" in refusal, refusal
    assert minted == []
    assert queued_rows(root)["WI-021"]["Predecessors"] == "WI-005"


def test_a_successor_done_when_verdict_with_an_unclosed_block_is_refused(tmp_path):
    """Implements: TC-360"""
    # A SUCCESSOR Done-when verdict's own section reads through the same
    # parser, so its unpaired fence is refused there too, never dropped.
    root = git_repo(tmp_path)
    rel = "docs/reviews/wi-008/001-ADJUDICATE-abc1234.md"
    verdict = root / rel
    verdict.parent.mkdir(parents=True, exist_ok=True)
    verdict.write_text(
        "DONE-WHEN: SUCCESSOR changes=2 digest=abc\n\n## Dispositions\n\n"
        '```toml\ntitle = "Render the widget"\n```\n\nIts scope.\n\n'
        '```toml\ntitle = "The lost half"\n\nmore prose\n',
        encoding="utf-8",
        newline="\n",
    )
    _commit(root, "the verdict", when=T_CODE)
    drafts, refusal = intake._successor_drafts(root, _rev(root), ("SUCCESSOR", rel))
    assert refusal is not None and "fence" in refusal.lower(), refusal
    assert drafts == []


def write_open_items(root):
    """A minimal TOML open-items registry — the carrier the OI mint appends to."""
    path = root / "docs" / "requirements" / "open-items.toml"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("# open-items registry\n", encoding="utf-8", newline="\n")
    return path


# The operator's whole card, as the adjudicator authors it: the four cells a
# hand-filed pending row carries, multi-line and quote-bearing so "verbatim" is
# tested on the shapes a real brief has, not on one tidy sentence.
_BRIEF = {
    "one_line": 'Does the retention window include partial closes? Recommend (a): "yes".',
    "blast_radius": "- choosing (a): none.\n- deferring: the successor waits.",
    "options": (
        "- (a) INCLUDE. FOR: one rule. AGAINST: a longer window.\n"
        "- (b) EXCLUDE. FOR: shorter. AGAINST: a second rule."
    ),
    "recommendation": "(a).\n\n- the deciding reason: one rule, not two.",
}

# The typed table closes the block: after a `[table]` header every key belongs
# to the table, so it is the block's LAST part.
_OPEN_ITEM_TABLE = "\n[open_item]\n" + "".join(
    "{} = {}\n".format(key, wi_convert.toml_string(text))
    for key, text in _BRIEF.items()
)

_OPERATOR_OWED_HEAD = """
## Deliverable

Adjudicated: the remaining question is the operator's to answer.

## Dispositions

```toml
title = "Continue once the operator rules the boundary"
workstream = "scripts"
buildtier = "medium"
supersedes = "WI-005"
"""

_OPERATOR_OWED = _OPERATOR_OWED_HEAD + _OPEN_ITEM_TABLE + "```\n"


def test_the_close_mints_a_pending_oi_that_gates_the_successor(tmp_path):
    # WI-790: a handback disposition with an `[open_item]` table yields a
    # queued, blocked row citing the new item in its `needs` - the successor is
    # the item's placeholder on the queue - and the open item carries no
    # pointer back. Given no specref, the mint points the row at the item's own
    # registry record, which R-E resolves.
    root = git_repo(tmp_path)
    write_sr(root)
    write_open_items(root)
    write_spec(
        root, "partial", "WI-005", slug="returned", body="\n## Deliverable\n\nstopped\n"
    )
    write_spec(
        root,
        "complete",
        "WI-008",
        slug="adjudicate",
        safety_class="adjudication",
        body=_OPERATOR_OWED,
    )
    _commit(root, "setup", when=T_CODE)
    before = after = _rev(root)
    minted, refusal = intake.intake_after_merge(
        root, before, after, {"WI-008": "merged"}, "wi-008"
    )
    assert refusal is None, refusal
    assert len(minted) == 1
    successor = minted[0][0]
    rows = queued_rows(root)
    oi_rows = intake.spine_carrier.load(root / intake.OPEN_ITEMS_REL, "OI-ID")
    (oi,) = oi_rows
    assert oi["Status"] == "pending" and not oi.get("WI-Refs")
    assert rows[successor]["Predecessors"] == oi["OI-ID"]
    # This draft's own specref is kept; a successor drafted without a real
    # specref gets the item's registry record instead (A6).
    assert rows[successor]["SpecRef"] == "docs/work/complete/WI-008-adjudicate.md"
    sched = load_script("schedule")
    records = {
        r["id"]: r
        for r in sched.evaluate(sched._load(root), oi_status=sched.load_oi_status(root))
    }
    assert records[successor]["status"] == "queued"
    assert records[successor]["disposition"] == "blocked"
    assert "blocked:open-item-pending:" + oi["OI-ID"] in records[successor]["reasons"]
    ct = load_script("check_trajectory")
    wis = ct.load_wis(ct.read_registry_rows(root / ct.WI_CSV))[0]
    (row,) = [w for w in wis if w["id"] == successor]
    assert ct.specref_findings(root, row) == []
    assert (
        ct.uncited_open_item_findings(root, ct.read_registry_rows(root / ct.WI_CSV))
        == []
    )
    bare, refusal = intake._inject_open_item(
        root, {"title": "t", "open_item": dict(_BRIEF)}, "WI-099"
    )
    assert refusal is None
    assert bare["specref"] == "docs/requirements/open-items.toml#" + bare["needs"][-1]


def test_the_minted_open_item_carries_the_adjudicators_brief_verbatim(tmp_path):
    # The thin card made unrepresentable: the minted row is field-identical in
    # shape to a hand-filed pending row (one_line, decision, blast_radius,
    # options, recommendation) and every authored cell lands byte-for-byte, so
    # gen_open_items renders it with no special case. Before the typed table
    # the mint wrote title/status/raised/one_line/wi_refs only, and OI-77 and
    # OI-78 reached the operator as a bare question.
    root = git_repo(tmp_path)
    write_sr(root)
    registry = write_open_items(root)
    write_spec(
        root, "partial", "WI-005", slug="returned", body="\n## Deliverable\n\nstopped\n"
    )
    write_spec(
        root,
        "complete",
        "WI-008",
        slug="adjudicate",
        safety_class="adjudication",
        body=_OPERATOR_OWED,
    )
    _commit(root, "setup", when=T_CODE)
    before = after = _rev(root)
    minted, refusal = intake.intake_after_merge(
        root, before, after, {"WI-008": "merged"}, "wi-008"
    )
    assert refusal is None, refusal
    successor = minted[0][0]
    rows = tomllib.loads(registry.read_text(encoding="utf-8"))["open_item"]
    assert len(rows) == 1
    ((oi_id, row),) = rows.items()
    for cell, text in _BRIEF.items():
        assert row[cell] == text, cell
    # `decision` ("what is being decided") is derived from the one-line, so the
    # row carries every brief cell a hand-filed pending row does.
    assert row["decision"] == _BRIEF["one_line"]
    assert row["status"] == "pending" and "wi_refs" not in row
    # Rendered through the owner surface's own card builder, over the one
    # queue projection: no special case, every cell shown, beside the row
    # that cites it.
    gen = load_script("gen_open_items")
    pend = load_script("pending")
    card = gen._brief_cards(pend.open_item_queue(root))
    assert 'id="{}"'.format(oi_id) in card
    for label in ("One line", "What is being decided", "Blast radius"):
        assert label in card, label
    for label in ("Options", "Recommendation", "Holds"):
        assert label in card, label
    assert successor in card


_WHERE = "docs/work/complete/WI-008-adjudicate.md"


def test_the_bare_scalar_open_item_is_refused_by_name():
    # The retired form: a question where the registry wants a brief. Refused,
    # not tolerated - a thin card must be unrepresentable at the mint rather
    # than caught by a reviewer.
    scalar = (
        _OPERATOR_OWED_HEAD
        + 'open_item = "Does the retention window include partial closes?"\n```\n'
    )
    drafts, refusal = intake.parse_dispositions(scalar, _WHERE)
    assert drafts == []
    assert refusal is not None and "[open_item] table" in refusal
    assert "bare" in refusal
    for cell in _BRIEF:
        assert cell in refusal, cell
    # The mint's own rung refuses the same shape on a DERIVED draft, which no
    # hand-authored block validation ever sees.
    derived = intake._mint_shape_refusal(
        {"title": "s", "open_item": "a bare question?"}, "intake at merge of wi-008"
    )
    assert derived is not None and "[open_item] table" in derived


@pytest.mark.parametrize("cell", sorted(_BRIEF))
@pytest.mark.parametrize("thin", ["missing", "empty"])
def test_an_open_item_table_missing_a_cell_is_refused_by_name(cell, thin):
    brief = dict(_BRIEF)
    if thin == "missing":
        del brief[cell]
    else:
        brief[cell] = "   "
    table = "\n[open_item]\n" + "".join(
        "{} = {}\n".format(k, wi_convert.toml_string(v)) for k, v in brief.items()
    )
    drafts, refusal = intake.parse_dispositions(
        _OPERATOR_OWED_HEAD + table + "```\n", _WHERE
    )
    assert drafts == []
    assert refusal is not None and "[open_item]" in refusal
    assert cell in refusal, refusal
    derived = intake._mint_shape_refusal(
        {"title": "s", "open_item": brief}, "intake at merge of wi-008"
    )
    assert derived is not None and cell in derived


# Every non-string TOML value type, as authored. Each is truthy, so a
# "non-empty" check alone would pass it and the mint would serialize whatever
# `str` makes of it onto the operator's card.
_NON_STRING_TOML = {
    "integer": "7",
    "float": "1.5",
    "boolean": "true",
    "array": '["(a)", "(b)"]',
    "table": '{ a = "x" }',
    "date": "2026-09-27",
}


@pytest.mark.parametrize("kind", sorted(_NON_STRING_TOML))
def test_an_open_item_cell_that_is_not_a_string_is_refused_by_name(kind):
    table = "\n[open_item]\n" + "".join(
        "{} = {}\n".format(
            key,
            _NON_STRING_TOML[kind]
            if key == "options"
            else wi_convert.toml_string(text),
        )
        for key, text in _BRIEF.items()
    )
    drafts, refusal = intake.parse_dispositions(
        _OPERATOR_OWED_HEAD + table + "```\n", _WHERE
    )
    assert drafts == []
    assert refusal is not None and "not strings" in refusal
    assert "options" in refusal and "blast_radius" not in refusal, refusal


def test_a_non_string_cell_mints_nothing_and_renders_nothing(tmp_path):
    # Through the whole path: the merge's mint refuses by cell name, the
    # registry is byte-identical, and the operator's surface has no card to draw.
    root = git_repo(tmp_path)
    write_sr(root)
    registry = write_open_items(root)
    before_bytes = registry.read_bytes()
    body = _OPERATOR_OWED.replace(
        "options = " + wi_convert.toml_string(_BRIEF["options"]), "options = 7"
    )
    assert "options = 7" in body
    write_spec(
        root, "partial", "WI-005", slug="returned", body="\n## Deliverable\n\nstopped\n"
    )
    write_spec(
        root,
        "complete",
        "WI-008",
        slug="adjudicate",
        safety_class="adjudication",
        body=body,
    )
    _commit(root, "setup", when=T_CODE)
    before = after = _rev(root)
    minted, refusal = intake.intake_after_merge(
        root, before, after, {"WI-008": "merged"}, "wi-008"
    )
    assert minted == []
    assert refusal is not None and "options (int)" in refusal, refusal
    assert registry.read_bytes() == before_bytes
    gen = load_script("gen_open_items")
    queue = load_script("pending").open_item_queue(root)
    assert queue["cards"] == [] and queue["uncited"] == []
    assert "No pending decision" in gen._brief_cards(queue)


def test_an_open_item_table_with_an_unknown_cell_is_refused():
    # A typo'd cell is a silently dropped cell on a row minted with nobody
    # watching - refused, exactly as an unknown top-level draft key is.
    table = _OPEN_ITEM_TABLE + 'blast_radus = "typo"\n'
    drafts, refusal = intake.parse_dispositions(
        _OPERATOR_OWED_HEAD + table + "```\n", _WHERE
    )
    assert drafts == [] and refusal is not None and "blast_radus" in refusal


def test_the_typed_open_item_table_is_read_whole():
    drafts, refusal = intake.parse_dispositions(_OPERATOR_OWED, _WHERE)
    assert refusal is None, refusal
    assert len(drafts) == 1 and drafts[0]["open_item"] == _BRIEF
    assert drafts[0]["supersedes"] == "WI-005"


def test_the_oi_mint_refuses_on_a_non_toml_registry(tmp_path):
    # A downstream repo without a TOML open-items registry keeps its
    # hand-authored path rather than getting a malformed row — the mint refuses
    # loudly (all-or-nothing) instead of writing nowhere.
    root = git_repo(tmp_path)
    write_sr(root)  # no open-items registry at all
    # The row the draft supersedes has to EXIST — the mint's lineage rung refuses
    # a `supersedes` naming no live row, and would otherwise pre-empt the
    # open-items refusal this test is about.
    write_spec(
        root, "partial", "WI-005", slug="returned", body="\n## Deliverable\n\nstopped\n"
    )
    write_spec(
        root,
        "complete",
        "WI-008",
        slug="adjudicate",
        safety_class="adjudication",
        body=_OPERATOR_OWED,
    )
    _commit(root, "setup", when=T_CODE)
    before = after = _rev(root)
    minted, refusal = intake.intake_after_merge(
        root, before, after, {"WI-008": "merged"}, "wi-008"
    )
    assert minted == []
    assert refusal is not None and "open-items" in refusal


def test_a_malformed_disposition_block_refuses_and_mints_nothing(tmp_path):
    bad = DISPOSITIONS.replace('title = "Re-verify', '= "Re-verify')
    root = merged_adjudication_repo(tmp_path, body=bad)
    before = after = _rev(root)
    minted, refusal = intake.intake_after_merge(
        root, before, after, {"WI-008": "merged"}, "wi-008"
    )
    assert minted == []
    assert refusal is not None and "Dispositions" in refusal


def test_a_draft_declaring_the_adjudication_kind_is_refused(tmp_path):
    # Deeper review is a drafted follow-up with planmode = dual — NEVER a
    # second adjudication row (the amendment's tier-signals clause).
    bad = DISPOSITIONS.replace('planmode = "dual"', 'safety_class = "adjudication"')
    root = merged_adjudication_repo(tmp_path, body=bad)
    before = after = _rev(root)
    minted, refusal = intake.intake_after_merge(
        root, before, after, {"WI-008": "merged"}, "wi-008"
    )
    assert minted == []
    assert refusal is not None and "adjudication" in refusal


# --- the context block (WI-388 clause 4): pure registry joins ------------------


def context_repo(tmp_path):
    """A repo whose registries hold one of EVERY join the context block makes:
    a cancelled precedent with its reason, a pending OI naming kin, the LLR/TC
    code map (the design row's file read from its `Implements:` tag), a
    component knowledge pack and an IF seam of the component the design row is
    placed in (its case names IF-001, which CMP-001 owns), and a review record
    of the precedent row."""
    root = git_repo(tmp_path)
    req = root / "docs" / "requirements"
    req.mkdir(parents=True, exist_ok=True)
    write_sr(root)
    (req / "low-level-requirements.csv").write_text(
        LLR_HEADER + 'LLR-001,SR-001,Core,src/widget.py,widget_f,"the detail","why",'
        "TC-001,Accepted,CMP-001,1\n",
        encoding="utf-8",
        newline="\n",
    )
    test_dir = root / "docs" / "test"
    test_dir.mkdir(parents=True, exist_ok=True)
    (test_dir / "test-cases.csv").write_text(
        "TC-ID,Verifies,Level,Method,Tier,Parameters,Expected,Automated,"
        "Evidence,Status,Phase\n"
        "TC-001,SR-001;LLR-001;IF-001,Unit,run it,smoke,,works,Y,tests/test_widget.py,"
        "Accepted,1\n",
        encoding="utf-8",
        newline="\n",
    )
    (req / "components.csv").write_text(
        "CMP-ID,Name,Category,Knowledge,State,SupersededBy,PartOf,Notes\n"
        "CMP-001,Widget core,software,docs/knowledge/widgetry,built,,,\n",
        encoding="utf-8",
        newline="\n",
    )
    # `Owner` and `Channel` are the required endpoint/typing cells since OI-67.
    # The `Contract` column stays because it is the LEGACY cell an adopter's
    # registry still carries, and `_seam_lines` falls back to it when a row
    # states no `Data` — this fixture is the only place that fallback runs.
    (req / "interfaces.csv").write_text(
        "IF-ID,Owner,Consumers,Channel,Contract,Version,"
        "Status,Notes\n"
        'IF-001,CMP-001,CMP-001,cli,"widget CLI: exits 1 on '
        'a bad widget",v1,Accepted,\n',
        encoding="utf-8",
        newline="\n",
    )
    (req / "open-items.csv").write_text(
        "OI-ID,Title,Status,Raised,OneLine,Decision,BlastRadius,Options,"
        "Recommendation,WI-Refs,RuledDate,RulingRef\n"
        "OI-002,widget premise,pending,2026-08-01,is the widget premise still "
        "true,,,,,,,\n"
        # OI-003's historical `wi_refs` names WI-005, but no kin cites it in
        # `needs`: since WI-790 nothing derives a relationship from that cell.
        "OI-003,stale pointer,pending,2026-08-01,a pointer nobody reads,,,,,"
        "WI-005,,\n",
        encoding="utf-8",
        newline="\n",
    )
    (root / "src").mkdir(parents=True, exist_ok=True)
    (root / "src" / "widget.py").write_text(
        "# Implements: LLR-001\n", encoding="utf-8", newline="\n"
    )
    reviews = root / "docs" / "reviews"
    reviews.mkdir(parents=True, exist_ok=True)
    (reviews / "WI-002-REVIEW-A.md").write_text(
        "VERDICT: CHANGES-REQUESTED findings=2\n", encoding="utf-8", newline="\n"
    )
    write_spec(
        root,
        "cancelled",
        "WI-002",
        slug="refuted",
        sr_refs=["SR-001"],
        body=(
            "\n## Deliverable\n\ncancelled: REFUTED - proposed navigation "
            "with no driving necessity\n"
        ),
    )
    write_spec(
        root,
        "queued",
        "WI-005",
        sr_refs=["SR-001"],
        specref="seed.txt",
        needs=["OI-002"],
    )
    _commit(root, "the joined registries", when=T_CODE)
    return root


def test_the_context_block_renders_from_real_joins_in_failure_cost_order(tmp_path):
    root = context_repo(tmp_path)
    acommon = load_script("agent_common")
    rows = acommon.read_spec_rows(root / "docs" / "work")
    row = next(r for r in rows if r["WI-ID"] == "WI-005")
    text = intake.context_block(root, row, rows)
    # Every join present...
    assert "WI-002" in text and "REFUTED" in text  # precedent WITH ITS REASONS
    assert "OI-002" in text  # a pending OI the row cites in `needs` (WI-790)
    assert "OI-003" not in text  # a historical `wi_refs` pointer is read by nothing
    assert "LLR-001" in text and "src/widget.py" in text  # the Implements index
    assert "placed: CMP-001" in text  # derived through IF-001's owner
    assert "tests/test_widget.py" in text  # the TC evidence map
    assert "docs/knowledge/widgetry" in text  # placement -> CMP.Knowledge
    assert "IF-001" in text  # the seams of the placed component
    assert "docs/reviews/WI-002-REVIEW-A.md" in text  # precedent reviews
    # ...in the ruled order (content order by failure cost: the refuted
    # precedent first, premise risk second, then the maps).
    assert (
        text.index("WI-002")
        < text.index("OI-002")
        < text.index("LLR-001")
        < text.index("docs/knowledge/widgetry")
        < text.index("IF-001")
        < text.index("docs/reviews/WI-002-REVIEW-A.md")
    )


def test_an_absorbed_row_is_not_briefed_to_its_successor_as_refuted(tmp_path):
    """The reason the fourth terminal word exists (2026-09-02 restructure plan
    §1.6). `context_block`'s first section tells a later row on the same SRs
    "do not re-propose the refuted" and names each CANCELLED precedent with its
    reason. A consolidation absorbs rows into a successor, so filing an absorbed
    row as `cancelled` would brief the successor against the very scope it was
    minted to carry. The join is keyed on `cancelled` alone, and this is the
    driven proof: same registry, same SRs, one row moved from `cancelled/` to
    `restructured/` — the precedent section goes away."""
    root = context_repo(tmp_path)
    acommon = load_script("agent_common")
    row = next(
        r
        for r in acommon.read_spec_rows(root / "docs" / "work")
        if r["WI-ID"] == "WI-005"
    )
    # The control: as a CANCELLED row, WI-002 is briefed as refuted precedent.
    text = intake.context_block(root, row, None)
    assert "do not re-propose the refuted" in text
    assert "WI-002" in text

    # Re-file the SAME row as restructured — absorbed, not refuted.
    src = root / "docs" / "work" / "cancelled" / "WI-002-refuted.md"
    dest = root / "docs" / "archive" / "work" / "restructured" / "WI-002-refuted.md"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(
        src.read_text(encoding="utf-8").replace(
            "cancelled: REFUTED - proposed navigation with no driving necessity",
            "Restructured into WI-005.",
        ),
        encoding="utf-8",
        newline="\n",
    )
    src.unlink()
    rows = acommon.read_spec_rows(root / "docs" / "work")
    assert {r["WI-ID"]: r["Status"] for r in rows}["WI-002"] == "restructured"
    text = intake.context_block(root, row, rows)
    assert "do not re-propose the refuted" not in text, text
    assert "WI-002 (cancelled)" not in text, text


def test_a_restructured_row_mints_no_disposition(tmp_path):
    """A restructure is not a CLOSE, so it owes no judgement: the verdict that
    absorbed the row has already been made and already named the successor, and
    a disposition over it would ask an adjudicator to re-judge a verdict.
    `_closed_spec`'s directory set is the mechanism — `restructured/` is in no
    caller's set — and the sweep's folder→outcome map does not name it either,
    because it is a terminal STATE and not a lane OUTCOME."""
    root = git_repo(tmp_path)
    write_sr(root)
    path = root / "docs" / "archive" / "work" / "restructured" / "WI-005-absorbed.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        spec_text(
            "WI-005",
            safety_class="ordinary",
            body="\n## Deliverable\n\nRestructured into WI-009.\n",
        ),
        encoding="utf-8",
        newline="\n",
    )
    _commit(root, "the consolidation filed WI-005", when=T_CODE)
    # The early-close arm cannot see it at all...
    assert intake._closed_spec(root, "WI-005") is None
    # ...nor can the clean-close spot check, and the sweep names three folders.
    assert intake._closed_spec(root, "WI-005", dirs=("complete",)) is None
    assert "restructured" not in intake.SWEEP_OUTCOMES
    # ...but the id IS taken: the mint sweeps both roots, so the watermark can
    # never re-issue a number an absorbed row still holds.
    assert intake.next_wi_id(root) == "WI-006"


def test_the_context_block_is_advisory_never_gating(tmp_path):
    # No registries, no git, a half-empty row: the block answers "" or partial
    # text — never a raise. Advisory means the caller cannot be broken by it.
    (tmp_path / "empty").mkdir()
    assert intake.context_block(tmp_path / "empty", {"WI-ID": "WI-001"}) == ""
    assert (
        intake.context_block(tmp_path / "does-not-exist", {}) == ""
    )  # nothing to join


def test_minted_rows_carry_the_context_block(tmp_path):
    # Consumer 1: minted rows have no spec author, so the mint writes the
    # block into the body at mint — the cancelled precedent's REASON included
    # (the measured WI-391 failure mode: re-proposing the refuted).
    root = context_repo(tmp_path)
    write_sr(root, requirement="the AMENDED text")
    before = _rev(root, "HEAD")
    _commit(root, "the merged delta", when=T_CODE + 100)
    minted, refusal = intake.intake_after_merge(root, before, _rev(root), {}, "b")
    assert refusal is None, refusal
    assert len(minted) == 1
    text = (root / minted[0][1]).read_text(encoding="utf-8")
    assert "## Context" in text
    assert "WI-002" in text and "REFUTED" in text


# --- trigger (c): the gap census mints concrete gap-closure rows ---------------


def test_the_census_mints_gap_rows_and_dedupes_on_rerun(tmp_path):
    root = git_repo(tmp_path)
    write_sr(root)
    (root / "docs" / "work" / "queued").mkdir(parents=True)
    census = [
        "SR-001 is not Accepted (Status=Drafted)",
        "SN SN-002 is a draft need (unaccepted)",
    ]
    minted, refusal = intake.mint_gap_rows(root, census)
    assert refusal is None, refusal
    assert len(minted) == 2
    rows = queued_rows(root)
    for wid, _rel in minted:
        assert rows[wid]["SafetyClass"] == "ordinary"
        assert rows[wid]["Title"].startswith("close registry gap:")
    # The dispatcher's ladder re-derives the census every idle tick; an open
    # row per gap means the re-run mints NOTHING (no mint loop).
    again, refusal = intake.mint_gap_rows(root, census)
    assert refusal is None, refusal
    assert again == []


def test_a_row_the_converter_refuses_mints_nothing_and_leaves_the_checkout(
    tmp_path, monkeypatch
):
    """The mint is all or nothing: when the converter refuses its second row,
    the first row, written beside it, is not filed either, no commit is made
    and the checkout is left as it was.

    Implements: TC-145
    """
    root = git_repo(tmp_path)
    write_sr(root)
    (root / "docs" / "work" / "queued").mkdir(parents=True)
    head = _rev(root)
    status = _git(root, "status", "--porcelain")
    real = intake.wi_convert.write_spec_file
    written = []

    def refusing(work_dir, row):
        if written:
            raise intake.wi_convert.ConvertError("a row the converter refuses")
        written.append(row["WI-ID"])
        return real(work_dir, row)

    monkeypatch.setattr(intake.wi_convert, "write_spec_file", refusing)
    census = [
        "SR-001 is not Accepted (Status=Drafted)",
        "SN SN-002 is a draft need (unaccepted)",
    ]
    minted, refusal = intake.mint_gap_rows(root, census)
    assert minted == [] and refusal and "could not write" in refusal, refusal
    assert written, "the first row was written before the second was refused"
    assert _rev(root) == head
    assert queued_rows(root) == {}
    assert _git(root, "status", "--porcelain") == status


# --- the gate-policy arms (ruled decision 2, operator 2026-07-31; §A8) ------------


def _policy_repo(tmp_path, dial):
    """A repo with one Drafted SR, one Accepted SR, one Drafted LLR, and the
    declared acceptance `dial` — the state an adjudication row's cheap
    outcome acts on.

    `dial` IS A `DevStg-*` RUNG SINCE WI-493, not the retired 0-4 ordinal. The
    ordinal would still be READ (the migration window translates it and warns),
    which is exactly why the fixture does not use it: a suite that keeps
    declaring the retired spelling proves the window works and stops proving
    anything about the dial the kit actually ships.

    THE FIXTURE ROWS READ `Drafted` SINCE D-9 STEP 7. They read `Modified`, the
    marker that named "accepted text that has since moved" and the one state
    `_apply_flips` ever moved FROM; the word retired with the step, and a
    fixture carrying it would be driving this repo's writer with a value its own
    integrity floor now refuses. `Drafted` is the live below-`Accepted` value,
    which is what these fixtures need: a located row that is NOT already at the
    value the act writes."""
    root = git_repo(tmp_path)
    req = root / "docs" / "requirements"
    req.mkdir(parents=True, exist_ok=True)
    (req / "system-requirements.csv").write_text(
        SR_HEADER
        + 'SR-001,Adder,SN-001,"the text","why","ac",,C,Test,Drafted\n'
        + 'SR-002,Widget,SN-001,"other text","why","ac",,C,Test,Accepted\n',
        encoding="utf-8",
        newline="\n",
    )
    (req / "low-level-requirements.csv").write_text(
        LLR_HEADER + 'LLR-001,SR-001,Core,src/d.py,f,"the detail","why",TC-001,Drafted,'
        "CMP-001,1\n",
        encoding="utf-8",
        newline="\n",
    )
    _declare_dial(root, dial)
    _commit(root, "the flagged spine + the declared policy", when=T_CODE)
    return root


# The rung `_declare_dial` records, named because both sides of the comparison
# are read against it: a dial AT or BELOW `DevStg-Tests` holds this repo, and a
# dial above it does not.
FIXTURE_STAGE = kit_ladder.STAGE_TESTS


def _declare_dial(root, dial):
    """Declare BOTH halves of SN-029's comparison: the operator-acceptance dial
    in docs/process.toml, and the spine stage the derived record reports.

    The stage is RECORDED rather than derived from a real spine, because what is
    under test here is the COMPARISON — a fixture that had to build a whole spine
    to move one side of it would be testing spine_rules instead.

    THE CARRIER MOVED AT WI-498 SLICE 5, and this fixture had to move with it.
    `agent_common.spine_stage_of` used to scrape `stage=` off a comment line in
    the generated `docs/gate`; it now goes through `kitlib.stage.read_stage`,
    which re-fingerprints the declared derivation inputs on EVERY call and trusts
    a recorded value only on a match. A fixture still writing `docs/gate`
    therefore declared no stage at all: the reader answered None, `operator_holds`
    reads None as OPERATOR-HELD (its documented fail-safe), and both arms of the
    comparison silently collapsed onto the same answer — a below-the-dial test
    passing for the reason a held one does.

    So the record is written to `docs/stage` WITH the current fingerprint, which
    is what puts the reader on its recorded fast path. Only `stage` and
    `fingerprint` are written: `parse` addresses fields BY NAME and leaves an
    absent one absent, so a fixture states what it is declaring and nothing
    else."""
    set_process_key(root, "authority", "operator_accepts_through", dial)
    path = root / kit_stage.STAGE_FILE
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as fh:
        fh.write(
            "# DERIVED STAGE (fixture-written; see tests/test_intake.py)\n"
            "stage = {}\n"
            "fingerprint = {}\n".format(
                FIXTURE_STAGE, kit_stage.fingerprint(root, memo=None)
            )
        )


def test_under_attended_adjudication_recommends_and_never_flips(tmp_path, capsys):
    # Ruled decision 2: under `attended` the flip is a Status change that
    # RECOVERS THE GATE — an acceptance, and acceptance is the operator's act.
    # The helper prepares the brief and touches NOTHING.
    root = _policy_repo(tmp_path, kit_ladder.STAGE_RELEASE)
    before = (root / "docs" / "requirements" / "system-requirements.csv").read_bytes()
    action, flipped, refusal = intake.flip_verified(root, ["SR-001", "LLR-001"])
    assert refusal is None, refusal
    assert action == "recommend"
    assert flipped == []
    out = capsys.readouterr().out
    assert "recommend" in out and "SR-001" in out and "LLR-001" in out
    assert (
        root / "docs" / "requirements" / "system-requirements.csv"
    ).read_bytes() == before


def test_below_the_operator_dial_a_NON_FLIPPABLE_row_is_NAMED_not_skipped(tmp_path):
    """D-9 STEP 7, and this test replaces a capability rather than losing one.

    It used to prove the other arm of ruled decision 2: below the operator's
    acceptance dial a recorded LLM verdict carries acceptance authority, so
    the helper enacted `Modified` -> `Accepted`. Step 7 retired `Modified`, the
    ONE state that act ever moved from, and the guard it left behind — a silent
    `continue` over every other status — resolved into an explicit refusal.

    So what is proved here now is the refusal, at the SAME authority level the
    flip used to run at: a located row this act cannot move is NAMED, with its
    status quoted, and NOTHING is written. Fail-closed matters more than the
    lost arm — the alternative resolutions (write to a `Drafted` row, or
    re-bless a drifted `Accepted` one) are both WIDER than the silent skip they
    would replace, and widening mechanical acceptance authority is an operator
    ruling, not a migration step's to take. The writer's own properties did not
    move with the guard and are proved directly below.

    THE TWO DIALS ARE THE RE-KEYED 0 AND 2 (WI-493): `DevStg-Below` is the
    sentinel that holds nothing, and `DevStg-Arch` is BELOW the fixture's
    recorded `DevStg-Tests`, so neither holds this repo and both reach the
    writer's guard. Driving both is what keeps the arm honest — a single
    `DevStg-Below` case would also pass against a `operator_holds` that had
    collapsed to a constant False.
    """
    for i, dial in enumerate((kit_stage.BELOW, kit_ladder.STAGE_ARCH)):
        (tmp_path / str(i)).mkdir()
        root = _policy_repo(tmp_path / str(i), dial)
        assert ac.operator_holds(root / "docs", ac.spine_stage_of(root)) is False, dial
        sr_csv = root / "docs" / "requirements" / "system-requirements.csv"
        llr_csv = root / "docs" / "requirements" / "low-level-requirements.csv"
        before = (sr_csv.read_bytes(), llr_csv.read_bytes())
        with pytest.raises(SystemExit) as excinfo:
            intake.flip_verified(root, ["SR-001", "LLR-001"])
        msg = str(excinfo.value)
        # The row is NAMED, and so is the status that made it non-flippable.
        assert "LLR-001" in msg and "Drafted" in msg, msg
        assert "Modified" in msg and "step 7" in msg, msg
        # A `Drafted` row owes a FIRST acceptance, so the remedy is a reviewed
        # Status move plus the copy — never `--reaccepts`, which is the remedy
        # for accepted text that drifted. The `--accepts` token it prints must
        # be one the snapshot CLI's own resolver accepts for this registry.
        assert "move its `Status` to `Accepted`" in msg, msg
        assert "--reaccepts" not in msg, msg
        assert _accepts_resolves_to(msg, "low-level-requirements"), msg
        # ...and the refusal wrote nothing: it raises before the write loops.
        assert (sr_csv.read_bytes(), llr_csv.read_bytes()) == before


def _accepts_resolves_to(text, stem):
    """True when `text` prescribes `--accepts "<REGISTRY>=<REF>"` and the real
    `baseline_snapshot.parse_accepts` resolves that REGISTRY to `stem`'s rel."""
    m = re.search(r'--accepts "([^"]*)"', text)
    if not m:
        return False
    snap = load_script("baseline_snapshot")
    return [pathlib.PurePosixPath(r).stem for r in snap.parse_accepts(m.group(1))] == [
        stem
    ]


def test_a_FOUNDED_row_is_refused_with_the_reaccept_remedy_naming_it(tmp_path):
    """The other status the refusal meets. A `Founded` row claims acceptance, so
    what an amendment of it owes is a fresh read plus a re-copy that NAMES it
    (`--reaccepts <id>`): a bare `intake.py snapshot` refuses a drifted
    accepted row it neither flips nor names. It is not a first acceptance, so the
    Status-move remedy a `Drafted` row gets would be wrong here."""
    root = _policy_repo(tmp_path, kit_stage.BELOW)
    sr_csv = root / "docs" / "requirements" / "system-requirements.csv"
    sr_csv.write_bytes(sr_csv.read_bytes().replace(b",Test,Accepted", b",Test,Founded"))
    with pytest.raises(SystemExit) as excinfo:
        intake.flip_verified(root, ["SR-002"])
    msg = str(excinfo.value)
    assert 'reads `status = "Founded"`' in msg, msg
    assert "intake.py snapshot --reaccepts SR-002" in msg, msg
    assert "move its `Status` to `Accepted`" not in msg, msg


def test_a_row_already_at_the_written_value_is_the_ONE_silent_skip(tmp_path):
    """The other half of the resolved guard: idempotence survives.

    `SR-002` is `Accepted` — already at the value this act writes — so it is
    skipped rather than named, and the act reports no flip. That skip is the one
    the old `if status != "Modified": continue` was RIGHT about, and separating
    it from the refusal is the whole content of the step-7 resolution: one
    branch was two unrelated cases wearing one `continue`.
    """
    root = _policy_repo(tmp_path, kit_stage.BELOW)
    sr_csv = root / "docs" / "requirements" / "system-requirements.csv"
    before = sr_csv.read_bytes()
    action, flipped, refusal = intake.flip_verified(root, ["SR-002"])
    assert (action, flipped, refusal) == ("flip", [], None)
    assert sr_csv.read_bytes() == before


def test_a_declaration_header_on_the_csv_carrier_still_locates_the_row(tmp_path):
    """OI-67: a registry CSV may open with a `#` declaration header, and the ONE
    comment-skipping reader (`kitlib.spine.csv_body`) strips it before the header
    row for every kit loader. This locator read its CSV carrier RAW, so the
    comment's first line became `rows[0]` — no `Status` column in it, every
    staged row read as ABSENT, and the brief reported nothing to adjudicate over
    a registry that stages two rows."""
    root = _policy_repo(tmp_path, kit_stage.BELOW)
    sr_csv = root / "docs" / "requirements" / "system-requirements.csv"
    plain, _ = intake._locate_spine_rows(root, {"SR-001", "SR-002"})
    sr_csv.write_text(
        "# the system-requirements registry — the OI-67 declaration header\n"
        "# Contracts: IF-999\n"
        "\n" + sr_csv.read_text(encoding="utf-8"),
        encoding="utf-8",
        newline="\n",
    )
    located, tables = intake._locate_spine_rows(root, {"SR-001", "SR-002"})
    assert sorted(located) == ["SR-001", "SR-002"]
    rel, status, row, status_ix = located["SR-001"]
    assert status == "Drafted" and row[0] == "SR-001" and row[status_ix] == "Drafted"
    # ...the header the locator indexed is the REAL one, not the comment...
    assert tables[rel][1][0][0] == "SR-ID"
    # ...and the answer is identical to the same registry without the header.
    assert {k: v[:2] for k, v in located.items()} == {
        k: v[:2] for k, v in plain.items()
    }


SR_TOML = (
    "# The system requirements. Comments here are LOAD-BEARING for this test.\n"
    "\n"
    "[requirement.SR-001]\n"
    'title = "Adder"\n'
    'sn_refs = ["SN-001"]\n'
    'requirement = """the text"""\n'
    'status = "Drafted"\n'
    "phase = 1\n"
    "\n"
    "# a comment BETWEEN rows, which a re-serialisation would delete\n"
    "[requirement.SR-002]\n"
    'title = "Widget"\n'
    'sn_refs = ["SN-001"]\n'
    'status = "Accepted"\n'
)

# The registry key the writer tests below pass directly.
# `_rewrite_toml_statuses` resolves the TOML table name from it, so it is
# the writer's real argument rather than a convenience.
SR_REL = "docs/requirements/system-requirements.toml"


def _write(root, text, newline="\n"):
    """Plant `text` as the live TOML SR registry and return its path — the
    four writer tests below share this setup exactly.

    THEY DRIVE `_rewrite_toml_statuses` DIRECTLY SINCE D-9 STEP 7, where they
    used to reach it through `flip_verified`. The properties under test are
    the WRITER's — a line rewrite rather than a re-serialisation, TOML string
    awareness, and the file's own newline style — and not one of them moved at
    step 7. What moved is the POLICY guard above the writer, which now refuses
    every located row (there is no longer a state it can move FROM), so
    routing through it would test the refusal four more times and test the
    writer zero times."""
    req = root / "docs" / "requirements"
    (req / "system-requirements.csv").unlink()
    sr_toml = req / "system-requirements.toml"
    sr_toml.write_text(text, encoding="utf-8", newline=newline)
    return sr_toml


def test_the_flip_rewrites_ONE_LINE_of_the_toml_carrier(tmp_path):
    # Step 4 of the carrier migration: under the TOML carrier the
    # flip is a LINE REWRITE, on bootstrap.set_process_key's pattern. The
    # properties that matter are what a re-serialisation would destroy —
    # comments, ordering, and every untouched byte — so this asserts the file is
    # byte-identical apart from the single status line of the named row.
    root = _policy_repo(tmp_path, kit_stage.BELOW)
    sr_toml = _write(root, SR_TOML)
    before = sr_toml.read_text(encoding="utf-8")

    intake._rewrite_toml_statuses(sr_toml, SR_REL, ["SR-001"])

    after = sr_toml.read_text(encoding="utf-8")
    b, a = before.split("\n"), after.split("\n")
    assert len(b) == len(a)
    moved = [i for i in range(len(b)) if b[i] != a[i]]
    assert len(moved) == 1, [(b[i], a[i]) for i in moved]
    assert (b[moved[0]], a[moved[0]]) == ('status = "Drafted"', 'status = "Accepted"')
    # The comments and the untouched row survived, which is the whole reason
    # this is a line rewrite rather than a re-emit.
    assert "# a comment BETWEEN rows" in after
    assert 'status = "Accepted"' in after.split("[requirement.SR-002]")[1]
    # ...and it never reached past the row it was asked for: SR-002 read
    # `Accepted` before and reads it after, so the file now holds exactly two.
    assert after.count('status = "Accepted"') == 2


# A row whose REQUIREMENT PROSE quotes registry syntax — the counterexample the
# adversarial review used to break the first line rewrite. Every line here is
# ordinary registry content; none of it is a key.
SR_TOML_PROSE = (
    "[requirement.SR-001]\n"
    'title = "Adder"\n'
    'requirement = """The row shall record its own state.\n'
    "status = literal prose inside the requirement\n"
    "[requirement.SR-999] is not a table header either.\n"
    'End of requirement."""\n'
    'status = "Drafted"\n'
)


def test_the_flip_is_toml_STRING_aware_not_line_aware(tmp_path):
    """The review's BLOCKER 3, planted verbatim.

    A physical-line rewrite edited a `status = ...` line INSIDE a multi-line
    requirement string, left the row's real status where it was, and returned
    True — so the tool reported an acceptance it had not made while silently
    rewriting accepted requirement text. Two damages from one defect: a false
    record, and a corrupted registry cell.
    """
    root = _policy_repo(tmp_path, kit_stage.BELOW)
    sr_toml = _write(root, SR_TOML_PROSE)

    intake._rewrite_toml_statuses(sr_toml, SR_REL, ["SR-001"])

    after = sr_toml.read_text(encoding="utf-8")
    # The REAL cell moved...
    assert tomllib.loads(after)["requirement"]["SR-001"]["status"] == "Accepted"
    # ...and the prose that merely looks like registry syntax is untouched.
    assert "status = literal prose inside the requirement" in after
    assert "[requirement.SR-999] is not a table header either." in after
    assert (
        tomllib.loads(after)["requirement"]["SR-001"]["requirement"]
        == tomllib.loads(SR_TOML_PROSE)["requirement"]["SR-001"]["requirement"]
    )


def test_a_row_with_no_status_key_at_all_REFUSES(tmp_path):
    """The review's MAJOR 5: absent is not "not Modified".

    A row that never carried a status cannot be re-verified, and accepting it as
    an idempotent no-op reports a clean adjudication over a row the registry
    never staged for one. Distinct from the existing test below, which removes
    the line only AFTER locating a Modified row.
    """
    root = _policy_repo(tmp_path, kit_stage.BELOW)
    req = root / "docs" / "requirements"
    (req / "system-requirements.csv").unlink()
    (req / "system-requirements.toml").write_text(
        '[requirement.SR-001]\ntitle = "Adder"\n', encoding="utf-8", newline="\n"
    )
    with pytest.raises(SystemExit) as excinfo:
        intake.flip_verified(root, ["SR-001"])
    assert "no `status`" in str(excinfo.value)
    assert "SR-001" in str(excinfo.value)


def test_a_crlf_registry_keeps_its_line_endings_through_a_flip(tmp_path):
    """The review's MAJOR 6: the writer advertises "every other byte unchanged",
    and a wholesale CRLF -> LF conversion makes a one-word acceptance a
    whole-file diff — on the registry whose diffs the amendment guard reads."""
    root = _policy_repo(tmp_path, kit_stage.BELOW)
    sr_toml = _write(root, SR_TOML, newline="\r\n")
    before = sr_toml.read_bytes()
    assert before.count(b"\r\n") > 3  # a genuinely CRLF fixture

    intake._rewrite_toml_statuses(sr_toml, SR_REL, ["SR-001"])

    after = sr_toml.read_bytes()
    assert after.count(b"\r\n") == before.count(b"\r\n")
    changed = [
        (b, a) for b, a in zip(before.split(b"\r\n"), after.split(b"\r\n")) if b != a
    ]
    assert changed == [(b'status = "Drafted"', b'status = "Accepted"')]


def test_an_lf_registry_is_not_given_crlf_either(tmp_path):
    """The other half of MAJOR 6 — preserving the style must not mean guessing
    it. An LF file stays LF."""
    root = _policy_repo(tmp_path, kit_stage.BELOW)
    sr_toml = _write(root, SR_TOML)
    intake._rewrite_toml_statuses(sr_toml, SR_REL, ["SR-001"])
    assert b"\r\n" not in sr_toml.read_bytes()


def test_a_toml_row_with_no_status_line_refuses_rather_than_claiming_a_flip(tmp_path):
    # The mutation that proves the writer can still fail: a located row whose
    # status line the rewrite cannot find must REFUSE, because reporting a flip
    # that was never written is an acceptance the registry does not carry.
    root = _policy_repo(tmp_path, kit_stage.BELOW)
    # Plant the defect: the writer is asked for a row whose status LINE is not
    # in the file. It used to be planted by locating the row first and deleting
    # the line behind the locator's back; driving the writer directly says the
    # same thing without routing through the policy guard, which since D-9
    # step 7 refuses every located row before the writer is reached.
    sr_toml = _write(root, SR_TOML.replace('status = "Drafted"\n', ""))
    with pytest.raises(SystemExit) as excinfo:
        intake._rewrite_toml_statuses(sr_toml, SR_REL, ["SR-001"])
    assert "refusing to report a flip that was not written" in str(excinfo.value)


def test_an_unknown_row_id_refuses_the_flip(tmp_path):
    root = _policy_repo(tmp_path, kit_stage.BELOW)
    action, flipped, refusal = intake.flip_verified(root, ["SR-999"])
    assert flipped == []
    assert refusal is not None and "SR-999" in refusal


def test_an_unreadable_dial_or_stage_fails_toward_recommend(tmp_path):
    # Fail toward the operator, never toward a machine acceptance. Every input
    # this rung can fail on resolves the same way: an out-of-vocabulary dial, a
    # stage record with no stage field (a repo that predates the carrier), and
    # an unparseable one all read as OPERATOR-HELD.
    root = _policy_repo(tmp_path, kit_ladder.STAGE_RELEASE)
    action, _flipped, refusal = intake.flip_verified(root, ["SR-001"])
    assert refusal is None, refusal
    assert action == "recommend"

    assert intake.adjudication_action(True) == "recommend"
    assert intake.adjudication_action(False) == "flip"
    # OI-100 gap 2 (WI-791): the held arm's one stated case. A CLARITY verdict
    # accepts no new text, so the session re-accepts it; a MEANING verdict and
    # a first draft (no verdict) still stop at a recommendation to the operator.
    assert intake.adjudication_action(True, "CLARITY") == "reaccept"
    assert intake.adjudication_action(True, "MEANING") == "recommend"
    assert intake.adjudication_action(False, "CLARITY") == "flip"

    # The upstream comparison's own failure directions, driven at a MIDDLE dial.
    # THAT IS NOT A DETAIL: at `DevStg-Release` `operator_holds` answers True before
    # it ever looks at the stage, so an unreadable-stage assertion made there is
    # VACUOUS — it would pass against a `operator_holds` with the fail-safe deleted.
    # At `DevStg-Arch` the fixture's own recorded rung is NOT held, so a True can
    # only have come from the unreadable-stage arm.
    (tmp_path / "middle").mkdir()
    middle = _policy_repo(tmp_path / "middle", kit_ladder.STAGE_ARCH)
    docs = middle / "docs"
    assert ac.spine_stage_of(middle) == FIXTURE_STAGE, "the record must be READ"
    assert ac.operator_holds(docs, FIXTURE_STAGE) is False, "the baseline: not held"
    assert ac.operator_holds(docs, None) is True, "an unknown stage is operator-held"
    assert ac.operator_holds(docs, "3") is True, "a non-rung stage is operator-held"
    # ...and an unreadable DIAL holds every rung, whatever the stage says. The
    # rung is named rather than read back through `spine_stage_of` because the
    # write above moves the fingerprint, which would send the reader off to
    # re-derive — a different question than the one under test.
    set_process_key(middle, "authority", "operator_accepts_through", "four")
    assert ac.acceptance_through(docs) == kit_ladder.STAGE_RELEASE
    assert ac.operator_holds(docs, FIXTURE_STAGE) is True, "a wrong-typed dial holds"


def test_a_row_that_absorbed_a_sibling_is_still_re_pointed_for_the_rest(tmp_path):
    """Round-3 finding: the non-dependent decision is PER TOKEN, not per row.
    WI-050 absorbed WI-006 and hard-needs WI-005; WI-100 absorbs both. WI-050
    is not a dependent for WI-006 (dropped) but IS one for WI-005 (re-pointed
    to WI-100) - left alone, it would wait on a row this close archives."""
    root = tmp_path
    for absorbed in ("WI-005", "WI-006"):
        write_spec(
            root, "queued", absorbed, slug="absorbed", specref="seed.txt", needs=[]
        )
    write_spec(
        root,
        "queued",
        "WI-050",
        slug="half-sibling",
        specref="seed.txt",
        needs=["WI-005", "WI-006"],
        supersedes="WI-006",
    )
    write_spec(
        root,
        "queued",
        "WI-100",
        slug="successor",
        specref="seed.txt",
        needs=[],
        supersedes="WI-005;WI-006",
    )
    intake._apply_supersedes(root, [("WI-100", ["WI-005", "WI-006"])])
    assert queued_rows(root)["WI-050"]["Predecessors"] == "WI-100"


def test_the_re_point_message_names_only_the_edges_the_row_held(tmp_path, capsys):
    """Round-3 finding: the announcement names the tokens THIS row carried,
    never the whole absorbed group."""
    root = tmp_path
    for absorbed in ("WI-005", "WI-006"):
        write_spec(
            root, "queued", absorbed, slug="absorbed", specref="seed.txt", needs=[]
        )
    write_spec(
        root, "queued", "WI-010", slug="dependent", specref="seed.txt", needs=["WI-005"]
    )
    write_spec(
        root,
        "queued",
        "WI-101",
        slug="successor",
        specref="seed.txt",
        needs=[],
        supersedes="WI-005;WI-006",
    )
    intake._apply_supersedes(root, [("WI-101", ["WI-005", "WI-006"])])
    said = [
        line for line in capsys.readouterr().out.splitlines() if "re-pointed" in line
    ]
    assert said == [
        "intake: re-pointed queued/WI-010-dependent.md's edge(s) WI-005 -> WI-101"
    ]


def test_a_joined_string_inside_a_list_is_refused_at_the_authoring_boundary():
    """Round-3 finding: the strict authoring grammar applies to every string,
    inside a list too - `["WI-558;WI-559"]` is the joined spelling in a hat."""
    refusal = intake._authored_supersedes_refusal(["WI-558;WI-559"], "at")
    assert refusal and "exactly ONE WI-### id per string" in refusal
    assert intake._authored_supersedes_refusal(["WI-558", "WI-559"], "at") is None


# --- the consolidation cells and their lineage refusal (restructure plan §1.3) --


def test_the_mint_writes_the_digests_cell_the_census_computes():
    """The recursion guard is a CELL. A cell the census computes and the writer
    drops is a guard that never holds: every idle tick would read "nobody has
    judged this queue state" and mint the same row again."""
    row = intake._draft_row(
        "WI-042",
        {
            "title": "adjudicate queue overlap",
            "kind": "adjudication",
            "brief": "consolidate",
            "adjudicates": ["WI-010", "WI-011"],
            "digests": "aaaa1111bbbb|cccc2222dddd",
        },
    )
    assert row["Digests"] == "aaaa1111bbbb|cccc2222dddd"
    assert row["Brief"] == "consolidate"
    assert row["Adjudicates"] == "WI-010;WI-011"
    # ...and empty on a draft that names none, never a placeholder.
    assert intake._draft_row("WI-043", {"title": "ordinary"})["Digests"] == ""


def test_the_mint_refuses_a_draft_that_absorbs_a_consolidations_own_successor():
    """`_supersedes_refusal`'s absorbed arm and this one are DIFFERENT failures
    and neither substitutes: that one refuses CONTINUING a row somebody already
    absorbed (a lineage chain), this refuses ABSORBING a row an earlier
    consolidation MINTED — overturning that judgement, which is a
    RETURN-TO-DRAFT for the operator and never a second machine mint."""
    registry = [
        {"WI-ID": "WI-005", "Status": "restructured", "Supersedes": "", "Title": "a"},
        {"WI-ID": "WI-101", "Status": "queued", "Supersedes": "WI-005", "Title": "b"},
        {"WI-ID": "WI-102", "Status": "queued", "Supersedes": "", "Title": "c"},
        # The judgement that absorbed WI-005: without it and its recorded
        # verdict, WI-101 is a hand consolidation's host, which no judgement
        # protects.
        {
            "WI-ID": "WI-004",
            "Status": "done",
            "Brief": "consolidate",
            "Adjudicates": "WI-005",
            "Title": "j",
        },
    ]
    bodies = {
        "WI-004": '\n## Consolidation\n\n```toml\noutcome = "consolidate"\n```\n'
        '\n## Dispositions\n\n```toml\ntitle = "b"\nsupersedes = ["WI-005"]\n```\n'
    }
    ok = [{"title": "fine", "supersedes": ["WI-102"]}]
    assert intake._pre_mint_refusal(ok, "the census", registry, bodies) is None
    bad = [{"title": "overturn", "supersedes": ["WI-101"]}]
    refusal = intake._pre_mint_refusal(bad, "the census", registry, bodies)
    assert refusal and "WI-101" in refusal and "RETURN-TO-DRAFT" in refusal
    assert "the census" in refusal


# --- the `sweep` CLI: a range sweep is the merge slot's call, not a repo scan --
#
# The supervising session's out-of-band range (2026-09-04) could not use this
# subcommand: a bare sweep also walks the three terminal folders, so on a repo
# with years of closes under docs/archive/work/* every one of them was
# reconsidered on top of a two-commit range. The range shape now runs triggers
# (a)/(a2) and nothing else; `--with-terminal` asks the scan back.


def sweep_repo(tmp_path):
    """`(root, before, after)`: a trunk whose range amends an accepted SR, and
    which ALSO carries - outside that range - a handed-back spec in `partial/`
    owed a disposition. The two populations a sweep must keep apart."""
    root, before, after = amended_repo(
        tmp_path, lambda r: write_sr(r, requirement="the AMENDED text")
    )
    write_spec(root, "partial", "WI-005", slug="returned", specref="seed.txt")
    write_close_report(root, "WI-005", "wi-005", tier="strong")
    _commit(root, "an early close, landed after the range", when=T_LATER)
    return root, before, after


def _sweep(root, *extra):
    return intake.main(["--root", str(root), "sweep", *extra])


def _minted_specrefs(root):
    return {r["SpecRef"].replace("\\", "/") for r in queued_rows(root).values()}


def _adjudications(root):
    return [r for r in queued_rows(root).values() if r["SafetyClass"] == "adjudication"]


def _subject(root):
    return _git(root, "log", "-1", "--pretty=%s")


def test_a_range_sweep_mints_the_range_and_touches_no_terminal_folder(tmp_path, capsys):
    """Implements: TC-261"""
    root, before, after = sweep_repo(tmp_path)
    assert _sweep(root, "--before", before, "--after", after) == 0
    out = capsys.readouterr().out
    minted = _adjudications(root)
    # The mint's own per-row line, then the count — no second listing.
    assert "minted {} at".format(minted[0]["WI-ID"]) in out
    assert "sweep minted 1 row(s)." in out
    assert len(minted) == 1, [r["Title"] for r in minted]
    assert "SR-001" in minted[0]["Title"]
    # The terminal population is UNJUDGED: no disposition points at the
    # handed-back spec, which the bare sweep would have minted.
    assert not any("work/partial/WI-005" in ref for ref in _minted_specrefs(root))
    # The default mint subject names the range, not a branch.
    assert "sweep {}..{}".format(before, after) in _subject(root)


def test_a_range_sweep_run_twice_mints_nothing_the_second_time(tmp_path, capsys):
    """Implements: TC-261"""
    root, before, after = sweep_repo(tmp_path)
    assert _sweep(root, "--before", before, "--after", after) == 0
    capsys.readouterr()
    assert _sweep(root, "--before", before, "--after", after) == 0
    assert "nothing to mint." in capsys.readouterr().out
    assert len(_adjudications(root)) == 1


def test_with_terminal_asks_the_terminal_scan_back(tmp_path):
    """Implements: TC-261"""
    root, before, after = sweep_repo(tmp_path)
    assert _sweep(root, "--before", before, "--after", after, "--with-terminal") == 0
    assert len(_adjudications(root)) == 2
    assert any("work/partial/WI-005" in ref for ref in _minted_specrefs(root))


def test_a_custom_branch_label_names_the_mint_subject(tmp_path):
    root, before, after = sweep_repo(tmp_path)
    argv = ("--before", before, "--after", after, "--branch", "oob-lane")
    assert _sweep(root, *argv) == 0
    assert "oob-lane" in _subject(root)


def test_a_bare_sweep_still_walks_the_terminal_folders(tmp_path, capsys):
    """Implements: TC-261"""
    root, _before, _after = sweep_repo(tmp_path)
    assert _sweep(root) == 0
    assert "sweep minted 1 row(s)." in capsys.readouterr().out
    assert any("work/partial/WI-005" in ref for ref in _minted_specrefs(root))


def test_a_sweep_whose_mint_refuses_mints_nothing_and_exits_1_saying_why(
    tmp_path, capsys
):
    """A range sweep whose mint refuses (an uncommitted edit to a path the
    mint must write) mints nothing and exits 1, its reason on standard error
    after the intake's name, as a refused named-row sweep's reason is.

    Implements: TC-261
    """
    root, before, after = sweep_repo(tmp_path)
    head = _rev(root)
    mark = root / "docs" / "id-watermark"
    mark.write_text(mark.read_text(encoding="utf-8") + "# edit\n", encoding="utf-8")
    capsys.readouterr()
    assert _sweep(root, "--before", before, "--after", after) == 1
    err = capsys.readouterr().err
    assert err.startswith("intake: ") and "id-watermark" in err, err
    assert _rev(root) == head and _adjudications(root) == []
    assert _sweep(root, "--branch", "wi-005", "--merged", "WI-005") == 1
    err = capsys.readouterr().err
    assert err.startswith("intake: ") and "--merged" in err, err
    assert _rev(root) == head


# --- `sweep --merged`: the merge-slot intake for a merge the slot did not make --
#
# A hand merge (a coordinator squash-merging a lane) lands work without
# `integrate_one`, so nothing mints what the merge owed. The range sweep
# re-runs the diff triggers and the merge checkpoint but has no outcomes map;
# `--with-terminal` supplies one for EVERY close the repository ever made.
# `--merged` names the rows this merge closed, and their outcome is read from
# the terminal folder each one is in.


def hand_merged_repo(tmp_path):
    """`sweep_repo`, plus a SECOND early close with its own report that the
    hand merge did not land: the row a whole-history scan would wrongly judge."""
    root, before, after = sweep_repo(tmp_path)
    write_spec(root, "partial", "WI-006", slug="older", specref="seed.txt")
    write_close_report(root, "WI-006", "wi-006", tier="strong")
    _commit(root, "an older early close", when=T_LATER + 10)
    return root, before, _rev(root)


def test_merged_mints_what_the_named_rows_owe_and_nothing_else(tmp_path, capsys):
    """Implements: TC-261"""
    root, before, after = hand_merged_repo(tmp_path)
    argv = ("--before", before, "--after", after, "--branch", "wi-005")
    argv += ("--merged", "WI-005")
    assert _sweep(root, *argv) == 0
    assert "sweep minted 2 row(s)." in capsys.readouterr().out
    refs = _minted_specrefs(root)
    # The range's amendment row, and the named early close's disposition...
    assert any("work/partial/WI-005" in ref for ref in refs), refs
    assert len(_adjudications(root)) == 2
    # ...and never the close this merge did not land.
    assert not any("work/partial/WI-006" in ref for ref in refs), refs
    # Idempotent like every sweep: the titles are the events' identities.
    assert _sweep(root, *argv) == 0
    assert len(_adjudications(root)) == 2


def test_merged_refuses_a_row_no_terminal_folder_holds(tmp_path, capsys):
    """Implements: TC-261"""
    root, before, after = hand_merged_repo(tmp_path)
    head = _rev(root)
    argv = ("--before", before, "--after", after, "--branch", "wi-005")
    assert _sweep(root, *argv, "--merged", "WI-005;WI-003") == 1
    err = capsys.readouterr().err
    assert "WI-003" in err and "terminal" in err
    assert _rev(root) == head, "a refusal mints nothing"


def test_merged_refuses_a_row_two_terminal_folders_hold(tmp_path, capsys):
    """Two folders holding one row is two outcomes for one close; reading the
    first found would judge a close the merge may not have made.

    Implements: TC-261
    """
    root, before, after = hand_merged_repo(tmp_path)
    write_spec(root, "complete", "WI-005", slug="returned", specref="seed.txt")
    _commit(root, "the same row closed twice", when=T_LATER + 20)
    head = _rev(root)
    argv = ("--before", before, "--after", head, "--branch", "wi-005")
    assert _sweep(root, *argv, "--merged", "WI-005") == 1
    err = capsys.readouterr().err
    assert "WI-005" in err and "exactly one terminal folder" in err
    assert _rev(root) == head


def test_merged_and_with_terminal_are_one_question_asked_two_ways(tmp_path):
    """Implements: TC-261"""
    root, before, after = hand_merged_repo(tmp_path)
    with pytest.raises(SystemExit):
        _sweep(root, "--merged", "WI-005", "--with-terminal")


def test_merged_needs_a_real_range_and_the_lane_branch(tmp_path, capsys):
    """`--merged` judges ONE merge: the range it landed and the lane it landed
    from. A zero-length range judges no merge at all, and without the branch the
    Done-when arm could not look for the claim, so both refuse before anything
    is read.

    Implements: TC-261
    """
    root, before, after = hand_merged_repo(tmp_path)
    head = _rev(root)
    for argv in (
        ("--branch", "wi-005", "--merged", "WI-005"),
        (
            "--before",
            after,
            "--after",
            after,
            "--branch",
            "wi-005",
            "--merged",
            "WI-005",
        ),
        (
            "--before",
            "HEAD",
            "--after",
            "HEAD",
            "--branch",
            "wi-005",
            "--merged",
            "WI-005",
        ),
    ):
        assert _sweep(root, *argv) == 1, argv
        assert "range" in capsys.readouterr().err, argv
    assert _sweep(root, "--before", before, "--after", after, "--merged", "WI-005") == 1
    assert "--branch" in capsys.readouterr().err
    assert _rev(root) == head


def hand_lane_repo(tmp_path, tags=None):
    """`(root, before, after)`: ONE hand merge that lands four closes and an
    SR row handed over `Drafted`. Before it, trunk holds WI-007's claim under
    `active/wi-007/` with its Done-when; the merge closes WI-007 into
    `complete/` with that Done-when reworded, closes the clean row WI-008 (the
    spot check samples every 4th id), and merges the adjudication WI-009 whose
    `## Dispositions` drafts a follow-up. A clean close WI-012 already on file
    (also sampled) is one this merge did not land. `tags`, `{id: frontmatter}`,
    gives WI-007, WI-008 and WI-012 their declared tags."""
    tags = tags or {}
    root = git_repo(tmp_path)
    write_sr(root)
    write_spec(
        root,
        "complete",
        "WI-012",
        slug="older",
        specref="seed.txt",
        **tags.get("WI-012", {}),
    )
    write_spec(
        root, "active/wi-007", "WI-007", specref="seed.txt", body=DONE_WHEN_AT_CLAIM
    )
    _commit(root, "claim: WI-007 -> active/wi-007 (bookkeeping)", T_CODE)
    before = _rev(root)
    for stale in (root / "docs" / "work" / "active" / "wi-007").glob("*.md"):
        stale.unlink()
    reworded = DONE_WHEN_AT_CLAIM.replace("60 fps", "30 fps")
    write_spec(root, "complete", "WI-007", body=reworded, **tags.get("WI-007", {}))
    write_spec(
        root,
        "complete",
        "WI-008",
        slug="clean",
        specref="seed.txt",
        **tags.get("WI-008", {}),
    )
    write_spec(
        root,
        "complete",
        "WI-009",
        slug="judged",
        safety_class="adjudication",
        body=(
            "\n## Dispositions\n\n```toml\n"
            'title = "follow up the widget judgement"\n'
            'workstream = "process"\nbuildtier = "medium"\n```\n'
        ),
    )
    write_sr(root, requirement="fresh draft", status="Drafted")
    _commit(root, "WI-007: the squash-merged lane, closed by hand", when=T_LATER)
    _released(root)
    return root, before, _rev(root)


def _titles(root):
    return {r["Title"] for r in queued_rows(root).values()}


def test_merged_mints_every_arm_the_slot_would_have_for_a_hand_merge(tmp_path, capsys):
    """Implements: TC-261"""
    root, before, after = hand_lane_repo(tmp_path)
    argv = ("--before", before, "--after", after, "--branch", "wi-007")
    assert _sweep(root, *argv, "--merged", "WI-007;WI-008;WI-009") == 0
    titles = _titles(root)
    # (a2) the first-acceptance row over the SR the merge handed over Drafted,
    assert any("FIRST ACCEPTANCE" in t and "SR-001" in t for t in titles), titles
    # the clean-close spot check of the sampled row it closed, and not of the
    # sampled row already on file,
    assert any("spot-check the clean close of WI-008" in t for t in titles), titles
    assert not any("WI-012" in t for t in titles), titles
    # (d) the follow-up the merged adjudication drafted,
    assert "follow up the widget judgement" in titles, titles
    # and the Done-when arm, which found WI-007's claim under the named branch.
    assert any("Done-when WI-007 changed" in t for t in titles), titles
    # The two rows that branch never claimed say so, one line each.
    err = capsys.readouterr().err
    assert "WI-008" in err and "Done-when check did not run" in err
    assert "WI-009" not in err  # an adjudication row is excluded by rule (R3)


def test_merged_says_by_name_when_the_done_when_arm_cannot_run(tmp_path, capsys):
    """Implements: TC-261"""
    root, before, after = hand_lane_repo(tmp_path)
    argv = ("--before", before, "--after", after, "--branch", "build/wi-007")
    assert _sweep(root, *argv, "--merged", "WI-007") == 0
    err = capsys.readouterr().err
    line = [ln for ln in err.splitlines() if "WI-007" in ln]
    assert len(line) == 1 and "Done-when check did not run" in line[0], err
    assert "build/wi-007" in line[0]
    assert not any("Done-when WI-007 changed" in t for t in _titles(root))


def test_a_history_sweep_naming_a_branch_labels_its_commit_and_runs_no_done_when_check(
    tmp_path, capsys
):
    """The branch names the mint commit in every shape, but only a sweep
    naming its merged rows hands the Done-when check a claim identity: a
    history sweep over the same hand merge, naming the same branch, mints no
    Done-when row and says nothing about one.

    Implements: TC-261
    """
    root, before, after = hand_lane_repo(tmp_path)
    argv = ("--before", before, "--after", after, "--branch", "wi-007")
    assert _sweep(root, *argv, "--with-terminal") == 0
    assert not any("Done-when WI-007 changed" in t for t in _titles(root))
    assert "Done-when check did not run" not in capsys.readouterr().err
    assert "wi-007" in _subject(root)


# --- `consolidate`: the consolidation census as a command ----------------------
#
# The dispatcher's idle arm mints the census's row and discards its reason. A
# person running the census (a coordinator, or an adopter without the loop)
# needs the reason as much as the row: "nothing overlaps" and "a judgement
# already names these rows" are both answers.


def overlap_repo(tmp_path, *, overlap=True):
    """Two queued rows that share one spec of record (or do not), on a repo
    whose spine registry is the census's spec-of-record probe."""
    root = git_repo(tmp_path)
    write_sr(root)
    write_spec(
        root, "queued", "WI-010", slug="alpha", title="Alpha", specref="seed.txt"
    )
    write_spec(
        root,
        "queued",
        "WI-011",
        slug="beta",
        title="Beta",
        specref="seed.txt" if overlap else "docs/stack.ini",
    )
    _commit(root, "an overlapping queue", when=T_CODE)
    return root


def _consolidate(root, *extra):
    return intake.main(["--root", str(root), "consolidate", *extra])


def test_the_consolidation_census_dry_run_names_the_cluster_and_mints_nothing(
    tmp_path, capsys
):
    """Implements: TC-260"""
    root = overlap_repo(tmp_path)
    head = _rev(root)
    assert _consolidate(root, "--dry-run") == 0
    out = capsys.readouterr().out
    assert "WI-010;WI-011" in out and "share one spec of record" in out
    assert "dry run" in out
    assert _rev(root) == head and _adjudications(root) == []


def test_the_consolidation_census_mints_one_row_then_says_why_not_again(
    tmp_path, capsys
):
    """Implements: TC-260"""
    root = overlap_repo(tmp_path)
    assert _consolidate(root) == 0
    out = capsys.readouterr().out
    assert "consolidation census minted 1 row(s)" in out
    (row,) = _adjudications(root)
    assert row["Brief"] == "consolidate"
    assert row["Adjudicates"] == "WI-010;WI-011"
    # The printed digests pair IS the recorded cell.
    assert row["Digests"] and "digests {}".format(row["Digests"]) in out
    head = _rev(root)
    assert _consolidate(root) == 0
    out = capsys.readouterr().out
    assert row["WI-ID"] in out and "never stacks" in out
    assert _rev(root) == head


def test_a_refused_consolidation_mint_says_why_on_stderr_and_exits_1(tmp_path, capsys):
    """A mint refusal is a failure, not an answer: the census found a cluster
    and nothing was filed. An uncommitted edit to a path the mint must write
    (the id watermark) is the refusal the bookkeeping commit makes.

    Implements: TC-260
    """
    root = overlap_repo(tmp_path)
    mark = root / "docs" / "id-watermark"
    mark.write_text(mark.read_text(encoding="utf-8") + "# edit\n", encoding="utf-8")
    head = _rev(root)
    assert _consolidate(root) == 1
    err = capsys.readouterr().err
    assert err.startswith("intake: ") and "id-watermark" in err, err
    assert _rev(root) == head and _adjudications(root) == []


def test_the_consolidation_census_says_why_it_proposes_nothing(tmp_path, capsys):
    """Implements: TC-260"""
    root = overlap_repo(tmp_path, overlap=False)
    assert _consolidate(root) == 0
    assert "no queued rows overlap" in capsys.readouterr().out
    assert _adjudications(root) == []


# --- SR-215 at the merge checkpoint (TC-248's merge half) ---------------------
#
# An observation test case (Automated = No) whose declared input a merged work
# item changes is due for re-judging, and the merge-slot arm files one re-judge
# adjudication row for it; while that row is open, a later merge that moves the
# input again files none. The release half is in tests/test_rejudge.py.

OBSERVATION_TCS = (
    "TC-ID,Verifies,Level,Method,Tier,Expected,Automated,Evidence,Status,"
    "Inputs,MaxAge\n"
    "TC-001,SR-001,Inspection,a reader reads the page,Release,the page reads,"
    "No,docs/m.md,Accepted,src/page.txt,30\n"
)


def observed_repo(tmp_path):
    """A repo holding one observation case and a CURRENT result for it — judged
    against the committed input, expiring in twenty days."""
    import datetime

    obs = load_script("record_observation")
    import kitlib.observation as kit_obs

    root = git_repo(tmp_path)
    (root / "docs" / "process.toml").write_text(
        "[checks]\nobservation_min_work_items = 1\n", encoding="utf-8", newline="\n"
    )
    (root / "src").mkdir()
    (root / "src" / "page.txt").write_text(
        "as judged\n", encoding="utf-8", newline="\n"
    )
    tcs = root / "docs" / "test" / "test-cases.csv"
    tcs.parent.mkdir(parents=True, exist_ok=True)
    tcs.write_text(OBSERVATION_TCS, encoding="utf-8", newline="\n")
    now = datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0)
    stamp = now - datetime.timedelta(days=1)
    rec = {
        "tc": "TC-001",
        "outcome": "pass",
        "observed_at": stamp.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "provenance": "a reader",
        "expires": (now + datetime.timedelta(days=20)).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "judged": obs.inputs_digest(root, ["src/page.txt"]),
    }
    path = (
        root
        / kit_obs.OBSERVATIONS_DIR
        / kit_obs.record_name("TC-001", rec["observed_at"])
    )
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(kit_obs.render(rec), encoding="utf-8", newline="\n")
    write_spec(root, "queued", "WI-003", specref="seed.txt")
    _commit(root, "judged", when=T_CODE)
    return root


def _rejudge_rows(root):
    return [r for r in queued_rows(root).values() if r.get("Brief") == "rejudge"]


def test_a_merge_changing_an_observation_input_mints_one_rejudge_item(tmp_path):
    root = observed_repo(tmp_path)
    # A merge that touches none of the case's inputs files nothing.
    before = _rev(root)
    (root / "seed.txt").write_text("unrelated\n", encoding="utf-8", newline="\n")
    _commit(root, "an unrelated merge", when=T_CODE + 50)
    minted, refusal = intake.intake_after_merge(root, before, _rev(root), {}, "wi-003")
    assert refusal is None, refusal
    assert minted == [] and _rejudge_rows(root) == []
    # A merge that changes the declared input files exactly one re-judge row.
    before = _rev(root)
    (root / "src" / "page.txt").write_text("changed\n", encoding="utf-8", newline="\n")
    write_spec(
        root,
        "../archive/work/complete",
        "WI-010",
        slug="closed-merge",
        specref="seed.txt",
    )
    _commit(root, "the merged branch's delta", when=T_CODE + 100)
    minted, refusal = intake.intake_after_merge(root, before, _rev(root), {}, "wi-003")
    assert refusal is None, refusal
    assert len(minted) == 1
    (row,) = _rejudge_rows(root)
    assert row["WI-ID"] == minted[0][0]
    assert row["SafetyClass"] == "adjudication"
    assert row["Adjudicates"] == "TC-001"
    assert "TC-001" in row["Title"]
    text = (root / minted[0][1]).read_text(encoding="utf-8")
    assert "src/page.txt" in text
    # A second merge moving the input again while that row is open files none.
    before = _rev(root)
    (root / "src" / "page.txt").write_text(
        "changed again\n", encoding="utf-8", newline="\n"
    )
    _commit(root, "a second merge", when=T_CODE + 200)
    minted, refusal = intake.intake_after_merge(root, before, _rev(root), {}, "wi-004")
    assert refusal is None, refusal
    assert minted == []
    assert len(_rejudge_rows(root)) == 1


def test_a_sweep_after_a_hand_merge_runs_the_merge_checkpoint(tmp_path, capsys):
    """A merge made outside the slot runs no checkpoint, so a changed
    observation input files nothing until someone sweeps the range. The sweep's
    range shape runs the checkpoint at `--after`, which is the command a person
    who merged by hand runs.

    Implements: TC-261
    """
    root = observed_repo(tmp_path)
    before = _rev(root)
    (root / "src" / "page.txt").write_text("changed\n", encoding="utf-8", newline="\n")
    write_spec(
        root, "../archive/work/complete", "WI-005", slug="lane", specref="seed.txt"
    )
    _commit(root, "a squash-merged lane, its spec closed by hand", when=T_CODE + 100)
    after = _rev(root)
    argv = ("--before", before, "--after", after, "--branch", "wi-005")
    assert _sweep(root, *argv, "--merged", "WI-005") == 0
    assert "sweep minted 1 row(s)." in capsys.readouterr().out
    (row,) = _rejudge_rows(root)
    assert row["Adjudicates"] == "TC-001"
    # The same sweep again files none while that row is open.
    assert _sweep(root, *argv, "--merged", "WI-005") == 0
    assert "nothing to mint." in capsys.readouterr().out
    assert len(_rejudge_rows(root)) == 1


# --- S13: a lane's Done-when is fixed at claim ----------------------------------
#
# At merge each Done-when item's text AT CLAIM - the spec as trunk holds it under
# `active/<branch>/`, which is what the claim wrote - is compared with its text
# as the lane closed it, ticks and trailing evidence stripped. A change is the
# builder moving its own goalposts, and the precedent for flagging it is the one
# amended accepted spine text already follows: the merge mints an adjudication.

DONE_WHEN_AT_CLAIM = (
    "\n## Done-when\n\n"
    "- The widget renders at 60 fps on the reference box.\n"
    "- A test pins the empty-frame refusal.\n"
)


def done_when_merge(tmp_path, closed_body, wid="WI-007", branch="wi-007"):
    """`(root, before, after)`: trunk holds the claimed spec under
    `active/<branch>/`, and the merge moves it to `complete/` as `closed_body`.
    WI-007, not WI-008: the clean-close spot check samples every 4th id by
    default, and this fixture must mint only what the Done-when rule mints."""
    root = git_repo(tmp_path)
    write_spec(
        root, "active/" + branch, wid, specref="seed.txt", body=DONE_WHEN_AT_CLAIM
    )
    _commit(root, "claim: {} -> active/{} (bookkeeping)".format(wid, branch), T_CODE)
    before = _rev(root)
    for stale in (root / "docs" / "work" / "active" / branch).glob("*.md"):
        stale.unlink()
    write_spec(root, "complete", wid, body=closed_body)
    _commit(root, "integrate: merge " + branch, when=T_LATER)
    return root, before, _rev(root)


def test_a_lane_that_rewords_its_own_done_when_mints_an_adjudication(tmp_path):
    """Implements: TC-257"""
    reworded = DONE_WHEN_AT_CLAIM.replace("- The", "- [x] The").replace(
        "60 fps", "30 fps"
    )
    root, before, after = done_when_merge(tmp_path, reworded)
    minted, refusal = intake.intake_after_merge(
        root, before, after, {"WI-007": "merged"}, "wi-007"
    )
    assert refusal is None, refusal
    assert len(minted) == 1, minted
    row = queued_rows(root)[minted[0][0]]
    assert row["SafetyClass"] == "adjudication"
    assert "WI-007" in row["Title"] and "Done-when" in row["Title"]
    assert row["SpecRef"] == "docs/work/complete/WI-007-thing.md"
    body = (root / minted[0][1]).read_text(encoding="utf-8")
    assert "60 fps" in body and "30 fps" in body, "both texts, quoted"
    assert "empty-frame" not in body, "the unchanged item is not flagged"
    # Idempotent like every derived row: the title is the event's identity.
    again, refusal = intake.intake_after_merge(
        root, before, after, {"WI-007": "merged"}, "wi-007"
    )
    assert refusal is None and again == []


def test_a_lane_that_only_ticks_its_done_when_with_evidence_mints_nothing(tmp_path):
    """Implements: TC-257"""
    ticked = (
        DONE_WHEN_AT_CLAIM.replace("- The", "- [x] The")
        .replace("box.", "box. — measured 61 fps (docs/log.d/widget.md)")
        .replace("- A test", "- [x] A test")
        .replace("refusal.", "refusal. -> tests/test_widget.py::test_empty")
    )
    root, before, after = done_when_merge(tmp_path, ticked)
    minted, refusal = intake.intake_after_merge(
        root, before, after, {"WI-007": "merged"}, "wi-007"
    )
    assert refusal is None, refusal
    assert minted == []


# --- the authoring tags a minted row carries -----------------------------------
#
# A minted first-acceptance or amendment row routes as `process` / `adjudication`,
# so its own two cells say nothing about the lane that handed the row over. Its
# `AuthoringTags` cell carries that lane's tags, and only a route that names the
# authoring rows fills it: the merge slot and `sweep --merged`.

UNATTENDED_QUESTION = "what happens at 3am with nobody watching?"
ADOPTER_QUESTION = "can a new adopter do this from the guidance alone?"

# The two hats the SR-161 case turned on: one keyed on the lane's `unattended`,
# one keyed on the mint's own `process`.
AUTHORING_ROSTER = """
[hat.UNATTENDED-OPS]
applies_when = 'tags contains "unattended" or tags contains "loop"'
asks = "{}"
listens_for = "a failure that pages nobody"

[hat.FIRST-RUN-ADOPTER]
applies_when = 'tags contains "scripts" or tags contains "process"'
asks = "{}"
listens_for = "a step only a project insider could take"
""".format(UNATTENDED_QUESTION, ADOPTER_QUESTION)

LANE_TAGS = {"workstream": "unattended", "safety_class": "ordinary"}
ROW_KINDS = {
    "first-acceptance": lambda r: write_sr(r, requirement="fresh", status="Drafted"),
    "amendment": lambda r: write_sr(r, requirement="the AMENDED text"),
}


def authored_merge(tmp_path, kind="first-acceptance", **closed):
    """`(root, before, after)`: one merge whose delta owes a `kind` row and which
    closes WI-007 into `complete/` carrying the frontmatter `closed`, over an
    accepted need and the two-hat roster."""

    def seed(root):
        write_sn(root, status="Accepted")
        _write_toml(root, "hats.toml", AUTHORING_ROSTER)

    def amend(root):
        ROW_KINDS[kind](root)
        write_spec(root, "complete", "WI-007", specref="seed.txt", **closed)

    root, before, after = amended_repo(tmp_path, amend, seed=seed)
    _released(root)
    return root, before, after


def _of_kind(root, kind):
    return [r for r in queued_rows(root).values() if r["Brief"] == kind]


def _slot_mint(root, before, after):
    minted, refusal = intake.intake_after_merge(
        root, before, after, {"WI-007": "merged"}, "wi-007"
    )
    assert refusal is None, refusal
    return minted


@pytest.mark.parametrize("kind", sorted(ROW_KINDS))
def test_the_slot_mint_carries_the_closed_lanes_tags_on_both_row_kinds(tmp_path, kind):
    """The merge slot names the lane by its outcomes, so both row kinds carry
    its tags, and the two routing cells keep their values beside them.

    Implements: TC-399"""
    root, before, after = authored_merge(tmp_path, kind, **LANE_TAGS)
    _slot_mint(root, before, after)
    cells = [
        (r.get("AuthoringTags"), r["SafetyClass"], r["Workstream"])
        for r in _of_kind(root, kind)
    ]
    assert cells == [("unattended;ordinary", "adjudication", "process")]


def test_a_merged_sweep_unions_the_named_rows_tags(tmp_path):
    """Several named rows union, deduplicated and in sorted-id order whatever
    order they were named in, and a tagged close on file that the sweep does
    not name adds nothing.

    Implements: TC-399"""
    tags = {
        "WI-007": LANE_TAGS,
        "WI-008": {"workstream": "scripts", "safety_class": "ordinary"},
        "WI-012": {"workstream": "never-named"},
    }
    root, before, after = hand_lane_repo(tmp_path, tags=tags)
    argv = ("--before", before, "--after", after, "--branch", "wi-007")
    assert _sweep(root, *argv, "--merged", "WI-008;WI-007") == 0
    cells = [r.get("AuthoringTags") for r in _of_kind(root, "first-acceptance")]
    assert cells == ["unattended;ordinary;scripts"]


def test_a_minted_author_passes_its_cell_on(tmp_path):
    """A closed adjudication row authors by the tags it widens by itself, its
    cell and not its routing cells, so a lane's tags survive a second mint.

    Implements: TC-399"""
    root, before, after = authored_merge(
        tmp_path,
        workstream="process",
        safety_class="adjudication",
        authoring_tags=["unattended", "ordinary"],
    )
    _slot_mint(root, before, after)
    cells = [r.get("AuthoringTags") for r in _of_kind(root, "first-acceptance")]
    assert cells == ["unattended;ordinary"]


def test_a_real_mint_and_the_lane_row_compose_one_hat_set(tmp_path):
    """One system requirement, one hat set, whichever route composes it. The
    minted shape comes from a real mint, and the in-lane shape is the one the
    coordinator's lane composer builds: the lane's own row with `Brief`,
    `Adjudicates` and `SR-Refs` overridden. The adopter hat staying out is
    what catches a cell read beside the row's two cells, not in their place.

    Implements: TC-399"""
    root, before, after = authored_merge(tmp_path, **LANE_TAGS)
    _slot_mint(root, before, after)
    rows = {r["WI-ID"]: r for r in ac.read_spec_rows(root / "docs" / "work")}
    in_lane = dict(rows["WI-007"], Brief="first-acceptance", Adjudicates="SR-001")
    in_lane["SR-Refs"] = "SR-001"
    lane_block = plan_briefs.sitting_hat_block(root, in_lane, ["SR-001"], [])
    minted_blocks = [
        plan_briefs.sitting_hat_block(root, row, ["SR-001"], [])
        for row in _of_kind(root, "first-acceptance")
    ]
    assert minted_blocks == [lane_block]
    assert UNATTENDED_QUESTION in lane_block
    assert ADOPTER_QUESTION not in lane_block


@pytest.mark.parametrize(
    "extra",
    [(), ("--with-terminal",), ("--branch", "wi-007")],
    ids=["plain", "with-terminal", "branch-alone"],
)
def test_a_range_sweep_with_no_merged_leaves_the_cell_empty_and_widens_by_its_own_tags(
    tmp_path, extra
):
    """A range sweep names no authoring row: `--with-terminal` holds every close
    on file and `--branch` alone only labels the commit. So the cell stays empty
    and the row widens by its own `process`.

    Adequacy witness: an implementation keyed on `outcomes` rather than on the
    claim stamps WI-007's tags on the `--with-terminal` case.

    Implements: TC-399"""
    root, before, after = authored_merge(tmp_path, **LANE_TAGS)
    assert _sweep(root, "--before", before, "--after", after, *extra) == 0
    rows = _of_kind(root, "first-acceptance")
    assert [r["Adjudicates"] for r in rows] == ["SR-001"]
    assert not any(r.get("AuthoringTags") for r in rows)
    blocks = [plan_briefs.sitting_hat_block(root, r, ["SR-001"], []) for r in rows]
    assert all(ADOPTER_QUESTION in block for block in blocks)
    assert not any(UNATTENDED_QUESTION in block for block in blocks)


@pytest.mark.parametrize("kind", sorted(ROW_KINDS))
def test_a_bare_sweep_mints_neither_row_kind(tmp_path, kind):
    """A bare sweep reads HEAD..HEAD, so a delta that owes a row at HEAD stays
    unminted until a range names it; the range sweep after it shows the delta
    did owe one.

    Adequacy witness: a bare sweep that widened its range past HEAD..HEAD mints
    a row here.

    Implements: TC-399"""
    root, before, after = authored_merge(tmp_path, kind, **LANE_TAGS)
    assert _sweep(root) == 0
    assert _of_kind(root, kind) == []
    assert _sweep(root, "--before", before, "--after", after) == 0
    assert len(_of_kind(root, kind)) == 1


def test_a_dispositions_block_may_not_declare_authoring_tags(tmp_path):
    """The two drafters are the cell's only writers, so a drafted follow-up that
    declares it is refused as an unknown key and mints nothing.

    Adequacy witness: adding the key to the drafted-keys set admits a third
    writer, and this mint then succeeds.

    Implements: TC-399"""
    bad = DISPOSITIONS.replace('planmode = "dual"', 'authoring_tags = ["unattended"]')
    root = merged_adjudication_repo(tmp_path, body=bad)
    before = after = _rev(root)
    minted, refusal = intake.intake_after_merge(
        root, before, after, {"WI-008": "merged"}, "wi-008"
    )
    assert minted == []
    assert refusal is not None and "authoring_tags" in refusal
