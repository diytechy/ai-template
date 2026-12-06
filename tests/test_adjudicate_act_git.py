"""The act a committed verdict authorizes, derived over real git repositories
(WI-912).

Split verbatim out of `test_adjudicate_act.py` (WI-1039): every case here
builds a real git repository and commits a verdict, its binding, the
registries and their recorded copies, because the derivation reads them at a
revision (`scripts/adjudicate_act.py`). That made the module the heaviest the
per-commit smoke tier carried, so these cases are in `tests/conftest.py`
`SLOW_MODULES` and run at slice/phase close and in CI. Their in-process pin
is `test_adjudicate_act.py` (the bless-mark reader, the act arm against the
held-rung policy, and the parent-first wait's one predicate), whose fixture
builders and verdict texts this module imports.
"""

import re
import shlex
import shutil

import pytest
from conftest import env_gate_skipif, hooks_on, pin_autocrlf, set_process_key
from test_adjudicate_act import (
    AMENDMENT_CLARITY,
    CHILD_WAITING,
    COMBINED_KINDS,
    FIRST_ACCEPTANCE_MIXED,
    LLR_003_WAITS,
    LLR_REL,
    LLRS,
    LLRS_WITH_PARENT,
    NEW_LLR,
    ONLY_WAITING,
    RETIRE_COMBINED,
    SPINE_LLRS,
    SPINE_SRS,
    SPINE_TCS,
    SR_REL,
    SRS,
    TC_REL,
    TCS,
    VERDICT,
    WAITING,
    WI,
    _absent,
    _amend,
    _bound_verdict,
    _claim_lines,
    _combined_repo,
    _commit,
    _disposition,
    _done_when,
    _draft,
    _failed,
    _git,
    _malformed,
    _move_link,
    _pending,
    _replace,
    _repo,
    _retire,
    _returned_parent,
    _shell_command_count,
    _sr_digest,
    _take_acceptance_act,
    _take_amendment_act,
    _take_listed,
    _unbound,
    _uncommitted,
    _verdict,
    _write,
    acceptance_record,
    act,
    baseline_snapshot,
    ksitting,
    landing_rules,
)

pytestmark = env_gate_skipif("git")


@pytest.mark.parametrize(
    "state, words",
    [
        (_absent, "not committed"),
        (_uncommitted, "not committed"),
        (_unbound, "no binding"),
        (_pending, "pending"),
        (_failed, "failed"),
        (_malformed, "not a valid"),
        (_done_when, "owes no act"),
        (_disposition, "owes no act"),
    ],
)
def test_each_unrecorded_or_unreadable_verdict_is_refused_naming_why(
    tmp_path, state, words
):
    """Implements: TC-368"""
    repo = _repo(tmp_path)
    _amend(repo)
    state(repo)
    acts, why = act.owed_acts(repo, VERDICT, "HEAD")
    assert acts is None
    assert words in why, why
    values, why_values = act.act_values(repo, VERDICT, WI)
    assert values is None and why_values
    text, why_text = act.compose_act(repo, VERDICT, WI)
    assert text is None and why_text


def test_a_mixed_first_acceptance_verdict_accepts_only_its_accepted_rows_registries(
    tmp_path,
):
    """Implements: TC-368"""
    repo = _repo(tmp_path)
    _draft(repo)
    _verdict(repo, FIRST_ACCEPTANCE_MIXED, "first-acceptance")
    acts, why = act.owed_acts(repo, VERDICT, "HEAD")
    assert why is None
    assert acts == {"first-acceptance": {"accepts": {LLR_REL: ["LLR-002"]}}}
    values, why = act.act_values(repo, VERDICT, WI)
    assert why is None
    assert values["registries"] == "{}={}".format(LLR_REL, WI)
    assert TC_REL not in values["registries"]
    assert "LLR-002" in values["accepts_rows"]
    assert "TC-002" not in values["acceptance_act"]


def test_a_MEANING_row_without_the_bless_mark_is_left_unacted(tmp_path):
    """Implements: TC-368"""
    repo = _repo(tmp_path)
    _amend(repo)
    _verdict(
        repo,
        "- [MEANING] SR-001 Requirement -> add -> add ints -> differs\n"
        "- [CLARITY] LLR-001 Detail -> sum -> sum -> same\n\n"
        "VERDICT: MEANING rows=2\n",
        "amendment",
    )
    acts, why = act.owed_acts(repo, VERDICT, "HEAD")
    assert why is None
    assert acts == {"amendment": {"reaccepts": ["LLR-001"], "verdict": False}}


def test_a_blessed_MEANING_row_on_a_released_rung_is_reaccepted(tmp_path):
    """Implements: TC-368"""
    repo = _repo(tmp_path)
    _amend(repo)
    _verdict(
        repo,
        "- [MEANING+BLESS] SR-001 Requirement -> add -> add ints -> differs\n\n"
        "VERDICT: MEANING rows=1\n",
        "amendment",
    )
    acts, why = act.owed_acts(repo, VERDICT, "HEAD")
    assert why is None
    assert acts == {"amendment": {"reaccepts": ["SR-001"], "verdict": False}}


def test_a_blessed_MEANING_row_on_a_held_rung_is_left_unacted(tmp_path):
    """Implements: TC-368"""
    repo = _repo(tmp_path, dial="DevStg-Release")
    _amend(repo)
    _verdict(
        repo,
        "- [MEANING+BLESS] SR-001 Requirement -> add -> add ints -> differs\n"
        "- [CLARITY] LLR-001 Detail -> sum -> sum -> same\n\n"
        "VERDICT: MEANING rows=2\n",
        "amendment",
    )
    acts, why = act.owed_acts(repo, VERDICT, "HEAD")
    assert why is None
    assert acts == {"amendment": {"reaccepts": ["LLR-001"], "verdict": True}}


def test_a_held_rung_CLARITY_row_is_reaccepted_naming_its_verdict(tmp_path):
    """Implements: TC-368"""
    repo = _repo(tmp_path, dial="DevStg-Release")
    _amend(repo)
    _verdict(repo, AMENDMENT_CLARITY, "amendment")
    acts, why = act.owed_acts(repo, VERDICT, "HEAD")
    assert why is None
    assert acts == {"amendment": {"reaccepts": ["SR-001"], "verdict": True}}
    values, why = act.act_values(repo, VERDICT, WI)
    assert why is None
    assert "--reaccepts SR-001 --verdict {}".format(VERDICT) in values["amendment_act"]
    assert values["acceptance_act"] == act.NONE_OWED


def test_a_held_rung_ACCEPT_row_owes_no_act(tmp_path):
    """Implements: TC-368"""
    repo = _repo(tmp_path, dial="DevStg-Release")
    _draft(repo)
    _verdict(repo, FIRST_ACCEPTANCE_MIXED, "first-acceptance")
    acts, why = act.owed_acts(repo, VERDICT, "HEAD")
    assert acts is None
    assert "owes no act" in why, why


def test_a_held_CLARITY_act_bound_to_the_exact_text_is_owed(tmp_path, monkeypatch):
    """Implements: TC-398"""
    # The owed result is today's (the act this verdict authorizes); what is
    # new is that the derivation read the bound identity to reach it, which
    # the spy on the one reader of a binding's identities records.
    reader = ksitting.recorded_identities
    repo = _repo(tmp_path, dial="DevStg-Release")
    _amend(repo)
    _bound_verdict(repo, {"SR-001": _sr_digest(repo)})
    calls = []

    def spy(*args, **kwargs):
        calls.append(args)
        return reader(*args, **kwargs)

    monkeypatch.setattr(ksitting, "recorded_identities", spy)
    acts, why = act.owed_acts(repo, VERDICT, "HEAD")
    assert why is None, why
    assert acts == {"amendment": {"reaccepts": ["SR-001"], "verdict": True}}
    assert calls, "the act was derived without reading the bound identity"


def test_a_held_CLARITY_act_whose_text_changed_after_the_verdict_is_refused(tmp_path):
    """Implements: TC-398"""
    repo = _repo(tmp_path, dial="DevStg-Release")
    _amend(repo)
    bound = _sr_digest(repo)
    _bound_verdict(repo, {"SR-001": bound})
    _replace(repo, SRS, "add two integers.", "add two integers exactly.")
    _commit(repo, "edit SR-001 after its verdict")
    committed = _sr_digest(repo)
    acts, why = act.owed_acts(repo, VERDICT, "HEAD")
    assert acts is None, acts
    for word in ("SR-001", bound, committed):
        assert word in why, (word, why)


def test_a_held_CLARITY_act_whose_binding_has_no_identity_is_refused(tmp_path):
    """Implements: TC-398"""
    # A binding written before the identity existed binds no text, so a
    # verdict sat then is re-sat before its held act.
    repo = _repo(tmp_path, dial="DevStg-Release")
    _amend(repo)
    _verdict(repo, AMENDMENT_CLARITY, "amendment", bind=False)
    acts, why = act.owed_acts(repo, VERDICT, "HEAD")
    assert acts is None, acts
    assert "SR-001" in why and _sr_digest(repo) in why, why


def test_a_held_CLARITY_act_whose_link_moved_after_the_verdict_is_refused(tmp_path):
    """Implements: TC-398"""
    repo = _repo(tmp_path, dial="DevStg-Release")
    _amend(repo)
    bound = _sr_digest(repo)
    _bound_verdict(repo, {"SR-001": bound})
    _move_link(repo)
    committed = _sr_digest(repo)
    acts, why = act.owed_acts(repo, VERDICT, "HEAD")
    assert acts is None, acts
    for word in ("SR-001", bound, committed):
        assert word in why, (word, why)


def test_a_binding_over_accepted_cells_alone_refuses_a_row_carrying_a_link(tmp_path):
    """Implements: TC-398"""
    # The shape every binding written before WI-1069 has: a digest of the
    # accepted cells alone. A row carrying a link reads as moved text, so the
    # held act fails closed and the verdict is re-sat.
    repo = _repo(tmp_path, dial="DevStg-Release")
    _amend(repo)
    row = acceptance_record.rows_at(repo, "HEAD", SR_REL, "SR-ID")["SR-001"]
    assert row["SN-Refs"], "the premise: SR-001 carries a link"
    old = acceptance_record.accepted_text_digest(
        SR_REL, "SR-ID", dict(row, **{"SN-Refs": ""})
    )
    _bound_verdict(repo, {"SR-001": old})
    acts, why = act.owed_acts(repo, VERDICT, "HEAD")
    assert acts is None, acts
    for word in ("SR-001", old, _sr_digest(repo)):
        assert word in why, (word, why)


def test_a_held_claim_whose_link_moved_after_its_verdict_is_not_excepted(tmp_path):
    """Implements: TC-398"""
    bound = tmp_path / "bound"
    bound.mkdir()
    repo = _repo(bound, dial="DevStg-Release")
    _amend(repo)
    _bound_verdict(repo, {"SR-001": _sr_digest(repo)})
    _take_amendment_act(repo, ["SR-001"])
    assert _claim_lines(repo) == []  # the premise: the bound act is excepted
    moved = tmp_path / "moved"
    moved.mkdir()
    repo = _repo(moved, dial="DevStg-Release")
    _amend(repo)
    _bound_verdict(repo, {"SR-001": _sr_digest(repo)})
    _move_link(repo)
    _take_amendment_act(repo, ["SR-001"])
    assert _claim_lines(repo), "a link moved after the verdict was excepted"


def test_a_combined_verdict_lists_the_amendment_act_before_the_first_acceptance_act(
    tmp_path,
):
    """Implements: TC-368"""
    repo = _combined_repo(tmp_path)
    acts, why = act.owed_acts(repo, VERDICT, "HEAD")
    assert why is None
    assert list(acts) == ["amendment", "first-acceptance"]
    text, why = act.compose_act(repo, VERDICT, WI)
    assert why is None
    assert text.index("--reaccepts SR-001") < text.index("--accepts")


def test_a_combined_act_interrupted_between_its_commits_lists_only_the_first_acceptance_act(
    tmp_path,
):
    """Implements: TC-368"""
    repo = _combined_repo(tmp_path)
    _take_amendment_act(repo, ["SR-001"])
    acts, why = act.owed_acts(repo, VERDICT, "HEAD")
    assert why is None
    assert acts == {"first-acceptance": {"accepts": {LLR_REL: ["LLR-002"]}}}
    values, _why = act.act_values(repo, VERDICT, WI)
    assert values["amendment_act"] == act.NONE_OWED
    assert "--reaccepts" not in values["acceptance_act"]


def test_a_flip_committed_without_its_copy_is_refused_naming_the_row(tmp_path):
    """Implements: TC-368"""
    repo = _repo(tmp_path)
    _draft(repo)
    _verdict(repo, FIRST_ACCEPTANCE_MIXED, "first-acceptance")
    _replace(repo, LLRS, ",Drafted,,P1", ",Accepted,,P1")
    _commit(repo, "flip LLR-002 with no copy")
    acts, why = act.owed_acts(repo, VERDICT, "HEAD")
    assert acts is None
    assert "LLR-002" in why and "inconsistent" in why, why


def test_a_Drafted_row_present_unchanged_in_a_whole_registry_copy_is_owed(tmp_path):
    """Implements: TC-368"""
    repo = _repo(tmp_path)
    _draft(repo)
    copy = repo / baseline_snapshot.SNAPSHOT_DIR / LLRS
    shutil.copyfile(repo / LLRS, copy)
    _commit(repo, "a whole-registry copy carrying LLR-002 Drafted")
    _verdict(repo, FIRST_ACCEPTANCE_MIXED, "first-acceptance")
    acts, why = act.owed_acts(repo, VERDICT, "HEAD")
    assert why is None
    assert acts == {"first-acceptance": {"accepts": {LLR_REL: ["LLR-002"]}}}


def test_a_reaccept_of_a_row_below_Accepted_is_refused_naming_the_row(tmp_path):
    """Implements: TC-368"""
    repo = _repo(tmp_path)
    _draft(repo)
    _verdict(
        repo,
        "- [CLARITY] LLR-002 Detail -> sub -> sub -> same\n\nVERDICT: CLARITY rows=1\n",
        "amendment",
    )
    acts, why = act.owed_acts(repo, VERDICT, "HEAD")
    assert acts is None
    assert "LLR-002" in why and "inconsistent" in why, why


def test_a_completed_act_owes_none_and_is_refused(tmp_path):
    """Implements: TC-368"""
    repo = _combined_repo(tmp_path)
    values, why = act.act_values(repo, VERDICT, WI)
    assert why is None
    _take_amendment_act(repo, ["SR-001"])
    _take_acceptance_act(repo, ["LLR-002"], values["registries"])
    acts, why = act.owed_acts(repo, VERDICT, "HEAD")
    assert acts is None
    assert "owes no act" in why, why
    text, why = act.compose_act(repo, VERDICT, WI)
    assert text is None and "owes no act" in why


def test_the_rendered_act_commands_survive_a_shell(tmp_path):
    """Implements: TC-368"""
    repo = _repo(tmp_path)
    _draft(repo)
    _verdict(
        repo,
        "- [ACCEPT] LLR-002 -> sub -> chain holds -> ready\n"
        "- [ACCEPT] TC-002 -> sub -> chain holds -> ready\n\n"
        "OUTCOME: ACCEPT rows=2\n",
        "first-acceptance",
    )
    text, why = act.compose_act(repo, VERDICT, WI)
    assert why is None
    lines = [ln.strip() for ln in text.splitlines() if "snapshot --accepts" in ln]
    commands = [ln for ln in lines if ln.startswith("python ")]
    assert len(commands) == 1, lines
    assert _shell_command_count(commands[0]) == 1, commands[0]
    argv = shlex.split(commands[0])
    accepts = baseline_snapshot.parse_accepts(argv[argv.index("--accepts") + 1])
    assert accepts == {LLR_REL: WI, TC_REL: WI}


def test_the_act_reads_HEAD_not_the_working_tree(tmp_path):
    """Implements: TC-368"""
    repo = _repo(tmp_path)
    _draft(repo)
    _verdict(repo, FIRST_ACCEPTANCE_MIXED, "first-acceptance")
    _replace(repo, LLRS, ",Drafted,,P1", ",Accepted,,P1")
    baseline_snapshot.copy_live(
        repo, accepts=baseline_snapshot.parse_accepts("{}={}".format(LLR_REL, WI))
    )
    acts, why = act.owed_acts(repo, VERDICT, "HEAD")
    assert why is None
    assert acts == {"first-acceptance": {"accepts": {LLR_REL: ["LLR-002"]}}}


def test_the_composed_act_brief_names_its_verdict_and_trailer(tmp_path):
    """Implements: TC-368"""
    repo = _repo(tmp_path)
    _amend(repo)
    _verdict(repo, AMENDMENT_CLARITY, "amendment")
    text, why = act.compose_act(repo, VERDICT, WI)
    assert why is None
    assert VERDICT in text
    assert "WI: {}".format(WI) in text
    assert not act.prompts.slots(text)


@pytest.mark.parametrize(
    "layout,scripts",
    [
        ("project-trajectory/scripts/check.py", "project-trajectory/scripts"),
        ("scripts/check.py", "scripts"),
    ],
    ids=["this-repository", "scaffold"],
)
def test_the_filled_act_names_the_repositorys_own_scripts_directory(
    tmp_path, layout, scripts
):
    """Implements: TC-368"""
    # The act brief named `scripts/intake.py`, the scaffold's path, in its
    # instructions and its commands alike, so an act taken in this repository
    # exactly as worded failed (WI-1051). It now takes the scripts directory
    # the reviewer and worker briefs take: every mention of the snapshot
    # script, instruction or command, names the repository's own.
    repo = _combined_repo(tmp_path)
    _write(repo, layout, "")
    _commit(repo, "the layout's scripts directory")
    text, why = act.compose_act(repo, VERDICT, WI)
    assert why is None, why
    commands = [
        ln.strip() for ln in text.splitlines() if ln.strip().startswith("python ")
    ]
    assert len(commands) == 2, commands
    for command in commands:
        assert shlex.split(command)[1] == "{}/intake.py".format(scripts), command
    prefixes = re.findall(r"([\w./-]*)intake\.py", text)
    assert len(prefixes) == 4, prefixes
    assert set(prefixes) == {scripts + "/"}, prefixes


def test_a_two_registry_act_says_which_rows_each_accepts_token_covers(tmp_path):
    """Implements: TC-368"""
    # Moved from the judging brief (WI-572 REVIEW-A round 7, MAJOR 3), where
    # the `--accepts` argument was fixed at composition and the session had
    # to drop a returned registry's token by hand. The act derives it from
    # the committed verdict, and still says which rows each token covers.
    repo = _repo(tmp_path)
    _draft(repo)
    _verdict(
        repo,
        "- [ACCEPT] LLR-002 -> sub -> chain holds -> ready\n"
        "- [ACCEPT] TC-002 -> sub -> chain holds -> ready\n\n"
        "OUTCOME: ACCEPT rows=2\n",
        "first-acceptance",
    )
    values, why = act.act_values(repo, VERDICT, WI)
    assert why is None
    covers = values["accepts_rows"]
    assert "`{}={}` covers LLR-002".format(LLR_REL, WI) in covers
    assert "`{}={}` covers TC-002".format(TC_REL, WI) in covers
    for rel in baseline_snapshot.parse_accepts(values["registries"]):
        assert "`{}=".format(rel) in covers, rel


def test_a_row_ruled_on_two_lines_is_listed_once(tmp_path):
    """Implements: TC-368"""
    # Moved from the judging brief's two-SR token test: a row named twice
    # reads as two rows, and the act's lists are what the session counts.
    repo = _repo(tmp_path)
    _draft(repo)
    _verdict(
        repo,
        "- [ACCEPT] LLR-002 -> sub -> chain of SR-001 -> ready\n"
        "- [ACCEPT] LLR-002 -> sub -> chain of SR-002 -> ready\n\n"
        "OUTCOME: ACCEPT rows=1\n",
        "first-acceptance",
    )
    acts, why = act.owed_acts(repo, VERDICT, "HEAD")
    assert why is None
    assert acts == {"first-acceptance": {"accepts": {LLR_REL: ["LLR-002"]}}}
    values, _why = act.act_values(repo, VERDICT, WI)
    assert values["accepts_rows"].count("LLR-002") == 1


def test_a_retired_row_ruled_CLARITY_beside_a_first_acceptance_is_listed_in_the_reaccepts(
    tmp_path,
):
    """Implements: TC-368"""
    repo = _repo(tmp_path)
    _retire(repo)
    _verdict(repo, RETIRE_COMBINED, "combined", COMBINED_KINDS)
    acts, why = act.owed_acts(repo, VERDICT, "HEAD")
    assert why is None, why
    assert acts == {
        "amendment": {"reaccepts": ["TC-001"], "verdict": False, "retires": ["TC-001"]},
        "first-acceptance": {"accepts": {TC_REL: ["TC-002"]}},
    }
    text, why = act.compose_act(repo, VERDICT, WI)
    assert why is None, why
    assert "Retire" in text and "TC-001" in text
    assert text.index("--reaccepts TC-001") < text.index("--accepts")


def test_a_retirement_and_its_first_acceptance_taken_through_the_snapshot_writer_leave_nothing_owed(
    tmp_path,
):
    """Implements: TC-368"""
    repo = _repo(tmp_path)
    _retire(repo)
    _verdict(repo, RETIRE_COMBINED, "combined", COMBINED_KINDS)
    values, why = act.act_values(repo, VERDICT, WI)
    assert why is None, why
    _take_amendment_act(repo, ["TC-001"])
    acts, why = act.owed_acts(repo, VERDICT, "HEAD")
    assert why is None, why
    assert acts == {"first-acceptance": {"accepts": {TC_REL: ["TC-002"]}}}
    _take_acceptance_act(repo, ["TC-002"], values["registries"])
    acts, why = act.owed_acts(repo, VERDICT, "HEAD")
    assert acts is None and "owes no act" in why, why
    assert act.left_owed(repo, VERDICT, "HEAD") is None


def test_a_retirement_on_a_held_rung_owes_no_act(tmp_path):
    """Implements: TC-368"""
    repo = _repo(tmp_path, dial="DevStg-Release")
    _retire(repo, draft=False)
    _verdict(
        repo,
        "- [CLARITY] TC-001 Status -> Accepted -> (deleted) -> retirement\n\n"
        "VERDICT: CLARITY rows=1\n",
        "amendment",
    )
    acts, why = act.owed_acts(repo, VERDICT, "HEAD")
    assert acts is None and "owes no act" in why, why
    _amend(repo)
    _verdict(
        repo,
        "- [CLARITY] TC-001 Status -> Accepted -> (deleted) -> retirement\n"
        "- [CLARITY] SR-001 Requirement -> add -> add -> same\n\n"
        "VERDICT: CLARITY rows=2\n",
        "amendment",
    )
    acts, why = act.owed_acts(repo, VERDICT, "HEAD")
    assert why is None, why
    assert acts == {"amendment": {"reaccepts": ["SR-001"], "verdict": True}}


def test_a_first_acceptance_of_a_row_absent_from_the_committed_tree_is_refused_naming_it(
    tmp_path,
):
    """Implements: TC-368"""
    repo = _repo(tmp_path)
    _verdict(
        repo,
        "- [ACCEPT] LLR-009 -> x -> chain holds -> ready\n\nOUTCOME: ACCEPT rows=1\n",
        "first-acceptance",
    )
    acts, why = act.owed_acts(repo, VERDICT, "HEAD")
    assert acts is None
    assert "LLR-009" in why and "inconsistent" in why, why


def test_an_acceptance_owed_where_no_acceptance_record_exists_is_refused(tmp_path):
    """Implements: TC-368"""
    repo = tmp_path / "repo"
    repo.mkdir()
    _git(repo, "init", "-q")
    hooks_on(repo)  # every route refuses a checkout without hooks
    pin_autocrlf(repo)
    _git(repo, "config", "user.email", "loop@example.com")
    _git(repo, "config", "user.name", "Loop Test")
    _write(repo, SRS, SPINE_SRS)
    _write(repo, LLRS, SPINE_LLRS + NEW_LLR)
    _write(repo, TCS, SPINE_TCS)
    set_process_key(repo, "authority", "operator_accepts_through", "DevStg-Needs")
    _commit(repo, "a spine with no acceptance record")
    _verdict(repo, FIRST_ACCEPTANCE_MIXED, "first-acceptance")
    acts, why = act.owed_acts(repo, VERDICT, "HEAD")
    assert acts is None
    assert "no acceptance record" in why, why


def test_a_ruled_row_no_compared_tier_holds_is_refused_naming_it(tmp_path):
    """Implements: TC-368"""
    # CLARITY, since an APPROVE of such a row reads as held and owes no act.
    repo = _repo(tmp_path)
    _verdict(
        repo,
        "- [CLARITY] PB-001 Title -> a -> a -> same\n\nVERDICT: CLARITY rows=1\n",
        "amendment",
    )
    acts, why = act.owed_acts(repo, VERDICT, "HEAD")
    assert acts is None
    assert "PB-001" in why and "no compared tier" in why, why


def test_a_verdict_path_outside_the_root_is_refused(tmp_path):
    """Implements: TC-368"""
    repo = _repo(tmp_path)
    _amend(repo)
    _verdict(repo, AMENDMENT_CLARITY, "amendment")
    outside = tmp_path / "elsewhere" / "001-ADJUDICATE-abc1234.md"
    acts, why = act.owed_acts(repo, outside, "HEAD")
    assert acts is None
    assert "lies outside" in why, why


def test_a_flip_under_a_returned_parent_waits_and_the_listed_flips_pass_the_parent_first_check(
    tmp_path,
):
    """Implements: TC-368"""
    repo = _returned_parent(tmp_path)
    _verdict(repo, WAITING, "first-acceptance")
    acts, why = act.owed_acts(repo, VERDICT, "HEAD")
    assert why is None, why
    assert acts == {
        "first-acceptance": {
            "accepts": {LLR_REL: ["LLR-002"]},
            "waiting": {"LLR-003": [("SR-002", "Drafted")]},
        }
    }
    values, why = act.act_values(repo, VERDICT, WI)
    assert why is None, why
    part = values["acceptance_act"]
    flip_line = next(ln for ln in part.splitlines() if "exactly these rows" in ln)
    assert "LLR-002" in flip_line and "LLR-003" not in flip_line, flip_line
    assert "Not in this act" in part and LLR_003_WAITS in part, part
    assert "LLR-003" not in values["accepts_rows"] + values["registries"]
    text, why = act.compose_act(repo, VERDICT, WI)
    assert why is None and LLR_003_WAITS in text, why
    _take_listed(repo, acts, values)
    assert landing_rules.commit_parent_first_lines(repo, "HEAD") == []


def test_a_parent_accepted_in_the_same_act_lets_its_child_be_listed(tmp_path):
    """Implements: TC-368"""
    repo = _returned_parent(tmp_path)
    _verdict(
        repo,
        "- [ACCEPT] SR-002 -> subtract -> chain holds -> ready\n"
        "- [ACCEPT] LLR-003 -> diff -> chain of SR-002 -> ready\n\n"
        "OUTCOME: ACCEPT rows=2\n",
        "first-acceptance",
    )
    acts, why = act.owed_acts(repo, VERDICT, "HEAD")
    assert why is None, why
    assert acts == {
        "first-acceptance": {"accepts": {SR_REL: ["SR-002"], LLR_REL: ["LLR-003"]}}
    }
    values, why = act.act_values(repo, VERDICT, WI)
    assert why is None and "Not in this act" not in values["acceptance_act"], why
    _take_listed(repo, acts, values)
    assert landing_rules.commit_parent_first_lines(repo, "HEAD") == []
    assert act.left_owed(repo, VERDICT, "HEAD") is None


def test_a_test_case_waits_on_a_waiting_design_row_and_names_every_parent(tmp_path):
    """Implements: TC-368"""
    repo = _returned_parent(tmp_path, tc=True)
    _verdict(
        repo,
        "- [ACCEPT] LLR-002 -> sub -> chain holds -> ready\n"
        "- [ACCEPT] LLR-003 -> diff -> chain of SR-002 -> ready\n"
        "- [ACCEPT] TC-003 -> diff -> verifies SR-002 and LLR-003 -> ready\n"
        "- [RETURN] SR-002 -> subtract -> no evidence -> not ready\n\n"
        "OUTCOME: RETURN rows=4\n",
        "first-acceptance",
    )
    acts, why = act.owed_acts(repo, VERDICT, "HEAD")
    assert why is None, why
    assert acts == {
        "first-acceptance": {
            "accepts": {LLR_REL: ["LLR-002"]},
            "waiting": {
                "LLR-003": [("SR-002", "Drafted")],
                "TC-003": [("SR-002", "Drafted"), ("LLR-003", "Drafted")],
            },
        }
    }
    values, why = act.act_values(repo, VERDICT, WI)
    assert why is None, why
    tc_waits = "TC-003 ({}) waiting on SR-002 (Drafted), LLR-003 (Drafted)".format(
        TC_REL
    )
    assert tc_waits in values["acceptance_act"], values["acceptance_act"]
    assert TC_REL not in values["registries"]


def test_a_child_design_row_waits_on_its_returned_parent_design_row(tmp_path):
    """A child design row's flip waits on the parent design row its `Parent`
    names, as a design row's waits on its SR: the act lists LLR-002, names
    LLR-004 waiting on LLR-003, and the listed act, taken, passes the
    parent-first commit judgement. The act reads the rule's own findings, so
    it needs no change of its own (`test_the_wait_is_read_from_the_parent_first_rules_one_predicate`)."""
    repo = _repo(tmp_path)
    _write(repo, LLRS, LLRS_WITH_PARENT)
    _commit(repo, "draft LLR-002, LLR-003 and its child LLR-004")
    _verdict(repo, CHILD_WAITING, "first-acceptance")
    acts, why = act.owed_acts(repo, VERDICT, "HEAD")
    assert why is None, why
    assert acts == {
        "first-acceptance": {
            "accepts": {LLR_REL: ["LLR-002"]},
            "waiting": {"LLR-004": [("LLR-003", "Drafted")]},
        }
    }
    values, why = act.act_values(repo, VERDICT, WI)
    assert why is None, why
    waits = "LLR-004 ({}) waiting on LLR-003 (Drafted)".format(LLR_REL)
    assert waits in values["acceptance_act"], values["acceptance_act"]
    _take_listed(repo, acts, values)
    assert landing_rules.commit_parent_first_lines(repo, "HEAD") == []


def test_a_verdict_whose_only_remaining_act_waits_is_refused_naming_each_row_and_parent(
    tmp_path,
):
    """Implements: TC-368"""
    repo = _returned_parent(tmp_path)
    _verdict(repo, ONLY_WAITING, "first-acceptance")
    refusal = (
        "the verdict {} owes no act that can be taken at HEAD: every flip it "
        "still owes waits on a parent that is not accepted, and a later act lists "
        "each once its parent is accepted: {}".format(VERDICT, LLR_003_WAITS)
    )
    assert act.owed_acts(repo, VERDICT, "HEAD") == (None, refusal)
    assert act.compose_act(repo, VERDICT, WI) == (None, refusal)


def test_the_later_act_derivation_reports_a_waiting_flip_as_owed_and_marked_never_taken(
    tmp_path,
):
    """Implements: TC-368"""
    repo = _returned_parent(tmp_path)
    _verdict(repo, WAITING, "first-acceptance")
    assert act.left_owed(repo, VERDICT, "HEAD") == "flip LLR-002 ({}); flip {}".format(
        LLR_REL, LLR_003_WAITS
    )
    acts, _why = act.owed_acts(repo, VERDICT, "HEAD")
    values, _why = act.act_values(repo, VERDICT, WI)
    _take_listed(repo, acts, values)
    assert act.left_owed(repo, VERDICT, "HEAD") == "flip " + LLR_003_WAITS


def test_once_its_parent_is_accepted_the_same_verdicts_act_lists_the_waiting_flip(
    tmp_path,
):
    """Implements: TC-368"""
    repo = _returned_parent(tmp_path)
    _verdict(repo, ONLY_WAITING, "first-acceptance")
    acts, why = act.owed_acts(repo, VERDICT, "HEAD")
    assert acts is None and "waits on a parent" in why, why
    # The parent's own act, under a later verdict, lands.
    _take_acceptance_act(repo, ["SR-002"], "{}={}".format(SR_REL, WI))
    acts, why = act.owed_acts(repo, VERDICT, "HEAD")
    assert why is None, why
    assert acts == {"first-acceptance": {"accepts": {LLR_REL: ["LLR-003"]}}}


def test_a_parent_registry_that_does_not_parse_refuses_the_derivation_naming_it(
    tmp_path,
):
    """Implements: TC-368"""
    # The design rows' system requirements are read from the first listed
    # carrier, here a TOML file beside the CSV that does not parse: the hook
    # would refuse the act's commit on it, so the derivation refuses first.
    repo = _returned_parent(tmp_path)
    _verdict(repo, WAITING, "first-acceptance")
    _write(repo, SR_REL, "[requirement.SR-001\nstatus = \n")
    _commit(repo, "an SR carrier that does not parse")
    acts, why = act.owed_acts(repo, VERDICT, "HEAD")
    assert acts is None
    for reason in (why, act.left_owed(repo, VERDICT, "HEAD")):
        assert SR_REL in reason and "does not parse" in reason, reason
