"""The session service's keep operation: adjudicator session retention.

Retention rides the service's act and record steps: resuming by id, reading
occupancy, draining and resetting, and the keep-warm ping are all ordinary
calls through `session_service`, and the layer is INERT at the shipped
`[adjudicator] context_reset_pct = 0`. The rules and the store are
`session_keep`'s. Driven in memory with an injected launch over the recorded
fixtures in `tests/golden/sessions/` (all three LIVE: the claude one
recorded 2026-09-28, the codex and opencode ones 2026-09-30, WI-541). The store lives under a temporary repository root.

Implements: TC-266, TC-268, TC-303
"""

import errno
import io
import json
import os
import subprocess
import threading
import time
import tomllib
from pathlib import Path

import pytest

from conftest import ROOT, claimed_lane, fixture_git, load_script, trunk_repo

svc = load_script("session_service")
keep = load_script("session_keep")
adapters = load_script("session_adapters")
common = load_script("agent_common")


# Every retained launch here prepares with a resolvable runner (WI-846).
pytestmark = [pytest.mark.usefixtures("retained_runners"), pytest.mark.smoke]

GOLDEN = Path(__file__).parent / "golden" / "sessions"
TEMPLATES = {
    "ANTHROPIC": "claude -p --model {model} --output-format stream-json --verbose",
    "OPENAI": "codex exec --model {model}",
    "OPENCODE": "opencode run --dir . -m {model} --auto",
}
STREAMS = {
    "ANTHROPIC": "claude-stream-json.jsonl",
    "OPENAI": "codex-exec-json.jsonl",
    "OPENCODE": "opencode-run-json.jsonl",
}
ON = keep.KeepConfig(context_reset_pct=50, keepwarm_minutes=50)


@pytest.fixture(autouse=True)
def _hooks_on(monkeypatch):
    """The commit-hooks reader reads every checkout's hooks on, so a call
    launches: the session service refuses a launch anywhere else. The
    reader's own refusal and admission over a real checkout are pinned in
    tests/test_commit_hooks.py and tests/test_hooks_on_routes.py."""
    monkeypatch.setattr(svc.commit_hooks, "hooks_refusal", lambda root: None)


@pytest.fixture(autouse=True)
def _claude_token(monkeypatch, tmp_path):
    """A canary long-lived token for a token account (WI-846, re-pointed at
    the account by WI-798: the token binds to the declared account whose
    `token_file_variable` names this variable, never to a family), so a
    planned keep or a keep-warm ping on such an account launches;
    tests/test_adjudicator_token.py tests the token itself."""
    token = tmp_path / "token" / "claude-token"
    token.parent.mkdir()
    token.write_text("canary-token", encoding="utf-8")
    monkeypatch.setenv("AGENT_CLAUDE_TOKEN_FILE", str(token))


@pytest.fixture(autouse=True)
def _codex_home(monkeypatch, tmp_path):
    """The ambient codex home an unqualified codex route reads its rollouts
    under (WI-798: an ambient entry has no kit-held home), a temporary one so
    no test writes beside the repository; a test that needs another sets its
    own."""
    monkeypatch.setenv("CODEX_HOME", str(tmp_path / "codex-home"))


def _fixture(name):
    return (GOLDEN / name).read_text(encoding="utf-8")


def _launch(stream, code=0, timed_out=False, seen=None, envs=None):
    def run(argv, root, timeout, **kwargs):
        if seen is not None:
            seen.append(list(argv))
        if envs is not None:
            envs.append(kwargs.get("env"))
        if "--output-last-message" in argv:
            path = argv[argv.index("--output-last-message") + 1]
            Path(path).write_text("VERDICT", encoding="utf-8")
        return code, stream, timed_out

    return run


def _call(tmp_path, family, kept, runner, role="ADJUDICATE"):
    return svc.Call(
        root=tmp_path,
        role=role,
        template=TEMPLATES[family],
        model="m",
        prompt="judge",
        provider=family,
        route_id=family + "-ROUTE",
        keep=kept,
        runner=runner,
    )


ROUTE_ROWS = "".join(
    '[agent.{f}-ROUTE]\nfamily = "{f}"\nmodel = "m"\nversion = "1"\n'
    'tier = "strong"\ncmd_template = "{t}"\nenv = ""\nnotes = "test row"\n\n'.format(
        f=family, t=template
    )
    for family, template in TEMPLATES.items()
)
# The token account a retained Claude launch authenticates on (WI-846's token,
# bound to a declared account by WI-798: its `token_file_variable` names the
# variable the `_claude_token` fixture sets).
TOKEN_ACCOUNT = "TOKACCT"
ROUTE_ROWS += (
    '[account.TOKACCT]\ncli = "claude"\nnotes = "test token account"\n'
    'token_file_variable = "AGENT_CLAUDE_TOKEN_FILE"\n'
)


def _route(tmp_path, family="ANTHROPIC", route_id=None):
    """The registry row a test's caller SELECTED: read once from the test's
    registry (`ROUTE_ROWS`, written here unless the test wrote its own)."""
    registry = Path(tmp_path) / "docs" / "agents.toml"
    if not registry.exists():
        registry.parent.mkdir(parents=True, exist_ok=True)
        registry.write_text(ROUTE_ROWS, encoding="utf-8")
    rows = svc.agent_route.load_registry(registry)[0]
    return rows.get(route_id or family + "-ROUTE")


def _account(tmp_path, account):
    """The declared account `account` of the test's registry, or None (the
    ambient login) for none."""
    if not account:
        return None
    registry = Path(tmp_path) / "docs" / "agents.toml"
    _route(tmp_path)  # the registry, written unless the test wrote its own
    return svc.agent_route.load_registry(registry)[0].accounts[account]


def _prepared(tmp_path, family="ANTHROPIC", route_id=None, account=""):
    """The validated launch every retained Keep carries (WI-846): one helper,
    so a test builds its Keeps the way the session service does, from the
    selected row and account (WI-798; "" the ambient login)."""
    row = _route(tmp_path, family, route_id)
    return svc.prepare_launch(tmp_path, row, _account(tmp_path, account))


def _warm_prepare(tmp_path):
    """`take_warm_lease`'s `prepare` for a test's ANTHROPIC route and its
    entry's account ("" the ambient login)."""
    return lambda route_id, account: (
        _prepared(tmp_path, route_id=route_id, account=account),
        "",
    )


def _keep(
    tmp_path, cfg, family="ANTHROPIC", wi="WI-1", brief="disposition", account="", **kw
):
    kw.setdefault("lease_wait", 0)
    kw.setdefault("prepared", _prepared(tmp_path, family, account=account))
    return keep.keep_for(
        tmp_path,
        cfg,
        role="ADJUDICATE",
        brief=brief,
        family=family,
        route_id=family + "-ROUTE",
        wi=wi,
        account=account,
        **kw,
    )


# --- dial 0: the layer is inert (TC-266) ----------------------------------------


def test_the_shipped_dial_is_off_and_this_repo_shares_its_structure():
    """The template ships the dial off; this repo's VALUE may diverge (it is
    on at 55 since WI-835, operator ruling (b)) while its keys stay the same."""
    live = tomllib.loads((ROOT / "docs" / "process.toml").read_text(encoding="utf-8"))
    kit = (ROOT / "project-trajectory" / "process.toml.template").read_text(
        encoding="utf-8"
    )
    template = tomllib.loads(kit)
    assert template["adjudicator"]["context_reset_pct"] == 0
    assert live["adjudicator"]["context_reset_pct"] == 55
    assert set(live["adjudicator"]) == set(template["adjudicator"])
    # And retains first acceptances too (operator, 2026-10-05,
    # docs/decisions/wi-835.toml#D-007), since WI-841 the Done-when brief and
    # the combined lane-checkpoint sitting, and since WI-865 the dispute
    # sitting; the template's list is unchanged.
    assert keep.keep_config(ROOT) == keep.KeepConfig(
        context_reset_pct=55,
        retain_for=(
            "disposition",
            "amendment",
            "evidence-gap",
            "first-acceptance",
            "done-when",
            "combined",
            "dispute",
        ),
    )


def test_at_dial_zero_an_adjudication_launches_exactly_as_a_fresh_session(
    tmp_path, monkeypatch
):
    ran = []
    monkeypatch.setattr(svc, "cli_version", lambda *a, **k: ran.append(a) or "")

    def unread(*a, **k):
        raise AssertionError("an uncovered call read the store")

    monkeypatch.setattr(svc.session_keep, "_read_record", unread)
    kept = svc.plan_keep(
        tmp_path,
        keep.KeepConfig(),
        route=_route(tmp_path),
        role="ADJUDICATE",
        brief="disposition",
        wi="WI-1",
    )
    assert kept is None and ran == []  # nothing minted, no version read
    stream = _fixture(STREAMS["ANTHROPIC"])
    retained, fresh, envs = [], [], []
    svc.act(
        _call(tmp_path, "ANTHROPIC", kept, _launch(stream, seen=retained, envs=envs))
    )
    svc.act(_call(tmp_path, "ANTHROPIC", None, _launch(stream, seen=fresh, envs=envs)))
    assert retained == fresh
    assert envs == [None, None]  # the ambient environment, exactly
    assert "--session-id" not in retained[0] and "--resume" not in retained[0]
    assert not keep.store_dir(tmp_path).exists()


def test_a_missing_or_malformed_table_reads_as_the_off_dial(tmp_path):
    (tmp_path / "docs").mkdir()
    assert keep.keep_config(tmp_path) == keep.KeepConfig()
    (tmp_path / "docs" / "process.toml").write_text(
        '[adjudicator]\ncontext_reset_pct = "lots"\n', encoding="utf-8"
    )
    assert not keep.keep_config(tmp_path).enabled


def test_the_keep_configuration_reads_each_adjudicator_setting(tmp_path):
    """The adjudicator table's four settings: the reset percent, the
    retained classes, the keep-warm minutes and the same-artifact reset."""
    (tmp_path / "docs").mkdir()
    (tmp_path / "docs" / "process.toml").write_text(
        '[adjudicator]\ncontext_reset_pct = 40\nretain_for = ["amendment"]\n'
        "keepwarm_minutes = 30\nreset_on_same_artifact = true\n",
        encoding="utf-8",
    )
    assert keep.keep_config(tmp_path) == keep.KeepConfig(
        context_reset_pct=40,
        retain_for=("amendment",),
        keepwarm_minutes=30,
        reset_on_same_artifact=True,
    )


@pytest.mark.parametrize(
    "line,setting",
    [
        ("context_reset_pct = true", "context_reset_pct"),
        ("context_reset_pct = 150", "context_reset_pct"),
        ("context_reset_pct = -1", "context_reset_pct"),
        ('retain_for = "amendment"', "retain_for"),
        ('keepwarm_minutes = "30"', "keepwarm_minutes"),
        ('reset_on_same_artifact = "yes"', "reset_on_same_artifact"),
    ],
    ids=[
        "boolean-percent",
        "percent-150",
        "percent-minus-one",
        "classes-not-a-list",
        "minutes-a-string",
        "same-artifact-a-string",
    ],
)
def test_each_malformed_adjudicator_setting_reads_its_default(tmp_path, line, setting):
    """A value outside its type or range reads as that setting's default: a
    boolean is no percent, and a percent runs from 0 to 100."""
    (tmp_path / "docs").mkdir()
    (tmp_path / "docs" / "process.toml").write_text(
        "[adjudicator]\n" + line + "\n", encoding="utf-8"
    )
    read = getattr(keep.keep_config(tmp_path), setting)
    default = getattr(keep.KeepConfig(), setting)
    assert read == default and type(read) is type(default)


def test_only_a_retained_adjudication_class_is_kept(tmp_path):
    assert _keep(tmp_path, ON, brief="first-acceptance") is None
    assert not keep.applies(ON, "REVIEW-A", "disposition", "R")
    assert _keep(tmp_path, ON) is not None


@pytest.mark.parametrize(
    "role,brief,scope",
    [
        ("ADJUDICATE", "disposition", ""),
        ("REVIEW-A", "", "wi-1@base:REVIEW-A:iteration"),
        ("REVIEW-B", "", "wi-1@base:REVIEW-B:iteration"),
    ],
    ids=["adjudication", "review-a", "review-b"],
)
def test_a_call_on_no_named_route_or_outside_its_scope_is_never_kept(
    tmp_path, role, brief, scope
):
    """A call is covered only on a named route: an adjudication with no
    review scope, or a review round of either phase with one."""
    both = keep.KeepConfig(context_reset_pct=50, review_reset_pct=50)
    assert keep.applies(both, role, brief, "R", scope)
    assert not keep.applies(both, role, brief, "", scope)
    assert not keep.applies(both, role, brief, "R", "" if scope else "a-scope")


def test_a_keep_is_never_built_without_its_prepared_launch(tmp_path):
    """The prepared launch is required: neither the keep nor the hold it
    returns can be had without it, and nothing is written trying.

    Implements: TC-267
    """
    with pytest.raises(TypeError):
        keep.keep_for(
            tmp_path,
            ON,
            role="ADJUDICATE",
            brief="disposition",
            family="ANTHROPIC",
            route_id="ANTHROPIC-ROUTE",
            wi="WI-1",
            lease_wait=0,
        )
    assert not keep.store_dir(tmp_path).exists()
    with pytest.raises(TypeError):
        keep.Keep(
            family="ANTHROPIC",
            route_id="ANTHROPIC-ROUTE",
            session_id="",
            wi="WI-1",
            governing="",
            cfg=ON,
        )


def test_the_dispatcher_keeps_nothing_warm_at_dial_zero(tmp_path):
    assert svc.keep_warmer(tmp_path, keep.KeepConfig()) is None
    assert svc.keep_warmer(tmp_path, keep.KeepConfig(context_reset_pct=50)) is None
    assert not keep.store_dir(tmp_path).exists()


def _loop_ctx(root):
    from types import SimpleNamespace

    _route(root)  # the registry the loop selects from
    registry = svc.agent_route.load_registry(Path(root) / "docs" / "agents.toml")[0]
    return SimpleNamespace(
        root=root,
        prompt_templates={},
        args=SimpleNamespace(session_timeout=60),
        registry=registry,
    )


PLAN = {
    "phase": "ADJUDICATE",
    "brief": "disposition",
    "route_family": "ANTHROPIC",
    "route_id": "ANTHROPIC-ROUTE",
    "tmpl": TEMPLATES["ANTHROPIC"],
    "session_env": None,
}


def test_the_loop_retains_nothing_at_the_shipped_dial(tmp_path):
    al = load_script("agent_loop")
    assert al.adjudication_keep(_loop_ctx(tmp_path), PLAN, "WI-1") is None


# --- dial on: resume and occupancy per provider (TC-267) -----------------------


@pytest.mark.parametrize(
    "family,session_id,used",
    [
        ("ANTHROPIC", None, 48267),
        ("OPENAI", "01a0f5b5-ff52-73c1-b233-c11dd3defd4d", ""),
        ("OPENCODE", "ses_f0a498817ffe2U5tfcBE7s7Q2I", 10787),
    ],
)
def test_a_first_adjudication_mints_and_the_next_resumes(
    tmp_path, family, session_id, used
):
    """Implements: TC-267"""
    seen = []
    stream = _fixture(STREAMS[family])
    first = svc.act(
        _call(tmp_path, family, _keep(tmp_path, ON, family), _launch(stream, seen=seen))
    )
    record = keep.store_load(tmp_path, family, family + "-ROUTE")
    assert record["state"] == "active" and record["generation"] == 1
    if family == "ANTHROPIC":
        # claude takes a pre-minted id; the others report theirs.
        minted = seen[0][seen[0].index("--session-id") + 1]
        assert record["session_id"] == minted
    else:
        assert record["session_id"] == session_id
    assert record["occupancy"] == used
    assert record["window"] == first.metrics.get("context-window", "")
    assert first.metrics["session-gen"] == 1
    assert record["judged"] == ["WI-1"]
    assert "lease" not in record  # released when the call was bookkept

    svc.act(
        _call(tmp_path, family, _keep(tmp_path, ON, family), _launch(stream, seen=seen))
    )
    resumed = seen[1]
    sid = record["session_id"]
    if family == "ANTHROPIC":
        assert resumed[resumed.index("--resume") + 1] == sid
    elif family == "OPENAI":
        at = resumed.index("exec")
        assert resumed[at + 1 : at + 3] == ["resume", sid]
    else:
        assert resumed[resumed.index("--session") + 1] == sid


def test_codex_resume_drops_a_working_directory_and_ephemeral_flag():
    """Implements: TC-267"""
    argv = adapters.adapter_for(["codex"]).resume(
        ["codex", "exec", "-C", "/elsewhere", "--ephemeral", "--json"], "T1"
    )
    assert argv[:4] == ["codex", "exec", "resume", "T1"]
    assert "-C" not in argv and "--ephemeral" not in argv


def test_a_retained_codex_route_runs_under_its_dedicated_home_and_reads_occupancy(
    tmp_path, monkeypatch
):
    """The route-level path: a retained codex adjudication on a codex ACCOUNT
    launches with that account's CODEX_HOME (WI-798, re-pointed from the
    retired per-family home), and its occupancy is read from the rollout
    under that home.

    Implements: TC-267
    """
    thread = "01a0f5b5-ff52-73c1-b233-c11dd3defd4d"
    config = tmp_path / "user-config"
    monkeypatch.setenv("APPDATA" if os.name == "nt" else "XDG_CONFIG_HOME", str(config))
    home = config / "project-trajectory" / "accounts" / "CODEX1"
    home.mkdir(parents=True)  # a login account's home: the person provisions it
    _route(tmp_path)
    with (tmp_path / "docs" / "agents.toml").open("a", encoding="utf-8") as handle:
        handle.write('[account.CODEX1]\ncli = "codex"\nnotes = "test"\n')
    registry = svc.agent_route.load_registry(tmp_path / "docs" / "agents.toml")[0]
    prepared = svc.prepare_launch(
        tmp_path, registry["OPENAI-ROUTE"], registry.accounts["CODEX1"]
    )
    kept = _keep(tmp_path, ON, "OPENAI", prepared=prepared, account="CODEX1")
    assert kept.home_env["CODEX_HOME"] == str(home)
    assert not (keep.store_dir(tmp_path) / "home").exists()  # no family home
    day = home / "sessions" / "2026" / "09" / "30"
    day.mkdir(parents=True)
    (day / "rollout-2026-09-30T23-25-40-{}.jsonl".format(thread)).write_text(
        _fixture("codex-rollout.jsonl"), encoding="utf-8"
    )
    envs = []
    out = svc.act(
        _call(
            tmp_path,
            "OPENAI",
            kept,
            _launch(_fixture(STREAMS["OPENAI"]), envs=envs),
        )
    )
    assert envs[0]["CODEX_HOME"] == str(home)
    assert out.metrics["context-used"] == 15224
    assert (
        keep.store_load(tmp_path, "OPENAI", "OPENAI-ROUTE", account="CODEX1")["pct"]
        == 6
    )
    assert keep.store_load(tmp_path, "OPENAI", "OPENAI-ROUTE") is None


def test_an_unqualified_retained_route_retains_under_the_ambient_environment(
    tmp_path,
):
    """An unqualified entry has no account home: its keep carries none, its
    retained call launches under the ambient environment, and its record is
    the ambient login's, with no account home created.

    Implements: TC-267
    """
    kept = _keep(tmp_path, ON)
    assert kept.account == "" and kept.home_env == {}
    envs = []
    svc.act(_call(tmp_path, "ANTHROPIC", kept, _launch(_claude_stream(10), envs=envs)))
    assert envs == [None]  # the ambient environment, exactly
    record = _state(tmp_path)
    assert record["account"] == "" and record["session_id"]
    assert not (keep.user_config_dir() / "project-trajectory" / "accounts").exists()


def test_an_unretained_codex_call_reads_occupancy_under_the_inherited_home(
    tmp_path, monkeypatch
):
    thread = "01a0f5b5-ff52-73c1-b233-c11dd3defd4d"
    day = tmp_path / "home" / "sessions" / "2026"
    day.mkdir(parents=True)
    (day / "rollout-x-{}.jsonl".format(thread)).write_text(
        _fixture("codex-rollout.jsonl"), encoding="utf-8"
    )
    monkeypatch.setenv("CODEX_HOME", str(tmp_path / "home"))
    out = svc.act(_call(tmp_path, "OPENAI", None, _launch(_fixture(STREAMS["OPENAI"]))))
    assert out.metrics["context-used"] == 15224  # env=None inherits CODEX_HOME


# --- dial on: the reset rules (TC-267) ------------------------------------------


def _claude_stream(pct, window=1000000, is_error=False, sid="S"):
    used = pct * window // 100
    return "\n".join(
        [
            json.dumps(
                {
                    "type": "assistant",
                    "message": {
                        "model": "m",
                        "usage": {"input_tokens": used, "output_tokens": 1},
                    },
                }
            ),
            json.dumps(
                {
                    "type": "result",
                    "is_error": is_error,
                    "session_id": sid,
                    "usage": {"input_tokens": used, "output_tokens": 1},
                    "modelUsage": {"m": {"contextWindow": window}},
                }
            ),
        ]
    )


def _adjudicate(tmp_path, cfg, stream, wi="WI-1", code=0, timed_out=False, **kw):
    return svc.act(
        _call(
            tmp_path,
            "ANTHROPIC",
            _keep(tmp_path, cfg, wi=wi, **kw),
            _launch(stream, code=code, timed_out=timed_out),
        )
    )


def _state(tmp_path, account=""):
    return keep.store_load(tmp_path, "ANTHROPIC", "ANTHROPIC-ROUTE", account=account)


def _rows(**statuses):
    """Work-item rows: `WI_n="status[:adjudication][:pred=WI-m]"`."""
    rows = {}
    for key, spec in statuses.items():
        parts = spec.split(":")
        row = {"Status": parts[0], "SafetyClass": "", "Predecessors": ""}
        for part in parts[1:]:
            if part == "adjudication":
                row["SafetyClass"] = "adjudication"
            elif part.startswith("pred="):
                row["Predecessors"] = part[5:]
        rows[key.replace("_", "-")] = row
    return rows


def test_a_session_under_the_dial_stays_active(tmp_path):
    """Implements: TC-267"""
    _adjudicate(tmp_path, ON, _claude_stream(20))
    assert _state(tmp_path)["state"] == "active"
    assert _state(tmp_path)["pct"] == 20


def test_cresting_the_dial_drains_and_does_not_retire(tmp_path):
    """Implements: TC-267"""
    out = _adjudicate(tmp_path, ON, _claude_stream(60))
    assert _state(tmp_path)["state"] == "draining"
    assert out.metrics["reset-reason"] == "crest 60% >= 50%"
    at = tmp_path / "at-the-dial"  # an occupancy exactly at the dial drains too
    out = _adjudicate(at, ON, _claude_stream(50))
    assert _state(at)["state"] == "draining"
    assert out.metrics["reset-reason"] == "crest 50% >= 50%"


def test_a_draining_session_resumes_while_its_chain_has_a_queued_adjudication(
    tmp_path,
):
    """Implements: TC-267"""
    _adjudicate(tmp_path, ON, _claude_stream(60), wi="WI-1")
    minted = _state(tmp_path)["session_id"]
    rows = _rows(WI_1="done", WI_2="queued:adjudication:pred=WI-1", WI_9="queued")
    kept = _keep(tmp_path, ON, wi="WI-9", rows=rows)
    assert kept.session_id == minted  # WI-2 continues its chain: not clear
    assert _state(tmp_path)["state"] == "draining"


def test_a_draining_session_resumes_while_a_lane_is_out_on_its_chain(tmp_path):
    """Implements: TC-267"""
    _adjudicate(tmp_path, ON, _claude_stream(60), wi="WI-1")
    rows = _rows(WI_1="done", WI_3="active:pred=WI-1", WI_9="queued")
    assert _keep(tmp_path, ON, wi="WI-9", rows=rows).session_id != ""


def test_a_draining_session_resumes_for_an_item_that_continues_its_chain(tmp_path):
    """Implements: TC-267"""
    _adjudicate(tmp_path, ON, _claude_stream(60), wi="WI-1")
    rows = _rows(WI_1="done", WI_4="queued:adjudication:pred=WI-1")
    assert _keep(tmp_path, ON, wi="WI-4", rows=rows).session_id != ""


def test_a_draining_session_retires_at_a_clear_point(tmp_path):
    """Implements: TC-267"""
    _adjudicate(tmp_path, ON, _claude_stream(60), wi="WI-1")
    rows = _rows(WI_1="done", WI_2="done:pred=WI-1", WI_9="queued")
    kept = _keep(tmp_path, ON, wi="WI-9", rows=rows)
    assert kept.session_id == ""  # the next launch is fresh
    assert _state(tmp_path)["state"] == "retired"
    seen = []
    svc.act(_call(tmp_path, "ANTHROPIC", kept, _launch(_claude_stream(5), seen=seen)))
    assert "--session-id" in seen[0]
    assert _state(tmp_path)["generation"] == 2


def test_a_queued_non_adjudication_row_never_holds_a_draining_session(tmp_path):
    """Only a queued adjudication, or a lane out on work, keeps a draining
    session's chain open: a queued row of its chain that is no adjudication
    does not, so the session retires at this clear point.

    Implements: TC-267
    """
    _adjudicate(tmp_path, ON, _claude_stream(60), wi="WI-1")
    rows = _rows(WI_1="done", WI_2="queued:pred=WI-1", WI_9="queued")
    kept = _keep(tmp_path, ON, wi="WI-9", rows=rows)
    assert kept.session_id == ""
    assert _state(tmp_path)["state"] == "retired"


@pytest.mark.parametrize(
    "stream_kw,code,timed_out",
    [({"is_error": True}, 0, False), ({}, 1, False), ({}, -1, "idle")],
)
def test_an_errored_session_retires_at_once(tmp_path, stream_kw, code, timed_out):
    """Implements: TC-267"""
    out = _adjudicate(
        tmp_path, ON, _claude_stream(10, **stream_kw), code=code, timed_out=timed_out
    )
    assert _state(tmp_path)["state"] == "retired"
    assert out.metrics["reset-reason"] == "session unusable"


def test_a_timed_out_call_retires_its_session_at_exit_zero(tmp_path):
    """A timeout retires the session even when the runner exited 0.

    Implements: TC-267
    """
    out = _adjudicate(tmp_path, ON, _claude_stream(10), code=0, timed_out="wall")
    assert _state(tmp_path)["state"] == "retired"
    assert out.metrics["reset-reason"] == "session unusable"


def test_a_raising_retained_launch_retires_the_session(tmp_path):
    """Implements: TC-267"""
    _adjudicate(tmp_path, ON, _claude_stream(10))
    kept = _keep(tmp_path, ON)
    assert kept.session_id

    def broken(*a, **k):
        raise RuntimeError("launch broke")

    with pytest.raises(RuntimeError):
        svc.act(_call(tmp_path, "ANTHROPIC", kept, broken))
    assert _state(tmp_path)["state"] == "retired"
    assert _state(tmp_path)["reset_reason"] == "session unusable"
    assert "lease" not in _state(tmp_path)


@pytest.mark.parametrize(
    "name",
    [
        "CLAUDE.md",
        "AGENTS.md",
        "GEMINI.md",
        "docs/process.toml",
        ".agents/skills/review/SKILL.md",
    ],
)
def test_changed_governing_inputs_drain_the_session(tmp_path, name):
    """Each agent guide, the process configuration and a skill in either
    agent tool's skill directory is a governing input.

    Implements: TC-267
    """
    path = tmp_path / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("# v1\n", encoding="utf-8")
    _adjudicate(tmp_path, ON, _claude_stream(10))
    path.write_text("# a new rule\n", encoding="utf-8")
    _keep(tmp_path, ON, wi="WI-1")
    assert _state(tmp_path)["state"] == "draining"
    assert _state(tmp_path)["reset_reason"] == "governing-inputs changed"


def test_a_changed_loaded_skill_drains_the_session(tmp_path):
    """Implements: TC-267"""
    skill = tmp_path / ".claude" / "skills" / "review" / "SKILL.md"
    skill.parent.mkdir(parents=True)
    skill.write_text("v1", encoding="utf-8")
    _adjudicate(tmp_path, ON, _claude_stream(10))
    skill.write_text("v2", encoding="utf-8")
    _keep(tmp_path, ON, wi="WI-1")
    assert _state(tmp_path)["reset_reason"] == "governing-inputs changed"


def test_cli_version_drift_drains_the_session(tmp_path):
    """Implements: TC-267"""
    _adjudicate(tmp_path, ON, _claude_stream(10), cli_version="2.1.266")
    assert _state(tmp_path)["cli_version"] == "2.1.266"
    _keep(tmp_path, ON, wi="WI-1", cli_version="2.1.300")
    assert _state(tmp_path)["state"] == "draining"
    assert _state(tmp_path)["reset_reason"] == "cli version 2.1.266 -> 2.1.300"


@pytest.mark.parametrize(
    "minted,now", [("2.1.266", ""), ("", "2.1.300")], ids=["now", "at-the-mint"]
)
def test_an_unknown_runner_version_drains_nothing(tmp_path, minted, now):
    """A runner version that could not be read, now or when the session was
    minted, is no change of version: the session stays active.

    Implements: TC-267
    """
    _adjudicate(tmp_path, ON, _claude_stream(10), cli_version=minted)
    _keep(tmp_path, ON, wi="WI-1", cli_version=now)
    assert _state(tmp_path)["state"] == "active"


def test_the_runner_version_is_read_for_a_retained_launch(tmp_path, monkeypatch):
    """Implements: TC-267"""
    from types import SimpleNamespace

    calls = []

    def fake_run(argv, **kw):
        calls.append(argv)
        return SimpleNamespace(returncode=0, stdout="2.1.266 (Claude Code)\n")

    _prepared(tmp_path)  # the route's registry row
    monkeypatch.setattr(svc.subprocess, "run", fake_run)
    monkeypatch.setattr(svc, "signin_status", lambda *a, **k: "signed-in")
    kept = svc.plan_keep(
        tmp_path,
        ON,
        route=_route(tmp_path),
        role="ADJUDICATE",
        brief="disposition",
        wi="WI-1",
        lease_wait=0,
    )
    assert any(argv[-1] == "--version" for argv in calls)
    assert kept.cli_version == "2.1.266 (Claude Code)"


def test_the_same_artifact_guard_retires_before_rejudging(tmp_path):
    """Implements: TC-267"""
    cfg = keep.KeepConfig(context_reset_pct=50, reset_on_same_artifact=True)
    _adjudicate(tmp_path, cfg, _claude_stream(10), wi="WI-1")
    kept = _keep(tmp_path, cfg, wi="WI-1")
    assert kept.session_id == ""
    assert _state(tmp_path)["state"] == "retired"


def test_the_codex_dial_is_clamped_to_its_own_compaction_limit():
    """Implements: TC-267"""
    cfg = keep.KeepConfig(context_reset_pct=95)
    assert keep.reset_pct(cfg, "OPENAI") == 85
    assert keep.reset_pct(cfg, "ANTHROPIC") == 95


def test_the_loop_folds_the_adjudication_template_into_the_governing_inputs(
    tmp_path, monkeypatch
):
    """Implements: TC-267"""
    al = load_script("agent_loop")
    monkeypatch.setattr(svc, "cli_version", lambda *a, **k: "")
    monkeypatch.setattr(
        al.session_service, "signin_status", lambda *a, **k: "signed-in"
    )
    _prepared(tmp_path)  # the route's registry row
    (tmp_path / "docs" / "process.toml").write_text(
        "[adjudicator]\ncontext_reset_pct = 50\n", encoding="utf-8"
    )
    kit = al.adjudication_keep(_loop_ctx(tmp_path), PLAN, "WI-1")
    keep.keep_abandon(tmp_path, kit, "test")  # release the lease it took
    ctx = _loop_ctx(tmp_path)
    ctx.prompt_templates = {"ADJUDICATE-DISPOSITION": "an override brief"}
    override = al.adjudication_keep(ctx, PLAN, "WI-1")
    assert kit is not None and override is not None
    assert kit.governing != override.governing
    assert kit.governing != keep.governing_hash(tmp_path)


# --- the store: its lock, its lease (TC-267) --------------------------------------


def test_records_are_written_through_their_own_temporary_file(tmp_path):
    """Implements: TC-267"""
    _adjudicate(tmp_path, ON, _claude_stream(10))
    names = sorted(p.name for p in keep.store_dir(tmp_path).iterdir())
    assert not any(n.endswith(".tmp") for n in names)
    assert ".lock" not in names  # released after each write


def test_a_record_is_written_through_a_temporary_file_and_a_replace(
    tmp_path, monkeypatch
):
    """A record lands by a replace of its own temporary file beside it, never
    by a write to its own path, so no reader sees half of one.

    Implements: TC-267
    """
    replaced, real = [], keep.os.replace

    def spy(source, target):
        replaced.append((Path(source), Path(target)))
        return real(source, target)

    monkeypatch.setattr(keep.os, "replace", spy)
    _adjudicate(tmp_path, ON, _claude_stream(10))
    record = keep.store_dir(tmp_path) / keep._record_name(
        "ANTHROPIC", "ANTHROPIC-ROUTE"
    )
    landed = [source for source, target in replaced if target == record]
    assert record.is_file() and landed
    assert all(s.parent == record.parent and s.name != record.name for s in landed)
    assert not list(record.parent.glob("*.tmp"))


def test_the_store_lock_excludes_a_second_holder(tmp_path):
    """Implements: TC-267, TC-317"""
    with keep.store_lock(tmp_path):
        with pytest.raises(keep.StoreBusy):
            with keep.store_lock(tmp_path, wait=0.1):
                pass
    with keep.store_lock(tmp_path, wait=0.1):
        pass  # free again once released


def test_the_store_lock_is_the_directory_lock_on_the_store(tmp_path):
    """The store lock is the directory lock on the retained-session store: a
    holder of the directory lock there holds the store lock, and one on
    another directory does not.

    Implements: TC-267
    """
    with keep.dir_lock(keep.store_dir(tmp_path)):
        with pytest.raises(keep.StoreBusy):
            with keep.store_lock(tmp_path, wait=0.1):
                pass
    with keep.dir_lock(tmp_path / "elsewhere"):
        with keep.store_lock(tmp_path, wait=0.1):
            pass


def _refuse_lock_creates(monkeypatch, code, times=None):
    """Refuse the lock's exclusive create with `code`: the first `times`
    attempts, or every one when `times` is None. Only a create of a file
    named `.lock` with `O_EXCL` is touched; a record's temporary file and
    every marker reach the real `os.open`. Returns the attempts seen, each
    True when it was refused."""
    real, attempts = os.open, []

    def refusing(path, flags, *args, **kwargs):
        if Path(path).name != ".lock" or not flags & os.O_EXCL:
            return real(path, flags, *args, **kwargs)
        refuse = times is None or len(attempts) < times
        attempts.append(refuse)
        if refuse:
            raise OSError(code, os.strerror(code), str(path))
        return real(path, flags, *args, **kwargs)

    monkeypatch.setattr(keep.os, "open", refusing)
    monkeypatch.setattr(keep.time, "sleep", lambda s: None)
    return attempts


def test_a_lock_create_refused_once_as_access_denied_is_retried_and_taken(
    tmp_path, monkeypatch
):
    """Windows refuses the create as access denied while a holder's delete
    of the lock is still running (WI-923): the lock reads as held, and the
    next attempt takes it.

    Implements: TC-267
    """
    attempts = _refuse_lock_creates(monkeypatch, errno.EACCES, times=1)
    store = tmp_path / "store"
    with keep.dir_lock(store) as directory:
        assert (directory / ".lock").exists()
    assert not (store / ".lock").exists()
    assert attempts == [True, False]


def test_a_lock_create_refused_as_access_denied_past_the_wait_is_busy_and_named(
    tmp_path, monkeypatch
):
    """Implements: TC-267"""
    attempts = _refuse_lock_creates(monkeypatch, errno.EACCES)
    store = tmp_path / "store"
    with pytest.raises(keep.StoreBusy) as busy:
        with keep.dir_lock(store, wait=0):
            pass
    assert attempts == [True]
    assert str(store / ".lock") in str(busy.value)
    assert "access denied" in str(busy.value)


def test_any_other_lock_create_refusal_is_raised_at_once(tmp_path, monkeypatch):
    """Implements: TC-267"""
    attempts = _refuse_lock_creates(monkeypatch, errno.ENOSPC, times=1)
    with pytest.raises(OSError) as refused:
        with keep.dir_lock(tmp_path / "store"):
            pass
    assert not isinstance(refused.value, keep.StoreBusy)
    assert refused.value.errno == errno.ENOSPC
    assert attempts == [True]


@pytest.mark.parametrize("age,stale", [(121, True), (60, False)])
def test_a_lock_file_older_than_two_minutes_is_taken_over_and_a_younger_one_holds(
    tmp_path, age, stale
):
    """A lock file left by a holder that died is stale after two minutes and
    is taken over; a younger one is still held, and the wait ends busy.

    Implements: TC-267
    """
    store = tmp_path / "store"
    store.mkdir()
    lock = store / ".lock"
    lock.write_text("4242", encoding="ascii")
    then = time.time() - age
    os.utime(lock, (then, then))
    if stale:
        with keep.dir_lock(store, wait=1.0) as directory:
            assert (directory / ".lock").read_text(encoding="ascii") == str(os.getpid())
        assert not lock.exists()
    else:
        with pytest.raises(keep.StoreBusy):
            with keep.dir_lock(store, wait=0.2):
                pass
        assert lock.read_text(encoding="ascii") == "4242"


def _lane(tmp_path):
    """A primary checkout at `tmp_path/primary` with one linked lane worktree
    at `tmp_path/lane`, both returned."""
    import subprocess

    primary, lane = tmp_path / "primary", tmp_path / "lane"
    run = dict(check=True, capture_output=True)
    subprocess.run(["git", "init", "-q", str(primary)], **run)
    ident = ["-c", "user.name=t", "-c", "user.email=t@t"]
    git = ["git", "-C", str(primary)] + ident
    subprocess.run(git + ["commit", "-q", "--allow-empty", "-m", "base"], **run)
    subprocess.run(git + ["worktree", "add", "-q", "--detach", str(lane)], **run)
    return primary, lane


def test_one_store_operation_resolves_the_primary_checkout_at_most_once(
    tmp_path, monkeypatch
):
    """WI-874: the primary checkout's `out/` is looked up once per root, not
    by a git spawn on every store access. Each store operation below (a keep
    taking its lease, an adjudication's bookkeeping releasing it, and the
    coordinator lease's take and release) spawns the lookup at most once,
    and the lane worktree still shares the primary checkout's stores.

    Implements: TC-267
    """
    import subprocess

    guard = load_script("coordinator_guard")
    # The one session_keep a running process holds: the service's and the
    # guard's import, not this module's own load_script copy.
    store = svc.session_keep
    assert guard.session_keep is store
    primary, lane = _lane(tmp_path)
    spawns = []
    real = subprocess.run

    def counting(argv, *args, **kwargs):
        if "--git-common-dir" in argv:
            spawns.append(argv)
        return real(argv, *args, **kwargs)

    monkeypatch.setattr(subprocess, "run", counting)

    def lookups(operation):
        spawns.clear()
        result = operation()
        assert len(spawns) <= 1, operation
        return result

    prepared = _prepared(lane)
    kept = lookups(
        lambda: store.keep_for(
            lane,
            ON,
            role="ADJUDICATE",
            brief="disposition",
            family="ANTHROPIC",
            route_id="ANTHROPIC-ROUTE",
            wi="WI-1",
            lease_wait=0,
            prepared=prepared,
        )
    )
    assert kept is not None
    lookups(
        lambda: svc.act(_call(lane, "ANTHROPIC", kept, _launch(_claude_stream(10))))
    )
    assert lookups(lambda: guard.take(lane, "S-1")) is None
    assert lookups(lambda: guard.release(lane, "test")) is None
    monkeypatch.setattr(subprocess, "run", real)
    assert store.store_dir(lane) == store.store_dir(primary)
    assert guard.lease_dir(lane) == guard.lease_dir(primary)
    assert store.store_dir(primary) == primary / "out" / "adjudicator"
    assert store.store_load(primary, "ANTHROPIC", "ANTHROPIC-ROUTE")["session_id"]


@pytest.mark.parametrize("common", [None, "repo.git"])
def test_outside_a_repository_the_output_directory_is_the_roots(
    tmp_path, monkeypatch, common
):
    """IF-272's fallback: when git gives no answer (no repository, or no git)
    or names a common directory that is not a checkout's own `.git`, the
    output directory, and the store under it, are the given root's.

    Implements: TC-267
    """
    answer = None if common is None else str(tmp_path / common) + "\n"
    monkeypatch.setattr(keep.kgit, "git_out", lambda *a, **k: answer)
    monkeypatch.setattr(keep, "_COMMON_DIR", {})
    root = tmp_path / "root"
    assert keep.primary_out_dir(root) == root / "out"
    assert keep.store_dir(root) == root / "out" / "adjudicator"


def test_an_adjudication_waits_out_a_keep_warm_lease_then_runs_unretained(
    tmp_path, capsys
):
    """Implements: TC-267"""
    _adjudicate(tmp_path, ON, _claude_stream(10))
    ping, reason = keep.take_warm_lease(
        tmp_path,
        ON,
        now=10**10,
        work_pending=True,
        holder="keep-warm:x",
        prepare=_warm_prepare(tmp_path),
    )
    assert ping is not None and reason is None
    assert _keep(tmp_path, ON, lease_wait=0) is None  # never races the ping
    assert "held by keep-warm:x" in capsys.readouterr().err


def test_a_keep_warm_lease_meeting_a_held_store_lock_writes_nothing(tmp_path):
    """Every record write holds the store lock: a keep-warm lease that
    cannot have it takes no lease and writes nothing, saying why.

    Implements: TC-267
    """
    _adjudicate(tmp_path, ON, _claude_stream(10))
    before = _state(tmp_path)
    with keep.store_lock(tmp_path):
        ping, reason = keep.take_warm_lease(
            tmp_path,
            ON,
            now=10**10,
            work_pending=True,
            holder="keep-warm:x",
            prepare=_warm_prepare(tmp_path),
        )
        assert ping is None and reason == "the store lock is held"
        assert _state(tmp_path) == before


def test_a_keep_warm_lease_retires_an_expired_unreleased_lease(tmp_path, monkeypatch):
    """A lease that expired unreleased is retired by the keep-warm's locked
    read as by a keep's: the session is never pinged, and the stale lease is
    dropped.

    Implements: TC-267
    """
    _adjudicate(tmp_path, ON, _claude_stream(10))
    _keep(tmp_path, ON, lease_seconds=5)  # taken, never bookkept
    _later(monkeypatch)
    ping, reason = keep.take_warm_lease(
        tmp_path,
        ON,
        now=10**10,
        work_pending=True,
        holder="keep-warm:x",
        prepare=_warm_prepare(tmp_path),
    )
    assert ping is None and reason is None
    record = _state(tmp_path)
    assert record["state"] == "retired" and "lease" not in record
    assert record["reset_reason"] == "lease expired unreleased"


# --- a route's first mint takes the lease (TC-329) --------------------------------


def _first_calls(tmp_path, count=2):
    """`count` first calls on one route, released together, each meeting
    the store with no record; the keeps they got, in finishing order."""
    gate, kept = threading.Barrier(count), []

    def first():
        gate.wait()
        kept.append(_keep(tmp_path, ON, lease_wait=0))

    threads = [threading.Thread(target=first) for _ in range(count)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join(30)
    return kept


def test_two_concurrent_first_calls_mint_one_session_and_run_one_unretained(
    tmp_path, capsys
):
    """Implements: TC-329"""
    _route(tmp_path)  # the registry exists before the two calls race
    kept = _first_calls(tmp_path)
    minting = [k for k in kept if k is not None]
    assert len(kept) == 2 and len(minting) == 1  # one mints, one is refused
    assert minting[0].session_id == ""
    lease_only = _state(tmp_path)
    assert lease_only["lease"]["holder"] == minting[0].holder
    assert "session_id" not in lease_only and "state" not in lease_only
    assert set(lease_only) == {"family", "route_id", "account", "lease"}
    assert (lease_only["family"], lease_only["route_id"], lease_only["account"]) == (
        "ANTHROPIC",
        "ANTHROPIC-ROUTE",
        "",
    )
    assert "runs unretained" in capsys.readouterr().err
    seen = []
    svc.act(_call(tmp_path, "ANTHROPIC", None, _launch(_claude_stream(10))))
    svc.act(
        _call(tmp_path, "ANTHROPIC", minting[0], _launch(_claude_stream(10), seen=seen))
    )
    record = _state(tmp_path)
    minted = seen[0][seen[0].index("--session-id") + 1]
    assert record["session_id"] == minted and record["generation"] == 1
    assert record["state"] == "active" and "lease" not in record


def test_a_crashed_first_calls_lease_expires_and_is_retired(tmp_path, monkeypatch):
    """Implements: TC-329"""
    crashed = _keep(tmp_path, ON, lease_seconds=5)  # minted, never bookkept
    assert crashed is not None and crashed.session_id == ""
    assert _keep(tmp_path, ON) is None  # its lease holds while it is live
    later = keep.time.time() + 60
    monkeypatch.setattr(keep.time, "time", lambda: later)  # the lease expired
    nxt = _keep(tmp_path, ON)
    assert nxt is not None and nxt.session_id == ""  # the next call mints
    assert _state(tmp_path)["state"] == "retired"
    assert _state(tmp_path)["reset_reason"] == "lease expired unreleased"
    assert _state(tmp_path)["lease"]["holder"] == nxt.holder
    # The overrunning first call finishing late lands on nothing of its own.
    late = svc.act(_call(tmp_path, "ANTHROPIC", crashed, _launch(_claude_stream(10))))
    assert late.metrics["reset-reason"] == "store moved on"
    assert _state(tmp_path)["lease"]["holder"] == nxt.holder


def test_a_late_first_mint_never_replaces_the_session_that_took_its_lease_over(
    tmp_path, monkeypatch
):
    """Implements: TC-329"""
    crashed = _keep(tmp_path, ON, lease_seconds=5)  # minted, never bookkept
    later = keep.time.time() + 60
    monkeypatch.setattr(keep.time, "time", lambda: later)  # the lease expired
    svc.act(
        _call(tmp_path, "ANTHROPIC", _keep(tmp_path, ON), _launch(_claude_stream(10)))
    )
    replacement = _state(tmp_path)
    assert replacement["state"] == "active" and "lease" not in replacement
    # The overrunning first call finishes after the replacement released.
    late = svc.act(_call(tmp_path, "ANTHROPIC", crashed, _launch(_claude_stream(10))))
    assert late.metrics["reset-reason"] == "store moved on"
    assert _state(tmp_path) == replacement  # generation 1, its session kept


def test_a_first_mint_that_raises_removes_its_lease_only_record(tmp_path):
    """Implements: TC-329"""
    kept = _keep(tmp_path, ON)
    assert _state(tmp_path)["lease"]["holder"] == kept.holder

    def broken(*a, **k):
        raise RuntimeError("launch broke")

    with pytest.raises(RuntimeError):
        svc.act(_call(tmp_path, "ANTHROPIC", kept, broken))
    assert _state(tmp_path) is None
    assert not list(keep.store_dir(tmp_path).glob("*.json"))
    assert not list(keep.store_dir(tmp_path).glob("*.mark"))
    assert _keep(tmp_path, ON) is not None  # the route is free again


def test_a_first_call_whose_lock_create_is_refused_as_access_denied_runs_unretained(
    tmp_path, monkeypatch, capsys
):
    """The observed path (WI-923): a second first call meeting an access
    refusal at the store lock retries it, takes the lock, meets the first
    call's lease and runs unretained, naming why; nothing escapes.

    Implements: TC-329
    """
    first = _keep(tmp_path, ON)
    assert first is not None and first.session_id == ""
    capsys.readouterr()
    attempts = _refuse_lock_creates(monkeypatch, errno.EACCES, times=1)
    assert _keep(tmp_path, ON, lease_wait=0) is None
    assert attempts == [True, False]
    err = capsys.readouterr().err
    assert "runs unretained" in err and first.holder in err
    lease_only = _state(tmp_path)
    assert lease_only["lease"]["holder"] == first.holder
    assert "session_id" not in lease_only and "state" not in lease_only
    assert len(list(keep.store_dir(tmp_path).glob("*.json"))) == 1
    assert not list(keep.store_dir(tmp_path).glob("*.mark"))


def test_at_dial_zero_a_first_call_writes_no_lease(tmp_path):
    """Implements: TC-329"""
    assert _keep(tmp_path, keep.KeepConfig()) is None
    assert not keep.store_dir(tmp_path).exists()


# --- keep-warm (TC-268) -------------------------------------------------------------


class _Row:
    def __init__(self, family, cmd_template=None):
        self.id = family + "-ROUTE"
        self.family = family
        self.model = "m"
        self.tier = "strong"
        self.cmd_template = cmd_template or TEMPLATES[family]
        self.env = ""


def test_keep_warmer_excludes_a_route_whose_argv_is_refused(tmp_path, monkeypatch):
    def refuse_prompt_transport(argv, stdin_input):
        if argv[0] == "gemini":
            raise ValueError("prompt-in-argv refused")

    monkeypatch.setattr(
        svc.agent_session, "_validate_prompt_transport", refuse_prompt_transport
    )
    warmer = svc.KeepWarmer(
        tmp_path,
        ON,
        {
            "GEMINI-ROUTE": _Row("GEMINI", "gemini -p {prompt}"),
            "ANTHROPIC-ROUTE": _Row("ANTHROPIC"),
        },
        entries=["GEMINI-ROUTE", "ANTHROPIC-ROUTE"],
    )
    assert isinstance(warmer, svc.KeepWarmer)
    assert ("GEMINI-ROUTE", "") not in warmer.routes
    assert ("ANTHROPIC-ROUTE", "") in warmer.routes


def test_keep_warm_is_due_only_for_an_active_anthropic_session_with_work():
    record = {"state": "active", "family": "ANTHROPIC", "last_used_epoch": 0}
    assert keep.keepwarm_due(record, ON, now=3001, work_pending=True)
    assert not keep.keepwarm_due(record, ON, now=2999, work_pending=True)
    assert not keep.keepwarm_due(record, ON, now=3001, work_pending=False)
    assert not keep.keepwarm_due({**record, "state": "draining"}, ON, 3001, True)
    assert not keep.keepwarm_due({**record, "family": "OPENAI"}, ON, 3001, True)
    assert not keep.keepwarm_due(record, keep.KeepConfig(), 3001, True)


def test_keep_warm_skips_a_session_an_adjudication_holds(tmp_path):
    _adjudicate(tmp_path, ON, _claude_stream(10))
    assert _keep(tmp_path, ON) is not None  # an adjudication takes the lease
    ping, reason = keep.take_warm_lease(
        tmp_path,
        ON,
        now=10**10,
        work_pending=True,
        holder="keep-warm:x",
        prepare=_warm_prepare(tmp_path),
    )
    assert ping is None and reason.startswith("the session is leased to adjudicate:")


def test_the_keep_warm_prepares_under_the_lock_and_carries_the_prepared_family(
    tmp_path,
):
    """The keep-warm prepares the selected route while it holds the store
    lock and before it takes any lease, and the ping it leases carries the
    prepared launch's family and home."""
    from types import SimpleNamespace

    _adjudicate(tmp_path, ON, _claude_stream(10))
    prepared = SimpleNamespace(family="ANTHROPIC", home={"CLAUDE_CONFIG_DIR": "h"})
    asked = []

    def prepare(route_id, account):
        held = (keep.store_dir(tmp_path) / ".lock").exists()
        asked.append((held, "lease" in _state(tmp_path)))
        return prepared, ""

    ping, reason = keep.take_warm_lease(
        tmp_path,
        ON,
        now=10**10,
        work_pending=True,
        holder="keep-warm:x",
        prepare=prepare,
    )
    assert reason is None and asked == [(True, False)]  # locked, nothing leased
    assert ping.family == "ANTHROPIC" and ping.prepared is prepared
    assert ping.home_env == {"CLAUDE_CONFIG_DIR": "h"}
    assert _state(tmp_path)["lease"]["holder"] == "keep-warm:x"


def test_keep_warm_pings_only_a_route_whose_adapter_bounds_one_turn(tmp_path):
    _adjudicate(tmp_path, ON, _claude_stream(10))
    seen = []
    opencode = svc.KeepWarmer(
        tmp_path,
        ON,
        {"ANTHROPIC-ROUTE": _Row("ANTHROPIC", "opencode run -m anthropic/model")},
        entries=["ANTHROPIC-ROUTE"],
        runner=_launch(_claude_stream(11), seen=seen),
        clock=lambda: 10**10,
        dirty=lambda: False,
    )

    assert opencode.tick(work_pending=True) == []
    assert opencode.thread is None
    assert "lease" not in _state(tmp_path)
    assert seen == []

    claude = _warmer(tmp_path, _launch(_claude_stream(11), seen=seen))
    assert claude.tick(work_pending=True) == []
    claude.thread.join(10)
    assert seen
    argv = seen[0]
    assert argv[argv.index("--max-turns") + 1] == "1"


def _warmer(tmp_path, runner, dirty=lambda: False, account=""):
    """A warmer over the test's ANTHROPIC route, on `account`'s entry ("" the
    ambient login's)."""
    registry = svc.agent_route.Registry({"ANTHROPIC-ROUTE": _Row("ANTHROPIC")})
    if account:
        registry.accounts[account] = _account(tmp_path, account)
    return svc.KeepWarmer(
        tmp_path,
        ON,
        registry,
        entries=[svc.agent_route.entry_of("ANTHROPIC-ROUTE", account)],
        runner=runner,
        clock=lambda: 10**10,
        dirty=dirty,
    )


def test_a_keep_warm_ping_is_one_bounded_turn_off_the_tick_and_recorded_on_it(
    tmp_path, monkeypatch
):
    """The enabled dispatcher path: the tick returns at once while the ping
    runs on its own thread, a second tick skips with its reason, and the
    session log is written and committed on the tick's thread afterwards."""
    root = claimed_lane(tmp_path)  # a claimed lane commits its log (WI-960)
    committed = []
    monkeypatch.setattr(
        svc.agent_common,
        "commit_telemetry",
        lambda *a, **k: committed.append(threading.current_thread().name),
    )
    _adjudicate(root, ON, _claude_stream(10))
    minted = _state(root)["session_id"]
    release, seen, asked = threading.Event(), [], []

    def slow(argv, root, timeout, **kw):
        seen.append(list(argv))
        asked.append((timeout, kw.get("stdin_input")))
        release.wait(10)
        return 0, _claude_stream(11, sid=minted), False

    warmer = _warmer(root, slow)
    assert warmer.tick(work_pending=True) == []  # started, not waited on
    assert warmer.thread is not None and warmer.thread.is_alive()
    assert _state(root)["lease"]["holder"].startswith("keep-warm:")
    lines = warmer.tick(work_pending=True)
    assert lines == ["keep-warm: skipped (a ping is in flight)"]
    assert committed == []  # nothing recorded while the ping runs
    release.set()
    warmer.thread.join(10)
    warmer.tick(work_pending=False)  # records; with no work, starts no ping
    assert committed == [threading.current_thread().name]  # the tick's thread
    assert warmer.thread is None
    argv = seen[0]
    assert argv[argv.index("--resume") + 1] == minted
    assert argv[argv.index("--max-turns") + 1] == "1"
    assert asked == [(300, "ack")]  # a 300-second wall, a one-word prompt
    (log,) = (root / "docs" / "iteration").glob("call_*.log")
    row = common.read_log_meta(log)
    assert row["role"] == "KEEP-WARM" and row["source-event"] == "keep-warm"
    assert row["outcome"] == "COMPLETED" and row["context-pct"] == "11"
    assert _state(root)["pct"] == 11 and "lease" not in _state(root)


class _Pipe:
    """A fake child's stdin pipe: what was written, then "EOF" once closed."""

    def __init__(self):
        self.read = []
        self.closed = threading.Event()

    def write(self, text):
        self.read.append(text)

    def close(self):
        self.read.append("EOF")
        self.closed.set()


class _PipedChild:
    """A fake child under the real launch (`agent_session.run_session`): it
    reads its stdin pipe, when it has one, to end-of-file, then exits 0 with
    `stream` as its output."""

    pid = 4244

    def __init__(self, piped, stream):
        self.stdin = _Pipe() if piped else None
        self.stdout = io.StringIO(stream)
        self.returncode = None

    def wait(self, timeout=None):
        if self.stdin is not None:
            self.stdin.closed.wait(timeout)  # the feeder's close, not a clock
        self.returncode = 0
        return 0


SLOT_TEMPLATE = (
    "claude -p {prompt} --model {model} --output-format stream-json --verbose"
)


@pytest.mark.parametrize(
    "template, stdin, read, prompt_in_argv",
    [
        pytest.param(
            TEMPLATES["ANTHROPIC"], subprocess.PIPE, ["ack", "EOF"], False, id="no-slot"
        ),
        pytest.param(SLOT_TEMPLATE, subprocess.DEVNULL, None, True, id="prompt-slot"),
    ],
)
def test_the_dispatchers_keep_warm_session_takes_its_prompt_on_stdin(
    tmp_path, monkeypatch, template, stdin, read, prompt_in_argv
):
    """Implements: TC-026"""
    # The dispatcher's own session, the keep-warm ping its tick starts, goes
    # through the same launch as a worker's, down to a fake child: with no
    # prompt slot the prompt arrives on stdin and then end-of-file; with one
    # the prompt rides the command line and stdin is closed (DEVNULL). The
    # runner resolves as a native executable, so the batch-shim refusal of a
    # prompt-carrying argv does not apply.
    monkeypatch.setattr(
        svc.agent_session, "_windows_batch_executable", lambda *a, **k: ""
    )
    _adjudicate(tmp_path, ON, _claude_stream(10))
    stream = _claude_stream(11, sid=_state(tmp_path)["session_id"])
    launched = []

    def spawn(argv, **kwargs):
        child = _PipedChild(kwargs["stdin"] == subprocess.PIPE, stream)
        launched.append((argv, kwargs["stdin"], child))
        return child

    monkeypatch.setattr(svc.agent_session, "_spawn_session", spawn)
    warmer = svc.KeepWarmer(
        tmp_path,
        ON,
        svc.agent_route.Registry({"ANTHROPIC-ROUTE": _Row("ANTHROPIC", template)}),
        entries=[svc.agent_route.entry_of("ANTHROPIC-ROUTE", "")],
        clock=lambda: 10**10,
        dirty=lambda: False,
    )  # no runner: the ping takes the real launch
    assert warmer.tick(work_pending=True) == []
    warmer.thread.join(10)
    ((argv, given, child),) = launched
    assert given == stdin
    assert (child.stdin and child.stdin.read) == read
    assert ("ack" in argv) == prompt_in_argv
    assert warmer.finished[0][3] == "COMPLETED"


def test_a_finished_ping_waits_for_a_clean_trunk_to_be_recorded(tmp_path, monkeypatch):
    root = claimed_lane(tmp_path)  # a claimed lane commits its log (WI-960)
    committed = []
    monkeypatch.setattr(
        svc.agent_common, "commit_telemetry", lambda *a, **k: committed.append(1)
    )
    _adjudicate(root, ON, _claude_stream(10))
    dirty = [True]
    warmer = _warmer(root, _launch(_claude_stream(11)), dirty=lambda: dirty[0])
    warmer.tick(work_pending=True)
    warmer.thread.join(10)
    assert warmer.tick(work_pending=True) == [
        "keep-warm: session log held (the trunk is dirty)"
    ]
    assert committed == []
    dirty[0] = False
    warmer.tick(work_pending=False)
    assert committed == [1]


def test_keep_warm_skips_with_its_reason_when_an_adjudication_holds_the_lease(
    tmp_path,
):
    _adjudicate(tmp_path, ON, _claude_stream(10))
    assert _keep(tmp_path, ON) is not None
    warmer = _warmer(tmp_path, _launch(_claude_stream(11)))
    (line,) = warmer.tick(work_pending=True)
    assert line.startswith("keep-warm: skipped (the session is leased to adjudicate:")
    assert warmer.thread is None
    assert warmer.tick(work_pending=True) == []  # said once


def test_the_run_end_records_a_ping_still_in_flight(tmp_path, monkeypatch):
    root = claimed_lane(tmp_path)  # a claimed lane commits its log (WI-960)
    committed = []
    monkeypatch.setattr(
        svc.agent_common, "commit_telemetry", lambda *a, **k: committed.append(1)
    )
    _adjudicate(root, ON, _claude_stream(10))
    warmer = _warmer(root, _launch(_claude_stream(11)))
    warmer.tick(work_pending=True)
    warmer.finish()
    assert committed == [1]


def test_the_run_end_waits_out_a_ping_still_in_flight(tmp_path, monkeypatch):
    """A ping still running when the run ends is waited out, then recorded
    over a clean trunk."""
    root = claimed_lane(tmp_path)  # a claimed lane commits its log (WI-960)
    waiting, committed, alive = threading.Event(), [], []
    monkeypatch.setattr(
        svc.agent_common,
        "commit_telemetry",
        lambda *a, **k: committed.append(waiting.is_set()),
    )
    _adjudicate(root, ON, _claude_stream(10))
    minted = _state(root)["session_id"]

    def slow(argv, root, timeout, **kw):
        assert waiting.wait(10)  # the run's end is waiting on this ping
        return 0, _claude_stream(11, sid=minted), False

    warmer = _warmer(root, slow)
    warmer.tick(work_pending=True)
    thread = warmer.thread
    real_join = thread.join

    def join(timeout=None):
        alive.append(thread.is_alive())
        if timeout is None or timeout > 0:  # a real wait: only now may it finish
            waiting.set()
        return real_join(timeout)

    thread.join = join
    try:
        warmer.finish()
        assert alive == [True]  # the ping was still in flight when the wait began
        assert committed == [True]  # recorded after the wait began
        assert not thread.is_alive()
    finally:  # never leave the ping's thread blocked behind the test
        waiting.set()
        real_join(10)


def test_a_keep_warm_ping_from_the_primary_checkout_spools_its_log(
    tmp_path, monkeypatch
):
    """The dispatcher's warmer is rooted at the primary checkout, which is
    never a lane (WI-960): the ping's log is written to the primary's spool,
    nothing is committed, and trunk's HEAD does not move, even with a claimed
    lane beside it.

    Implements: TC-384
    """
    claimed_lane(tmp_path)
    primary = tmp_path / "primary"
    head = fixture_git(primary, "rev-parse", "HEAD")
    committed = []
    monkeypatch.setattr(
        svc.agent_common, "commit_telemetry", lambda *a, **k: committed.append(1)
    )
    _adjudicate(primary, ON, _claude_stream(10))
    warmer = _warmer(primary, _launch(_claude_stream(11)))
    warmer.tick(work_pending=True)
    warmer.finish()
    assert committed == []
    assert list((primary / "docs" / "iteration").glob("*.log")) == []
    (log,) = svc.spool_dir(primary).glob("call_*.log")
    assert common.read_log_meta(log)["role"] == "KEEP-WARM"
    assert fixture_git(primary, "rev-parse", "HEAD") == head


def test_the_dispatcher_builds_its_warmer_from_the_routing_registry(tmp_path):
    (tmp_path / "docs").mkdir()
    (tmp_path / "docs" / "agents.toml").write_text(
        '[agent.ANTHROPIC-ROUTE]\nfamily = "ANTHROPIC"\nmodel = "m"\n'
        'version = "1"\ntier = "strong"\n'
        'cmd_template = "claude -p --model {model}"\n'
        'env = "CLAUDE_CODE_EFFORT_LEVEL=high"\nnotes = ""\n',
        encoding="utf-8",
    )
    (tmp_path / "docs" / "agents-enabled").write_text(
        "ANTHROPIC-ROUTE\n", encoding="utf-8"
    )
    warmer = svc.keep_warmer(tmp_path, ON)
    row = warmer.registry["ANTHROPIC-ROUTE"]
    assert row.cmd_template == "claude -p --model {model}"
    assert warmer.routes == {("ANTHROPIC-ROUTE", "")}  # the enabled entry
    assert svc.launch_env(tmp_path, row)["CLAUDE_CODE_EFFORT_LEVEL"] == "high"


# --- round 3: lineage, shutdown, tombstone, the real dirty read -------------------


def test_a_re_adjudication_naming_only_the_worker_keeps_the_chain_open(tmp_path):
    """adjudication WI-1 -> worker WI-2 (pred WI-1) -> re-adjudication WI-3
    (pred WI-2 only): WI-3 still belongs to WI-1's chain through the worker,
    so a draining session is not at a clear point while WI-3 is queued.

    Implements: TC-267
    """
    _adjudicate(tmp_path, ON, _claude_stream(60), wi="WI-1")
    rows = _rows(
        WI_1="done",
        WI_2="done:pred=WI-1",
        WI_3="queued:adjudication:pred=WI-2",
        WI_9="queued",
    )
    assert keep.chain_pending(rows, ["WI-1"], "WI-9") == ["WI-3"]
    assert _keep(tmp_path, ON, wi="WI-9", rows=rows).session_id != ""
    assert _state(tmp_path)["state"] == "draining"


def test_the_lineage_is_followed_through_supersession_and_survives_a_cycle():
    """Implements: TC-267"""
    rows = _rows(WI_1="done", WI_2="done", WI_3="active", WI_4="done:pred=WI-3")
    rows["WI-2"]["Supersedes"] = "WI-1"
    rows["WI-3"]["Predecessors"] = "WI-2;WI-4"  # a cycle back through WI-4
    assert keep.chain_pending(rows, ["WI-1"], "WI-9") == ["WI-3"]


def test_launching_the_re_adjudication_itself_continues_the_chain(tmp_path):
    """Implements: TC-267"""
    _adjudicate(tmp_path, ON, _claude_stream(60), wi="WI-1")
    rows = _rows(
        WI_1="done", WI_2="done:pred=WI-1", WI_3="queued:adjudication:pred=WI-2"
    )
    assert not keep.is_clear_point(rows, ["WI-1"], "WI-3")
    assert _keep(tmp_path, ON, wi="WI-3", rows=rows).session_id != ""


def test_the_run_end_records_a_finished_ping_only_over_a_clean_trunk(
    tmp_path, monkeypatch, capsys
):
    committed = []
    monkeypatch.setattr(
        svc.agent_common, "commit_telemetry", lambda *a, **k: committed.append(1)
    )
    _adjudicate(tmp_path, ON, _claude_stream(10))
    warmer = _warmer(tmp_path, _launch(_claude_stream(11)), dirty=lambda: True)
    warmer.tick(work_pending=True)
    lines = warmer.finish()
    assert committed == []  # never beside a dirty trunk, not even at exit
    assert lines == ["keep-warm: session log not recorded (the trunk is dirty)"]
    assert "the trunk is dirty" in capsys.readouterr().err
    assert not (tmp_path / "docs" / "iteration").exists()
    assert not list(svc.spool_dir(tmp_path).glob("*.log"))  # nor spooled


# --- WI-895: a ping whose session tree cannot be ended stops the run ------------


def _raising(exc):
    def run(argv, root, timeout, **kw):
        raise exc

    return run


def _tree_ping(tmp_path, monkeypatch, dirty, exc=None):
    """A warmer whose one ping raised `exc` (a TreeNotEnded by default), joined
    so the next tick or finish sees it; returns (warmer, exc, committed)."""
    committed = []
    monkeypatch.setattr(
        svc.agent_common, "commit_telemetry", lambda *a, **k: committed.append(1)
    )
    _adjudicate(tmp_path, ON, _claude_stream(10))
    exc = exc or svc.agent_session.TreeNotEnded("the ping's tree survived")
    warmer = _warmer(tmp_path, _raising(exc), dirty=lambda: dirty)
    warmer.tick(work_pending=True)
    warmer.thread.join(10)
    return warmer, exc, committed


def _logged_outcomes(tmp_path):
    logs = sorted((tmp_path / "docs" / "iteration").glob("call_*.log"))
    return [common.read_log_meta(log)["outcome"] for log in logs]


@pytest.mark.parametrize("end", ["tick", "finish"])
def test_a_ping_whose_tree_cannot_be_ended_is_recorded_then_raised(
    tmp_path, monkeypatch, end
):
    """Implements: TC-268"""
    root = claimed_lane(tmp_path)  # a claimed lane commits its log (WI-960)
    warmer, exc, committed = _tree_ping(root, monkeypatch, dirty=False)
    with pytest.raises(svc.agent_session.TreeNotEnded) as raised:
        if end == "tick":
            warmer.tick(work_pending=False)
        else:
            warmer.finish()
    assert raised.value is exc
    assert committed == [1]  # recorded first, over the clean trunk
    assert _logged_outcomes(root) == ["ERROR"]


@pytest.mark.parametrize("end", ["tick", "finish"])
def test_over_a_dirty_trunk_the_unended_tree_is_raised_unrecorded(
    tmp_path, monkeypatch, capsys, end
):
    """Implements: TC-268"""
    warmer, exc, committed = _tree_ping(tmp_path, monkeypatch, dirty=True)
    with pytest.raises(svc.agent_session.TreeNotEnded) as raised:
        if end == "tick":
            warmer.tick(work_pending=False)
        else:
            warmer.finish()
    assert raised.value is exc
    assert committed == []
    assert not (tmp_path / "docs" / "iteration").exists()
    assert not list(svc.spool_dir(tmp_path).glob("*.log"))  # nor spooled
    if end == "finish":
        assert "session log not recorded (the trunk is dirty)" in (
            capsys.readouterr().err
        )


def test_a_failed_recording_never_replaces_the_unended_tree(tmp_path, monkeypatch):
    """Implements: TC-268"""
    warmer, exc, _ = _tree_ping(tmp_path, monkeypatch, dirty=False)
    broken = OSError("the log could not be written")

    def fail(*a, **k):
        raise broken

    monkeypatch.setattr(svc, "record", fail)
    with pytest.raises(svc.agent_session.TreeNotEnded) as raised:
        warmer.tick(work_pending=False)
    assert raised.value is exc
    assert raised.value.__context__ is broken


def test_an_ordinary_ping_failure_is_still_recorded_and_swallowed(
    tmp_path, monkeypatch
):
    """Implements: TC-268"""
    root = claimed_lane(tmp_path)  # a claimed lane commits its log (WI-960)
    warmer, _, committed = _tree_ping(
        root, monkeypatch, dirty=False, exc=RuntimeError("launch broke")
    )
    assert warmer.tick(work_pending=False) == []
    assert committed == [1]
    assert _logged_outcomes(root) == ["ERROR"]
    assert warmer.finished == []


def test_a_raising_launch_under_a_held_store_lock_still_retires_its_session(
    tmp_path,
):
    """Implements: TC-267"""
    _adjudicate(tmp_path, ON, _claude_stream(10))
    kept = _keep(tmp_path, ON)
    sid = kept.session_id
    assert sid

    def broken(*a, **k):
        raise RuntimeError("launch broke")

    with keep.store_lock(tmp_path):  # another holder keeps the lock throughout
        with pytest.raises(RuntimeError):
            svc.act(_call(tmp_path, "ANTHROPIC", kept, broken))
        assert _state(tmp_path)["state"] == "active"  # the record was unreachable
    # The tombstone it left is honoured by the next launch and by keep-warm.
    assert keep.due_routes(tmp_path, ON, 10**10, True) == []
    nxt = _keep(tmp_path, ON)
    assert nxt.session_id == ""  # the next launch mints
    assert _state(tmp_path)["state"] == "retired"
    assert _state(tmp_path)["reset_reason"] == "session unusable"
    assert not list(keep.store_dir(tmp_path).glob("*.mark"))


def test_the_warmer_reads_the_trunk_through_the_shared_dirty_check(tmp_path):
    import subprocess

    subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)
    _adjudicate(tmp_path, ON, _claude_stream(10))
    (tmp_path / "work.py").write_text("x = 1\n", encoding="utf-8")  # substantive
    warmer = svc.KeepWarmer(
        tmp_path,
        ON,
        {"ANTHROPIC-ROUTE": _Row("ANTHROPIC")},
        entries=["ANTHROPIC-ROUTE"],
        runner=_launch(_claude_stream(11)),
        clock=lambda: 10**10,
    )
    warmer.tick(work_pending=True)
    warmer.thread.join(10)
    assert warmer.tick(work_pending=False) == [
        "keep-warm: session log held (the trunk is dirty)"
    ]


def test_an_expired_unreleased_lease_retires_the_session_rather_than_reusing_it(
    tmp_path, monkeypatch
):
    """The interleaving: an adjudication holds the session and is still
    running when its lease expires (a retained launch has no wall of its own
    beyond the lease). The next keep_for must not resume that session: an
    expired lease that was never released means its holder is still running
    or crashed, so the session is retired and the launch mints fresh.

    Implements: TC-267
    """
    _adjudicate(tmp_path, ON, _claude_stream(10))
    held = _keep(tmp_path, ON, lease_seconds=5)  # the long-running holder
    assert held.session_id
    later = keep.time.time() + 60
    monkeypatch.setattr(keep.time, "time", lambda: later)  # its lease expired
    nxt = _keep(tmp_path, ON)
    assert nxt is not None and nxt.session_id == ""  # never the held session
    assert _state(tmp_path)["state"] == "retired"
    assert _state(tmp_path)["reset_reason"] == "lease expired unreleased"
    assert _state(tmp_path)["lease"]["holder"] == nxt.holder


def _split_clock(monkeypatch, start):
    """A clock whose every read advances one second: two reads in one
    decision straddle a lease that ends half a second after the first."""
    reads = iter(range(10**6))
    monkeypatch.setattr(keep.time, "time", lambda: start + next(reads))
    monkeypatch.setattr(keep.time, "sleep", lambda s: None)


def _lease_to_other(tmp_path, until):
    with keep.store_lock(tmp_path):
        record = keep.store_load(tmp_path, "ANTHROPIC", "ANTHROPIC-ROUTE")
        record["lease"] = {"holder": "adjudicate:other", "until": until}
        keep.store_save(tmp_path, record)
    return record["session_id"]


def test_keep_for_reads_one_clock_per_decision_and_never_resumes_a_stale_lease(
    tmp_path, monkeypatch
):
    _adjudicate(tmp_path, ON, _claude_stream(10))
    start = keep.time.time()
    held = _lease_to_other(tmp_path, start + 0.5)
    _split_clock(monkeypatch, start)
    nxt = _keep(tmp_path, ON, lease_wait=30)
    assert nxt is not None and nxt.session_id == ""  # minted, never `held`
    assert nxt.session_id != held
    assert _state(tmp_path)["state"] == "retired"
    assert _state(tmp_path)["reset_reason"] == "lease expired unreleased"


def test_take_warm_lease_reads_one_clock_per_decision(tmp_path, monkeypatch):
    _adjudicate(tmp_path, ON, _claude_stream(10))
    start = keep.time.time()
    _lease_to_other(tmp_path, start + 0.5)
    _split_clock(monkeypatch, start)
    ping, reason = keep.take_warm_lease(
        tmp_path,
        ON,
        now=10**10,
        work_pending=True,
        holder="keep-warm:x",
        prepare=_warm_prepare(tmp_path),
    )
    assert ping is None  # the session is never leased to the ping
    assert _state(tmp_path)["lease"]["holder"] != "keep-warm:x"


# TC-303: inline variants of recorded events, not additional live recordings.
def _codex_total(total, thread=None):
    events = [json.loads(ln) for ln in _fixture("codex-exec-json.jsonl").splitlines()]
    events[-1]["usage"]["input_tokens"] = total
    if thread:
        events[0]["thread_id"] = thread
    return "\n".join(json.dumps(e) for e in events)


def _codex_turn(root, total, cfg=ON, thread=None):
    retained = _keep(root, cfg, family="OPENAI")
    return svc.act(
        _call(root, "OPENAI", retained, _launch(_codex_total(total, thread)))
    )


def test_codex_rollout_prompt_drop_labels_inference(tmp_path, monkeypatch):
    prompts = []
    for total, prompt in ((15489, 15489), (35911, 20422), (71822, 35911)):
        prompts.append(prompt)
        _codex_rollout(tmp_path, prompts)
        out = _codex_turn(tmp_path, total)
        assert out.metrics["compacted"] is False
    _codex_rollout(tmp_path, prompts + [15717])
    out = _codex_turn(tmp_path, 87539)
    assert out.metrics["compacted"] is True
    assert out.metrics["compaction-source"] == "inferred"
    record = keep.store_load(tmp_path, "OPENAI", "OPENAI-ROUTE")
    assert record["compacted"] is True
    assert record["request_prompt"] == 15717
    monkeypatch.setattr(common, "commit_telemetry", lambda *a, **k: None)
    path = svc.record(out, {"session": "compaction", "stamp": "now"})
    text = path.read_text(encoding="utf-8")
    assert "compacted: True" in text
    assert "compaction-source: inferred" in text


def test_codex_reported_rollout_compaction_takes_precedence(tmp_path):
    retained = _keep(tmp_path, ON, family="OPENAI")
    home = Path(os.environ["CODEX_HOME"])
    thread = json.loads(_fixture("codex-exec-json.jsonl").splitlines()[0])["thread_id"]
    rollout = _fixture("codex-rollout.jsonl")
    # The fixture lacks compacted: inline envelope variant with the observed
    # WI-541 compacted/replacement_history shape; not a live recording.
    entry = json.loads(rollout.splitlines()[0])
    entry.update(type="compacted", payload={"replacement_history": []})
    day = home / "sessions"
    day.mkdir(parents=True, exist_ok=True)
    (day / f"rollout-test-{thread}.jsonl").write_text(
        rollout + json.dumps(entry) + "\n", encoding="utf-8"
    )
    out = svc.act(_call(tmp_path, "OPENAI", retained, _launch(_codex_total(30378))))
    assert out.metrics["compacted"] is True
    assert out.metrics["compaction-source"] == "reported"
    assert (
        keep.store_load(tmp_path, "OPENAI", "OPENAI-ROUTE")["compaction_source"]
        == "reported"
    )


def test_codex_inferred_compaction_holds_on_later_rising_requests(tmp_path):
    _codex_rollout(tmp_path, [35911])
    _codex_turn(tmp_path, 35911)
    _codex_rollout(tmp_path, [35911, 15717])
    out = _codex_turn(tmp_path, 51628)
    assert out.metrics["compaction-source"] == "inferred"
    _codex_rollout(tmp_path, [35911, 15717, 18000])
    out = _codex_turn(tmp_path, 69628)
    assert out.metrics["compacted"] is True
    assert out.metrics["compaction-source"] == "inferred"


def test_codex_reported_replaces_inferred_and_holds_on_new_drop(tmp_path):
    _codex_rollout(tmp_path, [35911])
    _codex_turn(tmp_path, 35911)
    _codex_rollout(tmp_path, [35911, 15717])
    out = _codex_turn(tmp_path, 51628)
    assert out.metrics["compaction-source"] == "inferred"
    _codex_rollout(tmp_path, [35911, 15717])
    retained = _keep(tmp_path, ON, family="OPENAI")
    home = Path(os.environ["CODEX_HOME"]) / "sessions"
    thread = json.loads(_fixture("codex-exec-json.jsonl").splitlines()[0])["thread_id"]
    rollout = home / f"rollout-test-{thread}.jsonl"
    entry = json.loads(_fixture("codex-rollout.jsonl").splitlines()[0])
    entry.update(type="compacted", payload={"replacement_history": []})
    rollout.write_text(
        rollout.read_text(encoding="utf-8") + "\n" + json.dumps(entry) + "\n",
        encoding="utf-8",
    )
    out = svc.act(_call(tmp_path, "OPENAI", retained, _launch(_codex_total(51628))))
    assert out.metrics["compacted"] is True
    assert out.metrics["compaction-source"] == "reported"
    record = keep.store_load(tmp_path, "OPENAI", "OPENAI-ROUTE")
    assert record["compaction_source"] == "reported"
    assert record["rollout_requests"] == 2
    assert record["request_prompt"] == 15717
    # Rewrite without the old compacted entry: only the stored source can win
    # over this new drop beyond the cursor, not a re-read reported observation.
    _codex_rollout(tmp_path, [35911, 15717, 10000])
    out = _codex_turn(tmp_path, 61628)
    assert out.metrics["compacted"] is True
    assert out.metrics["compaction-source"] == "reported"
    record = keep.store_load(tmp_path, "OPENAI", "OPENAI-ROUTE")
    assert record["compaction_source"] == "reported"
    assert record["rollout_requests"] == 3
    assert record["request_prompt"] == 10000


def test_codex_kit_reset_discards_prompt_comparison(tmp_path):
    cfg = keep.KeepConfig(context_reset_pct=50, reset_on_same_artifact=True)
    _codex_rollout(tmp_path, [35911])
    _codex_turn(tmp_path, 35911, cfg)
    out = _codex_turn(tmp_path, 15717, cfg, thread="new-thread")
    assert out.metrics["session-gen"] == 2
    assert out.metrics["compacted"] is False
    assert out.metrics["compaction-source"] == ""


def _codex_thread_rollout(thread, prompts):
    # Inline token_count variants of the live rollout for one thread, in
    # request order (`_codex_rollout` writes the recorded thread's).
    home = Path(os.environ["CODEX_HOME"]) / "sessions"
    home.mkdir(parents=True, exist_ok=True)
    event = next(
        json.loads(line)
        for line in _fixture("codex-rollout.jsonl").splitlines()
        if json.loads(line).get("payload", {}).get("type") == "token_count"
    )
    lines = []
    for prompt in prompts:
        event["payload"]["info"]["last_token_usage"]["input_tokens"] = prompt
        lines.append(json.dumps(event))
    (home / f"rollout-test-{thread}.jsonl").write_text(
        "\n".join(lines), encoding="utf-8"
    )


def test_codex_a_minted_session_carries_no_compaction_from_the_one_it_replaces(
    tmp_path,
):
    # The first session infers a compaction; the same-artifact reset then
    # retires it, and the session minted in its place starts with no compacted
    # flag, no source and no comparison baseline: its own rising requests,
    # the last of them below the retired session's baseline, infer nothing.
    cfg = keep.KeepConfig(context_reset_pct=50, reset_on_same_artifact=True)

    def turn(wi, total, thread):
        retained = _keep(tmp_path, cfg, family="OPENAI", wi=wi)
        runner = _launch(_codex_total(total, thread))
        return svc.act(_call(tmp_path, "OPENAI", retained, runner))

    _codex_thread_rollout("old-thread", [35911])
    turn("WI-1", 35911, "old-thread")
    _codex_thread_rollout("old-thread", [35911, 15717])
    out = turn("WI-2", 51628, "old-thread")
    assert out.metrics["compaction-source"] == "inferred"
    _codex_thread_rollout("new-thread", [10000, 12000, 14000])
    out = turn("WI-1", 36000, "new-thread")
    assert out.metrics["session-gen"] == 2
    assert out.metrics["compacted"] is False
    assert out.metrics["compaction-source"] == ""
    record = keep.store_load(tmp_path, "OPENAI", "OPENAI-ROUTE")
    assert record["session_id"] == "new-thread"
    assert record["compacted"] is False
    assert record["compaction_source"] == ""
    assert record["rollout_requests"] == 3
    assert record["request_prompt"] == 14000


def test_codex_equal_prompt_is_not_compaction(tmp_path):
    _codex_rollout(tmp_path, [10000])
    _codex_turn(tmp_path, 10000)
    _codex_rollout(tmp_path, [10000, 10000])
    out = _codex_turn(tmp_path, 20000)
    assert out.metrics["compacted"] is False


def test_codex_rollout_request_drop_is_inferred_without_reported_entry(tmp_path):
    retained = _keep(tmp_path, ON, family="OPENAI")
    home = Path(os.environ["CODEX_HOME"]) / "sessions"
    home.mkdir(parents=True, exist_ok=True)
    events = [json.loads(ln) for ln in _fixture("codex-rollout.jsonl").splitlines()]
    requests = [e for e in events if e.get("payload", {}).get("type") == "token_count"]
    # Inline count variants: the recorded prompts grow rather than compact.
    requests[0]["payload"]["info"]["last_token_usage"]["input_tokens"] = 35911
    requests[-1]["payload"]["info"]["last_token_usage"]["input_tokens"] = 15717
    thread = json.loads(_fixture("codex-exec-json.jsonl").splitlines()[0])["thread_id"]
    (home / f"rollout-test-{thread}.jsonl").write_text(
        "\n".join(json.dumps(e) for e in events), encoding="utf-8"
    )
    out = svc.act(_call(tmp_path, "OPENAI", retained, _launch(_codex_total(87539))))
    assert out.metrics["compaction-source"] == "inferred"
    assert out.metrics["compacted"] is True


def test_codex_legacy_record_learns_running_total_before_inference(tmp_path):
    _codex_turn(tmp_path, 35911)
    record = keep.store_load(tmp_path, "OPENAI", "OPENAI-ROUTE")
    record.pop("input_total")
    record.pop("request_prompt")
    keep.store_save(tmp_path, record)
    out = _codex_turn(tmp_path, 51628)
    assert out.metrics["compacted"] is False
    assert keep.store_load(tmp_path, "OPENAI", "OPENAI-ROUTE")["request_prompt"] is None
    out = _codex_turn(tmp_path, 67345)
    assert out.metrics["compacted"] is False


def test_codex_unrelated_rollout_cannot_report_compaction(tmp_path):
    retained = _keep(tmp_path, ON, family="OPENAI")
    day = Path(os.environ["CODEX_HOME"]) / "sessions"
    day.mkdir(parents=True, exist_ok=True)
    entry = json.loads(_fixture("codex-rollout.jsonl").splitlines()[0])
    entry.update(type="compacted", payload={"replacement_history": []})
    (day / "rollout-test-other-thread.jsonl").write_text(
        json.dumps(entry), encoding="utf-8"
    )
    out = svc.act(_call(tmp_path, "OPENAI", retained, _launch(_codex_total(30378))))
    assert out.metrics["compacted"] is False


def test_codex_multiple_exec_totals_without_rollout_cannot_infer(tmp_path):
    retained = _keep(tmp_path, ON, family="OPENAI")
    stream = "\n".join(_codex_total(total) for total in (15489, 35911, 71822, 87539))
    out = svc.act(_call(tmp_path, "OPENAI", retained, _launch(stream)))
    assert out.metrics["compaction-source"] == ""


def _codex_rollout(root, prompts):
    # Inline token_count variants of the live rollout, in request order.
    _keep(root, ON, family="OPENAI")  # takes the lease the rollout read folds
    home = Path(os.environ["CODEX_HOME"]) / "sessions"
    with keep.store_lock(root):
        record = keep.store_load(root, "OPENAI", "OPENAI-ROUTE")
        if record:
            record.pop("lease", None)
            keep.store_save(root, record)
    home.mkdir(parents=True, exist_ok=True)
    event = next(
        json.loads(line)
        for line in _fixture("codex-rollout.jsonl").splitlines()
        if json.loads(line).get("payload", {}).get("type") == "token_count"
    )
    thread = json.loads(_fixture("codex-exec-json.jsonl").splitlines()[0])["thread_id"]
    lines = []
    for prompt in prompts:
        event["payload"]["info"]["last_token_usage"]["input_tokens"] = prompt
        lines.append(json.dumps(event))
    (home / f"rollout-test-{thread}.jsonl").write_text(
        "\n".join(lines), encoding="utf-8"
    )


def test_codex_multi_request_exec_turn_then_smaller_turn_cannot_infer(tmp_path):
    _codex_turn(tmp_path, 15154 + 15224)
    out = _codex_turn(tmp_path, 15154 + 15224 + 15717)
    assert out.metrics["compacted"] is False
    assert out.metrics["compaction-source"] == ""


@pytest.mark.parametrize("new", [[15717, 18200], [36000, 38000, 40000]])
def test_codex_scans_every_new_rollout_request_from_stored_baseline(tmp_path, new):
    _codex_rollout(tmp_path, [35911])
    _codex_turn(tmp_path, 35911)
    _codex_rollout(tmp_path, [35911] + new)
    out = _codex_turn(tmp_path, 35911 + sum(new))
    assert out.metrics["compacted"] is (new[0] < 35911)
    assert out.metrics["compaction-source"] == ("inferred" if new[0] < 35911 else "")
    assert (
        keep.store_load(tmp_path, "OPENAI", "OPENAI-ROUTE")["request_prompt"] == new[-1]
    )


def test_codex_legacy_rollout_learns_baseline_without_rechecking_old_drop(tmp_path):
    _codex_turn(tmp_path, 35911)
    _codex_rollout(tmp_path, [35911, 15717])
    out = _codex_turn(tmp_path, 51628)
    assert out.metrics["compacted"] is False
    record = keep.store_load(tmp_path, "OPENAI", "OPENAI-ROUTE")
    assert record["request_prompt"] == 15717
    assert record["rollout_requests"] == 2
    _codex_rollout(tmp_path, [35911, 15717, 18200, 20000])
    out = _codex_turn(tmp_path, 89828)
    assert out.metrics["compacted"] is False


def test_codex_context_and_compaction_receive_same_ambient_environment(
    tmp_path, monkeypatch
):
    seen = []
    monkeypatch.setenv("CODEX_HOME", str(tmp_path / "ambient"))
    monkeypatch.setattr(svc, "_launch_env", lambda call: None)
    monkeypatch.setattr(
        svc.session_adapters.CodexAdapter,
        "context",
        lambda self, stream, env, sid: seen.append(env) or (sid, "", "", ""),
    )
    monkeypatch.setattr(
        svc.session_adapters.CodexAdapter,
        "compaction",
        lambda self, stream, env, sid: seen.append(env) or {},
    )
    _codex_turn(tmp_path, 30378)
    assert seen[0] is seen[1]
    assert seen[1]["CODEX_HOME"] == str(tmp_path / "ambient")


# --- WI-887: REVIEW retention within a lane, and the persisted final reviewer --
#
# The loop's REVIEW role resumes its session within one lane's iteration under
# its own dial (`[reviewer] context_reset_pct`, shipped 0), through the same
# keep operation, store and lease as the adjudicator, keyed by a verbatim
# `scope` (the lane, its claim base, the review phase and the stage), so no
# lane or phase resumes another's transcript. The final reviewer is fresh by
# default, or persisted under its own scope (`[reviewer] final_reviewer`).

REVIEW_ON = keep.KeepConfig(review_reset_pct=50)
NO_RETENTION = keep.ReviewRetention()  # nothing kept, no stage, no pin
CLAIM_A, CLAIM_B = "a" * 40, "b" * 40
LANE_A = "wi-1@{}:REVIEW-A:iteration".format(CLAIM_A)
LANE_B = "wi-2@{}:REVIEW-A:iteration".format(CLAIM_B)


def _review_keep(tmp_path, cfg, scope, family="ANTHROPIC", **kw):
    kw.setdefault("lease_wait", 0)
    kw.setdefault("prepared", _prepared(tmp_path, family))
    return keep.keep_for(
        tmp_path,
        cfg,
        role="REVIEW-A",
        brief="",
        family=family,
        route_id=family + "-ROUTE",
        wi="WI-1",
        scope=scope,
        **kw,
    )


def _review(tmp_path, cfg, scope, seen=None):
    kept = _review_keep(tmp_path, cfg, scope)
    runner = _launch(_claude_stream(20), seen=seen)
    return svc.act(_call(tmp_path, "ANTHROPIC", kept, runner, role="REVIEW-A"))


def _reviewer_toml(root, body):
    docs = Path(root) / "docs"
    docs.mkdir(parents=True, exist_ok=True)
    (docs / "process.toml").write_text(body, encoding="utf-8")


def test_two_iteration_rounds_resume_one_review_session(tmp_path):
    """Implements: TC-351"""
    seen = []
    first = _review(tmp_path, REVIEW_ON, LANE_A, seen=seen)
    second = _review(tmp_path, REVIEW_ON, LANE_A, seen=seen)
    record = keep.store_load(tmp_path, "ANTHROPIC", "ANTHROPIC-ROUTE", LANE_A)
    minted = seen[0][seen[0].index("--session-id") + 1]
    assert seen[1][seen[1].index("--resume") + 1] == minted == record["session_id"]
    assert record["scope"] == LANE_A and record["generation"] == 1
    # The session log's audit columns: minted fresh, then resumed, both scoped.
    assert first.metrics["session-mode"] == "fresh"
    assert second.metrics["session-mode"] == "resumed"
    assert first.metrics["keep-scope"] == second.metrics["keep-scope"] == LANE_A


@pytest.mark.parametrize(
    "worker,phase",
    [
        ({"train": "wi-1", "claim": CLAIM_B}, "REVIEW-A"),
        ({"train": "wi-1", "claim": CLAIM_A}, "REVIEW-B"),
    ],
    ids=["another-claim", "another-phase"],
)
def test_another_claim_or_phase_keeps_its_own_review_session(tmp_path, worker, phase):
    """A review session is keyed by its lane, claim and phase: a round for
    another claim of the lane, or for its other phase, pins nothing of the
    first's and mints its own.

    Implements: TC-351
    """
    _reviewer_toml(tmp_path, "[reviewer]\ncontext_reset_pct = 50\n")
    first = keep.review_retention(tmp_path, _final_worker(), "REVIEW-A", True)
    assert first.scope == LANE_A
    _review(tmp_path, REVIEW_ON, first.scope)
    other = keep.review_retention(tmp_path, worker, phase, True)
    assert other.scope not in ("", first.scope) and other.pin == ()
    assert _review_keep(tmp_path, REVIEW_ON, other.scope).session_id == ""


def test_a_scoped_record_skips_the_same_artifact_reset(tmp_path):
    """The same-artifact guard is the adjudicator's: a review session that
    judged the work item still resumes for it.

    Implements: TC-351
    """
    guarded = keep.KeepConfig(review_reset_pct=50, reset_on_same_artifact=True)
    _review(tmp_path, guarded, LANE_A)  # judges WI-1
    kept = _review_keep(tmp_path, guarded, LANE_A)  # WI-1 again
    record = keep.store_load(tmp_path, "ANTHROPIC", "ANTHROPIC-ROUTE", LANE_A)
    assert kept.session_id and kept.session_id == record["session_id"]
    assert record["state"] == "active"


def test_a_scoped_record_drains_at_the_reviewer_percent(tmp_path):
    """A scoped record drains at the reviewer percent, not the adjudicator's.

    Implements: TC-351
    """
    cfg = keep.KeepConfig(context_reset_pct=90, review_reset_pct=15)
    out = _review(tmp_path, cfg, LANE_A)  # 20% occupancy
    record = keep.store_load(tmp_path, "ANTHROPIC", "ANTHROPIC-ROUTE", LANE_A)
    assert record["state"] == "draining"
    assert out.metrics["reset-reason"] == "crest 20% >= 15%"


def test_a_second_lane_on_the_same_route_does_not_resume_the_first(tmp_path):
    """Implements: TC-351"""
    seen = []
    _review(tmp_path, REVIEW_ON, LANE_A, seen=seen)
    _review(tmp_path, REVIEW_ON, LANE_B, seen=seen)
    assert "--resume" not in seen[1] and "--session-id" in seen[1]
    a = keep.store_load(tmp_path, "ANTHROPIC", "ANTHROPIC-ROUTE", LANE_A)
    b = keep.store_load(tmp_path, "ANTHROPIC", "ANTHROPIC-ROUTE", LANE_B)
    assert a["session_id"] != b["session_id"]
    # Neither is the route's adjudicator record, which keeps its own file.
    assert keep.store_load(tmp_path, "ANTHROPIC", "ANTHROPIC-ROUTE") is None


def test_the_empty_scope_keeps_the_adjudicators_file_name(tmp_path):
    """Implements: TC-267, TC-351"""
    import hashlib

    key = hashlib.sha256(b"ANTHROPIC-ROUTE").hexdigest()[:24]
    path = keep.store_dir(tmp_path) / "ANTHROPIC-{}.json".format(key)
    assert keep._store_path(tmp_path, "ANTHROPIC", "ANTHROPIC-ROUTE") == path
    assert keep._store_path(tmp_path, "ANTHROPIC", "ANTHROPIC-ROUTE", LANE_A) != path
    # A record with no `scope` key loads under the empty scope: a full record
    # as its writer writes it, every session field present. One written
    # before accounts (no `account` key, WI-798) is not its own at that same
    # name, so the next launch mints once.
    path.parent.mkdir(parents=True)
    old = {
        "family": "ANTHROPIC",
        "route_id": "ANTHROPIC-ROUTE",
        "session_id": "S",
        "generation": 1,
        "governing_hash": "",
        "cli_version": "",
        "judged": [],
        "state": "active",
        "reset_reason": "",
    }
    path.write_text(json.dumps(old), encoding="utf-8")
    assert keep.store_load(tmp_path, "ANTHROPIC", "ANTHROPIC-ROUTE") is None
    current = dict(old, account="")
    path.write_text(json.dumps(current), encoding="utf-8")
    assert keep.store_load(tmp_path, "ANTHROPIC", "ANTHROPIC-ROUTE") == current
    assert keep.store_load(tmp_path, "ANTHROPIC", "ANTHROPIC-ROUTE", LANE_A) is None


def test_a_record_naming_another_scope_reads_as_no_record(tmp_path):
    """Implements: TC-351"""
    seen = []
    _review(tmp_path, REVIEW_ON, LANE_A, seen=seen)
    a = keep._store_path(tmp_path, "ANTHROPIC", "ANTHROPIC-ROUTE", LANE_A)
    b = keep._store_path(tmp_path, "ANTHROPIC", "ANTHROPIC-ROUTE", LANE_B)
    b.write_text(a.read_text(encoding="utf-8"), encoding="utf-8")  # misfiled
    assert keep.store_load(tmp_path, "ANTHROPIC", "ANTHROPIC-ROUTE", LANE_B) is None
    _review(tmp_path, REVIEW_ON, LANE_B, seen=seen)
    assert "--resume" not in seen[1], "a record of another scope was resumed"


def test_with_the_review_dial_off_nothing_changes(tmp_path):
    # The adjudicator's dial on does not retain a reviewer: REVIEW has its own.
    adjudicator_only = keep.KeepConfig(context_reset_pct=50, keepwarm_minutes=50)
    assert not keep.applies(adjudicator_only, "REVIEW-A", "", "R", LANE_A)
    assert _review_keep(tmp_path, adjudicator_only, LANE_A) is None
    assert not keep.store_dir(tmp_path).exists()
    # ...and on, a review with no scope is never kept (it would share the
    # adjudicator's record), nor an adjudication with one.
    assert not keep.applies(REVIEW_ON, "REVIEW-A", "", "R", "")
    assert not keep.applies(ON, "ADJUDICATE", "disposition", "R", LANE_A)
    worker = {"train": "wi-1", "claim": CLAIM_A}
    assert keep.review_retention(tmp_path, worker, "REVIEW-A", True) == NO_RETENTION


def test_a_malformed_reviewer_dial_reads_off_and_fresh(tmp_path):
    _reviewer_toml(
        tmp_path, '[reviewer]\ncontext_reset_pct = "lots"\nfinal_reviewer = 7\n'
    )
    cfg = keep.keep_config(tmp_path)
    assert cfg.review_reset_pct == 0 and cfg.final_reviewer == "fresh"
    _reviewer_toml(tmp_path, "[reviewer]\ncontext_reset_pct = true\n")
    assert keep.keep_config(tmp_path).review_reset_pct == 0
    _reviewer_toml(tmp_path, "[reviewer\n")  # does not parse
    assert keep.keep_config(tmp_path) == keep.KeepConfig()
    _reviewer_toml(
        tmp_path, '[reviewer]\ncontext_reset_pct = 40\nfinal_reviewer = "persisted"\n'
    )
    cfg = keep.keep_config(tmp_path)
    assert (cfg.review_reset_pct, cfg.final_reviewer) == (40, "persisted")
    # An absent final reviewer and the explicit fresh word keep the percent.
    _reviewer_toml(tmp_path, "[reviewer]\ncontext_reset_pct = 40\n")
    assert keep.kconfig.reviewer_dials(tmp_path) == (40, "fresh")
    _reviewer_toml(
        tmp_path, '[reviewer]\ncontext_reset_pct = 40\nfinal_reviewer = "fresh"\n'
    )
    assert keep.kconfig.reviewer_dials(tmp_path) == (40, "fresh")


@pytest.mark.parametrize(
    "body",
    [
        '[reviewer]\ncontext_reset_pct = 101\nfinal_reviewer = "persisted"\n',
        '[reviewer]\ncontext_reset_pct = -1\nfinal_reviewer = "persisted"\n',
        '[reviewer]\ncontext_reset_pct = true\nfinal_reviewer = "persisted"\n',
        None,  # the configuration cannot be read at all
    ],
    ids=["101", "minus-one", "boolean", "unreadable"],
)
def test_each_malformed_reviewer_setting_reads_off_and_fresh(tmp_path, body):
    """A percent outside 0 to 100, a boolean percent, or a configuration that
    cannot be read reads off and fresh, even beside a persisted final
    reviewer."""
    if body is None:
        (tmp_path / "docs" / "process.toml").mkdir(parents=True)  # unreadable
    else:
        _reviewer_toml(tmp_path, body)
    assert keep.kconfig.reviewer_dials(tmp_path) == (0, "fresh")


def test_the_shipped_reviewer_dial_is_off_and_fresh():
    kit = (ROOT / "project-trajectory" / "process.toml.template").read_text(
        encoding="utf-8"
    )
    template = tomllib.loads(kit)["reviewer"]
    assert template == {"context_reset_pct": 0, "final_reviewer": "fresh"}
    live = tomllib.loads((ROOT / "docs" / "process.toml").read_text(encoding="utf-8"))
    assert set(live["reviewer"]) == set(template)


def test_keep_warm_never_pings_a_reviewer_record(tmp_path):
    """Implements: TC-351"""
    _review(tmp_path, REVIEW_ON, LANE_A)
    record = keep.store_load(tmp_path, "ANTHROPIC", "ANTHROPIC-ROUTE", LANE_A)
    warm = keep.KeepConfig(
        context_reset_pct=50, keepwarm_minutes=1, review_reset_pct=50
    )
    later = record["last_used_epoch"] + 3600
    assert not keep.keepwarm_due(record, warm, later, True)
    assert keep.due_routes(tmp_path, warm, later, True) == []


def _final_worker():
    return {"train": "wi-1", "claim": CLAIM_A}


def test_the_gating_round_in_fresh_mode_mints_fresh_and_retires_the_iteration(
    tmp_path,
):
    """Implements: TC-351"""
    _reviewer_toml(tmp_path, "[reviewer]\ncontext_reset_pct = 50\n")
    worker = _final_worker()
    scope, stage, pin = keep.review_retention(tmp_path, worker, "REVIEW-A", True)
    assert (scope, stage, pin) == (LANE_A, "iteration", ())  # nothing to pin yet
    _review(tmp_path, REVIEW_ON, scope)
    # The next narrow round pins the lane's retained reviewer route.
    assert keep.review_retention(tmp_path, worker, "REVIEW-A", True) == (
        LANE_A,
        "iteration",
        ("ANTHROPIC-ROUTE",),
    )
    # The gating round is unretained in fresh mode, and drawing it retires the
    # lane's iteration record, so the next iteration mints.
    assert keep.review_retention(tmp_path, worker, "REVIEW-A", False) == NO_RETENTION
    record = keep.store_load(tmp_path, "ANTHROPIC", "ANTHROPIC-ROUTE", LANE_A)
    assert record["state"] == "retired"
    assert record["reset_reason"] == "gating round drawn"
    assert keep.review_retention(tmp_path, worker, "REVIEW-A", True).pin == ()
    assert _review_keep(tmp_path, REVIEW_ON, LANE_A).session_id == ""


def test_persisted_mode_resumes_only_the_final_reviewers_scope(tmp_path):
    """Implements: TC-351"""
    _reviewer_toml(
        tmp_path, '[reviewer]\ncontext_reset_pct = 50\nfinal_reviewer = "persisted"\n'
    )
    cfg = keep.keep_config(tmp_path)
    worker = _final_worker()
    final = keep.review_retention(tmp_path, worker, "REVIEW-A", False).scope
    assert final == "wi-1@{}:REVIEW-A:final".format(CLAIM_A)
    seen = []
    _review(tmp_path, cfg, final, seen=seen)  # the first full round mints
    iteration = keep.review_retention(tmp_path, worker, "REVIEW-A", True).scope
    _review(tmp_path, cfg, iteration, seen=seen)  # the iteration mints its own
    _review(tmp_path, cfg, iteration, seen=seen)  # ...and resumes it
    gating = keep.review_retention(tmp_path, worker, "REVIEW-A", False).scope
    assert gating == final
    _review(tmp_path, cfg, gating, seen=seen)
    minted = [argv[argv.index("--session-id") + 1] for argv in (seen[0], seen[1])]
    resumed = [argv[argv.index("--resume") + 1] for argv in (seen[2], seen[3])]
    assert resumed == [minted[1], minted[0]], "the final round resumed another scope"
    retired = keep.store_load(tmp_path, "ANTHROPIC", "ANTHROPIC-ROUTE", iteration)
    assert retired["state"] == "retired"


def test_a_lane_with_no_claim_base_retains_no_reviewer(tmp_path):
    """Implements: TC-351"""
    _reviewer_toml(tmp_path, "[reviewer]\ncontext_reset_pct = 50\n")
    worker = {"train": "wi-1", "claim": None}
    assert keep.review_retention(tmp_path, worker, "REVIEW-A", True) == NO_RETENTION


def test_an_unretained_call_logs_a_fresh_unscoped_session(tmp_path):
    """Implements: TC-351"""
    out = svc.act(_call(tmp_path, "ANTHROPIC", None, _launch(_claude_stream(20))))
    assert out.metrics["session-mode"] == "fresh" and out.metrics["keep-scope"] == ""
    meta = {"session": "001", "stamp": "20260101-000000", **out.metrics}
    log = common.write_session_log(tmp_path / "iter", meta, "t")
    text = Path(log).read_text(encoding="utf-8")
    assert "# session-mode: fresh\n" in text and "# keep-scope:\n" in text


def test_the_loop_draw_pins_a_narrow_round_and_its_launch_keeps_its_scope(
    tmp_path, monkeypatch
):
    """Implements: TC-351"""
    from types import SimpleNamespace

    al = load_script("agent_loop")
    _reviewer_toml(tmp_path, "[reviewer]\ncontext_reset_pct = 50\n")
    st = al.RoutingState(1, 900, set(), 3, {})
    st.narrow_from = ("c" * 40, "f.md")  # a CHANGES-REQUESTED round left it
    drawn = []

    def select(ctx, st_, phase, tier, exclude, prefer, ids, now):
        drawn.append(list(ids))
        return "ANTHROPIC-ROUTE", "drawn"

    monkeypatch.setattr(al, "select_with_probe", select)
    ctx = _loop_ctx(tmp_path)
    ctx.worker, ctx.run = _final_worker(), SimpleNamespace(routing=st)
    plan = {**PLAN, "phase": "REVIEW-A"}
    for _round in range(2):  # two narrow rounds, each drawn then launched
        al.draw_session_route(ctx, st, "REVIEW-A", "strong", set(), 1, ["X"], 0)
        kept = al.adjudication_keep(ctx, plan, "WI-1")
        assert st.keep_scope == kept.scope == LANE_A
        assert st.keep_stage == keep.ITERATION  # the stage it settled is kept too
        runner = _launch(_claude_stream(20))
        svc.act(_call(tmp_path, "ANTHROPIC", kept, runner, role="REVIEW-A"))
    # The first draw had nothing to pin; the second pins the lane's retained
    # route and resumes its session.
    assert drawn == [["X"], ["ANTHROPIC-ROUTE", "X"]]
    assert kept.session_id, "the second narrow round did not resume"
    # Any other session's draw clears the scope, and an adjudication never
    # takes one.
    al.draw_session_route(ctx, st, "ADJUDICATE", "strong", set(), 1, [], 0)
    assert st.keep_scope == "" and al.review_keep_scope(ctx, PLAN) == ""
    assert st.keep_stage == ""


# --- WI-887 round 1 (review 001 F1, F2, F4) ------------------------------------


def test_a_persisted_final_reviewer_reads_fresh_with_retention_off(tmp_path):
    # F1: the mode is resolved once, from both dials: a persisted final
    # reviewer needs review retention on, so the keep operation and the gate
    # cannot disagree on it.
    kconfig = keep.kconfig
    _reviewer_toml(tmp_path, '[reviewer]\nfinal_reviewer = "persisted"\n')
    assert kconfig.reviewer_dials(tmp_path) == (0, "fresh")
    _reviewer_toml(
        tmp_path, '[reviewer]\ncontext_reset_pct = 0\nfinal_reviewer = "persisted"\n'
    )
    assert kconfig.reviewer_dials(tmp_path) == (0, "fresh")
    _reviewer_toml(
        tmp_path, '[reviewer]\ncontext_reset_pct = 1\nfinal_reviewer = "persisted"\n'
    )
    assert kconfig.reviewer_dials(tmp_path) == (1, "persisted")


def test_review_retention_names_the_stage_it_settled(tmp_path):
    """Implements: TC-351"""
    # F1: the stage is a typed fact of the draw, which the session log's
    # review-scope kind is derived from.
    worker = _final_worker()
    assert keep.review_retention(tmp_path, worker, "REVIEW-A", False).stage == ""
    _reviewer_toml(
        tmp_path, '[reviewer]\ncontext_reset_pct = 50\nfinal_reviewer = "persisted"\n'
    )
    assert keep.review_retention(tmp_path, worker, "REVIEW-A", True).stage == (
        keep.ITERATION
    )
    assert keep.review_retention(tmp_path, worker, "REVIEW-A", False).stage == (
        keep.FINAL
    )


def _store_file(tmp_path, name, body):
    path = keep.store_dir(tmp_path) / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(body, encoding="utf-8")
    return path


def test_a_malformed_scoped_record_is_no_record_and_the_draw_mints(tmp_path):
    """Implements: TC-351"""
    # F2: the reviewer's object, a scope and a state but no identity, read as
    # no record by the store's one reader: the draw pins nothing and the
    # round mints, where it raised KeyError 'family' before.
    _reviewer_toml(tmp_path, "[reviewer]\ncontext_reset_pct = 50\n")
    _store_file(
        tmp_path, "ANTHROPIC-x.json", json.dumps({"scope": LANE_A, "state": "active"})
    )
    worker = _final_worker()
    assert keep.review_retention(tmp_path, worker, "REVIEW-A", True) == (
        LANE_A,
        "iteration",
        (),
    )
    assert keep.scoped_route(tmp_path, LANE_A) is None
    assert _review_keep(tmp_path, REVIEW_ON, LANE_A).session_id == ""
    keep.retire_scope(tmp_path, LANE_A, "gating round drawn")  # no raise


@pytest.mark.parametrize(
    "record",
    [
        {"family": "ANTHROPIC", "route_id": 7, "scope": LANE_A, "state": "active"},
        {"family": "ANTHROPIC", "route_id": "ANTHROPIC-ROUTE", "scope": 3},
        {
            "family": "ANTHROPIC",
            "route_id": "ANTHROPIC-ROUTE",
            "scope": LANE_A,
            "state": "active",
            "lease": "held",
        },
        {
            "family": "ANTHROPIC",
            "route_id": "ANTHROPIC-ROUTE",
            "scope": LANE_A,
            "state": "awake",
        },
    ],
)
def test_a_record_of_the_wrong_shape_is_no_record_at_its_own_name(tmp_path, record):
    """Implements: TC-351"""
    # F2: filed under its own name, a record whose identity or shape is not
    # one the store declares still reads as no record, so nothing pins,
    # resumes or crashes on it.
    name = keep._store_path(tmp_path, "ANTHROPIC", "ANTHROPIC-ROUTE", LANE_A).name
    _store_file(tmp_path, name, json.dumps(record))
    assert keep.scoped_route(tmp_path, LANE_A) is None
    assert keep.store_load(tmp_path, "ANTHROPIC", "ANTHROPIC-ROUTE", LANE_A) is None
    assert _review_keep(tmp_path, REVIEW_ON, LANE_A).session_id == ""


def test_an_unreadable_record_file_is_no_record_and_the_call_mints(tmp_path):
    """A record file that cannot be read as text is no record to a load and
    a scan alike, and the next round mints.

    Implements: TC-351
    """
    name = keep._record_name("ANTHROPIC", "ANTHROPIC-ROUTE", LANE_A)
    path = keep.store_dir(tmp_path) / name
    path.parent.mkdir(parents=True)
    path.write_bytes(b"\xff\xfe not text {")
    assert keep.store_load(tmp_path, "ANTHROPIC", "ANTHROPIC-ROUTE", LANE_A) is None
    assert keep.scoped_route(tmp_path, LANE_A) is None
    kept = _review_keep(tmp_path, REVIEW_ON, LANE_A)
    assert kept is not None and kept.session_id == ""


def test_a_misfiled_or_non_object_record_is_no_record_for_every_scan(tmp_path):
    """Implements: TC-351"""
    # F2: discovery, the pin and keep-warm read through the one reader.
    _review(tmp_path, REVIEW_ON, LANE_A)
    a = keep._store_path(tmp_path, "ANTHROPIC", "ANTHROPIC-ROUTE", LANE_A)
    moved = a.with_name("ANTHROPIC-elsewhere.json")
    a.replace(moved)
    assert keep.scoped_route(tmp_path, LANE_A) is None
    _store_file(tmp_path, "ANTHROPIC-list.json", "[1, 2]")
    record = json.loads(moved.read_text(encoding="utf-8"))
    del record["scope"]  # an adjudicator-shaped record, misfiled
    moved.write_text(json.dumps(record), encoding="utf-8")
    warm = keep.KeepConfig(context_reset_pct=50, keepwarm_minutes=1)
    assert keep.due_routes(tmp_path, warm, record["last_used_epoch"] + 3600, True) == []


def _draw_ctx(tmp_path, monkeypatch, al):
    """The loop's real draw over two available strong routes weighted 1:2,
    advancing its draw ordinal at every draw."""
    from types import SimpleNamespace

    ctx = _loop_ctx(tmp_path)
    ordinals = iter(range(100))
    monkeypatch.setattr(al, "phase_draw_ordinal", lambda dirs, phase: next(ordinals))
    ctx.worker = _final_worker()
    ctx.enabled = ["ANTHROPIC-ROUTE", "OPENCODE-ROUTE"]
    ctx.weight_map = {
        "ANTHROPIC-ROUTE": {"REVIEW-A": 1},
        "OPENCODE-ROUTE": {"REVIEW-A": 2},
    }
    ctx.draw_iter_dirs = []
    st = al.RoutingState(1, 900, set(), 3, {})
    ctx.run = SimpleNamespace(routing=st)
    return ctx, st


def _gating_draws(ctx, st, al, count):
    return [
        al.draw_session_route(ctx, st, "REVIEW-A", "strong", set(), False, [], 0)[0]
        for _ in range(count)
    ]


def test_consecutive_gating_draws_resume_the_persisted_final_reviewer(
    tmp_path, monkeypatch
):
    """Implements: TC-351"""
    # F4: with two available weighted routes, the gating round's draw pins the
    # live final reviewer's route, so the next gate resumes it instead of
    # minting another reviewer on the other route.
    al = load_script("agent_loop")
    ctx, st = _draw_ctx(tmp_path, monkeypatch, al)
    assert set(_gating_draws(ctx, st, al, 3)) == {"ANTHROPIC-ROUTE", "OPENCODE-ROUTE"}
    _reviewer_toml(
        tmp_path, '[reviewer]\ncontext_reset_pct = 50\nfinal_reviewer = "persisted"\n'
    )
    cfg = keep.keep_config(tmp_path)
    final = "wi-1@{}:REVIEW-A:final".format(CLAIM_A)
    seen = []
    _review(tmp_path, cfg, final, seen=seen)  # the first gate minted on ANTHROPIC
    assert _gating_draws(ctx, st, al, 3) == ["ANTHROPIC-ROUTE"] * 3
    assert st.keep_scope == final
    _review(tmp_path, cfg, st.keep_scope, seen=seen)
    minted = seen[0][seen[0].index("--session-id") + 1]
    assert seen[1][seen[1].index("--resume") + 1] == minted


def test_an_unavailable_final_route_falls_back_and_mints(tmp_path, monkeypatch):
    """Implements: TC-351"""
    # F4: the pin is a preference: a cooling final route falls back through
    # the ordinary selection, and the record there is another route's: it mints.
    al = load_script("agent_loop")
    ctx, st = _draw_ctx(tmp_path, monkeypatch, al)
    _reviewer_toml(
        tmp_path, '[reviewer]\ncontext_reset_pct = 50\nfinal_reviewer = "persisted"\n'
    )
    cfg = keep.keep_config(tmp_path)
    final = "wi-1@{}:REVIEW-A:final".format(CLAIM_A)
    _review(tmp_path, cfg, final)
    st.cooldowns["ANTHROPIC-ROUTE"] = 10**12
    assert _gating_draws(ctx, st, al, 1) == ["OPENCODE-ROUTE"]
    kept = keep.keep_for(
        tmp_path,
        cfg,
        role="REVIEW-A",
        brief="",
        family="OPENCODE",
        route_id="OPENCODE-ROUTE",
        wi="WI-1",
        scope=st.keep_scope,
        lease_wait=0,
        prepared=_prepared(tmp_path, "OPENCODE"),
    )
    assert kept.scope == final and kept.session_id == ""


def test_a_changed_reviewer_template_drains_the_retained_reviewer(tmp_path):
    """Implements: TC-351"""
    # F3, end to end through the keep operation: a reviewer minted under the
    # shipped reviewer template retires at its next round once the operator
    # wires an override for its phase, and that round mints; another phase's
    # override changes nothing.
    ab = load_script("adjudicate_brief")

    def identity(templates):
        paths, texts = ab.governing_templates((), templates, role="REVIEW-A")
        return {"template_paths": paths, "template_texts": texts}

    seen = []
    first = _review_keep(tmp_path, REVIEW_ON, LANE_A, **identity({}))
    svc.act(
        _call(
            tmp_path,
            "ANTHROPIC",
            first,
            _launch(_claude_stream(20), seen=seen),
            role="REVIEW-A",
        )
    )
    other = identity({"REVIEW-B": "another phase's reviewer"})
    resumed = _review_keep(tmp_path, REVIEW_ON, LANE_A, **other)
    assert resumed.session_id == seen[0][seen[0].index("--session-id") + 1]
    keep.keep_release(tmp_path, resumed)
    changed = identity({"REVIEW-A": "the operator's reviewer"})
    assert _review_keep(tmp_path, REVIEW_ON, LANE_A, **changed).session_id == ""
    record = keep.store_load(tmp_path, "ANTHROPIC", "ANTHROPIC-ROUTE", LANE_A)
    assert record["reset_reason"] == "governing-inputs changed"


# --- WI-887 round 2 (review 002 F1, F2) ------------------------------------


def _rewrite_record(tmp_path, scope, edit, family="ANTHROPIC"):
    path = keep._store_path(tmp_path, family, family + "-ROUTE", scope)
    record = json.loads(path.read_text(encoding="utf-8"))
    edit(record)
    path.write_text(json.dumps(record), encoding="utf-8")


@pytest.mark.parametrize(
    "edit",
    [
        *(
            pytest.param(lambda r, f=f: r.pop(f), id="missing-" + f)
            for f in (
                "judged",
                "governing_hash",
                "session_id",
                "generation",
                "state",
                "reset_reason",
                "cli_version",
            )
        ),
        pytest.param(lambda r: r.update(cli_version=["1"]), id="list-cli_version"),
    ],
)
def test_a_live_record_missing_a_field_its_consumers_read_mints_fresh(tmp_path, edit):
    """Implements: TC-351"""
    # F1 (review 002), end to end: a live scoped record whose session fields
    # are incomplete or mistyped is no record at the store's one reader, so
    # the next round mints, and the service's bookkeeping lands the new
    # session, where it resumed and raised KeyError 'judged' before.
    seen = []
    _review(tmp_path, REVIEW_ON, LANE_A, seen=seen)
    _rewrite_record(tmp_path, LANE_A, edit)
    assert keep.store_load(tmp_path, "ANTHROPIC", "ANTHROPIC-ROUTE", LANE_A) is None
    assert keep.scoped_route(tmp_path, LANE_A) is None
    _review(tmp_path, REVIEW_ON, LANE_A, seen=seen)
    assert "--resume" not in seen[1] and "--session-id" in seen[1]
    record = keep.store_load(tmp_path, "ANTHROPIC", "ANTHROPIC-ROUTE", LANE_A)
    assert record["session_id"] == seen[1][seen[1].index("--session-id") + 1]
    assert record["state"] == "active" and record["judged"] == ["WI-1"]


def test_every_record_variant_the_store_writes_reads_back(tmp_path):
    """Implements: TC-351"""
    # F1 (review 002): the declared variants are the writers' own: a first
    # call's lease-only record, the retired-first record a stale first lease
    # leaves (with the next call's lease on it), and the full live record.
    first = _review_keep(tmp_path, REVIEW_ON, LANE_A)
    lease_only = keep.store_load(tmp_path, "ANTHROPIC", "ANTHROPIC-ROUTE", LANE_A)
    assert keep.is_lease_only(lease_only) and lease_only["lease"]["holder"]
    _rewrite_record(
        tmp_path,
        LANE_A,
        lambda r: r.update(lease={"holder": "review-a:gone", "until": 1}),
    )
    second = _review_keep(tmp_path, REVIEW_ON, LANE_A)
    retired = keep.store_load(tmp_path, "ANTHROPIC", "ANTHROPIC-ROUTE", LANE_A)
    assert retired["state"] == "retired" and "session_id" not in retired
    assert retired["lease"]["holder"] == second.holder != first.holder
    runner = _launch(_claude_stream(20))
    svc.act(_call(tmp_path, "ANTHROPIC", second, runner, role="REVIEW-A"))
    full = keep.store_load(tmp_path, "ANTHROPIC", "ANTHROPIC-ROUTE", LANE_A)
    assert full["state"] == "active" and full["session_id"] and "lease" not in full


def _shipped_reviewer(tmp_path, monkeypatch, brief):
    """Point the shipped reviewer template at a scratch copy; returns it."""
    prompts = brief.prompts
    shipped = tmp_path / "shipped-prompts"
    shipped.mkdir()
    name = prompts.KIT_PROMPTS[prompts.REVIEWER]
    (shipped / name).write_bytes((prompts.PROMPTS / name).read_bytes())
    monkeypatch.setattr(prompts, "PROMPTS", shipped)
    return shipped / name


def _add_rule(template, rule):
    text = template.read_text(encoding="utf-8")
    template.write_text(text.rstrip("\n") + "\n\n" + rule + "\n", encoding="utf-8")


def test_an_edited_shipped_reviewer_template_reaches_the_next_rounds_brief(
    tmp_path, monkeypatch
):
    """Implements: TC-351, TC-082"""
    # F2 (review 002): an ordinary edit of the shipped reviewer template
    # between two rounds changes the next round's governing identity AND its
    # brief: the reviewer is never drained onto a template it is not sent.
    al = load_script("agent_loop")
    ab = load_script("adjudicate_brief")
    template = _shipped_reviewer(tmp_path, monkeypatch, al.agent_brief)
    trunk_repo(tmp_path)

    def one_round():
        body, _scope = al.agent_brief.review_round_brief(
            {},
            "REVIEW-A",
            tmp_path / "v.md",
            root=tmp_path,
            worker=None,
            sha="c" * 40,
            narrow_from=None,
        )
        paths, texts = ab.governing_templates((), {}, role="REVIEW-A")
        return body, keep.governing_hash(tmp_path, paths, texts)

    before = one_round()
    _add_rule(template, "RULE-887-R2: a newly shipped reviewer rule.")
    after = one_round()
    assert after[1] != before[1], "the edit did not change the identity"
    assert "RULE-887-R2" in after[0], "the next brief rendered the stale template"
    assert "RULE-887-R2" not in before[0]


def test_a_review_rounds_brief_and_identity_share_one_template_read(
    tmp_path, monkeypatch
):
    """Implements: TC-351, TC-322, TC-082"""
    # F2 (review 002): the loop resolves the reviewer template once per round,
    # at its draw; the launch's governing identity is that same content, so a
    # file edit after the brief rendered is neither half-seen nor hashed new.
    al = load_script("agent_loop")
    template = _shipped_reviewer(tmp_path, monkeypatch, al.agent_brief)
    ctx, st = _draw_ctx(tmp_path, monkeypatch, al)
    _reviewer_toml(tmp_path, "[reviewer]\ncontext_reset_pct = 50\n")
    st.narrow_from = ("c" * 40, "f.md")
    al.draw_session_route(ctx, st, "REVIEW-A", "strong", set(), False, [], 0)
    rendered = st.keep_templates["REVIEW-A"]
    _add_rule(template, "RULE-887-R2: shipped after the brief rendered.")
    plan = {**PLAN, "phase": "REVIEW-A"}
    kept = al.adjudication_keep(ctx, plan, "WI-1")
    assert "RULE-887-R2" not in rendered
    assert kept.governing == keep.governing_hash(tmp_path, [], [rendered])
    keep.keep_release(tmp_path, kept)
    al.draw_session_route(ctx, st, "REVIEW-A", "strong", set(), False, [], 0)
    assert "RULE-887-R2" in st.keep_templates["REVIEW-A"]


# --- WI-887 round 3 (gate review 007 F1, F2) -------------------------------

# Each optional field of a full record, set to a type its writer
# (`_fresh_record`, `_observe`, `_observe_compaction`) never produces.
MISTYPED_OPTIONAL = {
    "started": 1,
    "window": None,
    "occupancy": [1],
    "pct": {},
    "last_used": 1.5,
    "last_used_epoch": "now",
    "rollout_requests": "oops",
    "request_prompt": "120",
    "input_total": "220",
    "compaction_source": 1,
    "compacted": "yes",
}


def _codex_review(tmp_path, seen):
    kept = _review_keep(tmp_path, REVIEW_ON, LANE_A, family="OPENAI")
    runner = _launch(_fixture(STREAMS["OPENAI"]), seen=seen)
    return svc.act(_call(tmp_path, "OPENAI", kept, runner, role="REVIEW-A"))


@pytest.mark.parametrize("field", sorted(MISTYPED_OPTIONAL))
def test_a_mistyped_optional_field_is_no_record_and_the_resumed_review_mints(
    tmp_path, monkeypatch, field
):
    """Implements: TC-351"""
    # F1 (gate review 007, dispute DA): a live scoped record whose optional
    # field is of a type no writer produces is no record at the store's one
    # reader, so the next review round mints instead of resuming it and
    # raising in bookkeeping (rollout_requests "oops": TypeError at the
    # compaction slice).
    observation = {"prompts": [100, 120], "totals": [220], "reported": False}
    monkeypatch.setattr(
        svc.session_adapters.CodexAdapter,
        "compaction",
        lambda *a, **k: dict(observation),
    )
    seen = []
    _codex_review(tmp_path, seen)
    written = keep.store_load(tmp_path, "OPENAI", "OPENAI-ROUTE", LANE_A)
    assert field in written, "the writers no longer write this declared field"
    bad = MISTYPED_OPTIONAL[field]
    _rewrite_record(tmp_path, LANE_A, lambda r: r.update({field: bad}), "OPENAI")
    assert keep.store_load(tmp_path, "OPENAI", "OPENAI-ROUTE", LANE_A) is None
    assert keep.scoped_route(tmp_path, LANE_A) is None
    _codex_review(tmp_path, seen)
    assert "resume" not in seen[1]
    record = keep.store_load(tmp_path, "OPENAI", "OPENAI-ROUTE", LANE_A)
    assert record["state"] == "active" and record["judged"] == ["WI-1"]
    assert record["generation"] == 1 and record["rollout_requests"] == 2


@pytest.mark.parametrize("final", ['"persited"', "7", "true", '["persisted"]'])
def test_a_malformed_final_reviewer_turns_retention_off_through_the_draw(
    tmp_path, monkeypatch, final
):
    # F2 (gate review 007): a present final-reviewer value that is neither
    # fresh nor persisted is a malformed reviewer setting, so even with a
    # valid positive percent it reads as retention off and fresh: the loop's
    # narrow rounds settle no scope, keep nothing and never resume.
    from types import SimpleNamespace

    al = load_script("agent_loop")
    body = "[reviewer]\ncontext_reset_pct = 50\nfinal_reviewer = {}\n"
    _reviewer_toml(tmp_path, body.format(final))
    assert keep.kconfig.reviewer_dials(tmp_path) == (0, "fresh")
    st = al.RoutingState(1, 900, set(), 3, {})
    st.narrow_from = ("c" * 40, "f.md")
    monkeypatch.setattr(
        al, "select_with_probe", lambda *a: ("ANTHROPIC-ROUTE", "drawn")
    )
    ctx = _loop_ctx(tmp_path)
    ctx.worker, ctx.run = _final_worker(), SimpleNamespace(routing=st)
    plan = {**PLAN, "phase": "REVIEW-A"}
    seen = []
    for _round in range(2):  # two narrow rounds, each drawn then launched
        al.draw_session_route(ctx, st, "REVIEW-A", "strong", set(), 1, ["X"], 0)
        kept = al.adjudication_keep(ctx, plan, "WI-1")
        assert st.keep_scope == "" and kept is None
        runner = _launch(_claude_stream(20), seen=seen)
        svc.act(_call(tmp_path, "ANTHROPIC", kept, runner, role="REVIEW-A"))
    assert len(seen) == 2 and not any("--resume" in argv for argv in seen)
    worker = _final_worker()
    assert keep.review_retention(tmp_path, worker, "REVIEW-A", False) == NO_RETENTION


# --- WI-887 round 4 (gate review 010 F1, dispute DC) -----------------------

# A live lease of a type its writers (`_hold`, `take_warm_lease`) never
# produce: a holder that is not a non-empty str, or an `until` that is not a
# number. Each reads as no record, so the next call mints.
MALFORMED_LEASES = {
    "holder-list": {"holder": [], "until": "FUTURE"},
    "holder-null": {"holder": None, "until": "FUTURE"},
    "holder-zero": {"holder": 0, "until": "FUTURE"},
    "holder-empty": {"holder": "", "until": "FUTURE"},
    "until-string": {"holder": "review-a:other", "until": "soon"},
}
# A judged list whose item is not the work-item id str `_observe` appends.
MISTYPED_JUDGED = {"int": [1], "null": [None], "list": [["WI-1"]]}


def _next_review_mints(tmp_path, edit):
    # Two real review rounds through the keep operation and the service; the
    # record is edited between them. The second must mint, never resume.
    seen = []
    _codex_review(tmp_path, seen)
    _rewrite_record(tmp_path, LANE_A, edit, "OPENAI")
    _codex_review(tmp_path, seen)
    assert len(seen) == 2 and "resume" not in seen[1]
    record = keep.store_load(tmp_path, "OPENAI", "OPENAI-ROUTE", LANE_A)
    assert record["state"] == "active" and record["judged"] == ["WI-1"]
    assert "lease" not in record


@pytest.mark.parametrize("case", sorted(MALFORMED_LEASES))
def test_a_malformed_live_lease_is_no_record_and_the_next_review_mints(tmp_path, case):
    # F1 (gate review 010, dispute DC): a live lease on an active review
    # record whose holder is not a non-empty str (or whose until is not a
    # number) is no record at the store's one reader, so the next call mints
    # a fresh session rather than reading the falsy holder as no holder and
    # resuming a transcript the lease says is held.
    lease = dict(MALFORMED_LEASES[case])
    if lease["until"] == "FUTURE":
        lease["until"] = time.time() + 3600
    _next_review_mints(tmp_path, lambda r: r.update({"lease": lease}))


@pytest.mark.parametrize("case", sorted(MISTYPED_JUDGED))
def test_a_mistyped_judged_item_is_no_record_and_the_next_review_mints(tmp_path, case):
    # Dispute DC: `judged`'s items are typed in the one declaration too.
    items = MISTYPED_JUDGED[case]
    _next_review_mints(tmp_path, lambda r: r.update({"judged": items}))


@pytest.mark.parametrize("case", sorted(MALFORMED_LEASES))
@pytest.mark.parametrize("variant", ["lease-only", "retired-first"])
def test_a_malformed_lease_is_no_record_on_every_variant(tmp_path, case, variant):
    # Dispute DC: the lease is typed on every variant that carries one.
    lease = dict(MALFORMED_LEASES[case], until=time.time() + 3600)
    if case == "until-string":
        lease["until"] = "soon"
    record = {
        "family": "ANTHROPIC",
        "route_id": "ANTHROPIC-ROUTE",
        "account": "",
        "scope": LANE_A,
    }
    if variant == "retired-first":
        record.update(state="retired", reset_reason="lease expired unreleased")
    good = dict(record, lease={"holder": "review-a:x", "until": 1.5})
    assert keep._variant(good) == variant
    name = keep._store_path(tmp_path, "ANTHROPIC", "ANTHROPIC-ROUTE", LANE_A).name
    _store_file(tmp_path, name, json.dumps(dict(record, lease=lease)))
    assert keep.store_load(tmp_path, "ANTHROPIC", "ANTHROPIC-ROUTE", LANE_A) is None


# --- WI-858: every lease release and bookkeeping write survives store-lock -------
# contention through one lockless carrier, the store marker. The design's test
# list is WI-846's three Codex Sol rounds' contention findings
# (docs/decisions/wi-846.toml D-005): round 1 MAJOR 3, round 2 MAJORs 4 and 5,
# round 3 MAJOR 2. Contention is deterministic: the test holds the store lock.


@pytest.fixture
def short_apply(monkeypatch):
    """A producer's apply waits a twentieth of a second for the lock, so a
    held lock defers it at once (in this module's copy and the session
    service's own)."""
    monkeypatch.setattr(keep, "APPLY_WAIT", 0.05)
    monkeypatch.setattr(svc.session_keep, "APPLY_WAIT", 0.05)


def _markers(tmp_path):
    return sorted(keep.store_dir(tmp_path).glob("*.mark"))


def _locked_read(tmp_path, scope="", holder=""):
    with keep.store_lock(tmp_path):
        return keep.load_honoured(
            tmp_path, "ANTHROPIC", "ANTHROPIC-ROUTE", scope, holder
        )


def _auth_stream(sid):
    events = (
        {
            "type": "assistant",
            "message": {"model": "m", "content": []},
            "session_id": sid,
            "error": "authentication_failed",
        },
        {
            "type": "result",
            "is_error": True,
            "session_id": sid,
            "usage": {"input_tokens": 0, "output_tokens": 0},
        },
    )
    return "\n".join(json.dumps(event) for event in events)


def _later(monkeypatch, seconds=60):
    later = keep.time.time() + seconds
    monkeypatch.setattr(keep.time, "time", lambda: later)


def _marker_path(tmp_path, tag):
    stem = keep._record_name("ANTHROPIC", "ANTHROPIC-ROUTE")[: -len(".json")]
    return keep.store_dir(tmp_path) / "{}.{}.mark".format(stem, tag)


def test_a_bookkept_call_under_contention_keeps_its_observation_and_resumes(
    tmp_path, short_apply, monkeypatch
):
    """Implements: TC-267"""
    _adjudicate(tmp_path, ON, _claude_stream(10))
    held = _keep(tmp_path, ON, wi="WI-2")
    sid = held.session_id
    with keep.store_lock(tmp_path):  # another holder keeps the lock throughout
        out = svc.act(
            _call(tmp_path, "ANTHROPIC", held, _launch(_claude_stream(20, sid=sid)))
        )
        assert out.metrics["reset-reason"] == "pending"
        assert out.metrics["session-gen"] == held.generation
        assert len(_markers(tmp_path)) == 1
    # A deferred first mint reports its own next generation.
    fresh = tmp_path / "fresh"
    minting = _keep(fresh, ON)
    with keep.store_lock(fresh):
        out = svc.act(_call(fresh, "ANTHROPIC", minting, _launch(_claude_stream(20))))
    assert (out.metrics["session-gen"], out.metrics["reset-reason"]) == (1, "pending")
    _later(monkeypatch, 10**5)  # the call's lease has expired by the next read
    record = _locked_read(tmp_path).record
    assert "lease" not in record and record["state"] == "active"
    assert record["pct"] == 20 and "WI-2" in record["judged"]
    assert _markers(tmp_path) == []  # applied, then deleted by name
    assert _keep(tmp_path, ON, wi="WI-3").session_id == sid  # resumed


def test_a_draining_call_under_contention_drains_and_is_not_retired(
    tmp_path, short_apply
):
    """Implements: TC-267"""
    _adjudicate(tmp_path, ON, _claude_stream(10), wi="WI-1")
    held = _keep(tmp_path, ON, wi="WI-1")
    with keep.store_lock(tmp_path):
        out = svc.act(_call(tmp_path, "ANTHROPIC", held, _launch(_claude_stream(60))))
        assert out.metrics["reset-reason"] == "pending"
    record = _locked_read(tmp_path).record
    assert record["state"] == "draining" and "lease" not in record
    assert record["reset_reason"] == "crest 60% >= 50%"
    rows = _rows(WI_1="done", WI_2="queued:adjudication:pred=WI-1", WI_9="queued")
    assert _keep(tmp_path, ON, wi="WI-9", rows=rows).session_id == held.session_id


def test_an_auth_failure_release_under_contention_never_retires_the_session(
    tmp_path, short_apply, monkeypatch
):
    """WI-846 round 1 MAJOR 3: the lock held across an authentication
    failure's release left the lease; once it expired the next call retired
    the session 'lease expired unreleased'.

    Implements: TC-267
    """
    _adjudicate(tmp_path, ON, _claude_stream(10))
    held = _keep(tmp_path, ON, lease_seconds=5)
    runner = _launch(_auth_stream(held.session_id), code=1)
    with keep.store_lock(tmp_path):
        out = svc.act(_call(tmp_path, "ANTHROPIC", held, runner))
    assert out.metrics["reset-reason"] == ""
    _later(monkeypatch)  # the call's lease has expired since
    assert _keep(tmp_path, ON).session_id == held.session_id
    assert _state(tmp_path)["state"] == "active"


def test_a_keep_warm_ping_under_contention_leaves_no_lease_and_stays_warm(
    tmp_path, short_apply, monkeypatch
):
    """Implements: TC-267"""
    _adjudicate(tmp_path, ON, _claude_stream(10))
    sid = _state(tmp_path)["session_id"]
    warmer = _warmer(tmp_path, _launch(_claude_stream(11, sid=sid)))
    lock = keep.store_lock(tmp_path)
    original = svc.session_keep.take_warm_lease

    def take_then_hold(*a, **k):
        taken = original(*a, **k)
        lock.__enter__()  # the ping's bookkeeping meets a held lock
        return taken

    monkeypatch.setattr(svc.session_keep, "take_warm_lease", take_then_hold)
    try:
        warmer.tick(work_pending=True)
        warmer.thread.join(10)
    finally:
        lock.__exit__(None, None, None)
    (_, _, metrics, word, _) = warmer.finished[0]
    assert word == "COMPLETED" and metrics["reset-reason"] == "pending"
    record = _locked_read(tmp_path).record
    assert "lease" not in record and record["state"] == "active"
    assert record["pct"] == 11
    assert keep.due_routes(tmp_path, ON, 10**10, True) == [("ANTHROPIC-ROUTE", "")]


def test_a_release_marker_never_makes_keep_warm_skip_the_record(tmp_path, short_apply):
    """WI-846 round 2 MAJOR 4: a release published under contention made
    `due_routes` skip the record, so keep-warm never applied it.

    Implements: TC-267
    """
    _adjudicate(tmp_path, ON, _claude_stream(10))
    held = _keep(tmp_path, ON)
    with keep.store_lock(tmp_path):
        keep.keep_release(tmp_path, held)
    assert len(_markers(tmp_path)) == 1  # pending
    assert keep.due_routes(tmp_path, ON, 10**10, True) == [("ANTHROPIC-ROUTE", "")]
    ping, reason = keep.take_warm_lease(
        tmp_path,
        ON,
        now=10**10,
        work_pending=True,
        holder="keep-warm:x",
        prepare=_warm_prepare(tmp_path),
    )
    assert reason is None and ping.session_id == held.session_id
    assert _markers(tmp_path) == []


def test_a_reader_that_saw_expiry_after_a_release_was_published_does_not_retire(
    tmp_path, monkeypatch
):
    """WI-846 round 2 MAJOR 5: a locked reader that read the markers before a
    release was published, then read the clock and saw the lease expired,
    retired it. Here the release is published at the instant of the reader's
    clock read: the reader reads the clock first, so it lists the release.

    Implements: TC-267
    """
    _adjudicate(tmp_path, ON, _claude_stream(10))
    held = _keep(tmp_path, ON, lease_seconds=5)
    later, published = keep.time.time() + 60, []

    def clock():
        if not published:
            published.append(1)
            keep.publish_marker(tmp_path, keep.keep_marker(held, keep.RELEASE))
        return later

    monkeypatch.setattr(keep.time, "time", clock)
    found = _locked_read(tmp_path)
    assert found.record["state"] == "active" and "lease" not in found.record
    assert _markers(tmp_path) == []


def test_a_reader_never_deletes_a_marker_it_did_not_apply(tmp_path, monkeypatch):
    """WI-846 round 3 MAJOR 2: a reader holding an older marker unlinked a
    newer release published while it held the lock, without applying it,
    and the current session was retired.

    Implements: TC-267
    """
    _adjudicate(tmp_path, ON, _claude_stream(10))
    current = _keep(tmp_path, ON, lease_seconds=5)
    old = keep.Keep(**{**current.__dict__, "holder": "adjudicate:old"})
    keep.publish_marker(tmp_path, keep.keep_marker(old, keep.RELEASE))
    fold = keep.fold_marker

    def fold_then_publish(record, marker):
        keep.publish_marker(tmp_path, keep.keep_marker(current, keep.RELEASE))
        monkeypatch.setattr(keep, "fold_marker", fold)
        return fold(record, marker)

    monkeypatch.setattr(keep, "fold_marker", fold_then_publish)
    first = _locked_read(tmp_path)
    assert first.record["lease"]["holder"] == current.holder  # not yet applied
    assert len(_markers(tmp_path)) == 1  # the newer release stands
    _later(monkeypatch)
    assert _keep(tmp_path, ON).session_id == current.session_id  # never retired
    assert _markers(tmp_path) == []


def test_retire_scope_under_contention_retires_on_the_next_read(tmp_path, short_apply):
    """Implements: TC-267, TC-351"""
    _review(tmp_path, REVIEW_ON, LANE_A)
    assert keep.scoped_route(tmp_path, LANE_A) == "ANTHROPIC-ROUTE"
    with keep.store_lock(tmp_path):
        keep.retire_scope(tmp_path, LANE_A, "gating round drawn")  # no raise
        assert keep.scoped_route(tmp_path, LANE_A) is None  # the fold pins nothing
        on_disk = keep.store_load(tmp_path, "ANTHROPIC", "ANTHROPIC-ROUTE", LANE_A)
        assert on_disk["state"] == "active"
    (marker,) = _markers(tmp_path)
    body = json.loads(marker.read_text(encoding="utf-8"))
    assert body["publisher"].startswith("scope-retire:")
    assert body["session_id"] == on_disk["session_id"]
    assert body["generation"] == on_disk["generation"]
    record = _locked_read(tmp_path, LANE_A).record
    assert record["state"] == "retired"
    assert record["reset_reason"] == "gating round drawn"
    assert _markers(tmp_path) == []


def test_a_retire_marker_spares_a_newer_session_and_a_lease_it_does_not_hold():
    """Implements: TC-267"""
    record = {
        "family": "ANTHROPIC",
        "route_id": "R",
        "session_id": "S2",
        "generation": 2,
        "state": "active",
        "reset_reason": "",
        "lease": {"holder": "h", "until": 9},
    }
    marker = {
        "family": "ANTHROPIC",
        "route_id": "R",
        "scope": "",
        "kind": "retire",
        "publisher": "scope-retire:x",
        "session_id": "S1",
        "generation": 1,
        "published": 0,
        "reason": "gating round drawn",
    }
    folded, _ = keep.fold_marker(record, marker)
    assert folded == record  # another session, another holder's lease
    same = {**marker, "session_id": "S2", "generation": 2}
    folded, _ = keep.fold_marker(record, same)
    assert folded["state"] == "retired" and folded["lease"] == record["lease"]
    assert record["state"] == "active"  # the fold is pure


def test_a_malformed_marker_is_deleted_with_one_line_and_read_as_absent(
    tmp_path, capsys
):
    """Implements: TC-267"""
    _adjudicate(tmp_path, ON, _claude_stream(10))
    before = _state(tmp_path)
    bad = _marker_path(tmp_path, "0123456789abcdef")
    bad.write_text("{not json", encoding="utf-8")
    assert keep.due_routes(tmp_path, ON, 10**10, True) == [("ANTHROPIC-ROUTE", "")]
    assert bad.exists()  # a lockless reader never deletes
    capsys.readouterr()
    assert _locked_read(tmp_path).record == before
    assert not bad.exists()
    err = capsys.readouterr().err
    assert len(err.strip().splitlines()) == 1 and bad.name in err


def test_an_unreadable_marker_stays_and_holds_back_the_expired_lease(
    tmp_path, monkeypatch
):
    """Implements: TC-267"""
    _adjudicate(tmp_path, ON, _claude_stream(10))
    held = _keep(tmp_path, ON, lease_seconds=5)
    unreadable = _marker_path(tmp_path, "fedcba9876543210")
    unreadable.mkdir()  # reading it raises an OSError
    _later(monkeypatch)
    found = _locked_read(tmp_path)
    assert found.blocked and found.record["lease"]["holder"] == held.holder
    assert found.record["state"] == "active" and unreadable.exists()
    assert _keep(tmp_path, ON) is None  # not taken over while it stands
    unreadable.rmdir()
    assert _keep(tmp_path, ON).session_id == ""  # now retired, and minted
    assert _state(tmp_path)["reset_reason"] == "lease expired unreleased"


def test_a_failed_publication_raises_to_the_caller(tmp_path, monkeypatch):
    """Implements: TC-267"""
    _adjudicate(tmp_path, ON, _claude_stream(10))
    held = _keep(tmp_path, ON)

    def full(path, text):
        raise OSError("disk full")

    monkeypatch.setattr(svc.session_keep, "_write_whole", full)
    with pytest.raises(OSError):
        svc.act(_call(tmp_path, "ANTHROPIC", held, _launch(_claude_stream(20))))
    assert _markers(tmp_path) == []


# --- WI-858 round 2 (review 001 F1): a marker is applied at most once, and only to
# the record state it was published against. A marker a failed unlink left behind
# is replayed by every later locked read; its effect must be inert there.


@pytest.fixture
def stuck_markers(monkeypatch):
    """Every store marker's deletion fails (a sharing violation), so each
    applied marker stays on disk and every later locked read lists it again."""
    real = Path.unlink

    def unlink(path, *a, **kw):
        if path.suffix == keep.MARKER_SUFFIX:
            raise PermissionError("sharing violation")
        return real(path, *a, **kw)

    monkeypatch.setattr(Path, "unlink", unlink)


def test_a_replayed_bookkeep_marker_never_frees_a_newer_holders_lease(
    tmp_path, stuck_markers
):
    """F1: call 2 completes and its marker's deletion fails; call 3 takes the
    session; call 4's locked read replays call 2's marker. It must not drop
    call 3's lease (call 4 runs unretained) nor overwrite newer observations.

    Implements: TC-267
    """
    _adjudicate(tmp_path, ON, _claude_stream(10))  # call 1 mints
    second = _keep(tmp_path, ON, wi="WI-2")
    sid = second.session_id
    svc.act(_call(tmp_path, "ANTHROPIC", second, _launch(_claude_stream(20, sid=sid))))
    assert len(_markers(tmp_path)) == 2  # both applied, neither deleted
    third = _keep(tmp_path, ON, wi="WI-3")
    assert third.session_id == sid
    assert _keep(tmp_path, ON, wi="WI-4") is None  # the session is call 3's
    record = _state(tmp_path)
    assert record["lease"]["holder"] == third.holder
    svc.act(_call(tmp_path, "ANTHROPIC", third, _launch(_claude_stream(30, sid=sid))))
    record = _locked_read(tmp_path).record
    assert record["pct"] == 30 and "lease" not in record  # call 2 not replayed


def test_after_a_failed_unlink_two_competing_resumed_calls_get_one_session(
    tmp_path, stuck_markers
):
    """Implements: TC-267"""
    _adjudicate(tmp_path, ON, _claude_stream(10))
    second = _keep(tmp_path, ON, wi="WI-2")
    svc.act(_call(tmp_path, "ANTHROPIC", second, _launch(_claude_stream(20))))
    start, taken = threading.Barrier(2), []

    def compete(wi):
        start.wait()
        taken.append(_keep(tmp_path, ON, wi=wi, lease_wait=2))

    threads = [threading.Thread(target=compete, args=(w,)) for w in ("WI-3", "WI-4")]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join(30)
    resumed = [held for held in taken if held is not None]
    assert len(taken) == 2 and len(resumed) == 1
    assert _state(tmp_path)["lease"]["holder"] == resumed[0].holder


def test_a_replayed_release_is_inert(tmp_path, stuck_markers):
    """Implements: TC-267"""
    _adjudicate(tmp_path, ON, _claude_stream(10))
    second = _keep(tmp_path, ON, wi="WI-2")
    keep.keep_release(tmp_path, second)  # e.g. an authentication failure
    third = _keep(tmp_path, ON, wi="WI-3")
    assert third.session_id == second.session_id
    assert _keep(tmp_path, ON, wi="WI-4") is None
    assert _state(tmp_path)["lease"]["holder"] == third.holder


def test_a_replayed_retire_is_inert(tmp_path, stuck_markers):
    """Implements: TC-267"""
    _adjudicate(tmp_path, ON, _claude_stream(10))
    second = _keep(tmp_path, ON, wi="WI-2")
    keep.keep_abandon(tmp_path, second, "launch raised")
    assert _state(tmp_path)["state"] == "retired"
    _adjudicate(tmp_path, ON, _claude_stream(10), wi="WI-3")  # mints
    record = _locked_read(tmp_path).record  # call 2's retire is listed again
    assert record["session_id"] != second.session_id
    assert record["state"] == "active" and record["generation"] == 2
    third = _keep(tmp_path, ON, wi="WI-4")
    assert third.session_id == record["session_id"]
    found = _locked_read(tmp_path).record  # call 2's retire is listed again
    assert found["state"] == "active" and found["lease"]["holder"] == third.holder


def test_a_replayed_scope_retirement_spares_the_next_reviewer(tmp_path, stuck_markers):
    """Implements: TC-267"""
    _review(tmp_path, REVIEW_ON, LANE_A)
    keep.retire_scope(tmp_path, LANE_A, "gating round drawn")
    _review(tmp_path, REVIEW_ON, LANE_A)  # the next iteration mints
    record = _locked_read(tmp_path, LANE_A).record
    assert record["state"] == "active" and record["generation"] == 2


def test_an_overrun_calls_late_bookkeep_never_frees_its_successors_lease(
    tmp_path, monkeypatch
):
    """The same class without a failed unlink: call 2 overran its lease, call
    3 retired the session and took the route; call 2's bookkeeping then lands
    late. It must not touch the record call 3 now holds.

    Implements: TC-267
    """
    _adjudicate(tmp_path, ON, _claude_stream(10))
    second = _keep(tmp_path, ON, wi="WI-2", lease_seconds=5)
    _later(monkeypatch)
    third = _keep(tmp_path, ON, wi="WI-3")
    assert third.session_id == ""  # retired "lease expired unreleased"; mints
    taken = _state(tmp_path)
    late = _launch(_claude_stream(20, sid=second.session_id))
    out = svc.act(_call(tmp_path, "ANTHROPIC", second, late))
    assert out.metrics["reset-reason"] == "store moved on"
    record = _locked_read(tmp_path).record
    assert record == taken  # still retired, still call 3's lease
    assert _keep(tmp_path, ON, wi="WI-4") is None


# --- WI-1090: the rest of the marker and landing rules LLR-270 states ---------------


def test_each_scope_retirement_publishes_its_own_whole_marker(tmp_path, short_apply):
    """Each scope retirement publishes under a fresh publisher id: its marker
    is filed under its record and a hash of that publisher, and names the
    record's identity, its publisher, the session, the generation, when it
    was published and its kind.

    Implements: TC-267
    """
    _review(tmp_path, REVIEW_ON, LANE_A)
    _review(tmp_path, REVIEW_ON, LANE_B)
    with keep.store_lock(tmp_path):
        keep.retire_scope(tmp_path, LANE_A, "gating round drawn")
        keep.retire_scope(tmp_path, LANE_B, "gating round drawn")
        paths = _markers(tmp_path)
        bodies = [json.loads(p.read_text(encoding="utf-8")) for p in paths]
    assert len(bodies) == 2 and bodies[0]["publisher"] != bodies[1]["publisher"]
    for path, body in zip(paths, bodies):
        identity = ("ANTHROPIC", "ANTHROPIC-ROUTE", body["scope"], "")
        assert path.name == keep._marker_name(identity, body["publisher"])
        assert set(body) == {
            "family",
            "route_id",
            "account",
            "scope",
            "publisher",
            "session_id",
            "generation",
            "published",
            "kind",
            "reason",
        }
        assert body["kind"] == "retire" and isinstance(body["published"], float)


def test_a_resumed_calls_observation_never_lands_on_another_generation(tmp_path):
    """A resumed call's observation lands only on the session and generation
    it resumed: on another generation it lands nothing, the store having
    moved on.

    Implements: TC-267
    """
    _adjudicate(tmp_path, ON, _claude_stream(10))
    held = _keep(tmp_path, ON, wi="WI-2")
    with keep.store_lock(tmp_path):
        moved = dict(_state(tmp_path), generation=held.generation + 1)
        keep.store_save(tmp_path, moved)  # the call's lease is still on it
    late = _launch(_claude_stream(30, sid=held.session_id))
    out = svc.act(_call(tmp_path, "ANTHROPIC", held, late))
    assert out.metrics["reset-reason"] == "store moved on"
    after = _state(tmp_path)
    assert after["generation"] == held.generation + 1 and after["pct"] == 10
    assert "WI-2" not in after["judged"]


def test_a_bookkeeping_that_no_longer_lands_releases_its_own_lease(tmp_path):
    """A call whose observation no longer lands, its record retired under
    its lease, still releases that lease and changes nothing else.

    Implements: TC-267
    """
    _adjudicate(tmp_path, ON, _claude_stream(10))
    held = _keep(tmp_path, ON, wi="WI-2")
    with keep.store_lock(tmp_path):
        retired = dict(_state(tmp_path), state="retired", reset_reason="elsewhere")
        keep.store_save(tmp_path, retired)  # the call's lease is still on it
    late = _launch(_claude_stream(30, sid=held.session_id))
    out = svc.act(_call(tmp_path, "ANTHROPIC", held, late))
    assert out.metrics["reset-reason"] == "store moved on"
    after = _state(tmp_path)
    assert "lease" not in after
    assert {k: v for k, v in retired.items() if k != "lease"} == after


def test_markers_fold_in_publication_order(tmp_path, short_apply, monkeypatch):
    """A locked read folds a record's markers in the order they were
    published, whatever their names: the call's bookkeeping, published first,
    lands before a retirement published after it.

    Implements: TC-267
    """
    import dataclasses

    _adjudicate(tmp_path, ON, _claude_stream(10))
    # Fixed publishers, chosen so the retirement's marker name sorts BEFORE
    # the bookkeeping's although it is published after it.
    holder, publisher = "adjudicate:the-call", "scope-retire:later"
    identity = ("ANTHROPIC", "ANTHROPIC-ROUTE", "", "")
    assert keep._marker_name(identity, publisher) < keep._marker_name(identity, holder)
    held = dataclasses.replace(_keep(tmp_path, ON, wi="WI-2"), holder=holder)
    with keep.store_lock(tmp_path):  # the call's lease, under its fixed holder
        record = _state(tmp_path)
        record["lease"]["holder"] = holder
        keep.store_save(tmp_path, record)
    with keep.store_lock(tmp_path):
        late = _launch(_claude_stream(30, sid=held.session_id))
        out = svc.act(_call(tmp_path, "ANTHROPIC", held, late))
        assert out.metrics["reset-reason"] == "pending"
        _later(monkeypatch, 1)  # published after the bookkeeping
        keep.publish_marker(
            tmp_path,
            {
                "family": "ANTHROPIC",
                "route_id": "ANTHROPIC-ROUTE",
                "account": "",
                "scope": "",
                "publisher": publisher,
                "session_id": held.session_id,
                "generation": held.generation,
                "kind": keep.RETIRE,
                "reason": "retired after the call",
            },
        )
    record = _locked_read(tmp_path).record
    assert record["pct"] == 30 and "WI-2" in record["judged"]  # landed first
    assert record["state"] == "retired"
    assert record["reset_reason"] == "retired after the call"


def test_a_replayed_marker_is_inert_on_a_lockless_read(tmp_path, stuck_markers):
    """A marker a failed delete left behind changes nothing on a lockless
    read either: a replayed release keeps the newer holder's lease, and a
    replayed retirement spares the newer session.

    Implements: TC-267
    """
    _adjudicate(tmp_path, ON, _claude_stream(10))
    second = _keep(tmp_path, ON, wi="WI-2")
    keep.keep_release(tmp_path, second)  # applied; its marker stays on disk
    third = _keep(tmp_path, ON, wi="WI-3")
    raw = _state(tmp_path)
    assert _markers(tmp_path) and raw["lease"]["holder"] == third.holder
    assert keep._folded(tmp_path, raw) == raw
    keep.keep_abandon(tmp_path, third, "launch raised")  # retired; marker stays
    _adjudicate(tmp_path, ON, _claude_stream(10), wi="WI-4")  # mints anew
    raw = _state(tmp_path)
    assert raw["state"] == "active" and raw["session_id"] != third.session_id
    assert keep._folded(tmp_path, raw) == raw


def test_a_pending_bookkeeping_leaves_the_record_due_for_keep_warm(
    tmp_path, short_apply
):
    """A bookkeeping published under contention and not yet applied leaves
    the record due a keep-warm ping, as a pending release does.

    Implements: TC-267
    """
    _adjudicate(tmp_path, ON, _claude_stream(10))
    held = _keep(tmp_path, ON, wi="WI-2")
    with keep.store_lock(tmp_path):
        late = _launch(_claude_stream(20, sid=held.session_id))
        svc.act(_call(tmp_path, "ANTHROPIC", held, late))
    assert len(_markers(tmp_path)) == 1  # pending
    assert keep.due_routes(tmp_path, ON, 10**10, True) == [("ANTHROPIC-ROUTE", "")]
