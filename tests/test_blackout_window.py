"""The blackout window pauses lanes on both routes (WI-834 part B).

One window function (`agent_policy.blackout_at`) is the only reader of
`[policies] blackout`; the claim, the session service's launch boundary, the
coordinator guard's hooks and the retained adjudicator's retirement all ask
it. Driven in-process with the window's clock replaced (`agent_policy._utcnow`)
over a temporary repository; the subprocess and launcher routes are in
test_run_devsetup.py.
"""

import datetime
import json
import re
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

from conftest import hooked_checkout, hooks_on, load_script

pytestmark = pytest.mark.smoke

guard = load_script("coordinator_guard")
integ = load_script("integrate")
svc = load_script("session_service")
keep = load_script("session_keep")
loop = load_script("agent_loop")
coadj = load_script("coordinator_adjudicate")
# The modules the scripts above imported: the one clock every caller reads.
POLICY = sys.modules["agent_policy"]
DISPUTE = sys.modules["kitlib.dispute"]  # the one dispute-verdict parser

WINDOW = "12:00-19:00"
MON = datetime.datetime(2026, 7, 13)  # a Monday
INSIDE = MON.replace(hour=14)
END = MON.replace(hour=19)
AFTER = MON.replace(hour=20)
COORD = "c0c0c0c0-0000-4000-8000-0000000000b1"
HANDOFF = "# Handoff\n\n## Session prompt\n\n```text\nYou are the coordinator.\n```\n"
AGENTS = (
    '[agent.ANTHROPIC-ROUTE]\nfamily = "ANTHROPIC"\nmodel = "m"\nversion = "1"\n'
    'tier = "strong"\ncmd_template = "claude -p --model {model}"\nenv = ""\n'
    'notes = "test row"\n\n'
    '[agent.OPENAI-ROUTE]\nfamily = "OPENAI"\nmodel = "m"\nversion = "1"\n'
    'tier = "strong"\ncmd_template = "codex exec --model {model}"\nenv = ""\n'
    'notes = "test row"\n'
)


def write_policy(root, blackout=WINDOW, guard_pct=0, reset_pct=0):
    docs = Path(root) / "docs"
    docs.mkdir(parents=True, exist_ok=True)
    (docs / "process.toml").write_text(
        '[policies]\nblackout = "{}"\n\n[adjudicator]\ncontext_reset_pct = {}\n'
        "keepwarm_minutes = 50\n\n[coordinator]\ncontext_guard_pct = {}\n"
        "context_window_tokens = 1000\n".format(blackout, reset_pct, guard_pct),
        encoding="utf-8",
    )


@pytest.fixture
def clock(monkeypatch):
    """Set the window's clock: `clock(dt)`."""
    state = {"now": INSIDE}
    monkeypatch.setattr(POLICY, "_utcnow", lambda: state["now"])

    def set_now(now):
        state["now"] = now

    return set_now


@pytest.fixture
def root(tmp_path, clock):
    root = tmp_path / "repo"
    write_policy(root)
    (root / "docs" / "agents.toml").write_text(AGENTS, encoding="utf-8")
    return hooked_checkout(root)  # every route refuses a checkout without hooks


def at(docs, t):
    return POLICY.blackout_at(Path(docs), t)


# --- the one window function -------------------------------------------------------


def test_the_end_minute_is_exclusive_and_the_last_end_inclusive(root):
    """Implements: TC-335"""
    docs = root / "docs"
    assert at(docs, MON.replace(hour=11, minute=59)).inside is False
    inside = at(docs, MON.replace(hour=12))
    assert inside.end == END and inside.wake_seconds == 7 * 3600
    last_minute = at(docs, MON.replace(hour=18, minute=59, second=30))
    assert last_minute.end == END and last_minute.wake_seconds == 30
    at_end = at(docs, END)
    assert at_end.inside is False and at_end.last_end == END  # inclusive
    assert at(docs, END - datetime.timedelta(seconds=1)).last_end == END.replace(
        day=10
    )  # the Friday before: Monday's has not ended yet


def test_a_friday_night_window_runs_into_saturday(tmp_path):
    """Implements: TC-335"""
    write_policy(tmp_path, blackout="22:00-06:00")
    fri = datetime.datetime(2026, 7, 17)  # a Friday
    sat_two = fri + datetime.timedelta(days=1, hours=2)
    reading = at(tmp_path / "docs", sat_two)
    assert reading.inside and reading.end == fri + datetime.timedelta(days=1, hours=6)


def test_a_sunday_night_window_does_not_exist(tmp_path):
    """Implements: TC-335"""
    write_policy(tmp_path, blackout="22:00-06:00")
    sun_late = datetime.datetime(2026, 7, 19, 23)  # a Sunday
    mon_two = datetime.datetime(2026, 7, 20, 2)
    assert at(tmp_path / "docs", sun_late).inside is False
    reading = at(tmp_path / "docs", mon_two)
    assert reading.inside is False
    assert reading.last_end == datetime.datetime(2026, 7, 18, 6)  # Saturday 06:00


def test_a_weekend_daytime_is_clear_and_remembers_fridays_end(root):
    sat_noon = datetime.datetime(2026, 7, 18, 14)
    reading = at(root / "docs", sat_noon)
    assert reading.inside is False
    assert reading.last_end == datetime.datetime(2026, 7, 17, 19)


@pytest.mark.parametrize("value", ["", "12:00-12:00", "garbage", "24:00-19:00"])
def test_a_disabled_window_answers_neither_question(tmp_path, value):
    """Implements: TC-335"""
    write_policy(tmp_path, blackout=value)
    reading = at(tmp_path / "docs", INSIDE)
    assert (reading.inside, reading.last_end, reading.window) == (False, None, value)


def test_an_absent_window_answers_neither_question(tmp_path):
    """No blackout key at all, and no policy file at all, are disabled too.

    Implements: TC-335
    """
    docs = tmp_path / "docs"
    docs.mkdir()
    reading = at(docs, INSIDE)  # no process configuration
    assert (reading.inside, reading.last_end, reading.window) == (False, None, "")
    (docs / "process.toml").write_text("[policies]\npush = 'operator'\n", "utf-8")
    reading = at(docs, INSIDE)
    assert (reading.inside, reading.last_end, reading.window) == (False, None, "")


def test_with_no_instant_given_the_reading_is_taken_now(root, clock):
    """Called with no instant, the reading is taken at the current UTC time.

    Implements: TC-335
    """
    docs = root / "docs"
    clock(INSIDE)
    reading = POLICY.blackout_at(docs)
    assert reading.at == INSIDE and reading.inside and reading.end == END
    clock(AFTER)
    reading = POLICY.blackout_at(docs)
    assert reading.at == AFTER and not reading.inside and reading.last_end == END


def test_a_changed_value_applies_from_the_next_call(root):
    """Implements: TC-335"""
    assert at(root / "docs", INSIDE).inside
    write_policy(root, blackout="")
    assert not at(root / "docs", INSIDE).inside
    write_policy(root, blackout="13:00-15:00")
    assert at(root / "docs", INSIDE).end == MON.replace(hour=15)


def test_the_window_function_is_the_only_reader_of_the_dial():
    """No kit script names the dial's key or legacy file but the policy
    module that defines the window function (the migration tables excepted:
    bootstrap's converter and the key table are not readers).

    Implements: TC-335
    """
    scripts = Path(guard.__file__).parent
    readers = []
    for path in sorted(scripts.rglob("*.py")):
        text = path.read_text(encoding="utf-8")
        if "declared_policy(" in text and '"blackout"' in text:
            readers.append(path.stem)
    assert readers == ["agent_policy"]


# --- claims: every route, the dispatcher's included --------------------------------


def test_a_claim_inside_the_window_is_refused_with_the_guard_off(root, clock):
    """Implements: TC-317, TC-339"""
    refusal = guard.claim_refusal(root, env={})
    assert "blackout window 12:00-19:00 UTC is open until 2026-07-13 19:00" in refusal
    clock(AFTER)
    assert guard.claim_refusal(root, env={}) is None  # guard off: unchanged


def test_the_dispatchers_claim_is_refused_inside_the_window(root, monkeypatch, capsys):
    """Implements: TC-317, TC-338, TC-339"""

    def boom(*a, **k):
        raise AssertionError("the dispatcher's route consulted the context guard")

    monkeypatch.setattr(integ.coordinator_guard, "claim_refusal", boom)
    code = integ.claim(root, "WI-001", "wi-001", dispatch_lock_held=True)
    assert code != 0
    err = capsys.readouterr().err
    assert "no work item is claimed inside it" in err
    assert "open until 2026-07-13 19:00 UTC" in err  # the window's end, named


def test_the_dispatchers_context_guard_exemption_is_unchanged(tmp_path, clock):
    """Implements: TC-317"""
    root = tmp_path / "repo"
    write_policy(root, guard_pct=50)  # on, and no lease is held
    clock(AFTER)
    assert "no coordinator lease is held" in guard.claim_refusal(root, env={})
    assert guard.window_refusal(root) is None  # the dispatcher's whole check


def test_the_dispatcher_holds_its_claim_and_waits_out_an_idle_window(root, monkeypatch):
    """Implements: TC-338"""
    dispatch = load_script("dispatch")
    waits, said = [], []
    monkeypatch.setattr(dispatch.ac, "blackout_wait", lambda *a: waits.append(a[:3]))
    monkeypatch.setattr(dispatch, "_say", lambda msg, err=False: said.append(msg))
    state = {}
    assert dispatch._blackout_hold(root, True, state) is True  # lanes live
    assert dispatch._blackout_hold(root, True, state) is True
    assert len(said) == 1 and waits == []  # said once, nothing waited
    assert dispatch._blackout_hold(root, False, state) is True  # idle station
    assert waits == [(5 * 3600, WINDOW, END)]


def test_the_dispatcher_polls_normally_again_after_the_window(root, clock, monkeypatch):
    """Implements: TC-338"""
    dispatch = load_script("dispatch")
    waits = []
    monkeypatch.setattr(dispatch.ac, "blackout_wait", lambda *a: waits.append(a[:3]))
    monkeypatch.setattr(dispatch, "_say", lambda msg, err=False: None)
    state = {"blackout_said": END}
    clock(AFTER)
    assert dispatch._blackout_hold(root, False, state) is False  # the tick claims
    assert (waits, state) == ([], {})


# --- the session service's launch boundary ------------------------------------------


def _ran():
    calls = []

    def run(argv, root, timeout, **kw):
        calls.append(argv)
        return 0, '{"type":"result","result":"ok"}', False

    return calls, run


def active_claim(root, wi="WI-7"):
    spec = root / "docs" / "work" / "active" / wi.lower() / "{}-x.md".format(wi)
    spec.parent.mkdir(parents=True, exist_ok=True)
    spec.write_text(
        '+++\nid = "{}"\ntitle = "x"\nworkstream = "process"\nsr_refs = ["SR-1"]\n'
        'buildtier = "medium"\nsafety_class = "ordinary"\npriority = 1\n+++\n\n'
        "## Context\n\nx\n".format(wi),
        encoding="utf-8",
    )


def call(root, role, run, wi=""):
    return svc.Call(
        root=root, role=role, template="claude -p", model="m", runner=run, wi=wi
    )


@pytest.mark.parametrize("role", ["BUILD", "REVIEW", "PROBE", "KEEP-WARM", "PLAN"])
def test_a_non_adjudication_launch_is_refused_inside_the_window(root, role):
    """Implements: TC-336"""
    active_claim(root)
    calls, run = _ran()
    with pytest.raises(svc.BlackoutRefused, match="open until 2026-07-13 19:00"):
        svc.act(call(root, role, run, wi="WI-7"))
    assert calls == []


def test_an_adjudication_without_an_active_claim_is_refused(root):
    """Implements: TC-336"""
    calls, run = _ran()
    with pytest.raises(svc.BlackoutRefused):
        svc.act(call(root, "ADJUDICATE", run, wi="WI-7"))  # no claim at all
    active_claim(root)
    with pytest.raises(svc.BlackoutRefused):
        svc.act(call(root, "ADJUDICATE", run))  # no work item named
    assert calls == []


def test_a_wrap_up_adjudication_of_an_active_claim_launches(root):
    """Implements: TC-336"""
    active_claim(root)
    calls, run = _ran()
    svc.act(call(root, "ADJUDICATE", run, wi="WI-7"))
    assert len(calls) == 1


def test_the_wrap_up_exception_reads_the_primary_checkouts_claim(
    root, tmp_path, monkeypatch
):
    """A lane's own checkout is not enough: the wrap-up exception reads the
    claim in the primary checkout's registry.

    Implements: TC-336
    """
    primary = tmp_path / "primary"
    monkeypatch.setattr(svc.session_keep, "primary_out_dir", lambda r: primary / "out")
    calls, run = _ran()
    active_claim(root)  # only the lane's own checkout shows the claim
    with pytest.raises(svc.BlackoutRefused):
        svc.act(call(root, "ADJUDICATE", run, wi="WI-7"))
    active_claim(primary)
    svc.act(call(root, "ADJUDICATE", run, wi="WI-7"))
    assert len(calls) == 1


def test_a_refused_call_records_nothing(root, monkeypatch):
    """Implements: TC-336"""
    written = []
    monkeypatch.setattr(svc, "record", lambda *a, **k: written.append(a))
    calls, run = _ran()
    with pytest.raises(svc.BlackoutRefused):
        svc.call(call(root, "BUILD", run))
    assert calls == [] and written == []


def test_a_refused_call_builds_and_accounts_nothing(root, monkeypatch):
    """The window is read before the command is built or the call accounted.

    Implements: TC-336
    """
    built = []
    monkeypatch.setattr(svc.agent_session, "build_argv", lambda *a: built.append(a))
    metrics = {}
    calls, run = _ran()
    with pytest.raises(svc.BlackoutRefused):
        svc.act(call(root, "BUILD", run), metrics)
    assert (built, metrics, calls) == ([], {}, [])


def test_the_loop_waits_out_a_refused_launch_and_resumes_after_it(root, clock):
    """The loop's route: a lane claimed before the window starts no session
    inside it; the refusal is waited out and the launch resumes.

    Implements: TC-336, TC-337
    """
    calls, run = _ran()
    waited = []

    def sleep(seconds):
        waited.append(seconds)
        clock(AFTER)

    outcome = svc.through_blackout(
        lambda: svc.act(call(root, "BUILD", run)), emit=lambda line: None, sleep=sleep
    )
    assert outcome.code == 0 and len(calls) == 1
    assert sum(waited) == 5 * 3600


def test_the_loops_pre_session_wait_asks_the_window_function(root, monkeypatch):
    """Implements: TC-337"""
    waits = []
    monkeypatch.setattr(loop, "blackout_wait", lambda *a: waits.append(a[:3]))
    loop.wait_out_blackout(root / "docs")
    assert waits == [(5 * 3600, WINDOW, END)]


def test_the_loops_pre_session_wait_returns_at_once_outside_the_window(
    root, clock, monkeypatch
):
    """Implements: TC-337"""
    waits = []
    monkeypatch.setattr(loop, "blackout_wait", lambda *a: waits.append(a[:3]))
    clock(AFTER)
    loop.wait_out_blackout(root / "docs")
    clock(END)  # the end is exclusive: at it the window is over
    loop.wait_out_blackout(root / "docs")
    assert waits == []


def test_the_coordinators_adjudication_reports_a_refusal(root, monkeypatch, capsys):
    """The coordinator's route: a refused launch is reported, its verdict
    reservation released, and nothing waits.

    Implements: TC-321
    """
    released = []
    registry = coadj.agent_route.Registry({_Row.id: _Row()})
    monkeypatch.setattr(coadj, "_inputs", lambda r, a: (registry, "brief", None))
    monkeypatch.setattr(coadj, "_release", released.append)
    monkeypatch.setattr(svc, "adjudication_keep", lambda request: None)
    args = _Args(root)
    assert coadj.adjudicate(args) == coadj.agent_common.EXIT_PREFLIGHT
    assert released == [args.verdict]
    assert "blackout window" in capsys.readouterr().out


class _Row:
    id = "ANTHROPIC-ROUTE"
    family = "ANTHROPIC"
    model = "m"
    tier = "strong"
    cmd_template = "claude -p"
    env = ""


class _Args:
    def __init__(self, root):
        self.root = str(root)
        self.brief = "disposition"
        self.wi = "WI-404"  # no active claim
        self.verdict = str(Path(root) / "verdict.md")
        self.timeout = 60
        self.route = "ANTHROPIC-ROUTE"  # an ambient entry (WI-798)


@pytest.fixture
def waited(clock, monkeypatch):
    """The loop's wait on the controlled clock: what `through_blackout` sleeps
    advances the window's clock from INSIDE, so the window ends when the wait
    does. Returns the seconds slept."""
    slept = []

    def sleep(seconds):
        slept.append(seconds)
        clock(INSIDE + datetime.timedelta(seconds=sum(slept)))

    quiet = (lambda line: None, sleep)
    monkeypatch.setattr(loop.session_service.through_blackout, "__defaults__", quiet)
    return slept


@pytest.fixture
def runner(monkeypatch):
    """The outermost external model runner, the one substitute on the loop's
    routes: it records the window's clock at each launch it is handed."""
    launched = []

    def run(argv, root, timeout, **kw):
        launched.append(POLICY._utcnow())
        return 0, '{"type":"result","result":"OK"}', False

    monkeypatch.setattr(loop.session_service, "run_session", run)
    monkeypatch.setattr(loop.session_service, "run_attached", run)
    return launched


def test_each_loop_route_waits_out_a_refused_launch_and_retries(
    root, clock, waited, runner
):
    """The loop's three launch routes, each driven whole through a refusal: a
    worker session, the interactive sitting and a recovery probe each wait
    the window out to its end and then launch once.

    Implements: TC-337
    """
    ctx = SimpleNamespace(
        root=root,
        args=SimpleNamespace(
            no_session_echo=True, session_timeout=60, session_idle_timeout=0
        ),
        worker={"train": "t", "base": "b"},
        use_live=False,
        status_path=root / "docs" / "status.md",
        registry={},
        prompt_templates={},
    )
    plan = {"phase": "BUILD", "tmpl": "claude -p", "model": "m", "prompt": "go"}
    plan.update(
        route_family="ANTHROPIC", route_tier="strong", route_id="", session_env=None
    )
    interactive = SimpleNamespace(interactive_cmd="claude -p", model="m")
    routes = [
        ("launch_session", lambda: loop.launch_session(ctx, plan, "WI-7").code, 0),
        (
            "run_interactive",
            lambda: loop.run_interactive(interactive, root, {}, {}, "", "none", []),
            0,
        ),
        ("probe_route", lambda: loop.probe_route(_Row(), root)[0], True),
    ]
    for name, launch, answer in routes:
        clock(INSIDE)
        waited.clear()
        runner.clear()
        assert (launch(), sum(waited), runner) == (answer, 5 * 3600, [END]), name


def test_a_refused_retained_call_releases_its_lease(root, clock, retained):
    """A retained call the window refuses releases its lease and keeps its
    session's record, then raises: the retry after the window plans afresh.

    Implements: TC-336
    """
    cfg, prepared = retained
    seed(root, MON.replace(hour=11))
    kept = first_keep(root, cfg, prepared)  # inside: the lease is taken
    assert kept.session_id == "S1" and "lease" in state(root)
    calls, run = _ran()
    refused = svc.Call(
        root=root, role="ADJUDICATE", runner=run, wi="WI-7", keep=kept
    )  # no active claim: not a wrap-up
    with pytest.raises(svc.BlackoutRefused):
        svc.act(refused)
    assert calls == []
    after = state(root)
    assert "lease" not in after and after["session_id"] == "S1"


# --- the hooks: guard off, a window open -----------------------------------------


def ev(event, session=COORD, **extra):
    payload = {"hook_event_name": event, "session_id": session, "cwd": "."}
    payload.update(extra)
    return payload


def denial(out):
    spec = (out or {}).get("hookSpecificOutput") or {}
    return spec.get("permissionDecision") == "deny"


def denial_reason(out):
    spec = (out or {}).get("hookSpecificOutput") or {}
    return spec.get("permissionDecisionReason", "")


# The window's end as a denial's reason names it, its date and time in UTC:
# the declared window "12:00-19:00 UTC" alone already holds "19:00 UTC".
UNTIL_END = "until 2026-07-13 19:00 UTC"


def bash(command, tool="Bash"):
    return ev("PreToolUse", tool_name=tool, tool_input={"command": command})


DENIED = [
    ev("PreToolUse", tool_name="Agent", tool_input={"prompt": "x"}),
    ev("PreToolUse", tool_name="SendMessage", tool_input={"to": "a1"}),
    bash("claude -p 'judge'"),
    bash("codex exec --model m"),
    bash("timeout 600 codex exec -"),
    bash("timeout -k 5 600 claude -p x"),
    bash("env -u BAR FOO=1 claude -p x"),
    bash("FOO=bar BAZ=1 codex exec"),
    bash("git status && claude -p x"),
    bash("false || codex exec"),
    bash("cd lane; claude -p x"),
    bash("cat brief.md | codex exec -"),
    bash('/usr/local/bin/claude -p "x"'),
    bash('& "C:\\Tools\\codex.exe" exec --model m', tool="PowerShell"),
]
ALLOWED = [
    bash("git status && python -m pytest -q"),
    bash("echo claude codex"),
    bash("grep -n claude docs/agents.toml"),
    bash("python scripts/coordinator_adjudicate.py adjudicate --wi WI-7"),
    ev("PreToolUse", tool_name="Read", tool_input={"file_path": "x"}),
]


@pytest.mark.parametrize("payload", DENIED)
def test_the_hooks_deny_each_launch_form_with_the_guard_off(root, payload):
    """Implements: TC-317, TC-665"""
    out = guard.hook(payload, root, env={})
    assert denial(out)
    assert UNTIL_END in denial_reason(out)


@pytest.mark.parametrize("payload", ALLOWED)
def test_the_hooks_allow_everything_else(root, payload):
    """Implements: TC-665"""
    assert not denial(guard.hook(payload, root, env={}))


# The command line is read with its shell's quoting: a quoted assignment
# value is one word, a substitution's command runs, and a quoted operator or a
# comment is not a command boundary. One test per direction, each naming every
# case it gets wrong (the smoke tier's membership budget).
QUOTED_DENIED = [
    ('FOO="two words" claude -p x', "Bash"),
    ("timeout --signal=KILL 600 'codex' exec", "Bash"),
    ("echo ';' && claude -p x", "Bash"),
    ("out=$(claude -p q)", "Bash"),
    ('echo "$(codex exec -)"', "Bash"),
    ("if true; then claude -p x; fi", "Bash"),
    # One model CLI after each reserved word, and in a backtick substitution.
    ("time claude -p x", "Bash"),
    ("! claude -p x", "Bash"),
    ("{ claude -p x; }", "Bash"),
    ("if claude -p x; then :; fi", "Bash"),
    ("if false; then :; else claude -p x; fi", "Bash"),
    ("if false; then :; elif claude -p x; then :; fi", "Bash"),
    ("while claude -p x; do :; done", "Bash"),
    ("until claude -p x; do :; done", "Bash"),
    ("while true; do claude -p x; done", "Bash"),
    ("echo `claude -p x`", "Bash"),
    ('echo "`codex exec -`"', "Bash"),
    ("python -m pytest 2>&1 | codex exec -", "Bash"),
    ("cat > notes.md <<'EOF'\nit's a note; codex later\nEOF\nclaude -p x", "Bash"),
    ("$env:FOO = 'a b'; claude -p x", "PowerShell"),
    ('& "C:\\Program Files\\codex.exe" exec', "PowerShell"),
    # A PowerShell assignment runs its right-hand command: sitting 017's
    # table, plus `??=` and the operator written against its target.
    ("$response = claude -p x", "PowerShell"),
    ("[string]$r = claude -p x", "PowerShell"),
    ("$a, $b = claude -p x", "PowerShell"),
    ("$r += claude -p x", "PowerShell"),
    ("$env:X = claude -p x", "PowerShell"),
    ("$r ??= codex exec -", "PowerShell"),
    ("$r=claude -p x", "PowerShell"),
]
QUOTED_ALLOWED = [
    ("echo 'pause; claude notes'", "Bash"),
    ('echo "a && claude -p x | codex"', "Bash"),
    ("git commit -m 'stop; codex exec after the window'", "Bash"),
    ('FOO="two words" python -m pytest', "Bash"),
    ("echo hi # ; claude -p x", "Bash"),
    ("cat > handoff.md <<'EOF'\nNext: claude -p review; don't launch\nEOF", "Bash"),
    ("git commit -m \"$(cat <<'EOF'\nPause; claude resumes (later)\nEOF\n)\"", "Bash"),
    ("Write-Output 'it''s; claude'", "PowerShell"),
    ('Write-Output "x`"; claude"', "PowerShell"),
    ("git commit -m @'\nPause; claude's turn is over\n'@", "PowerShell"),
    # A quoted or variable right-hand side is a value, not a command (D-020).
    ("$r = 'claude -p x'", "PowerShell"),
    ('$r = "claude -p x"', "PowerShell"),
    ("$r='claude -p x'", "PowerShell"),
    ("$r = $other", "PowerShell"),
    ("echo a = claude", "PowerShell"),
    ("$x -match 'a=claude'", "PowerShell"),
    ("function f { claude; }", "Bash"),  # a definition runs nothing
]
# Each cause in each shell that has it. The quoted "$(" stops at its unclosed
# double quote, so the bare one carries the unclosed substitution.
UNREADABLE = [
    ("echo 'unbalanced; claude -p x", "Bash"),
    ('echo "unbalanced; claude -p x', "Bash"),
    ("echo $'unbalanced; claude -p x", "Bash"),
    ("echo `claude -p x", "Bash"),
    ('echo "$(claude -p x"', "Bash"),
    ("echo $(claude -p x", "Bash"),
    ("Write-Output 'unbalanced", "PowerShell"),
    ('Write-Output "unbalanced; claude -p x', "PowerShell"),
    ("Write-Output $(claude -p x", "PowerShell"),
    ("git commit -m @'\nno end; claude -p x", "PowerShell"),
    ('git commit -m @"\nno end; claude -p x', "PowerShell"),
]


def _decisions(root, cases):
    return [
        (command, (guard.hook(bash(command, tool=tool), root, env={}) or {}))
        for command, tool in cases
    ]


def test_a_quoted_launch_form_is_denied(root):
    """Implements: TC-665"""
    wrong = [c for c, out in _decisions(root, QUOTED_DENIED) if not denial(out)]
    assert wrong == []


def test_a_quoted_operator_is_not_a_command_boundary(root):
    """Implements: TC-665"""
    wrong = [c for c, out in _decisions(root, QUOTED_ALLOWED) if denial(out)]
    assert wrong == []


def test_an_unreadable_command_line_is_denied_inside_the_window(root, clock):
    """A line the hook cannot read is refused, its reason saying so and
    naming the window's end, rather than read as no launch (decision D-010);
    outside the window it is not read at all.

    Implements: TC-665
    """
    wrong = [
        command
        for command, out in _decisions(root, UNREADABLE)
        if not denial(out)
        or "cannot read" not in denial_reason(out)
        or UNTIL_END not in denial_reason(out)
    ]
    assert wrong == []
    clock(AFTER)
    assert all(not out for _command, out in _decisions(root, UNREADABLE))


def test_the_one_reading_keeps_quoted_text_in_its_word():
    """`kitlib.shell_line.segments`, the hook's one reading of a command
    line: quotes stay inside their word, operators split only unquoted, and
    a substitution's command line is read as a further command.

    Implements: TC-665
    """
    segments = sys.modules["kitlib.shell_line"].segments
    assert segments('FOO="two words" claude -p x') == [
        ["FOO=two words", "claude", "-p", "x"]
    ]
    assert segments("echo 'a; b' && c 2>&1 > out") == [["echo", "a; b"], ["c"]]
    assert segments("x=$(claude -p q)") == [["x=$(claude -p q)"], ["claude", "-p", "q"]]
    assert segments("cat <<EOF\n'; x\nEOF\nnext") == [["cat"], ["next"]]
    assert segments("Write-Output 'it''s'", "powershell") == [["Write-Output", "it's"]]


def test_a_json_array_template_names_its_cli(root):
    """The CLI names are read by the kit's one template reader, so the
    declared JSON-array form names its executable too.

    Implements: TC-665
    """
    (root / "docs" / "agents.toml").write_text(
        AGENTS.replace(
            'cmd_template = "codex exec --model {model}"',
            """cmd_template = '["C:/Tools/gpt runner.exe", "exec"]'""",
        ),
        encoding="utf-8",
    )
    assert guard.model_clis(root) == {"claude", "gpt runner"}


def test_a_subagents_call_is_never_denied(root):
    """A subagent's call of each form the main session is denied, and its
    unreadable line, is never denied, with the guard off or on.

    Implements: TC-665
    """
    calls = DENIED + [bash(command, tool=tool) for command, tool in UNREADABLE]
    for guard_pct in (0, 50):
        write_policy(root, guard_pct=guard_pct)
        denied = [
            call
            for call in calls
            if denial(guard.hook({**call, "agent_id": "a1"}, root, env={}))
        ]
        assert denied == [], guard_pct


def test_with_the_guard_on_the_hooks_still_deny_and_tell_the_close_down(root, tmp_path):
    """The hooks act inside the window at every context-guard dial: with the
    guard on, the lease holder's own launch is denied, naming the window's
    end, and its session start is told the close-down.

    Implements: TC-665
    """
    write_policy(root, guard_pct=50)
    _held(root, tmp_path)
    transcript = str(tmp_path / "coord.jsonl")
    out = guard.hook({**bash("claude -p x"), "transcript_path": transcript}, root, {})
    assert denial(out) and UNTIL_END in denial_reason(out)
    start = guard.hook(ev("SessionStart", transcript_path=transcript), root, env={})
    assert "BLACKOUT WINDOW" in start["hookSpecificOutput"]["additionalContext"]


def test_the_cli_names_come_from_the_route_registry(root):
    """Implements: TC-665"""
    assert guard.model_clis(root) == {"claude", "codex"}
    (root / "docs" / "agents.toml").write_text(
        AGENTS.replace("codex exec", "gpt-runner exec"), encoding="utf-8"
    )
    assert guard.model_clis(root) == {"claude", "gpt-runner"}
    assert denial(guard.hook(bash("gpt-runner exec"), root, env={}))


def test_a_disabled_routes_cli_is_still_denied_inside_the_window(root):
    """The CLI names come from every route row, enabled or not: a route left
    off the enable-list still names its executable, and the hook denies it.

    Implements: TC-665
    """
    (root / "docs" / "agents-enabled").write_text("ANTHROPIC-ROUTE\n", "utf-8")
    assert guard.model_clis(root) == {"claude", "codex"}
    out = guard.hook(bash("codex exec --model m"), root, env={})
    assert denial(out)
    assert "codex" in out["hookSpecificOutput"]["permissionDecisionReason"]


def test_outside_the_window_with_the_guard_off_the_hooks_do_nothing(root, clock):
    """Implements: TC-317"""
    clock(AFTER)
    for payload in DENIED + [ev("SessionStart"), ev("Stop")]:
        assert guard.hook(payload, root, env={}) is None


def test_session_start_and_the_monitored_events_tell_the_close_down(root):
    """The close-down at the session start, then at the first monitored event
    and every twentieth after it (the count written out, not read from the
    guard).

    Implements: TC-665
    """
    start = guard.hook(ev("SessionStart"), root, env={})
    text = start["hookSpecificOutput"]["additionalContext"]
    assert "BLACKOUT WINDOW" in text and "next obligation" in text
    assert "pause point" in text and "end the session" in text
    assert "no relaunch is requested" in text
    assert "wrap-up adjudication of an active claim" in text
    told = [guard.hook(ev("Stop"), root, env={}) for _ in range(41)]
    assert [i for i, t in enumerate(told) if t is not None] == [0, 20, 40]


def test_the_close_down_count_is_kept_per_session_and_per_window(root, clock):
    """Each main session hears the close-down at its own first monitored
    event in a window, whatever another session has heard there, and the
    next window counts afresh.

    Implements: TC-665
    """
    other = "c0c0c0c0-0000-4000-8000-0000000000b2"
    told = [
        guard.hook(ev("Stop"), root, env={}),
        guard.hook(ev("Stop"), root, env={}),
        guard.hook(ev("Stop", session=other), root, env={}),
    ]
    assert [t is not None for t in told] == [True, False, True]
    clock(INSIDE + datetime.timedelta(days=1))  # Tuesday's window
    assert guard.hook(ev("Stop"), root, env={}) is not None


KIT_SETTINGS = (
    Path(guard.__file__).resolve().parent.parent
    / "agent-hooks"
    / "claude.settings.json"
)


def _pre_tool_use_matcher(settings):
    """The matcher of the guard's one PreToolUse group in `settings`."""
    (group,) = guard.guard_hooks.guard_groups(settings)["PreToolUse"]
    return group.get("matcher")


def test_every_denied_launch_reaches_the_pre_tool_use_matcher():
    """Each tool a blackout denial names still runs the guard before its
    call: a full match also matches under an unanchored reading.

    Implements: TC-665
    """
    matcher = _pre_tool_use_matcher(json.loads(KIT_SETTINGS.read_text("utf-8")))
    assert matcher, "the guard's PreToolUse group carries no matcher"
    missed = [
        p["tool_name"] for p in DENIED if not re.fullmatch(matcher, p["tool_name"])
    ]
    assert missed == []


@pytest.mark.parametrize("event", ["PostToolUse", "PostToolUseFailure"])
def test_a_tool_outside_the_matcher_hears_the_close_down_after_the_call(root, event):
    """Inside the window, with the guard off, a tool the matcher leaves out
    is told the close-down at its post-call event, at the reminder cadence,
    and nothing is denied.

    Implements: TC-665
    """
    read = ev(event, tool_name="Read", tool_input={"file_path": "x"})
    told = [guard.hook(read, root, env={}) for _ in range(guard.REMINDER_EVERY + 1)]
    assert [t is not None for t in told] == (
        [True] + [False] * (guard.REMINDER_EVERY - 1) + [True]
    )
    for out in filter(None, told):
        assert "BLACKOUT WINDOW" in out["hookSpecificOutput"]["additionalContext"]
        assert "permissionDecision" not in out["hookSpecificOutput"]


def test_the_window_check_subcommand_exits_nonzero_inside(root, clock, capsys):
    """Implements: TC-318, TC-340, TC-665"""
    assert guard.main(["--root", str(root), "window-check"]) == 1
    assert "blackout window" in capsys.readouterr().err
    clock(AFTER)
    assert guard.main(["--root", str(root), "window-check"]) == 0


# --- the relaunch: neither written nor launched inside the window -----------------


def _held(root, tmp_path):
    hooked_checkout(root)  # the take refuses a checkout without hooks
    transcript = tmp_path / "coord.jsonl"
    transcript.write_text("", encoding="utf-8")
    assert guard.take(root, COORD, str(transcript)) is None
    handoff = tmp_path / "handoff.md"
    handoff.write_text(HANDOFF, encoding="utf-8")
    return handoff


def test_no_relaunch_is_written_inside_the_window(tmp_path, clock):
    """Implements: TC-318, TC-340"""
    root = tmp_path / "repo"
    write_policy(root, guard_pct=50)
    handoff = _held(root, tmp_path)
    refusal = guard.request_relaunch(root, handoff, COORD)
    assert "no relaunch is requested inside it" in refusal
    assert not (guard.lease_dir(root) / "relaunch.json").exists()


@pytest.mark.parametrize("guard_pct", [0, 50])
def test_a_pending_relaunch_at_session_end_inside_the_window_is_cancelled(
    tmp_path, clock, guard_pct
):
    """Implements: TC-318, TC-340"""
    root = tmp_path / "repo"
    write_policy(root, guard_pct=50)
    handoff = _held(root, tmp_path)
    clock(AFTER)
    assert guard.request_relaunch(root, handoff, COORD) is None
    write_policy(root, guard_pct=guard_pct)
    clock(INSIDE)
    launched = []
    out = guard.hook(
        ev("SessionEnd", reason="prompt_input_exit"),
        root,
        env={},
        launch=lambda *a: launched.append(a),
    )
    directory = guard.lease_dir(root)
    assert out is None and launched == []
    assert not (directory / "relaunch.json").exists()
    assert len(list(directory.glob("relaunch.*.cancelled"))) == 1
    events = [
        json.loads(x)
        for x in (directory / "events.jsonl").read_text("utf-8").splitlines()
    ]
    assert events[-1]["event"] == "relaunch-cancelled"
    assert events[-1]["reason"] == "blackout"


def test_reopening_the_same_session_with_both_drains_needs_the_operators_clear(
    tmp_path, clock
):
    """The context latch tripped inside the window (round 035 F2): it is
    recorded, but a new latch and the latched holder's resumed start each get
    the one blackout close-down, never the relaunch request the window
    refuses; after the window the latch still needs the operator's clear.

    Implements: TC-316, TC-318
    """
    root = tmp_path / "repo"
    write_policy(root, guard_pct=50)
    _held(root, tmp_path)
    usage = {"input_tokens": 600, "cache_creation_input_tokens": 0}
    usage.update(cache_read_input_tokens=0, output_tokens=5)
    record = {"parentUuid": None, "isSidechain": False, "uuid": "u-1"}
    record.update(sessionId=COORD, type="assistant")
    record["message"] = {"role": "assistant", "model": "m", "usage": usage}
    transcript = tmp_path / "coord.jsonl"
    transcript.write_text(json.dumps(record) + "\n", encoding="utf-8")  # 60%
    directory = guard.lease_dir(root)
    for event in ("PostToolUse", "SessionStart"):  # a new latch, then a resume
        payload = ev(event, transcript_path=str(transcript), tool_name="Read")
        said = guard.hook(payload, root, env={})["hookSpecificOutput"]
        text = said["additionalContext"]
        assert "request the relaunch" not in text, (event, text)
        assert "BLACKOUT WINDOW" in text and "no relaunch is" in text, (event, text)
        assert guard._load(directory).get("draining"), event
    transcript.write_text("", encoding="utf-8")  # the reopened session's fresh context
    env = {guard.SESSION_ENV: COORD}
    assert "blackout window" in guard.claim_refusal(root, env=env)
    clock(AFTER)  # the blackout drain ends with the clock ...
    assert "drain mode is latched" in guard.claim_refusal(root, env=env)
    assert guard.clear(root, "owner: resume after the window") is None
    assert guard.claim_refusal(root, env=env) is None  # ... the latch by the clear


# --- the pause point ------------------------------------------------------------------


@pytest.mark.parametrize("role", ["REVIEW", "BUILD", "CRITIQUE"])
def test_a_review_next_or_rework_launch_is_refused_for_an_active_claim(root, role):
    """A review, build or critique launch for a work item whose claim is
    active is refused inside the window: an active claim admits only a
    wrap-up adjudication.

    Implements: TC-336
    """
    active_claim(root)
    calls, run = _ran()
    with pytest.raises(svc.BlackoutRefused):
        svc.act(call(root, role, run, wi="WI-7"))
    assert calls == []


def _git(where, *args):
    proc = subprocess.run(
        ["git", "-C", str(where), "-c", "user.name=t", "-c", "user.email=t@t"]
        + ["-c", "core.hooksPath=no-hooks", "-c", "core.autocrlf=false", *args],
        capture_output=True,
        text=True,
    )
    assert proc.returncode == 0, proc.stderr
    return proc.stdout.strip()


@pytest.fixture
def paused_lane(tmp_path, clock):
    """A primary checkout whose trunk holds WI-7's active claim, and the
    lane worktree claimed before the window, whose last finished step (a
    review round asking for rework) is committed: its pause point."""
    primary, lane = tmp_path / "primary", tmp_path / "lane"
    primary.mkdir()
    _git(primary, "init", "-b", "trunk")
    hooks_on(primary)  # every route refuses a checkout without hooks
    active_claim(primary)
    _git(primary, "add", "docs")
    _git(primary, "commit", "-m", "claim: WI-7")
    _git(primary, "worktree", "add", "-b", "wi-7", str(lane))
    review = lane / "docs" / "reviews" / "wi-7" / "001-REVIEW-A-abc1234.md"
    review.parent.mkdir(parents=True)
    review.write_text(
        "- [MAJOR] x.py:1 -> a defect -> fix it -> @builder\n\n"
        "VERDICT: CHANGES-REQUESTED findings=1\n",
        encoding="utf-8",
    )
    _git(lane, "add", "docs")
    _git(lane, "commit", "-m", "WI-7: review round 1")
    write_policy(lane)  # retention off: the wrap-up rule needs no keep
    (lane / "docs" / "agents.toml").write_text(AGENTS, encoding="utf-8")
    (lane / "docs" / "agents-enabled").write_text("ANTHROPIC-ROUTE\n", "utf-8")
    return lane


def test_a_wrap_up_verdict_asking_for_rework_leaves_the_rework_waiting(
    paused_lane, clock, monkeypatch, capsys
):
    """On the coordinator's route inside the window: the lane's committed
    review round is its pause point; the wrap-up dispute adjudication of its
    active claim is admitted and rules the finding FIX; the rework that
    ruling asks for (the builder's subagent, a model CLI, the service's
    BUILD and REVIEW launches) is refused until the window ends, then
    admitted. Writing the handoff that names the obligation is the
    coordinator's prose, not code: the close-down instruction asking for it
    is pinned in test_session_start_and_the_monitored_events_tell_the_close_down.

    Implements: TC-336
    """
    lane = paused_lane
    assert _git(lane, "status", "--porcelain", "--", "docs/reviews") == ""
    service = coadj.session_service
    verdict = lane / "docs" / "reviews" / "wi-7" / "002-ADJUDICATE-abc1234.md"
    launched = []

    def run(argv, root_, timeout, **kw):
        launched.append(argv)
        verdict.write_text("RULING: F1 FIX the defect holds\n", encoding="utf-8")
        return 0, '{"type":"result","is_error":false,"result":"ok"}', False

    monkeypatch.setattr(service, "run_session", run)
    monkeypatch.setattr(service, "cli_version", lambda *a, **k: "")
    monkeypatch.setattr(service.agent_common, "commit_telemetry", lambda *a, **k: None)
    brief = lane / "brief.md"
    brief.write_text("Rule it.\n\nDISPUTE: findings=F1\n", encoding="utf-8")
    argv = ["adjudicate", "--root", str(lane), "--route", "ANTHROPIC-ROUTE"]
    argv += ["--brief-file", str(brief), "--brief", "dispute", "--wi", "WI-7"]
    assert coadj.main(argv + ["--verdict", str(verdict)]) == 0, capsys.readouterr()
    assert len(launched) == 1
    rulings, why = DISPUTE.parse(verdict.read_text(encoding="utf-8"), ["F1"])
    assert why is None and rulings["F1"][0] == "FIX"  # the rework is owed

    assert denial(guard.hook(ev("PreToolUse", tool_name="Agent"), lane, env={}))
    assert denial(guard.hook(bash("codex exec --model m -"), lane, env={}))
    calls, run_next = _ran()
    for role in ("BUILD", "REVIEW"):
        with pytest.raises(service.BlackoutRefused):
            service.act(call(lane, role, run_next, wi="WI-7"))
    assert calls == []
    clock(AFTER)
    service.act(call(lane, "BUILD", run_next, wi="WI-7"))
    assert len(calls) == 1


# --- retention across the window ---------------------------------------------------


@pytest.fixture
def retained(root, retained_runners, monkeypatch, tmp_path):
    token = tmp_path / "token"
    token.write_text("canary-token", encoding="utf-8")
    monkeypatch.setenv("AGENT_CLAUDE_TOKEN_FILE", str(token))
    write_policy(root, reset_pct=50)
    cfg = keep.keep_config(root)
    rows = svc.agent_route.load_registry(root / "docs" / "agents.toml")[0]
    prepared = svc.prepare_launch(root, rows["ANTHROPIC-ROUTE"])
    return cfg, prepared


def epoch(dt):
    return dt.replace(tzinfo=datetime.timezone.utc).timestamp()


def seed(root, last_used, state="active", **extra):
    record = {
        "family": "ANTHROPIC",
        "route_id": "ANTHROPIC-ROUTE",
        "account": "",  # the ambient entry's record (WI-798)
        "session_id": "S1",
        "generation": 1,
        "governing_hash": "",
        "cli_version": "",
        "state": state,
        "reset_reason": "",
        "judged": ["WI-9"],
    }
    if last_used is not None:
        record["last_used_epoch"] = epoch(last_used)
    record.update(extra)
    with keep.store_lock(root):
        keep.store_save(root, record)


def first_keep(root, cfg, prepared, rows=None):
    return keep.keep_for(
        root,
        cfg,
        role="ADJUDICATE",
        brief="disposition",
        family="ANTHROPIC",
        route_id="ANTHROPIC-ROUTE",
        wi="WI-7",
        rows=rows,
        lease_wait=0,
        prepared=prepared,
    )


def state(root):
    return keep.store_load(root, "ANTHROPIC", "ANTHROPIC-ROUTE")


@pytest.mark.parametrize(
    "last_used, retired",
    [
        (MON.replace(hour=18, minute=30), True),  # the wrap-up ended inside
        (END, False),  # exactly at its end
        (MON.replace(hour=19, minute=5), False),  # after it
        (None, True),  # no last-use time
    ],
)
def test_the_first_keep_call_after_a_window_retires_by_the_predicate(
    root, clock, retained, last_used, retired
):
    """Implements: TC-267, TC-341"""
    cfg, prepared = retained
    seed(root, last_used)
    clock(AFTER)
    kept = first_keep(root, cfg, prepared)
    assert (kept.session_id == "") is retired
    assert (state(root)["reset_reason"] == "blackout") is retired


def test_a_draining_sessions_chain_does_not_survive_the_window(root, clock, retained):
    """Implements: TC-267, TC-341"""
    cfg, prepared = retained
    seed(root, MON.replace(hour=11), state="draining", reset_reason="crest")
    rows = {"WI-9": {"Status": "active", "SafetyClass": "", "Predecessors": ""}}
    clock(AFTER)
    kept = first_keep(root, cfg, prepared, rows=rows)
    assert kept.session_id == "" and state(root)["reset_reason"] == "blackout"


def test_the_blackout_retirement_comes_before_the_same_artifact_and_drain_rules(
    root, clock, retained
):
    """At the first keep after a window, a session last used before its end
    retires for the blackout, before the same-artifact guard or a changed
    governing input could retire or drain it.

    Implements: TC-267
    """
    import dataclasses

    cfg, prepared = retained
    guarded = dataclasses.replace(cfg, reset_on_same_artifact=True)
    seed(root, MON.replace(hour=18, minute=30), judged=["WI-7"], governing_hash="old")
    clock(AFTER)
    kept = first_keep(root, guarded, prepared)
    assert kept.session_id == "" and state(root)["reset_reason"] == "blackout"


def test_a_wrap_up_inside_the_window_resumes_the_retained_session(
    root, clock, retained
):
    """Implements: TC-267, TC-341"""
    cfg, prepared = retained
    seed(root, MON.replace(hour=11))  # used before this window, after Friday's
    kept = first_keep(root, cfg, prepared)  # inside: the wrap-up
    assert kept.session_id == "S1"


def test_no_keep_warm_ping_fires_inside_the_window(root, clock, retained):
    """Implements: TC-267, TC-341"""
    cfg, prepared = retained
    seed(root, MON.replace(hour=11))
    ping, reason = keep.take_warm_lease(
        root,
        cfg,
        now=epoch(INSIDE),
        work_pending=True,
        holder="keep-warm:x",
        prepare=lambda route_id, account: (prepared, ""),
    )
    assert (ping, reason) == (None, None)
    assert "lease" not in state(root)


def _wrap_up_across_the_end(root, cfg, prepared, clock, mp):
    """A wrap-up admitted at 18:59 whose call is still running at 19:01, when
    the dispatcher's real keep-warm tick runs; it is bookkept at 19:03. The
    window's clock and the store's clock are one. Returns the tick's lines and
    the record the tick left."""
    now = {}

    def set_now(dt):
        now["t"] = dt
        clock(dt)

    fake = SimpleNamespace(time=lambda: epoch(now["t"]), monotonic=lambda: 0.0)
    for module in (keep, svc.session_keep):  # the test's copy and the service's
        mp.setattr(module, "time", fake)
    mp.setattr(svc, "_now", lambda: now["t"].strftime("%Y-%m-%dT%H:%M:%SZ"))
    set_now(MON.replace(hour=18, minute=59))
    active_claim(root)
    rows = svc.agent_route.load_registry(root / "docs" / "agents.toml")[0]
    warmer = svc.KeepWarmer(
        root,
        cfg,
        rows,
        entries=["ANTHROPIC-ROUTE"],
        runner=None,
        clock=fake.time,
        dirty=lambda: False,
    )
    seen = {}

    def run(argv, root_, timeout, **kw):
        set_now(MON.replace(hour=19, minute=1))  # the call is still running
        seen["lines"] = warmer.tick(work_pending=True)
        seen["record"] = state(root)
        set_now(MON.replace(hour=19, minute=3))  # and completes
        return 0, '{"type":"result","result":"ok","session_id":"S1"}', False

    kept = first_keep(root, cfg, prepared)
    assert kept.session_id == "S1"
    svc.act(svc.Call(root=root, role="ADJUDICATE", runner=run, wi="WI-7", keep=kept))
    assert warmer.thread is None  # no ping started
    set_now(MON.replace(hour=19, minute=10))
    return seen["lines"], seen["record"]


def test_a_keep_warm_tick_first_after_the_window_retires_and_never_refreshes(
    root, clock, retained
):
    """Implements: TC-267, TC-341"""
    cfg, prepared = retained
    seed(root, MON.replace(hour=11))
    # A tick meeting a session another call's live lease holds leaves it to
    # that call: the call's own last use (19:03) decides at the next keep.
    with pytest.MonkeyPatch.context() as mp:
        lines, during = _wrap_up_across_the_end(root, cfg, prepared, clock, mp)
        assert len(lines) == 1 and "the session is leased to" in lines[0]
        assert during["state"] == "active" and during["reset_reason"] == ""
        assert first_keep(root, cfg, prepared).session_id == "S1"
    clock(INSIDE)  # an unleased stale record, on the real store clock
    seed(root, MON.replace(hour=11))
    before = state(root)["last_used_epoch"]
    clock(AFTER)
    ping, reason = keep.take_warm_lease(
        root,
        cfg,
        now=epoch(AFTER),
        work_pending=True,
        holder="keep-warm:x",
        prepare=lambda route_id, account: (prepared, ""),
    )
    assert ping is None and reason is None
    after = state(root)
    assert after["state"] == "retired" and after["reset_reason"] == "blackout"
    assert after["last_used_epoch"] == before


# --- dev-setup's sign-in reading (part C, in-process) --------------------------------


def test_the_sign_in_reading_is_off_while_retention_is_off(root, capsys):
    """Implements: TC-344, TC-365"""
    args = coadj._parser().parse_args(["signin", "--root", str(root), "--retained"])
    assert coadj.signin(args) == 0
    assert capsys.readouterr().out.strip() == "signin [-] retained: off"


# The adjudicator's declared token account (WI-798): the reading is its
# token file's, named by its `token_file_variable`, never a family's.
ADJUDICATOR = (
    '\n[account.ADJUDICATOR]\ncli = "claude"\nnotes = "test"\n'
    'token_file_variable = "AGENT_CLAUDE_TOKEN_FILE"\n'
)


def test_the_sign_in_reading_names_signed_in_and_missing(root, monkeypatch, capsys):
    """Implements: TC-344"""
    write_policy(root, reset_pct=55)
    (root / "docs" / "agents.toml").write_text(AGENTS + ADJUDICATOR, encoding="utf-8")
    entry = "ANTHROPIC-ROUTE@ADJUDICATOR"
    (root / "docs" / "agents-enabled").write_text(entry + "\n", encoding="utf-8")
    variable = "AGENT_CLAUDE_TOKEN_FILE"
    monkeypatch.delenv(variable, raising=False)
    argv = ["signin", "--root", str(root), "--retained", "--route", entry]
    args = coadj._parser().parse_args(argv)
    coadj.signin(args)
    lines = capsys.readouterr().out.splitlines()
    assert lines == [
        "signin [ADJUDICATOR] token: missing",
        "signin [ADJUDICATOR]: token_file_variable " + variable,
    ]
    token = root / "token"
    token.write_text("t", encoding="utf-8")
    monkeypatch.setenv(variable, str(token))
    coadj.signin(args)
    assert capsys.readouterr().out.splitlines()[0] == (
        "signin [ADJUDICATOR] token: signed-in"
    )


# --- the hooks opt-in (part D, in-process) --------------------------------------------


GUARD_GROUP = {
    "hooks": [
        {
            "type": "command",
            "command": 'python "${CLAUDE_PROJECT_DIR}/scripts/coordinator_guard.py" hook',
        }
    ]
}


def example(tmp_path):
    path = tmp_path / "settings.json.example"
    path.write_text(
        json.dumps(
            {
                "hooks": {
                    "PreToolUse": [
                        {"matcher": "Task|Agent", "hooks": [{"command": "gate"}]},
                        GUARD_GROUP,
                    ],
                    "SessionEnd": [GUARD_GROUP],
                }
            }
        ),
        encoding="utf-8",
    )
    return path


def _guard_cli(root, source, *extra):
    return guard.main(["--root", str(root), "hooks", "--example", str(source), *extra])


def _never_asked(prompt):
    raise AssertionError("asked: " + prompt)


def test_a_user_command_beside_the_guards_reads_occupied_and_nothing_is_written(
    tmp_path, capsys
):
    """The slot is never shared: a user command beside the guard's in one
    group, and a user command that merely names the guard's file, make the
    guard events occupied. The install is never asked, writes nothing, and
    the report exits 1 naming the commands; the committed settings are left
    alone.

    Implements: TC-345
    """
    root = tmp_path / "repo"
    local = root / ".claude" / "settings.local.json"
    local.parent.mkdir(parents=True)
    stale = dict(GUARD_GROUP["hooks"][0])
    user = {"type": "command", "command": "echo user-audit-notification"}
    lint = {
        "type": "command",
        "command": "ruff check project-trajectory/scripts/coordinator_guard.py",
    }
    mixed = {"matcher": "Bash", "hooks": [stale, user, lint]}
    mine = {
        "hooks": {"PreToolUse": [{"hooks": [{"command": "mine"}]}, mixed]},
        "x": 1,
    }
    local.write_text(json.dumps(mine), encoding="utf-8")
    before = local.read_bytes()
    shared = root / ".claude" / "settings.json"
    shared.write_text('{"hooks": {}}', encoding="utf-8")
    source = example(tmp_path)
    reading = guard.guard_hooks.hooks_state(root, source)
    assert reading.word == "occupied"
    text = "\n".join(reading.problems)
    assert "echo user-audit-notification" in text
    assert "ruff check project-trajectory/scripts/coordinator_guard.py" in text
    refusal = guard.guard_hooks.consent_install(root, source, _never_asked)
    assert isinstance(refusal, str) and "settings.local.json" in refusal
    assert "echo user-audit-notification" in refusal
    assert local.read_bytes() == before
    capsys.readouterr()
    assert _guard_cli(root, source) == 1
    out = capsys.readouterr()
    assert out.out.strip() == "occupied"
    assert "echo user-audit-notification" in out.err
    assert "move those hooks to another settings file" in out.err
    assert local.read_bytes() == before
    assert shared.read_text(encoding="utf-8") == '{"hooks": {}}'


def _second_group(settings):
    settings["hooks"]["SessionEnd"].append({"hooks": [{"command": "echo mine"}]})
    return json.dumps(settings)


def _missing_event(settings):
    del settings["hooks"]["SessionEnd"]
    return json.dumps(settings)


def _null_event(settings):
    settings["hooks"]["PreToolUse"] = None
    return json.dumps(settings)


OCCUPIED = {
    "a second group": (_second_group, ("SessionEnd", "2 hook groups", "echo mine")),
    "a missing event": (_missing_event, ("SessionEnd", "missing")),
    "an unparseable file": (lambda _: "{not json", ("does not parse",)),
    "a null document": (lambda _: "null", ("not a JSON object",)),
    "a null event": (_null_event, ("PreToolUse", "not a list")),
}


@pytest.mark.parametrize("route", ["consent_install", "cli"])
@pytest.mark.parametrize("shape", list(OCCUPIED))
def test_each_occupied_shape_refuses_and_writes_nothing(tmp_path, capsys, shape, route):
    """A second group on a guard event, a guard event missing while the
    others are installed, and a file that does not parse: each refuses at
    the install and at the report, names what is in the way, and leaves the
    file byte for byte as it was.

    Implements: TC-345
    """
    root = tmp_path / "repo"
    local = root / ".claude" / "settings.local.json"
    local.parent.mkdir(parents=True)
    source = example(tmp_path)
    installed = {"hooks": {"PreToolUse": [GUARD_GROUP], "SessionEnd": [GUARD_GROUP]}}
    make, named = OCCUPIED[shape]
    local.write_text(make(json.loads(json.dumps(installed))), encoding="utf-8")
    before = local.read_bytes()
    if route == "consent_install":
        text = guard.guard_hooks.consent_install(root, source, _never_asked)
        assert isinstance(text, str), text
    else:
        assert _guard_cli(root, source) == 1
        text = capsys.readouterr().err
    assert "settings.local.json" in text
    assert all(part in text for part in named), text
    assert local.read_bytes() == before


def test_a_settings_file_that_cannot_be_read_reads_occupied_and_nothing_is_written(
    tmp_path, capsys
):
    """A machine-local settings path that cannot be read (a directory stands
    where the file goes) reads occupied, named, as one that does not parse
    does: the install is never asked and writes nothing, and the report
    prints occupied and exits 1 naming the file.

    Implements: TC-345
    """
    root = tmp_path / "repo"
    local = root / ".claude" / "settings.local.json"
    local.mkdir(parents=True)
    source = example(tmp_path)
    reading = guard.guard_hooks.hooks_state(root, source)
    assert reading.word == "occupied", reading
    assert any("settings.local.json" in problem for problem in reading.problems)
    refusal = guard.guard_hooks.consent_install(root, source, _never_asked)
    assert isinstance(refusal, str) and "settings.local.json" in refusal
    assert _guard_cli(root, source) == 1
    out = capsys.readouterr()
    assert out.out.strip() == "occupied"
    assert "settings.local.json" in out.err
    assert local.is_dir() and not any(local.iterdir())


def test_the_hook_opt_in_with_no_guard_hooks_changes_nothing(tmp_path, capsys):
    """Implements: TC-345"""
    # the take refuses a checkout without hooks
    root = hooked_checkout(tmp_path / "repo")
    source = tmp_path / "plain.example"
    source.write_text('{"hooks": {"Stop": [{"hooks": [{"command": "x"}]}]}}', "utf-8")
    assert _guard_cli(root, source) == 0
    assert capsys.readouterr().out.strip() == "none"
    assert not (root / ".claude").exists()
    assert guard.take(root, COORD) is None
    assert guard._load(guard.lease_dir(root))["holder"] == COORD


def test_the_hooks_command_refuses_enable(tmp_path):
    """There is no re-enable path: the report's parser refuses `--enable`.

    Implements: TC-345
    """
    with pytest.raises(SystemExit) as raised:
        _guard_cli(tmp_path, example(tmp_path), "--enable")
    assert raised.value.code == 2


def _yes(prompt):
    assert "Write the coordinator's Claude Code hooks" in prompt
    return "y"


ABSENT = {
    "no file": None,
    "an empty object": {},
    "other keys and events": {
        "permissions": {"allow": ["Bash(git status)"]},
        "hooks": {"Notification": [{"hooks": [{"command": "notify-me"}]}]},
    },
}
GUARD_EVENTS = {
    "SessionStart",
    "UserPromptSubmit",
    "PreToolUse",
    "PostToolUse",
    "PostToolUseFailure",
    "Stop",
    "PreCompact",
    "SessionEnd",
}


def _kit_example(tmp_path):
    source = tmp_path / "settings.json.example"
    kit = Path(guard.__file__).resolve().parent.parent / "agent-hooks"
    source.write_bytes((kit / "claude.settings.json").read_bytes())
    return source


@pytest.mark.parametrize("before", list(ABSENT))
def test_an_absent_install_binds_every_group_and_keeps_other_keys(tmp_path, before):
    """From absent, a yes writes each guard event one group, bound to this
    interpreter; every other key and event is kept, and the reading is on.

    Implements: TC-345
    """
    root = tmp_path / "repo"
    local = root / ".claude" / "settings.local.json"
    if ABSENT[before] is not None:
        local.parent.mkdir(parents=True)
        local.write_text(json.dumps(ABSENT[before]), encoding="utf-8")
    source = _kit_example(tmp_path)
    reading = guard.guard_hooks.consent_install(root, source, _yes)
    assert reading.word == "on", reading
    settings = json.loads(local.read_text(encoding="utf-8"))
    hooks = settings["hooks"]
    assert GUARD_EVENTS <= set(hooks)
    bound = '"{}" '.format(Path(sys.executable).as_posix())
    for event in GUARD_EVENTS:
        ((entry,),) = [group["hooks"] for group in hooks[event]]
        assert entry["command"].startswith(bound), entry
    kept = ABSENT[before] or {}
    assert settings.get("permissions") == kept.get("permissions")
    notification = kept.get("hooks", {}).get("Notification")
    assert hooks.get("Notification") == notification
    assert not (root / ".claude" / "settings.json").exists()


@pytest.mark.parametrize("before", ["no file", "permissions only"])
def test_the_consented_install_writes_the_pre_tool_use_matcher(tmp_path, before):
    """Settings holding no guard group take the example's PreToolUse matcher
    from a yes, and the post-call groups stay unmatched.

    Implements: TC-345
    """
    root = tmp_path / "repo"
    local = root / ".claude" / "settings.local.json"
    if before == "permissions only":
        local.parent.mkdir(parents=True)
        local.write_text(json.dumps({"permissions": {"allow": []}}), encoding="utf-8")
    source = _kit_example(tmp_path)
    reading = guard.guard_hooks.consent_install(root, source, _yes)
    assert reading.word == "on", reading
    written = json.loads(local.read_text(encoding="utf-8"))
    wanted = _pre_tool_use_matcher(json.loads(source.read_text(encoding="utf-8")))
    assert wanted and _pre_tool_use_matcher(written) == wanted
    for event in ("PostToolUse", "PostToolUseFailure"):
        (group,) = guard.guard_hooks.guard_groups(written)[event]
        assert "matcher" not in group, (event, group)


@pytest.mark.parametrize("answer", ["n", "", "eof"])
def test_a_declined_or_empty_or_eof_answer_writes_nothing_and_asks_again(
    tmp_path, answer
):
    """Implements: TC-345"""
    root = tmp_path / "repo"
    root.mkdir()
    source = _kit_example(tmp_path)
    asked = []

    def ask(prompt):
        asked.append(prompt)
        if answer == "eof":
            raise EOFError
        return answer

    for _ in range(2):
        reading = guard.guard_hooks.consent_install(root, source, ask)
        assert reading.word == "absent", reading
    assert len(asked) == 2
    assert not (root / ".claude").exists()


def test_the_hooks_offer_exits_0_after_a_yes_or_a_no_and_1_without_a_terminal(
    tmp_path, monkeypatch, capsys
):
    """At absent, the guard's own offer run from its command line: with no
    terminal it refuses naming the consent step, exit 1, and writes nothing;
    after a no it writes nothing and prints only its skip line, exit 0; after
    a yes whose install does not read on it refuses naming the file and the
    fix, exit 1; after a yes whose re-read is on it prints nothing, exit 0.

    Implements: TC-345
    """
    root = tmp_path / "repo"
    local = root / ".claude" / "settings.local.json"
    source = _kit_example(tmp_path)
    monkeypatch.setattr(guard, "_terminal_ask", lambda: None)
    assert _guard_cli(root, source, "--offer") == 1
    out = capsys.readouterr()
    assert out.out == ""
    assert out.err.startswith("coordinator guard: "), out.err
    assert "settings.local.json" in out.err and "dev-setup at a terminal" in out.err
    assert not local.exists()
    monkeypatch.setattr(guard, "_terminal_ask", lambda: lambda prompt: "n")
    assert _guard_cli(root, source, "--offer") == 0
    assert capsys.readouterr().out == guard.SKIPPED + "\n"
    assert not local.exists()

    def partial(path, text):
        Path(path).parent.mkdir(parents=True, exist_ok=True)
        Path(path).write_text(text[: len(text) // 2], encoding="utf-8")

    monkeypatch.setattr(guard, "_terminal_ask", lambda: _yes)
    with monkeypatch.context() as patched:
        patched.setattr(guard.guard_hooks, "write_atomic", partial)
        assert _guard_cli(root, source, "--offer") == 1
    err = capsys.readouterr().err
    for part in ("settings.local.json", "did not read on", "move or repair that file"):
        assert part in err, err
    local.unlink()
    assert _guard_cli(root, source, "--offer") == 0
    assert capsys.readouterr().out == ""
    assert guard.guard_hooks.hooks_state(root, source).word == "on"


@pytest.mark.parametrize("bound", [True, False])
def test_an_on_file_is_left_byte_for_byte_and_nothing_is_asked(tmp_path, bound):
    """A file already holding the guard's groups, by name, whether bound to
    an interpreter path or run by the example's bare `python`, reads on and
    is never rewritten or asked about.

    Implements: TC-345
    """
    root = tmp_path / "repo"
    source = _kit_example(tmp_path)
    local = root / ".claude" / "settings.local.json"
    if bound:
        assert guard.guard_hooks.consent_install(root, source, _yes).word == "on"
    else:
        local.parent.mkdir(parents=True)
        example_settings = json.loads(source.read_text(encoding="utf-8"))
        groups = guard.guard_hooks.guard_groups(example_settings)
        local.write_text(json.dumps({"hooks": groups}), encoding="utf-8")
    before = local.read_bytes()
    assert guard.guard_hooks.consent_install(root, source, _never_asked).word == "on"
    assert guard.guard_hooks.install_hooks(root, source).word == "on"
    assert local.read_bytes() == before
