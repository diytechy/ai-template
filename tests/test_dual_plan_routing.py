"""Regression tests for the routing-ON dual-plan integration path (WI-215).

Two latent kit defects a downstream (gilbert) hit the first time it actually ran
the routing-ON round with real `--output-format stream-json` templates:

  1. `_dp_routes` and the mid-round planner fallback passed `resolve_enabled`'s
     `(ids, errors)` TUPLE straight into `planner_pair`/`planner_fallback`, which
     iterated it as the pool and crashed (TypeError: unhashable list) *before any
     session launched* — so the routing-ON dual-plan path had never worked.
  2. `_dp_session` returned the RAW json/stream-json event transcript, not the
     session result text, so the round's line-oriented consumers (plan_coverage,
     the {{PLAN}}/{{CRITIQUE}} briefs) parsed garbage and leaked thinking.

The kit's own DP-001 ran a plain-text, routing-off template, so neither fired in
the kit's tests — this file closes that coverage gap.

Implements: TC-076
"""

from conftest import (
    claimed_lane,
    fixture_git,
    hooked_checkout,
    load_script,
    reserved_watermark,
    write_lf,
)
import json
import datetime
from types import SimpleNamespace

import pytest

al = load_script("agent_loop")
# The dual-plan runner lives in plan_runner.py (WI-218 slice C); _dp_session
# resolves run_session in ITS namespace, so the monkeypatch targets pr, not al.
pr = load_script("plan_runner")
pb = load_script("plan_briefs")


@pytest.fixture
def hooked(tmp_path):
    """`tmp_path` as a checkout whose commit hooks are on: the session
    service refuses a launch anywhere else."""
    return hooked_checkout(tmp_path)


def test_planner_logs_coexist_with_worker_numbering_and_index(tmp_path, monkeypatch):
    root = claimed_lane(tmp_path)  # a claimed lane commits its log (WI-960)
    common = pr.session_service.agent_common
    docs = root / "docs"
    logs = docs / "iteration"
    old = common.write_session_log(
        logs, {"session": "002", "stamp": "old", "date": "2026-09-05 10:00"}, "legacy"
    )
    worker = common.write_session_log(
        logs,
        {"session": "003", "stamp": "worker", "train": "wi-1", "phase": "CRITIQUE"},
        "worker",
    )
    # Even an all-numeric UUID must not become a legacy ordinal.
    monkeypatch.setattr(
        pr.session_service.uuid, "uuid4", lambda: SimpleNamespace(hex="1" * 32)
    )
    monkeypatch.setattr(
        pr.session_service, "run_session", lambda *a, **k: (0, "plan result", False)
    )
    assert pr._dp_session(
        "tool", "m", "prompt", root, 1, attribution={"role": "CRITIQUE"}
    )[0]
    planner = next(logs.glob("call_*.log"))
    row = common.read_log_meta(planner)
    datetime.datetime.strptime(row["date"], "%Y-%m-%d %H:%M")
    assert row["started-at"].endswith("Z")
    assert common.next_session_number(logs) == 3
    assert common.next_session_number(logs, "wi-1") == 4
    assert common.phase_draw_ordinal(logs, "CRITIQUE") == 1
    common.regenerate_index(docs)
    index = (docs / "iteration_index.md").read_text()
    assert all(path.name in index for path in (old, worker, planner))


def test_failed_planning_invocations_keep_attribution_and_unknown_usage(
    tmp_path, monkeypatch
):
    root = claimed_lane(tmp_path)  # a claimed lane commits its log (WI-960)
    transcript = json.dumps(
        {
            "type": "result",
            "session_id": "same-conversation",
            "usage": {"input_tokens": 100},
        }
    )
    monkeypatch.setattr(
        pr.session_service, "run_session", lambda *a, **k: (1, transcript, "idle")
    )
    attribution = {
        "source-event": "operator-review",
        "role": "CRITIQUE",
        "provider": "ANTHROPIC",
        "tier": "strong",
        "roster-row": "route-A",
    }
    for _ in range(2):
        assert (
            pr._dp_session(
                "tool", "requested", "prompt", root, 1, attribution=attribution
            )[0]
            is False
        )
    logs = list((root / "docs" / "iteration").glob("*.log"))
    assert len(logs) == 2
    rows = [pr.session_service.agent_common.read_log_meta(p) for p in logs]
    assert len({row["invocation-id"] for row in rows}) == 2
    for row in rows:
        assert row["source-event"] == "operator-review"
        assert row["wi"] == ""
        assert row["role"] == "CRITIQUE"
        assert row["roster-row"] == "route-A"
        assert row["gen_ai.usage.input_tokens"] == "100"
        assert row["gen_ai.usage.output_tokens"] == ""
        assert row["usage-status"] == "partial"
        assert row["session-id"] == "same-conversation"
        assert row["outcome"] == "TIMEOUT"
    # Rereading a retained result cannot create another invocation or log.
    assert pr.session_service.agent_common.read_log_meta(logs[0]) == rows[0]
    assert len(list(logs[0].parent.glob("*.log"))) == 2


def test_a_hat_rooted_at_the_primary_checkout_spools_its_log(tmp_path, monkeypatch):
    """A dual-plan round run from the primary checkout records each hat there,
    and the primary is never a lane (WI-960): the hat's log goes to the
    primary's spool, nothing is committed and trunk's HEAD does not move.

    Implements: TC-384
    """
    claimed_lane(tmp_path)
    primary = tmp_path / "primary"
    head = fixture_git(primary, "rev-parse", "HEAD")
    committed = []
    monkeypatch.setattr(
        pr.session_service.agent_common,
        "commit_telemetry",
        lambda *a, **k: committed.append(1),
    )
    monkeypatch.setattr(
        pr.session_service, "run_session", lambda *a, **k: (0, "plan result", False)
    )
    assert pr._dp_session(
        "tool", "m", "prompt", primary, 1, attribution={"role": "CRITIQUE"}
    )[0]
    assert committed == []
    assert list((primary / "docs" / "iteration").glob("*.log")) == []
    (log,) = pr.session_service.spool_dir(primary).glob("call_*.log")
    assert pr.session_service.agent_common.read_log_meta(log)["role"] == "CRITIQUE"
    assert fixture_git(primary, "rev-parse", "HEAD") == head


# Two strong rows in different families so planner_pair can route a real pair.
REGISTRY_CSV = (
    "Id,Provider,Model,Version,Tier,CmdTemplate,Notes\n"
    "A-STRONG,ANTHROPIC,model-a,1,strong,run {model} {prompt},anthropic strong\n"
    "B-STRONG,OPENAI,model-b,1,strong,run {model} {prompt},openai strong\n"
)


def _routing_repo(tmp_path, enabled_ids):
    docs = tmp_path / "docs"
    docs.mkdir()
    (docs / "agents.csv").write_text(REGISTRY_CSV, encoding="utf-8")
    (docs / "agents-enabled").write_text(
        "\n".join(enabled_ids) + "\n", encoding="utf-8"
    )
    return tmp_path


# --- Bug 1: resolve_enabled tuple unpacking in the dual-plan routing path -----


def test_dp_routes_resolves_a_valid_pool_without_crashing(tmp_path):
    # THE regression: before the fix, resolve_enabled's (ids, errors) tuple was
    # handed to planner_pair, which iterated it and raised TypeError right here.
    root = _routing_repo(tmp_path, ["A-STRONG", "B-STRONG"])
    routes, registry, note = al._dp_routes(root, "strong")
    assert routes is not None, note
    assert registry is not None
    assert {label for label, *_ in routes} == {"A", "B"}


def test_dp_routes_pages_on_unresolvable_id(tmp_path):
    # An unresolvable enable-list id fails loudly (routes None + a naming note),
    # never a crash and never a silent skip.
    root = _routing_repo(tmp_path, ["A-STRONG", "GHOST-ID"])
    routes, registry, note = al._dp_routes(root, "strong")
    assert routes is None
    assert "unresolvable" in note and "GHOST-ID" in note


def test_dp_routes_off_when_no_enable_list(tmp_path):
    docs = tmp_path / "docs"
    docs.mkdir()
    (docs / "agents.csv").write_text(REGISTRY_CSV, encoding="utf-8")
    # No docs/agents-enabled -> routing off (degraded), not a crash.
    routes, registry, note = al._dp_routes(tmp_path, "strong")
    assert routes is None and registry is None and "routing-off" in note


def test_dp_routes_pages_when_enable_list_present_but_registry_broken(tmp_path):
    # Repo-review 2026-07-21 M-30: the enable-list is the consent surface —
    # with it PRESENT, a headerless/missing agents.csv must PAGE (the BUILD
    # workers' preflight posture), never silently drop both hats onto the
    # ambient template. The non-None registry return is the PAGE trigger.
    docs = tmp_path / "docs"
    docs.mkdir()
    (docs / "agents-enabled").write_text("A-STRONG\n", encoding="utf-8")
    (docs / "agents.csv").write_text("not,a,registry\nheader\n", encoding="utf-8")
    routes, registry, note = al._dp_routes(tmp_path, "strong")
    assert routes is None
    assert registry is not None  # the caller PAGEs on this shape
    assert "agents.toml unreadable/malformed" in note
    # Missing file entirely: same loud outcome.
    (docs / "agents.csv").unlink()
    routes2, registry2, note2 = al._dp_routes(tmp_path, "strong")
    assert routes2 is None and registry2 is not None
    assert "agents.toml unreadable/malformed" in note2


# --- Bug 2: _dp_session reduces a json/stream-json transcript to result text ---


@pytest.mark.usefixtures("hooked")
def test_dp_session_reduces_stream_json_to_result_text(tmp_path, monkeypatch):
    transcript = (
        '{"type":"assistant","message":"thinking out loud"}\n'
        '{"type":"result","result":"P1 | the real plan text"}\n'
    )
    monkeypatch.setattr(
        pr.session_service, "run_session", lambda *a, **k: (0, transcript, False)
    )
    ok, output = pr._dp_session("tmpl {prompt}", "m", "prompt", tmp_path, 10)
    assert ok is True
    assert output == "P1 | the real plan text"


@pytest.mark.usefixtures("hooked")
def test_dp_session_passes_plain_text_through(tmp_path, monkeypatch):
    monkeypatch.setattr(
        pr.session_service,
        "run_session",
        lambda *a, **k: (0, "P1 | plan\nP2 | plan\n", False),
    )
    ok, output = pr._dp_session("tmpl {prompt}", "m", "prompt", tmp_path, 10)
    assert ok is True
    assert output == "P1 | plan\nP2 | plan\n"


@pytest.mark.usefixtures("hooked")
def test_dp_session_failed_session_is_not_reduced(tmp_path, monkeypatch):
    # A failed session keeps its raw output (ok False); no result reduction.
    monkeypatch.setattr(
        pr.session_service, "run_session", lambda *a, **k: (1, "boom", False)
    )
    ok, output = pr._dp_session("tmpl {prompt}", "m", "prompt", tmp_path, 10)
    assert ok is False
    assert output == "boom"


# --- review-17c M4: the registry's tag-rank override reaches dual-plan routing --


def test_dp_routes_honors_registry_tag_rank_override(tmp_path):
    # A version-less enable token must resolve under the registry's own
    # `# tag-rank:` override — the same rule main() applies — so a dual-plan
    # round routes the same concrete row as every ordinary session. Before the
    # fix, _dp_routes called resolve_enabled without the tag rank and resolved
    # A-GA here (the DEFAULT maturity order) while the main loop resolved
    # A-BETA.
    docs = tmp_path / "docs"
    docs.mkdir()
    (docs / "agents.csv").write_text(
        "Id,Provider,Model,Version,Tier,CmdTemplate,Notes\n"
        "# tag-rank: beta>ga\n"
        "A-GA,ANTHROPIC,model-a,ga,strong,run {model} {prompt},ga row\n"
        "A-BETA,ANTHROPIC,model-a,beta,strong,run {model} {prompt},beta row\n"
        "B-STRONG,OPENAI,model-b,1,strong,run {model} {prompt},openai strong\n",
        encoding="utf-8",
    )
    (docs / "agents-enabled").write_text(
        "ANTHROPIC-MODEL-A\nB-STRONG\n", encoding="utf-8"
    )
    routes, _registry, note = al._dp_routes(tmp_path, "strong")
    assert routes is not None, note
    ids = {r[4] for r in routes}
    assert "A-BETA" in ids and "A-GA" not in ids


# --- L-28 / WI-265: the mechanical-repair prompt never carries the rival's -----
# coverage. `coverage_fails` holds BOTH plans' `plan_coverage: FAIL - <file>:`
# lines; the repair critique for a plan must be filtered to that plan's OWN file
# lines. When a plan owns no fail line, the payload must NOT fall back to the
# full report (which contains the rival's lines) — the pre-change
# `own_fails or coverage_fails` fallback was that residual leak.

# Only plan-B fails; plan-A owns no FAIL line.
_COVERAGE_FAILS_B_ONLY = (
    "plan_coverage: FAIL - plan-B.md: clause C9 cited but not declared in the goal\n"
    "plan_coverage: FAIL - plan-B.md: Q2 cites undeclared interface IF-999"
)


def test_repair_critique_for_a_omits_rivals_fail_lines():
    # THE regression: A owns no fail line, so its repair critique must carry a
    # generic own-clauses instruction and NONE of plan-B's coverage. Against the
    # old `own_fails or coverage_fails` fallback, B's lines leaked in verbatim.
    crit = pr._repair_critique(_COVERAGE_FAILS_B_ONLY, "plan-A.md")
    assert "plan-B.md" not in crit
    assert "C9" not in crit and "IF-999" not in crit
    assert "MECHANICAL REPAIR ONLY" in crit  # still a valid repair payload


def test_repair_critique_keeps_only_the_owning_plans_lines():
    # With both plans failing, each hat sees ONLY its own file's lines.
    both = (
        "plan_coverage: FAIL - plan-A.md: C1 cited but not delivered\n"
        + _COVERAGE_FAILS_B_ONLY
    )
    crit_a = pr._repair_critique(both, "plan-A.md")
    assert "plan-A.md" in crit_a and "C1" in crit_a
    assert "plan-B.md" not in crit_a and "C9" not in crit_a


def test_repair_prompt_for_a_contains_no_plan_b_content():
    # End-to-end through the real planner template: the assembled A repair
    # prompt (CRITIQUE slot = the filtered payload) contains no plan-B lines,
    # and the planner template declares no COVERAGE_REPORT slot at all.
    crit = pr._repair_critique(_COVERAGE_FAILS_B_ONLY, "plan-A.md")
    planner_tmpl = pb.strip_dispatcher_block(pb.load_template(pb.HAT_PLANNER))
    prompt = pb.assemble(
        pb.HAT_PLANNER,
        {
            "GOAL_BRIEF": "C1: do the thing.",
            "SR_SURFACE": "- SR-001 — one",
            "IF_REGISTRY": "| IF-ID |\n|---|",
            "OWN_PLAN": "| P1 | ... |",
            "CRITIQUE": crit,
            # WI-446: the planner template gained the hats slot (SN-036). Empty
            # here — this test is about what must NOT reach a repair prompt.
            pb.HAT_QUESTIONS_SLOT: "",
            # WI-1029: the planner template declares the component-context slot.
            "COMPONENT_CONTEXT": "",
        },
        planner_tmpl,
    )
    assert "plan-B.md" not in prompt
    assert "C9" not in prompt and "IF-999" not in prompt


def test_full_coverage_report_reaches_only_critic_and_arbiter_hats():
    # The full report (per-plan sets + the pairwise "only plan-B.md: ..." diff)
    # is a legitimate CRITIQUE/ARBITER input, but the planner template must not
    # even offer a slot for it — so a repair prompt can never carry it (L-28).
    planner_slots = pb._placeholders(pb.load_template(pb.HAT_PLANNER))
    critic_slots = pb._placeholders(pb.load_template(pb.HAT_CRITIC))
    arbiter_slots = pb._placeholders(pb.load_template(pb.HAT_ARBITER))
    assert "COVERAGE_REPORT" not in planner_slots
    assert "COVERAGE_REPORT" in critic_slots
    assert "COVERAGE_REPORT" in arbiter_slots


# --- An unreadable registry the round reads pages (WI-1136) -------------------

_ROUND_ROWS = {
    "docs/requirements/system-requirements.toml": (
        '[requirement.SR-001]\ntitle = "a need"\n'
    ),
    "docs/requirements/interfaces.toml": (
        '[interface.IF-001]\nowner = "CMP-001"\nchannel = "call"\n'
    ),
    "docs/requirements/low-level-requirements.toml": (
        '[design.LLR-001]\nsr_refs = ["SR-001"]\nconstrains = ["IF-001"]\n'
    ),
    "docs/test/test-cases.toml": '[test.TC-001]\nverifies = ["LLR-001"]\n',
    "docs/requirements/components.toml": '[component.CMP-001]\nname = "the first"\n',
}
_ROUND_ROW = {
    "WI-ID": "WI-9",
    "Title": "A contested row",
    "SR-Refs": "SR-001",
    "Predecessors": "",
    "SpecRef": "docs/goal.md",
    "Workstream": "",
    "SafetyClass": "",
}


def _round_repo(root, unreadable):
    """A repository the round reads, its registries readable but the one at
    `unreadable`, written as malformed TOML."""
    files = dict(
        _ROUND_ROWS,
        **{
            "docs/goal.md": "C1: the widget parses.\n",
            pr.PLAN_RUBRIC: "# Rubric\n",
            "docs/id-watermark": reserved_watermark({}),
            unreadable: "[broken\nowner =\n",
        },
    )
    for rel, text in files.items():
        write_lf(root, rel, text)
    return root


# Every registry the round reads through the carrier before its brief: the
# requirement and interface registries at its surface read, the rest first when
# its directory allocation raises the id watermark (the live id sweep).
_ROUND_REGISTRIES = {
    "requirement": "docs/requirements/system-requirements.toml",
    "interface": "docs/requirements/interfaces.toml",
    "design": "docs/requirements/low-level-requirements.toml",
    "test-case": "docs/test/test-cases.toml",
    "component": "docs/requirements/components.toml",
    "needs": "docs/requirements/stakeholder-needs.toml",
    "open-items": "docs/requirements/open-items.toml",
    "frame": "docs/requirements/external.toml",
    "assumptions": "docs/requirements/assumptions.toml",
}


@pytest.mark.parametrize(
    "unreadable", list(_ROUND_REGISTRIES.values()), ids=list(_ROUND_REGISTRIES)
)
def test_an_unreadable_registry_the_round_reads_pages_and_leaves_no_round(
    tmp_path, monkeypatch, unreadable
):
    """Each registry the round reads before its brief, made unreadable in turn
    while the others read, pages with the planning-context reason naming it,
    before any planner brief or session, leaving no round directory and the
    identifier watermark as it was: at the surface read for the requirement and
    interface registries, and when the round allocates its directory and
    raises the watermark for the rest.

    Implements: TC-076"""
    root = _round_repo(tmp_path, unreadable)
    mark = (root / "docs" / "id-watermark").read_bytes()
    composed, launched = [], []
    real_assemble = pr.plan_briefs.assemble

    def assemble(hat, *args, **kwargs):
        composed.append(hat)
        return real_assemble(hat, *args, **kwargs)

    monkeypatch.setattr(pr.plan_briefs, "assemble", assemble)
    monkeypatch.setattr(
        pr, "_dp_session", lambda *a, **k: launched.append(a) or (False, "")
    )
    outcome, detail = pr.run_dual_plan_round(
        root, "WI-9", _ROUND_ROW, "unused", "unused", 1
    )
    assert outcome == "PAGE", detail
    assert detail.startswith("the planning context is unusable: "), detail
    assert unreadable in detail.replace("\\", "/"), detail
    assert composed == [] and launched == []
    assert list((root / "docs" / "plans").glob("*")) == []
    assert (root / "docs" / "id-watermark").read_bytes() == mark
