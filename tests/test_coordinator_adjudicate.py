"""The coordinator's adjudication route and the retained launch's sign-in rule.

The coordinator adjudicates through the same keep operation and the same
`out/adjudicator/` record as the loop (WI-835): one entry point composes the
shared adjudication request, the session service plans the keep, launches,
records the session log, and the entry point prints the verdict. A retained
launch whose account is not signed in (its token, or the login in its own
home) is refused before launch on either route, naming dev-setup; nothing
signs in automatically and nothing falls back to a fresh session or the
ambient login.

No test calls a real model or a real CLI login: the launch is
`session_service.run_session`, replaced in the module the entry point
imported, and the sign-in probe's status command is an injected runner. The
entry point runs only from a lane (a linked worktree on a branch holding a
claim), so its fixture is a temporary primary checkout with one lane worktree;
the store lives under that primary checkout.
"""

import json
import subprocess
from pathlib import Path
from types import SimpleNamespace

import pytest

from conftest import ROOT, hooks_on, load_script

cli = load_script("coordinator_adjudicate")
svc = cli.session_service


# Every retained launch here prepares with a resolvable runner (WI-846).
pytestmark = pytest.mark.usefixtures("retained_runners")
keep = svc.session_keep

ROUTE = "ANTHROPIC-OPUS-STRONG"
# The adjudicator's entry (WI-798): the route on the declared token account
# ADJUDICATOR, whose table names the OI-110 (b) token variable.
ACCOUNT = "ADJUDICATOR"
ENTRY = ROUTE + "@" + ACCOUNT
TEMPLATE = "claude -p --model {model} --output-format stream-json --verbose"
AGENTS = """[agent.ANTHROPIC-OPUS-STRONG]
family = "ANTHROPIC"
model = "claude-opus-5-5"
version = "5.5"
tier = "strong"
cmd_template = "{template}"
env = ""
notes = "test row"

[agent.ANTHROPIC-OFF]
family = "ANTHROPIC"
model = "claude-opus-5-5"
version = "5.5"
tier = "medium"
cmd_template = "{template}"
env = ""
notes = "a row the enable-list does not name"

[account.ADJUDICATOR]
cli = "claude"
notes = "the adjudicator's token account"
token_file_variable = "AGENT_CLAUDE_TOKEN_FILE"
"""


def _claude_stream(pct, window=1000000, sid="S"):
    used = pct * window // 100
    usage = {"input_tokens": used, "output_tokens": 1}
    return "\n".join(
        [
            json.dumps(
                {"type": "assistant", "message": {"model": "m", "usage": usage}}
            ),
            json.dumps(
                {
                    "type": "result",
                    "is_error": False,
                    "result": "judged",
                    "session_id": sid,
                    "usage": usage,
                    "modelUsage": {"m": {"contextWindow": window}},
                }
            ),
        ]
    )


def _git(where, *args):
    proc = subprocess.run(
        ["git", "-C", str(where), "-c", "user.name=t", "-c", "user.email=t@t"]
        + ["-c", "core.hooksPath=no-hooks", "-c", "core.autocrlf=false", *args],
        capture_output=True,
        text=True,
    )
    assert proc.returncode == 0, proc.stderr
    return proc.stdout.strip()


def _lane(base, branch="wi-1"):
    """A primary checkout at `base/primary` and a linked worktree at
    `base/lane` on `branch`, whose committed tree claims WI-9 (the lane's
    own row, outside the chains the tests judge) under
    `docs/work/active/<branch>/`. Returns `(primary, lane)`."""
    primary, lane = base / "primary", base / "lane"
    primary.mkdir(parents=True)
    _git(primary, "init", "-b", "trunk")
    hooks_on(primary)  # every route refuses a checkout without hooks
    (primary / "README").write_text("x\n", encoding="utf-8")
    _git(primary, "add", "README")
    _git(primary, "commit", "-m", "base")
    _git(primary, "worktree", "add", "-b", branch, str(lane))
    claim = lane / "docs" / "work" / "active" / branch
    claim.mkdir(parents=True)
    (claim / "WI-9-test.md").write_text("+++\nid = 'WI-9'\n+++\n", encoding="utf-8")
    _git(lane, "add", "docs")
    _git(lane, "commit", "-m", "claim")
    return primary, lane


def _repo(tmp_path, dial=50, where="lane"):
    primary, lane = _lane(tmp_path)
    return _inputs(lane if where == "lane" else primary, dial)


def _inputs(tmp_path, dial=50):
    """Valid launch inputs under `tmp_path`: the policy, a registry with the
    route enabled, and a brief."""
    docs = tmp_path / "docs"
    docs.mkdir(parents=True, exist_ok=True)
    (docs / "process.toml").write_text(
        "[adjudicator]\ncontext_reset_pct = {}\n".format(dial), encoding="utf-8"
    )
    (docs / "agents.toml").write_text(
        AGENTS.replace("{template}", TEMPLATE), encoding="utf-8"
    )
    (docs / "agents-enabled").write_text(ENTRY + "\n", encoding="utf-8")
    (tmp_path / "brief.md").write_text("judge the amendment", encoding="utf-8")
    return tmp_path


@pytest.fixture
def launched(monkeypatch, tmp_path):
    """The launch and the telemetry commit replaced: each launch writes a
    valid amendment verdict and returns the queued stream (10% by default).
    The adjudicator account's long-lived token is a canary file outside the
    repository (WI-846, bound to the account by WI-798;
    tests/test_adjudicator_token.py tests it)."""
    seen = {"argv": [], "env": [], "streams": []}
    token = tmp_path / "token" / "claude-token"
    token.parent.mkdir()
    token.write_text("canary-token", encoding="utf-8")
    monkeypatch.setenv("AGENT_CLAUDE_TOKEN_FILE", str(token))

    def run(argv, root, timeout, **kw):
        seen["argv"].append(list(argv))
        seen["env"].append(kw.get("env"))
        VERDICT["path"].write_text("VERDICT: MEANING rows=SR-1\n", encoding="utf-8")
        stream = seen["streams"].pop(0) if seen["streams"] else _claude_stream(10)
        return 0, stream, False

    monkeypatch.setattr(svc, "run_session", run)
    monkeypatch.setattr(svc, "cli_version", lambda *a, **k: "")
    monkeypatch.setattr(svc.agent_common, "commit_telemetry", lambda *a, **k: None)
    return seen


def _signed_in(monkeypatch, status="signed-in"):
    calls = []
    monkeypatch.setattr(
        svc,
        "signin_status",
        lambda root, account, **k: (
            calls.append(getattr(account, "id", account)) or status
        ),
    )
    return calls


# The verdict path of the call in flight: each call names a fresh one, as the
# entry point requires, and the injected launch writes there.
VERDICT = {"path": None, "n": 0}


def _verdict(root):
    VERDICT["n"] += 1
    VERDICT["path"] = Path(root) / "verdict-{}.md".format(VERDICT["n"])
    return VERDICT["path"]


def _adjudicate(root, wi="WI-1", *extra, brief="amendment"):
    verdict = _verdict(root)
    return cli.main(
        [
            "adjudicate",
            "--root",
            str(root),
            "--brief-file",
            str(root / "brief.md"),
            "--brief",
            brief,
            "--wi",
            wi,
            "--verdict",
            str(verdict),
            *extra,
        ]
    )


def _state(root):
    return keep.store_load(root, "ANTHROPIC", ROUTE, account=ACCOUNT)


# --- the coordinator route (TC-321) ---------------------------------------------


def test_a_second_coordinator_adjudication_resumes_the_first(
    tmp_path, monkeypatch, launched, capsys
):
    """Implements: TC-321"""
    root = _repo(tmp_path)
    _signed_in(monkeypatch)
    assert _adjudicate(root) == 0
    assert _adjudicate(root, "WI-1") == 0
    first, second = launched["argv"]
    minted = first[first.index("--session-id") + 1]
    assert second[second.index("--resume") + 1] == minted
    record = _state(root)
    assert record["session_id"] == minted and record["generation"] == 1
    assert record["judged"] == ["WI-1"] and "lease" not in record
    # the retained launch runs under the adjudicator ACCOUNT's home (WI-798),
    # outside the checkout, created empty for a token account; the retired
    # per-family home under the store is never created
    home = keep.account_home(ACCOUNT)
    assert launched["env"][0]["CLAUDE_CONFIG_DIR"] == str(home) and home.is_dir()
    assert not (keep.store_dir(root) / "home").exists()
    out = capsys.readouterr().out
    assert "VERDICT: MEANING rows=SR-1" in out


def test_the_coordinator_route_writes_one_session_log_per_call(
    tmp_path, monkeypatch, launched
):
    """Implements: TC-321"""
    root = _repo(tmp_path)
    _signed_in(monkeypatch)
    _adjudicate(root)
    logs = sorted((root / "docs" / "iteration").glob("*.log"))
    assert len(logs) == 1
    text = logs[0].read_text(encoding="utf-8")
    assert "# phase: ADJUDICATE" in text and "# wi: WI-1" in text
    assert "# session-gen: 1" in text


def test_a_session_at_the_dial_drains_and_retires_at_the_next_clear_point(
    tmp_path, monkeypatch, launched
):
    """Implements: TC-321"""
    root = _repo(tmp_path, dial=50)
    _signed_in(monkeypatch)
    launched["streams"] += [_claude_stream(60), _claude_stream(10)]
    _adjudicate(root, "WI-1")
    assert _state(root)["state"] == "draining"
    # WI-1 continues the chain the draining session judged: it is resumed
    _adjudicate(root, "WI-1")
    assert "--resume" in launched["argv"][1]
    # WI-2 belongs to no chain it judged and nothing of its own is pending:
    # the clear point, so it retires and the launch mints generation 2
    _adjudicate(root, "WI-2")
    assert "--session-id" in launched["argv"][2]
    assert _state(root)["generation"] == 2 and _state(root)["state"] == "active"


def test_an_unknown_route_or_one_off_the_enable_list_is_refused(
    tmp_path, monkeypatch, launched, capsys
):
    """Implements: TC-321"""
    root = _repo(tmp_path)
    _signed_in(monkeypatch)
    assert _adjudicate(root, "WI-1", "--route", "NO-SUCH-ROW") == 2
    assert _adjudicate(root, "WI-1", "--route", "ANTHROPIC-OFF") == 2
    assert launched["argv"] == []
    assert "agents-enabled" in capsys.readouterr().out


def test_a_missing_or_malformed_verdict_is_reported_and_fails(
    tmp_path, monkeypatch, launched, capsys
):
    """Implements: TC-321"""
    root = _repo(tmp_path)
    _signed_in(monkeypatch)

    def run(argv, root_, timeout, **kw):
        VERDICT["path"].write_text("no machine line\n", encoding="utf-8")
        return 0, _claude_stream(10), False

    monkeypatch.setattr(svc, "run_session", run)
    assert _adjudicate(root) == 1
    assert "carries no `VERDICT:` machine line" in capsys.readouterr().out


# --- the loop's route composes the same request (TC-322) -------------------------


# The row the loop selected for PLAN's route (the loop's own registry).
LOOP_ROW = SimpleNamespace(
    id="ANTHROPIC-ROUTE",
    family="ANTHROPIC",
    model="claude-opus-5-5",
    tier="strong",
    cmd_template=TEMPLATE,
    env="X=1",
)


def _loop_ctx(root, templates=None, timeout=60):
    """A loop context whose registry, the snapshot the loop selects from,
    holds the repository's rows (when the root has them) and LOOP_ROW."""
    agents = Path(root) / "docs" / "agents.toml"
    registry = cli.agent_route.load_registry(agents)[0]  # absent: empty
    registry[LOOP_ROW.id] = LOOP_ROW  # its accounts stay with it (WI-798)
    return SimpleNamespace(
        root=root,
        prompt_templates=templates or {},
        args=SimpleNamespace(session_timeout=timeout),
        registry=registry,
    )


PLAN = {
    "phase": "ADJUDICATE",
    "brief": "disposition",
    "route_family": "ANTHROPIC",
    "route_id": "ANTHROPIC-ROUTE",
    "tmpl": TEMPLATE,
    "session_env": {"X": "1"},
}


@pytest.mark.parametrize(
    "templates,timeout",
    [({}, 60), ({"ADJUDICATE-DISPOSITION": "an override"}, None)],
)
def test_the_loop_composes_the_same_keep_request_as_before(
    tmp_path, monkeypatch, templates, timeout
):
    """The pre-extraction composition, written out: the loop's request is
    unchanged by moving it into the shared step, except the template identity,
    which since round 4 covers every class the dial retains (the shipped
    default: amendment, disposition, evidence-gap), each by its override text when
    one is loaded, else its shipped path.

    Implements: TC-267, TC-322, TC-351
    """
    al = load_script("agent_loop")
    prompts = load_script("prompts")
    seen = []
    monkeypatch.setattr(
        al.session_service, "plan_keep", lambda root, cfg, **kw: seen.append(kw)
    )
    al.adjudication_keep(_loop_ctx(tmp_path, templates, timeout), PLAN, "WI-7")
    override = templates.get("ADJUDICATE-DISPOSITION")
    shipped = [
        "ADJUDICATE-AMENDMENT",
        "ADJUDICATE-DISPOSITION",
        "ADJUDICATE-EVIDENCE-GAP",
    ]
    assert seen == [
        {
            "route": LOOP_ROW,  # the row the loop selected, carried whole
            "role": "ADJUDICATE",
            "brief": "disposition",
            "scope": "",  # WI-887: an adjudication is kept under no scope
            "account": None,  # WI-798: an unqualified entry, the ambient login
            "wi": "WI-7",
            "rows": {},
            # ...and the tier questions' home, which the amendment brief
            # composes (WI-854), and the act brief, which the act turn of a
            # retained amendment verdict is launched with (WI-912).
            "template_paths": [
                prompts.template_path(key)
                for key in shipped
                if not (override and key == "ADJUDICATE-DISPOSITION")
            ]
            + [
                cli.adjudicate_brief.amendment_brief.QUESTIONS_HOME,
                prompts.template_path("ADJUDICATE-ACT"),
            ],
            "template_texts": [override] if override else [],
            "lease_seconds": (timeout or 7200) + 300,
        }
    ]


def test_the_identity_covers_each_class_and_nothing_for_a_class_without_a_template():
    """Pins the no-template clause: a brief class with no template adds
    neither a path nor a text; each other class adds its override text when
    one is wired, else its shipped path.

    Implements: TC-267, TC-322
    """
    ab = cli.adjudicate_brief
    assert ab.governing_templates(["no-such-class"]) == ([], [])
    assert ab.governing_templates([]) == ([], [])
    paths, texts = ab.governing_templates(
        ["evidence-gap", "no-such-class", "amendment"],
        {"ADJUDICATE-EVIDENCE-GAP": "an override"},
    )
    # The amendment brief composes the tier questions' home, so the home is
    # one of its governing inputs: a change to it drains a retained session.
    assert paths == [
        ab.prompts.template_path("ADJUDICATE-AMENDMENT"),
        ab.amendment_brief.QUESTIONS_HOME,
        ab.prompts.template_path("ADJUDICATE-ACT"),
    ]
    assert texts == ["an override"]
    assert ab.governing_templates(["evidence-gap"])[0] == [
        ab.prompts.template_path("ADJUDICATE-EVIDENCE-GAP")
    ]


def test_the_identity_covers_the_act_brief_for_an_actable_retained_class():
    """WI-912: the act turn is launched on the session that retains the
    verdict's class, so the act brief governs every actable retained class,
    and an edit to it drains a retained session as any retained template's
    does; an operator override under its key counts by its text.

    Implements: TC-267, TC-322
    """
    ab = cli.adjudicate_brief
    act_path = ab.prompts.template_path(ab.prompts.ADJUDICATE_ACT)
    for cls in ("amendment", "first-acceptance", "combined"):
        assert act_path in ab.governing_templates([cls])[0], cls
    assert act_path not in ab.governing_templates(["evidence-gap", "disposition"])[0]
    paths, texts = ab.governing_templates(
        ["amendment"], {ab.prompts.ADJUDICATE_ACT: "an act override"}
    )
    assert act_path not in paths and "an act override" in texts


@pytest.mark.parametrize("cls", ["first-acceptance", "combined"])
def test_the_questions_home_joins_the_first_acceptance_and_combined_identities(cls):
    """The tier questions' home fills the first-acceptance and combined
    briefs' questions slot as it does the amendment brief's, so it governs
    each of them, the class's template overridden or not, and governs no
    class that does not compose it.

    Implements: TC-267
    """
    ab = cli.adjudicate_brief
    home = ab.amendment_brief.QUESTIONS_HOME
    assert home in ab.governing_templates([cls])[0]
    override = {ab.BRIEF_PROMPTS[cls]: "an override"}
    assert home in ab.governing_templates([cls], override)[0]
    assert home not in ab.governing_templates(["evidence-gap", "disposition"])[0]


# --- the sign-in probe (TC-323) ----------------------------------------------------


# The probe reads a LOGIN account's own home (WI-798, re-pointed from the
# retired per-family home): a codex account, the documented answers its status
# command gives.
CODEX = cli.agent_route.Account("CODEXACCT", "codex")


def _home(root, account="CODEXACCT"):
    home = keep.account_home(account)
    home.mkdir(parents=True)
    return home


@pytest.mark.parametrize(
    "family,code,text,expected",
    [
        ("OPENAI", 0, "Logged in using ChatGPT\n", "signed-in"),
        (
            "OPENAI",
            1,
            "WARNING: proceeding, even though we could not create PATH aliases:"
            " x\nNot logged in\n",
            "missing",
        ),
        ("OPENAI", 2, "error: unrecognized subcommand 'status'\n", "unknown"),
    ],
)
def test_the_probe_reports_signed_in_missing_or_unknown(
    tmp_path, family, code, text, expected
):
    """Implements: TC-323"""
    home = _home(tmp_path)
    seen = []

    def run(argv, env):
        seen.append((argv, env))
        return code, text

    assert svc.signin_status(tmp_path, CODEX, run=run) == expected
    argv, env = seen[0]
    assert argv[:2] == ["codex", "login"]  # a token account reads its file
    assert argv[-1] == "status"
    assert env["CODEX_HOME"] == str(home)  # its own home, nobody else's


@pytest.mark.parametrize("error", [OSError, TimeoutError, ValueError])
def test_a_probe_that_fails_or_times_out_reports_unknown(tmp_path, error):
    """Implements: TC-323"""
    _home(tmp_path)

    def run(argv, env):
        raise error("boom")

    assert svc.signin_status(tmp_path, CODEX, run=run) == "unknown"


def test_the_probe_resolves_the_home_without_creating_it(tmp_path):
    """Implements: TC-323"""
    ran = []
    token = cli.agent_route.Account(
        ACCOUNT, "claude", token_file_variable="AGENT_CLAUDE_TOKEN_FILE"
    )
    status = svc.signin_status(tmp_path, token, run=lambda argv, env: ran.append(argv))
    assert status == "missing" and ran == []  # the variable is unset
    assert not keep.store_dir(tmp_path).exists()
    login = svc.signin_status(tmp_path, CODEX, run=lambda argv, env: ran.append(argv))
    assert login == "missing" and ran == []  # an absent home runs nothing
    assert not keep.account_home("CODEXACCT").exists()  # and creates nothing
    opencode = cli.agent_route.Account("OC", "opencode")
    keep.account_home("OC").mkdir(parents=True)
    assert svc.signin_status(tmp_path, opencode) == "unknown"  # no status command


def test_the_signin_command_prints_the_probe_result(tmp_path, monkeypatch, capsys):
    """Implements: TC-323"""
    root = _inputs(tmp_path)
    _signed_in(monkeypatch, "missing")
    code = cli.main(["signin", "--root", str(root), "--route", ENTRY])
    out = capsys.readouterr().out
    assert code == 0 and "signin [ADJUDICATOR] token: missing" in out


# --- the refusal (TC-324) ------------------------------------------------------------


@pytest.mark.parametrize("status", ["missing", "unknown"])
def test_the_coordinator_route_refuses_a_retained_launch_not_signed_in(
    tmp_path, monkeypatch, launched, capsys, status
):
    """Implements: TC-324"""
    root = _repo(tmp_path)
    _signed_in(monkeypatch, status)
    assert _adjudicate(root) == svc.agent_common.EXIT_NEEDS_OPERATOR
    out = capsys.readouterr().out
    assert "dev-setup" in out and status in out
    assert launched["argv"] == []  # no launch, fresh or otherwise
    assert not (keep.store_dir(root) / "home").exists()  # no family home
    assert _state(root) is None  # no lease taken, nothing recorded


@pytest.mark.parametrize("status", ["missing", "unknown"])
def test_the_loop_route_refuses_a_retained_launch_not_signed_in(
    tmp_path, monkeypatch, capsys, status
):
    """Implements: TC-324"""
    al = load_script("agent_loop")
    root = _repo(tmp_path)
    monkeypatch.setattr(al.session_service, "cli_version", lambda *a, **k: "")
    monkeypatch.setattr(al.session_service, "signin_status", lambda *a, **k: status)
    ran = []
    monkeypatch.setattr(al.session_service, "act", lambda *a, **k: ran.append(a))
    ctx = _loop_ctx(root)
    ctx.status_path = root / "docs" / "status.md"
    ctx.worker = {"train": "t"}
    ctx.use_live = False
    ctx.args.no_session_echo = True
    plan = dict(PLAN, route_id=ROUTE, entry=ENTRY, session_env=None)
    assert al.launch_session(ctx, plan, "WI-1") == al.EXIT_NEEDS_OPERATOR
    assert ran == []
    out = capsys.readouterr().out
    assert "NEEDS-OPERATOR" in out and "dev-setup" in out


def test_an_unretained_call_is_never_probed(tmp_path, monkeypatch, launched):
    """The probe guards only a retained launch: at the off dial, or for a
    brief class the dial does not retain, nothing is probed and the call
    launches fresh as before.

    Implements: TC-324
    """
    calls = _signed_in(monkeypatch, "missing")
    root = _repo(tmp_path, dial=0)
    assert _adjudicate(root) == 0
    root2 = _repo(tmp_path / "two")
    # the stub's verdict line is an amendment's, not a first acceptance's: 1
    assert _adjudicate(root2, brief="first-acceptance") == 1
    assert calls == []
    assert all("--session-id" not in a for a in launched["argv"])


def test_the_shipped_entry_point_defaults_to_the_strong_anthropic_route():
    """WI-798: the default is the strong Anthropic route on the declared
    token account ADJUDICATOR, and this repository's own registry and enable
    list resolve it (its table names the OI-110 (b) variable).

    Implements: TC-321
    """
    assert cli.DEFAULT_ROUTE == ENTRY
    registry, why = cli.resolve_route(ROOT, cli.DEFAULT_ROUTE)
    assert why is None
    assert registry[ROUTE].family == "ANTHROPIC" and registry[ROUTE].tier == "strong"
    account = cli.agent_route.account_of(registry, cli.DEFAULT_ROUTE)
    assert (account.cli, account.token_file_variable) == (
        "claude",
        "AGENT_CLAUDE_TOKEN_FILE",
    )


# --- round 2 (Sol r1): the probe recognises only documented answers (TC-323) ----


@pytest.mark.parametrize(
    "family,code,text",
    [
        ("OPENAI", 0, "Logged in? No credentials found"),
        ("OPENAI", 2, "Not logged in"),
        ("OPENAI", 1, "Logged in using ChatGPT"),
        ("OPENAI", 0, "Logged in using ChatGPT\nNot logged in"),
        ("OPENAI", 0, "Logged in using ChatGPT\nfatal: status unavailable"),
        ("OPENAI", 1, "Not logged in\nfatal: status unavailable"),
        ("OPENAI", 0, "Logged in using ChatGPT\nLogged in using ChatGPT"),
        ("OPENAI", 0, "  Logged in using ChatGPT"),
        ("OPENAI", 0, "WARNING: other\nLogged in using ChatGPT"),
    ],
)
def test_an_undocumented_probe_answer_is_unknown(tmp_path, family, code, text):
    """Implements: TC-323"""
    _home(tmp_path)
    assert svc.signin_status(tmp_path, CODEX, run=lambda a, e: (code, text)) == (
        "unknown"
    )


# --- round 2 (Sol r1): the entry point runs only from a lane (TC-324) -----------


def test_a_primary_checkout_root_is_refused_before_launch(
    tmp_path, monkeypatch, launched, capsys
):
    """A run from the primary checkout would commit its session log onto
    trunk, which the integrator's audit refuses: it is refused before launch
    and writes nothing.

    Implements: TC-321
    """
    primary = _repo(tmp_path, where="primary")
    calls = _signed_in(monkeypatch)
    head = _git(primary, "rev-parse", "HEAD")
    assert _adjudicate(primary) == 2
    assert "primary checkout" in capsys.readouterr().out
    assert launched["argv"] == [] and calls == []
    assert _git(primary, "rev-parse", "HEAD") == head
    assert not (primary / "docs" / "iteration").exists()
    assert not keep.store_dir(primary).exists()


def test_a_worktree_whose_branch_holds_no_claim_is_refused(
    tmp_path, monkeypatch, launched, capsys
):
    """Implements: TC-321"""
    root = _repo(tmp_path)
    _git(root, "checkout", "-q", "-b", "not-a-lane")
    _signed_in(monkeypatch)
    assert _adjudicate(root) == 2
    assert "no claim" in capsys.readouterr().out
    assert launched["argv"] == []


def test_a_root_outside_any_repository_is_refused(
    tmp_path, monkeypatch, launched, capsys
):
    """Otherwise valid inputs (policy, enabled route, brief): only the lane
    check can refuse, so removing it makes this fail.

    Implements: TC-321
    """
    root = _inputs(tmp_path / "plain")
    _signed_in(monkeypatch)
    assert _adjudicate(root) == 2
    assert "is not the top of a git worktree" in capsys.readouterr().out
    assert launched["argv"] == []


def test_lane_refusal_is_unchanged_by_the_shared_worktree_index(tmp_path):
    """The worktree index moves to `agent_common` beside the records it reads
    (WI-960 P3), shared with the session service's lane reading, and
    `lane_refusal`'s five cases read exactly as before.

    Implements: TC-384
    """
    shared = getattr(cli.agent_common, "worktree_index", None)
    assert callable(shared), "agent_common has no shared worktree_index"
    assert not hasattr(cli, "_worktree_index"), "a second copy of the reader"
    primary, lane = _lane(tmp_path / "repo")
    records = cli.agent_common.worktree_records(lane)
    assert (shared(records, primary), shared(records, lane)) == (0, 1)
    assert shared(records, tmp_path) is None
    detached, scratch = tmp_path / "detached", tmp_path / "scratch"
    _git(primary, "worktree", "add", "--detach", str(detached), "HEAD")
    _git(primary, "worktree", "add", "-b", "scratch", str(scratch), "HEAD")
    assert cli.lane_refusal(lane) is None
    assert "primary checkout" in cli.lane_refusal(primary)
    assert "detached HEAD" in cli.lane_refusal(detached)
    assert "no claim" in cli.lane_refusal(scratch)
    assert "not the top of a git worktree" in cli.lane_refusal(lane / "docs")


# --- round 2 (Sol r1): a stale verdict never reads as success (TC-321) ----------


def test_a_failed_call_reusing_a_verdict_path_does_not_return_success(
    tmp_path, monkeypatch, launched, capsys
):
    """Sol's sequence: a successful run, then a failing call naming the same
    verdict path. The path already holds a verdict, so the second call is
    refused before launch; a failing call on a fresh path fails too.

    Implements: TC-321
    """
    root = _repo(tmp_path)
    _signed_in(monkeypatch)
    assert _adjudicate(root) == 0
    used = VERDICT["path"]
    monkeypatch.setattr(svc, "run_session", lambda *a, **k: (1, "failed", False))
    argv = [
        "adjudicate",
        "--root",
        str(root),
        "--brief-file",
        str(root / "brief.md"),
        "--brief",
        "amendment",
        "--wi",
        "WI-1",
        "--verdict",
        str(used),
    ]
    assert cli.main(argv) == 2
    assert "already exists" in capsys.readouterr().out
    assert _adjudicate(root) == 1


@pytest.mark.parametrize("code,timed_out", [(1, False), (0, "wall"), (0, "idle")])
def test_a_nonzero_exit_or_a_timeout_fails_whatever_file_exists(
    tmp_path, monkeypatch, launched, capsys, code, timed_out
):
    """Implements: TC-321"""
    root = _repo(tmp_path)
    _signed_in(monkeypatch)

    def run(argv, root_, timeout, **kw):
        VERDICT["path"].write_text("VERDICT: MEANING rows=SR-1\n", encoding="utf-8")
        return code, _claude_stream(10), timed_out

    monkeypatch.setattr(svc, "run_session", run)
    assert _adjudicate(root) == 1
    assert "verdict valid" not in capsys.readouterr().out


# --- round 2 (Sol r1): an undecodable brief is the input refusal (TC-321) -------


def test_an_undecodable_brief_is_refused_with_the_usage_exit(
    tmp_path, monkeypatch, launched, capsys
):
    """Implements: TC-321"""
    root = _repo(tmp_path)
    _signed_in(monkeypatch)
    (root / "brief.md").write_bytes(b"judge \xff this")
    assert _adjudicate(root) == 2
    assert "brief file cannot be read" in capsys.readouterr().out
    (root / "brief.md").unlink()  # an unreadable brief: none at all
    assert _adjudicate(root) == 2
    assert "brief file cannot be read" in capsys.readouterr().out
    assert launched["argv"] == []


# --- round 3 (Sol r2): the verdict path is owned exclusively (TC-321) -----------


def _argv(root, verdict):
    return [
        "adjudicate",
        "--root",
        str(root),
        "--brief-file",
        str(root / "brief.md"),
        "--brief",
        "amendment",
        "--wi",
        "WI-1",
        "--verdict",
        str(verdict),
    ]


def test_two_calls_naming_one_verdict_path_never_share_its_verdict(
    tmp_path, monkeypatch, launched, capsys
):
    """Sol's sequence, with retention on: call A passes its input check;
    call B, naming the same absent path, starts while A runs; A's session
    exits 0 without writing a verdict. B is refused at the reservation and
    never launches, and A reads its own empty reservation as no verdict.

    Implements: TC-321
    """
    root = _repo(tmp_path, dial=50)
    _signed_in(monkeypatch)
    verdict = root / "shared-verdict.md"
    seen = {}

    def run_a(argv, root_, timeout, **kw):
        if "b" in seen:  # B's session (only if B was let through): it writes
            verdict.write_text("VERDICT: MEANING rows=SR-1\n", encoding="utf-8")
            return 0, _claude_stream(10), False
        seen["b"] = None
        seen["b"] = cli.main(_argv(root, verdict))  # B, while A runs
        return 0, _claude_stream(10), False  # A writes nothing

    monkeypatch.setattr(svc, "run_session", run_a)
    assert cli.main(_argv(root, verdict)) == 1
    assert seen["b"] == 2
    out = capsys.readouterr().out
    assert "reserved" in out and "verdict valid" not in out
    assert verdict.read_bytes() == b""  # A's reservation, left for inspection


def test_the_adjudicate_reading_names_the_keep_the_exit_and_the_verdict(
    tmp_path, monkeypatch, launched, capsys
):
    """Implements: TC-321"""
    # The reading a coordinator reads: the call's retention, its exit, then,
    # for a successful call, the verdict and its validity or that it wrote
    # none; a failed call says its verdict is not read.
    root = _repo(tmp_path)
    _signed_in(monkeypatch)
    assert _adjudicate(root) == 0
    lines = capsys.readouterr().out.splitlines()
    assert "keep: minting a retained session" in lines, lines
    assert "adjudicate: exit 0" in lines, lines
    assert "adjudicate: verdict valid" in lines, lines
    assert lines.index("adjudicate: exit 0") < lines.index("adjudicate: verdict valid")

    def failed(argv, root_, timeout, **kw):
        VERDICT["path"].write_text("VERDICT: MEANING rows=SR-1\n", encoding="utf-8")
        return 1, _claude_stream(10), False

    monkeypatch.setattr(svc, "run_session", failed)
    assert _adjudicate(root) == 1
    lines = capsys.readouterr().out.splitlines()
    assert [ln for ln in lines if ln.startswith("keep: ")], lines
    assert "adjudicate: exit 1" in lines, lines
    assert "adjudicate: the call failed; its verdict is not read" in lines, lines

    def wrote_nothing(argv, root_, timeout, **kw):
        return 0, _claude_stream(10), False

    monkeypatch.setattr(svc, "run_session", wrote_nothing)
    assert _adjudicate(root) == 1
    out = capsys.readouterr().out
    assert "adjudicate: verdict missing: the call wrote nothing to" in out, out


def test_the_judging_turn_names_a_fresh_or_a_resumed_keep(
    tmp_path, monkeypatch, launched, capsys
):
    """The judging turn's reading names its keep: a fresh session while the
    dial retains nothing, and, on a second retained call, the session the
    first minted, resumed.

    Implements: TC-321
    """
    fresh = _repo(tmp_path / "fresh", dial=0)
    _signed_in(monkeypatch)
    assert _adjudicate(fresh) == 0
    lines = capsys.readouterr().out.splitlines()
    assert "keep: none (the dial does not retain this call); a fresh session" in lines
    kept = _repo(tmp_path / "kept", dial=50)
    assert _adjudicate(kept) == 0
    assert "keep: minting a retained session" in capsys.readouterr().out
    assert _adjudicate(kept) == 0
    first = launched["argv"][1]
    minted = first[first.index("--session-id") + 1]
    lines = capsys.readouterr().out.splitlines()
    assert "keep: resuming {} (generation 1)".format(minted) in lines, lines


def test_a_failed_call_leaves_its_written_verdict_for_inspection(
    tmp_path, monkeypatch, launched
):
    """A launched call that fails after writing its verdict leaves the file
    as written: the verdict is not read, and not removed.

    Implements: TC-321
    """
    root = _repo(tmp_path)
    _signed_in(monkeypatch)

    def run(argv, root_, timeout, **kw):
        VERDICT["path"].write_text("VERDICT: MEANING rows=SR-1\n", encoding="utf-8")
        return 1, _claude_stream(10), False

    monkeypatch.setattr(svc, "run_session", run)
    assert _adjudicate(root) == 1
    assert VERDICT["path"].read_text(encoding="utf-8") == "VERDICT: MEANING rows=SR-1\n"


def test_a_missing_or_invalid_verdict_is_recorded_failed_and_a_valid_one_recorded(
    tmp_path, monkeypatch, launched
):
    """After a successful call, a reservation the call left empty and a
    verdict that does not validate are each recorded failed in the binding;
    a valid verdict is recorded.

    Implements: TC-321
    """
    root = _repo(tmp_path)
    _signed_in(monkeypatch)
    ksitting = cli.adjudicate_brief.ksitting
    outcomes = []
    for text, code in (
        ("", 1),
        ("no machine line\n", 1),
        ("VERDICT: MEANING rows=SR-1\n", 0),
    ):

        def run(argv, root_, timeout, text=text, **kw):
            if text:
                VERDICT["path"].write_text(text, encoding="utf-8")
            return 0, _claude_stream(10), False

        monkeypatch.setattr(svc, "run_session", run)
        assert _adjudicate(root) == code
        binding = Path(ksitting.requested_path(VERDICT["path"]))
        outcomes.append(ksitting.read_requested(binding.read_text(encoding="utf-8"))[2])
    assert outcomes == ["failed", "failed", "recorded"]


def test_a_call_whose_session_writes_into_its_reservation_succeeds(
    tmp_path, monkeypatch, launched
):
    """Implements: TC-321"""
    root = _repo(tmp_path)
    _signed_in(monkeypatch)
    verdict = root / "own-verdict.md"

    def run(argv, root_, timeout, **kw):
        assert verdict.read_bytes() == b""  # reserved before the launch
        verdict.write_text("VERDICT: MEANING rows=SR-1\n", encoding="utf-8")
        return 0, _claude_stream(10), False

    monkeypatch.setattr(svc, "run_session", run)
    assert cli.main(_argv(root, verdict)) == 0


def test_a_call_refused_before_launch_releases_its_reservation(
    tmp_path, monkeypatch, launched
):
    """A refused call removes its reservation and its binding, and leaves
    the directory it created for the reservation.

    Implements: TC-321
    """
    root = _repo(tmp_path)
    _signed_in(monkeypatch, "missing")
    verdict = root / "refused-verdict.md"
    assert cli.main(_argv(root, verdict)) == svc.agent_common.EXIT_NEEDS_OPERATOR
    assert not verdict.exists() and launched["argv"] == []
    nested = root / "docs" / "reviews" / "wi-1-new" / "001-ADJUDICATE.md"
    assert cli.main(_argv(root, nested)) == svc.agent_common.EXIT_NEEDS_OPERATOR
    binding = cli.adjudicate_brief.ksitting.requested_path(nested)
    assert not nested.exists() and not Path(binding).exists()
    assert nested.parent.is_dir() and launched["argv"] == []


def test_a_verdict_path_that_cannot_be_reserved_is_refused(
    tmp_path, monkeypatch, launched, capsys
):
    """Implements: TC-321"""
    root = _repo(tmp_path)
    _signed_in(monkeypatch)
    (root / "a-file").write_text("x", encoding="utf-8")
    assert cli.main(_argv(root, root / "a-file" / "v.md")) == 2
    assert "cannot be reserved" in capsys.readouterr().out
    assert launched["argv"] == []


# --- round 4: the first live run (TC-321, TC-266) --------------------------------


def test_a_verdict_path_under_a_missing_directory_is_reserved_and_launches(
    tmp_path, monkeypatch, launched
):
    """A work item's first adjudication names a review directory that does
    not exist yet: the reservation creates it, and the call launches.

    Implements: TC-321
    """
    root = _repo(tmp_path)
    _signed_in(monkeypatch)
    verdict = root / "docs" / "reviews" / "wi-1-new" / "001-ADJUDICATE.md"
    VERDICT["path"] = verdict
    assert cli.main(_argv(root, verdict)) == 0
    assert len(launched["argv"]) == 1
    assert verdict.read_text(encoding="utf-8").startswith("VERDICT: MEANING")


RETAINED = '["disposition", "amendment", "evidence-gap", "first-acceptance"]'


def _retaining(tmp_path):
    """A lane whose dial retains four brief classes, as this repo's does."""
    root = _repo(tmp_path)
    (root / "docs" / "process.toml").write_text(
        "[adjudicator]\ncontext_reset_pct = 50\nretain_for = {}\n".format(RETAINED),
        encoding="utf-8",
    )
    return root


def test_switching_retained_classes_with_nothing_edited_keeps_the_session(
    tmp_path, monkeypatch, launched
):
    """Implements: TC-267, TC-322"""
    root = _retaining(tmp_path)
    _signed_in(monkeypatch)
    _adjudicate(root, "WI-1", brief="amendment")
    _adjudicate(root, "WI-1", brief="first-acceptance")
    assert "--resume" in launched["argv"][1]
    record = _state(root)
    assert record["state"] == "active" and record["reset_reason"] == ""


def test_editing_another_retained_class_template_drains_the_session(
    tmp_path, monkeypatch, launched
):
    """The governing identity covers every retained class's template, so an
    edit to one the call does not use still drains the session.

    Implements: TC-267, TC-322
    """
    root = _retaining(tmp_path)
    _signed_in(monkeypatch)
    prompts = cli.adjudicate_brief.prompts
    copied = tmp_path / "prompts"
    copied.mkdir()
    for name in prompts.KIT_PROMPTS.values():
        source = prompts.PROMPTS / name
        if source.is_file():
            (copied / name).write_bytes(source.read_bytes())
    monkeypatch.setattr(prompts, "PROMPTS", copied)
    _adjudicate(root, "WI-1", brief="amendment")
    evidence_gap = copied / prompts.KIT_PROMPTS[prompts.ADJUDICATE_EVIDENCE_GAP]
    evidence_gap.write_text(
        evidence_gap.read_text(encoding="utf-8") + "\nA new rule.\n"
    )
    _adjudicate(root, "WI-1", brief="amendment")
    record = _state(root)
    assert record["state"] == "draining"
    assert record["reset_reason"] == "governing-inputs changed"


def test_an_operator_override_still_drains_the_session(tmp_path, monkeypatch, launched):
    """The coordinator's call mints under the shipped templates; the loop's
    next call of the same class under an operator override drains it.

    Implements: TC-267, TC-322
    """
    al = load_script("agent_loop")
    root = _retaining(tmp_path)
    _signed_in(monkeypatch)
    _adjudicate(root, "WI-1", brief="amendment")
    assert _state(root)["state"] == "active"
    ctx = _loop_ctx(root, {"ADJUDICATE-AMENDMENT": "an override brief"})
    plan = dict(PLAN, brief="amendment", route_id=ROUTE, entry=ENTRY, session_env=None)
    assert al.adjudication_keep(ctx, plan, "WI-1") is not None
    record = _state(root)
    assert record["state"] == "draining"
    assert record["reset_reason"] == "governing-inputs changed"


def test_a_family_with_no_dedicated_home_passes_require_signin_unprobed(
    tmp_path, monkeypatch
):
    """Re-pointed by WI-798: an ambient entry (no account) has no kit-held
    home and no sign-in gate, so nothing is probed and nothing is refused.

    Implements: TC-324
    """
    calls = _signed_in(monkeypatch, "missing")
    assert svc.require_signin(tmp_path, SimpleNamespace(account=None)) is None
    assert calls == []


# --- WI-865: the dispute class through the entry point ----------------------------

DISPUTE_BRIEF = "Rule each finding.\n\nDISPUTE: findings=F1;R2\n\n=== FINDING F1 ===\n"


def _dispute_call(tmp_path, monkeypatch, verdict_text, brief=DISPUTE_BRIEF):
    root = _repo(tmp_path)
    _signed_in(monkeypatch)
    (root / "brief.md").write_text(brief, encoding="utf-8")

    def run(argv, root_, timeout, **kw):
        VERDICT["path"].write_text(verdict_text, encoding="utf-8")
        return 0, _claude_stream(10), False

    monkeypatch.setattr(svc, "run_session", run)
    return root, _adjudicate(root, brief="dispute")


def test_the_entry_point_takes_the_dispute_class():
    """Implements: TC-334"""
    args = cli._parser().parse_args(
        ["adjudicate", "--brief-file", "b", "--brief", "dispute", "--wi", "WI-1"]
        + ["--verdict", "v"]
    )
    assert args.brief == "dispute"


def test_a_dispute_verdict_ruling_every_finding_is_valid_and_bound(
    tmp_path, monkeypatch, launched, capsys
):
    """Implements: TC-334"""
    text = "RULING: F1 FIX real\nRULING: R2 DISMISS refuted it does not hold\n"
    _root, code = _dispute_call(tmp_path, monkeypatch, text)
    assert code == 0
    assert "verdict valid" in capsys.readouterr().out
    binding = Path(str(VERDICT["path"]) + ".requested").read_text(encoding="utf-8")
    assert "brief = dispute" in binding and "kinds = F1;R2" in binding
    assert "outcome = recorded" in binding


def test_a_dispute_verdict_ruling_a_finding_successor_is_valid_and_bound(
    tmp_path, monkeypatch, launched, capsys
):
    """WI-911: SUCCESSOR is a ruling of the one grammar, so the entry point
    binds a verdict carrying it `accepted` (the smoke tier's grammar pin).

    Implements: TC-334
    """
    text = "RULING: F1 SUCCESSOR file a row for the retry bound\nRULING: R2 FIX real\n"
    _root, code = _dispute_call(tmp_path, monkeypatch, text)
    assert code == 0
    assert "verdict valid" in capsys.readouterr().out
    binding = Path(str(VERDICT["path"]) + ".requested").read_text(encoding="utf-8")
    assert "outcome = recorded" in binding


def test_a_dispute_verdict_leaving_a_finding_unruled_fails(
    tmp_path, monkeypatch, launched, capsys
):
    """Implements: TC-334"""
    _root, code = _dispute_call(tmp_path, monkeypatch, "RULING: F1 FIX real\n")
    assert code == 1
    out = capsys.readouterr().out
    assert "unruled" in out and "R2" in out
    binding = Path(str(VERDICT["path"]) + ".requested").read_text(encoding="utf-8")
    assert "outcome = failed" in binding


def test_a_dispute_brief_naming_no_findings_is_refused_before_launch(
    tmp_path, monkeypatch, launched, capsys
):
    """Implements: TC-334"""
    root = _repo(tmp_path)
    _signed_in(monkeypatch)
    (root / "brief.md").write_text("Rule each finding.\n", encoding="utf-8")
    assert _adjudicate(root, brief="dispute") == 2
    assert launched["argv"] == []
    assert "DISPUTE:" in capsys.readouterr().out


# --- WI-878: the dispute binding records the findings file its brief names ------

RECORDED = "docs/reviews/wi-1/002-DISPUTE-findings.toml"
RECORDED_BRIEF = DISPUTE_BRIEF.replace(
    "DISPUTE: findings=F1;R2\n", "DISPUTE: findings=F1;R2\nFINDINGS-FILE: {}\n"
).format(RECORDED)


def _binding():
    return Path(str(VERDICT["path"]) + ".requested").read_text(encoding="utf-8")


def test_a_dispute_binding_records_its_findings_file_through_the_outcome(
    tmp_path, monkeypatch, launched
):
    """The brief's findings-file line is bound beside the verdict and kept
    through the outcome rewrite, recorded or failed; a brief without the
    line binds no record.

    Implements: TC-327, TC-321
    """
    line = "findings_file = {}".format(RECORDED)
    text = "RULING: F1 FIX real\nRULING: R2 DISMISS refuted it does not hold\n"
    _root, code = _dispute_call(tmp_path / "a", monkeypatch, text, RECORDED_BRIEF)
    assert code == 0
    assert line in _binding() and "outcome = recorded" in _binding(), _binding()
    unruled = "RULING: F1 FIX real\n"
    _root, code = _dispute_call(tmp_path / "f", monkeypatch, unruled, RECORDED_BRIEF)
    assert code == 1
    assert line in _binding() and "outcome = failed" in _binding(), _binding()
    _root, code = _dispute_call(tmp_path / "n", monkeypatch, text)
    assert code == 0
    assert "findings_file" not in _binding(), _binding()


def _findings(span, text):
    """A one-finding dispute findings file over `span`, its F1 `text`."""
    return (
        'range = "{}"\n\n[[finding]]\nid = "F1"\nheld_by = "builder"\n'
        "finding = '''\n{}\n'''\nposition = '''\nContested.\n'''\n".format(span, text)
    )


def test_the_entry_points_dispute_binding_resolves_only_its_own_rounds_finding(
    tmp_path, monkeypatch, launched
):
    """End to end: a brief composed over the lane's round-1 findings file,
    sat through the entry point and dismissed, then a later round's file
    reusing F1 beside it. The citation resolves round 1's F1 and refuses the
    later round's.

    Implements: TC-069
    """
    ab = load_script("adjudicate_brief")
    coverage = load_script("plan_coverage")
    root = _repo(tmp_path)
    _signed_in(monkeypatch)
    head = _git(root, "rev-parse", "--short=12", "HEAD")
    span = "{}..{}".format(head, head)
    first = "- [MAJOR] scripts/a.py:1 -> the first round's finding -> fix -> @owner"
    later = "- [MAJOR] scripts/b.py:2 -> a later round's finding -> fix -> @owner"
    (root / RECORDED).parent.mkdir(parents=True)
    (root / RECORDED).write_text(_findings(span, first), encoding="utf-8", newline="\n")
    verdict = "docs/reviews/wi-1/003-ADJUDICATE-abc1234.md"
    row = {"WI-ID": "WI-1", "Brief": "dispute", "Adjudicates": RECORDED}
    brief, why = ab.compose(root, row, verdict)
    assert why is None, why
    (root / "brief.md").write_text(brief, encoding="utf-8", newline="\n")
    VERDICT["path"] = root / verdict

    def run(argv, root_, timeout, **kw):
        VERDICT["path"].write_text(
            "RULING: F1 DISMISS refuted the code holds\n", encoding="utf-8"
        )
        return 0, _claude_stream(10), False

    monkeypatch.setattr(svc, "run_session", run)
    argv = _argv(root, root / verdict)
    argv[argv.index("amendment")] = "dispute"
    assert cli.main(argv) == 0
    (root / "docs/reviews/wi-1/004-DISPUTE-findings.toml").write_text(
        _findings(span, later), encoding="utf-8", newline="\n"
    )
    cite = coverage.RULING_CITE_RE.search(verdict + "#F1")
    resolving = coverage.RESOLVING
    assert coverage.ruling_problem(root, cite, "F1", first, resolving=resolving) is None
    refused = coverage.ruling_problem(root, cite, "F1", later, resolving=resolving)
    assert refused and "is not this review's F1" in refused, refused


# --- WI-887 round 1 (review 001 F3): a retained reviewer's own template ---------


def _keep_request_templates(monkeypatch, tmp_path, role, templates):
    """The governing template identity the shared request step hands the keep
    operation for a call of `role`, under the operator's `templates`."""
    svc = cli.session_service
    seen = []
    monkeypatch.setattr(svc, "plan_keep", lambda root, cfg, **kw: seen.append(kw))
    svc.adjudication_keep(
        svc.AdjudicationRequest(
            root=tmp_path,
            brief="" if role != "ADJUDICATE" else "disposition",
            route=LOOP_ROW,
            wi="WI-1",
            role=role,
            prompt_templates=templates,
            scope="wi-1@c:{}:iteration".format(role) if role != "ADJUDICATE" else "",
        )
    )
    return seen[0]["template_paths"], seen[0]["template_texts"]


def test_a_retained_reviewers_identity_is_its_own_template(tmp_path, monkeypatch):
    """Implements: TC-322"""
    # F3: a REVIEW call's governing identity is the template text its brief
    # is built from, the phase's override text else the shipped reviewer
    # template's (read per round, review 002 F2), so a changed reviewer
    # template or override drains the retained reviewer through the existing
    # mechanism. An ADJUDICATE call's identity is unchanged by either.
    prompts = load_script("prompts")
    shipped = prompts.load(prompts.REVIEWER)
    review = _keep_request_templates(monkeypatch, tmp_path, "REVIEW-A", {})
    assert review == ([], [shipped])
    overridden = {"REVIEW-A": "the operator's reviewer"}
    assert _keep_request_templates(monkeypatch, tmp_path, "REVIEW-A", overridden) == (
        [],
        ["the operator's reviewer"],
    )
    # The other phase's override is not this phase's template.
    assert _keep_request_templates(monkeypatch, tmp_path, "REVIEW-B", overridden) == (
        [],
        [shipped],
    )
    adjudication = _keep_request_templates(monkeypatch, tmp_path, "ADJUDICATE", {})
    assert shipped not in adjudication[1]
    assert prompts.template_path(prompts.REVIEWER) not in adjudication[0]
    assert (
        _keep_request_templates(monkeypatch, tmp_path, "ADJUDICATE", overridden)
        == adjudication
    )


def test_the_adjudicator_resolves_its_enabled_entry(tmp_path, monkeypatch):
    """WI-798: `--route` names an enable-list entry. The row is read through
    the entry's route, the account through its qualifier, and consent is the
    entry's own line: the qualified line never consents to the unqualified
    entry, and an unqualified entry is its route id.

    Implements: TC-321
    """
    root = _inputs(tmp_path)
    registry, why = cli.resolve_route(root, ENTRY)
    assert why is None and cli.agent_route.entry_route(ENTRY) == ROUTE
    assert registry[ROUTE].id == ROUTE
    assert cli.agent_route.account_of(registry, ENTRY).id == ACCOUNT
    registry, why = cli.resolve_route(root, ROUTE)
    assert registry is None and "not named on docs/agents-enabled" in why
    (root / "docs" / "agents-enabled").write_text(ROUTE + "\n", encoding="utf-8")
    registry, why = cli.resolve_route(root, ROUTE)
    assert why is None and cli.agent_route.account_of(registry, ROUTE) is None
