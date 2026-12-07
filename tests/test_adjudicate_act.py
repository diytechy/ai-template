"""The act a committed verdict authorizes, and the bless mark it reads (WI-912).

A sitting ends at its committed verdict; its act is a later adjudicator turn
taken from that verdict (revision 32 of the review-churn plan, Q1). These
tests pin the two pieces that turn reads: the amendment verdict's bless mark
(`kitlib.verdict.blessed_rows`, Q2) and the act assembler
(`scripts/adjudicate_act.py`), which derives from the verdict and the lane's
committed tree every act still owed, refuses every input that authorizes none,
and never returns a partial brief.

Each fixture is a real git repository: the derivation reads the verdict, its
binding, the registries, their recorded copies and the dial at a revision, so
an in-memory fake would test a reader the module does not have. The cases
that build one live in `test_adjudicate_act_git.py` (WI-1039), in
`tests/conftest.py` `SLOW_MODULES`, which imports the builders below; the
pure cases here are the family's in-process pin in the smoke tier.
"""

import inspect
import shlex
import subprocess

import pytest
from conftest import (
    SCRIPTS,
    env_gate_skipif,
    hooks_on,
    load_script,
    pin_autocrlf,
    set_process_key,
)

act = load_script("adjudicate_act")
acceptance_record = load_script("acceptance_record")
landing_rules = load_script("landing_rules")
baseline_snapshot = load_script("baseline_snapshot")
from kitlib import sitting as ksitting  # noqa: E402  (scripts/ is on the path)
from kitlib import verdict as kverdict  # noqa: E402

pytestmark = [env_gate_skipif("git"), pytest.mark.smoke]

VERDICT = "docs/reviews/wi-301/001-ADJUDICATE-abc1234.md"
WI = "WI-301"
SRS = "docs/requirements/system-requirements.csv"
LLRS = "docs/requirements/low-level-requirements.csv"
TCS = "docs/test/test-cases.csv"
LLR_REL = "docs/requirements/low-level-requirements.toml"
TC_REL = "docs/test/test-cases.toml"

SPINE_SRS = (
    "SR-ID,Title,SN-Refs,Requirement,Rationale,AcceptanceCriteria,Priority,"
    "Verification,Status,Phase,Area\n"
    "SR-001,Adds,SN-001,The system shall add two numbers.,arithmetic is the "
    "demo,the sum is right,Must,Test,Accepted,P1,core\n"
)
SPINE_LLRS = (
    "LLR-ID,SR-Refs,Title,Module,CodeSymbol,Detail,TestRefs,Status,Component,Phase\n"
    "LLR-001,SR-001,add impl,src/demo.py,add,add() returns a + b.,TC-001,"
    "Accepted,,P1\n"
)
SPINE_TCS = (
    "TC-ID,Verifies,Level,Method,Tier,Expected,Automated,Evidence,Status,Phase\n"
    'TC-001,LLR-001,unit,run pytest,fast,"add(2, 2) == 4",yes,'
    "tests/test_demo.py::test_add,Accepted,P1\n"
)
NEW_LLR = (
    "LLR-002,SR-001,sub impl,src/demo.py,sub,sub() returns a - b.,TC-002,Drafted,,P1\n"
)
NEW_TC = (
    'TC-002,LLR-002,unit,run pytest,fast,"sub(4, 2) == 2",yes,'
    "tests/test_demo.py::test_sub,Drafted,P1\n"
)


def _git(repo, *args):
    proc = subprocess.run(
        ["git", "-C", str(repo)] + list(args),
        capture_output=True,
        text=True,
        stdin=subprocess.DEVNULL,
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr
    return proc.stdout.strip()


def _write(repo, rel, text):
    path = repo / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


def _append(repo, rel, text):
    _write(repo, rel, (repo / rel).read_text(encoding="utf-8") + text)


def _replace(repo, rel, old, new):
    text = (repo / rel).read_text(encoding="utf-8")
    assert old in text, old
    _write(repo, rel, text.replace(old, new))


def _commit(repo, message):
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", message)


def _repo(tmp_path, dial="DevStg-Needs"):
    """A spine of three Accepted rows, its recorded copy seeded, and a dial
    that releases (by default) every spine rung, all committed."""
    repo = tmp_path / "repo"
    repo.mkdir()
    _git(repo, "init", "-q")
    hooks_on(repo)  # every route refuses a checkout without hooks
    pin_autocrlf(repo)
    _git(repo, "config", "user.email", "loop@example.com")
    _git(repo, "config", "user.name", "Loop Test")
    _write(repo, ".gitignore", "out/\n")
    _write(repo, SRS, SPINE_SRS)
    _write(repo, LLRS, SPINE_LLRS)
    _write(repo, TCS, SPINE_TCS)
    set_process_key(repo, "authority", "operator_accepts_through", dial)
    baseline_snapshot.copy_live(repo, seed=True)
    _commit(repo, "seed the spine and its record")
    return repo


def _amend(repo):
    """Move the accepted text of SR-001 and LLR-001, Status left put."""
    _replace(repo, SRS, "add two numbers.", "add two integers.")
    _replace(repo, LLRS, "add() returns a + b.", "add() returns the sum a + b.")
    _commit(repo, "amend SR-001 and LLR-001")


def _draft(repo):
    """Add a Drafted LLR and a Drafted TC under the accepted SR."""
    _append(repo, LLRS, NEW_LLR)
    _append(repo, TCS, NEW_TC)
    _commit(repo, "draft LLR-002 and TC-002")


def _judged_identities(repo, text):
    """`{row id: digest}` of each row an amendment verdict text rules, as
    committed at HEAD: the identities the route binds from the brief that
    showed those rows. A row absent at HEAD (a retirement) has no text."""
    out = {}
    part = ksitting.own_section(text, "amendment", "VERDICT") or text
    for rid in kverdict.row_rulings(part, "amendment"):
        tier = act._tier(rid)
        row = acceptance_record.rows_at(repo, "HEAD", *tier).get(rid) if tier else None
        if row is not None:
            out[rid] = acceptance_record.accepted_text_digest(tier[0], tier[1], row)
    return out


def _verdict(repo, text, brief, kinds=None, outcome="recorded", commit=True, bind=True):
    """The verdict and the binding a route writes beside it, recording the
    identity of each row an amendment part rules unless `bind` is False (a
    binding written before the identity existed)."""
    _write(repo, VERDICT, text)
    ids = _judged_identities(repo, text) if bind and brief != "first-acceptance" else {}
    binding = ksitting.render_requested(
        brief, kinds or (brief,), outcome, identities=ids or None
    )
    _write(repo, ksitting.requested_path(VERDICT), binding)
    if commit:
        _commit(repo, "the verdict\n\nWI: {}".format(WI))


AMENDMENT_CLARITY = (
    "- [CLARITY] SR-001 Requirement -> add -> add -> same\n\nVERDICT: CLARITY rows=1\n"
)
FIRST_ACCEPTANCE_MIXED = (
    "- [ACCEPT] LLR-002 -> sub -> chain holds -> ready\n"
    "- [RETURN] TC-002 -> sub -> no evidence -> not ready\n\n"
    "OUTCOME: RETURN rows=2\n"
)
COMBINED = (
    "## amendment\n\n"
    "- [CLARITY] SR-001 Requirement -> add -> add -> same\n\n"
    "VERDICT: CLARITY rows=1\n\n"
    "## first-acceptance\n\n"
    "- [ACCEPT] LLR-002 -> sub -> chain holds -> ready\n\n"
    "OUTCOME: ACCEPT rows=1\n\n"
    "SITTING: JUDGED kinds=amendment;first-acceptance\n"
)
COMBINED_KINDS = ("amendment", "first-acceptance")


def _take_amendment_act(repo, ids):
    baseline_snapshot.copy_live(repo, reaccepts=frozenset(ids))
    _commit(repo, "re-accept {}\n\nWI: {}".format(",".join(ids), WI))


def _take_acceptance_act(repo, ids, registries):
    for rid in ids:
        rel = {"SR": SRS, "LLR": LLRS, "TC": TCS}[rid.split("-")[0]]
        text = (repo / rel).read_text(encoding="utf-8")
        line = next(ln for ln in text.splitlines() if ln.startswith(rid + ","))
        _replace(repo, rel, line, line.replace(",Drafted,", ",Accepted,"))
    baseline_snapshot.copy_live(
        repo, accepts=baseline_snapshot.parse_accepts(registries)
    )
    _commit(repo, "accept {}\n\nWI: {}".format(",".join(ids), WI))


# --- the bless mark (Q2) ---------------------------------------------------


def test_a_MEANING_BLESS_row_reads_MEANING_and_blessed():
    """Implements: TC-368"""
    text = "- [MEANING+BLESS] SR-001 Requirement -> a -> b -> differs\n"
    assert kverdict.row_rulings(text, "amendment") == {"SR-001": "MEANING"}
    assert kverdict.verdict_rulings(text) == {"SR-001": "MEANING"}
    assert kverdict.blessed_rows(text) == frozenset({"SR-001"})


def test_an_unmarked_MEANING_row_is_not_blessed():
    """Implements: TC-368"""
    text = "- [MEANING] SR-001 Requirement -> a -> b -> differs\n"
    assert kverdict.row_rulings(text, "amendment") == {"SR-001": "MEANING"}
    assert kverdict.blessed_rows(text) == frozenset()


def test_a_row_tagged_both_ways_is_not_blessed():
    """Implements: TC-368"""
    for other in ("MEANING", "CLARITY"):
        text = (
            "- [MEANING+BLESS] SR-001 Requirement -> a -> b -> differs\n"
            "- [{}] SR-001 Rationale -> a -> b -> why\n".format(other)
        )
        assert kverdict.row_rulings(text, "amendment") == {"SR-001": "MEANING"}
        assert kverdict.blessed_rows(text) == frozenset(), other


def _parsed(text, brief):
    """`text` read through the one reader of a recorded verdict."""
    binding = ksitting.render_requested(brief, (brief,), "recorded")
    return ksitting.recorded(text, binding)


def test_judged_rows_admits_an_amendment_MEANING_row_only_with_its_bless_mark():
    """Implements: TC-368"""
    amendment = _parsed(
        "- [MEANING] SR-001 Requirement -> a -> b -> differs\n"
        "- [MEANING+BLESS] SR-002 Requirement -> a -> b -> differs\n"
        "- [CLARITY] SR-003 Requirement -> a -> a -> same\n"
        "- [MEANING+BLESS] SR-004 Requirement -> a -> b -> differs\n"
        "- [CLARITY] SR-004 Rationale -> a -> a -> why\n"
        "- [MEANING+BLESS] SR-005 Requirement -> a -> b -> differs\n"
        "- [MEANING] SR-005 Rationale -> a -> b -> why\n\n"
        "VERDICT: MEANING rows=5\n",
        "amendment",
    )
    assert ksitting.judged_rows(amendment) == {
        ("amendment", "SR-002"),
        ("amendment", "SR-003"),
    }
    first = _parsed(
        "- [ACCEPT] LLR-002 -> sub -> chain holds -> ready\n"
        "- [RETURN] TC-002 -> sub -> no evidence -> not ready\n\n"
        "OUTCOME: RETURN rows=2\n",
        "first-acceptance",
    )
    assert ksitting.judged_rows(first) == {("first-acceptance", "LLR-002")}


def test_the_bless_mark_has_one_reader_shared_by_the_merge_and_the_act():
    """Implements: TC-368"""
    holders = {
        p.relative_to(SCRIPTS).as_posix()
        for p in SCRIPTS.rglob("*.py")
        if "__pycache__" not in p.parts
        and "blessed_rows" in p.read_text(encoding="utf-8")
    }
    assert holders == {"kitlib/verdict.py", "kitlib/sitting.py"}, holders
    assert "blessed" not in inspect.signature(act._arm).parameters
    assert "judged_rows" in ksitting.__all__


# --- the assembler's refusals (the Trust section's inputs) -------------------


def _absent(repo):
    pass


def _uncommitted(repo):
    _verdict(repo, AMENDMENT_CLARITY, "amendment", commit=False)


def _unbound(repo):
    _write(repo, VERDICT, AMENDMENT_CLARITY)
    _commit(repo, "a verdict with no binding")


def _pending(repo):
    _verdict(repo, AMENDMENT_CLARITY, "amendment", outcome="pending")


def _failed(repo):
    _verdict(repo, AMENDMENT_CLARITY, "amendment", outcome="failed")


def _malformed(repo):
    _verdict(repo, "- [CLARITY] SR-001 Requirement -> a\n", "amendment")


def _done_when(repo):
    _verdict(repo, "DONE-WHEN: CLARITY changes=1 digest=sha256:00\n", "done-when")


def _disposition(repo):
    _verdict(repo, "VERDICT: ACCEPT\n", "disposition")


# --- what each ruling authorizes ------------------------------------------


# --- a held CLARITY act is bound to the text its verdict judged ------------
#
# The binding beside an amendment verdict records each judged row's
# accepted-text digest; on a held rung the act is owed only while the
# committed row still has that digest.

SR_REL = "docs/requirements/system-requirements.toml"


def _sr_digest(repo):
    """SR-001's accepted-text digest as committed at HEAD."""
    digest = acceptance_record.accepted_text_digest
    row = acceptance_record.rows_at(repo, "HEAD", SR_REL, "SR-ID")["SR-001"]
    return digest(SR_REL, "SR-ID", row)


def _bound_verdict(repo, identities):
    """The amendment verdict ruling SR-001 CLARITY, and the binding a route
    writes beside it recording `identities`, committed."""
    render = ksitting.render_requested
    _write(repo, VERDICT, AMENDMENT_CLARITY)
    binding = render("amendment", ("amendment",), "recorded", identities=identities)
    _write(repo, ksitting.requested_path(VERDICT), binding)
    _commit(repo, "the verdict\n\nWI: {}".format(WI))


# A routed link (here SR-001's `SN-Refs`) is in the identity a verdict binds:
# an act naming the row records the link with its accepted text, so a link
# moved after the verdict is text no sitting judged (WI-1069).


def _move_link(repo):
    _replace(repo, SRS, "SR-001,Adds,SN-001,", "SR-001,Adds,SN-001;SN-002,")
    _commit(repo, "re-point SR-001's needs after its verdict")


def _claim_lines(repo):
    """The lane rule's lines for the HEAD commit against its parent."""
    held_status = load_script("held_status")
    head = _git(repo, "rev-parse", "HEAD")
    parent = _git(repo, "rev-parse", "HEAD~1")
    lines = held_status.held_acceptance_lines(repo, [parent], head, "DevStg-Release")
    return [line for line in lines if "SR-001" in line]


# --- order, re-runs and the committed tree --------------------------------


def _combined_repo(tmp_path):
    repo = _repo(tmp_path)
    _replace(repo, SRS, "add two numbers.", "add two integers.")
    _append(repo, LLRS, NEW_LLR)
    _commit(repo, "amend SR-001, draft LLR-002")
    _verdict(repo, COMBINED, "combined", COMBINED_KINDS)
    return repo


def _shell_command_count(line):
    """How many commands a POSIX shell reads `line` as: `shlex` with
    `punctuation_chars` yields an unquoted `;` as its own token and keeps a
    quoted one inside its string."""
    lex = shlex.shlex(line, posix=True, punctuation_chars=True)
    lex.whitespace_split = True
    return sum(1 for token in lex if token == ";") + 1


# --- a retired row (WI-912, the S3 Re-runs partition) ----------------------

RETIRE_COMBINED = (
    "## amendment\n\n"
    "- [CLARITY] TC-001 Status -> Accepted -> (deleted) -> retirement\n\n"
    "VERDICT: CLARITY rows=1\n\n"
    "## first-acceptance\n\n"
    "- [ACCEPT] TC-002 -> sub -> chain holds -> ready\n\n"
    "OUTCOME: ACCEPT rows=1\n\n"
    "SITTING: JUDGED kinds=amendment;first-acceptance\n"
)


def _retire(repo, draft=True):
    """Delete the Accepted TC-001 from its live registry and, by default,
    draft TC-002 in the same registry, committed."""
    text = (repo / TCS).read_text(encoding="utf-8")
    kept = [ln for ln in text.splitlines() if not ln.startswith("TC-001,")]
    _write(repo, TCS, "\n".join(kept) + "\n")
    if draft:
        _append(repo, TCS, NEW_TC.replace("LLR-002", "LLR-001"))
    _commit(repo, "retire TC-001")


# --- refusals no other case reaches -----------------------------------------


# --- the arm each ruling owes follows the held-rung policy's one home -------


def test_each_rows_act_arm_follows_the_adjudication_action_policy_on_every_rung():
    """Implements: TC-368"""
    # Every (held, ruling) pair the verdict grammar admits: the assembler's arm
    # is read from `intake.adjudication_action`, so a change there moves both
    # together. The bless mark is not the arm's: it is read with the verdict
    # text, through `kitlib.sitting.judged_rows`, below.
    intake = load_script("intake")
    rulings = {
        word
        for kind in ("amendment", "first-acceptance")
        for word in kverdict.ROW_RULINGS[kind][0].values()
    }
    assert rulings == {"MEANING", "CLARITY", "ACCEPT", "RETURN"}
    for held in (True, False):
        for ruling in sorted(rulings):
            policy = intake.adjudication_action(held, ruling)
            arm = act._arm(ruling, held)
            case = (held, ruling, policy, arm)
            if ruling == "RETURN" or policy == "recommend":
                assert arm is None, case
            elif ruling == "ACCEPT":
                assert arm == "accept", case
            else:
                assert arm == "reaccept", case
    # With and without the bless mark, on each rung: only a marked MEANING row
    # is re-accepted, and only where the rung is released.
    parts = _parsed(
        "- [MEANING] SR-001 Requirement -> a -> b -> differs\n"
        "- [MEANING+BLESS] LLR-001 Detail -> a -> b -> differs\n"
        "- [CLARITY] TC-001 Method -> a -> a -> same\n\n"
        "VERDICT: MEANING rows=3\n",
        "amendment",
    )
    assert act._authorized(parts, "DevStg-Needs") == [
        ("reaccept", "LLR-001", False),
        ("reaccept", "TC-001", False),
    ]
    assert act._authorized(parts, "DevStg-Release") == [("reaccept", "TC-001", True)]


# --- a flip whose parent stays unaccepted waits (WI-1059) -------------------
#
# WI-1057's act listed LLR-406's flip while its parent SR-251 was returned,
# and the commit hook's parent-first step refused the act taken as listed. A
# first-acceptance flip whose parent the act leaves unaccepted now WAITS: the
# brief names it with each parent it waits on and does not list it, it stays
# owed, and the same verdict's act lists it once the parent is accepted.

SR_DRAFT = (
    "SR-002,Subtracts,SN-001,The system shall subtract two numbers.,arithmetic "
    "is the demo,the difference is right,Must,Test,Drafted,P1,core\n"
)
LLR_UNDER_DRAFT = (
    "LLR-003,SR-002,diff impl,src/demo.py,diff,diff() returns a - b.,TC-003,"
    "Drafted,,P1\n"
)
TC_UNDER_DRAFT = (
    'TC-003,SR-002; LLR-003,unit,run pytest,fast,"diff(4, 2) == 2",yes,'
    "tests/test_demo.py::test_diff,Drafted,P1\n"
)
# The returned parent's verdict: LLR-002 (under the accepted SR-001) and
# LLR-003 (under the returned SR-002) are accepted.
WAITING = (
    "- [ACCEPT] LLR-002 -> sub -> chain holds -> ready\n"
    "- [ACCEPT] LLR-003 -> diff -> chain of SR-002 -> ready\n"
    "- [RETURN] SR-002 -> subtract -> no evidence -> not ready\n\n"
    "OUTCOME: RETURN rows=3\n"
)
# WI-1057's shape: the child accepted, its parent returned, nothing else.
ONLY_WAITING = (
    "- [ACCEPT] LLR-003 -> diff -> chain of SR-002 -> ready\n"
    "- [RETURN] SR-002 -> subtract -> no evidence -> not ready\n\n"
    "OUTCOME: RETURN rows=2\n"
)
LLR_003_WAITS = "LLR-003 ({}) waiting on SR-002 (Drafted)".format(LLR_REL)


def _returned_parent(tmp_path, tc=False):
    """`_repo` with LLR-002 drafted under the accepted SR-001, and SR-002
    drafted with LLR-003 under it (and, when `tc`, TC-003 verifying both),
    committed."""
    repo = _repo(tmp_path)
    _append(repo, SRS, SR_DRAFT)
    _append(repo, LLRS, NEW_LLR + LLR_UNDER_DRAFT)
    if tc:
        _append(repo, TCS, TC_UNDER_DRAFT)
    _commit(repo, "draft SR-002 and its children")
    return repo


def _take_listed(repo, acts, values):
    """Take the first-acceptance act exactly as listed."""
    accepts = acts["first-acceptance"]["accepts"]
    ids = [rid for rel in sorted(accepts) for rid in accepts[rel]]
    _take_acceptance_act(repo, ids, values["registries"])


#: The design registry with a `Parent` column: LLR-002 under the accepted
#: SR-001, LLR-003 Drafted under it, and LLR-004 a child naming LLR-003.
LLRS_WITH_PARENT = (
    "LLR-ID,SR-Refs,Title,Module,CodeSymbol,Detail,TestRefs,Status,Component,"
    "Phase,Parent\n"
    "LLR-001,SR-001,add impl,src/demo.py,add,add() returns a + b.,TC-001,"
    "Accepted,,P1,\n"
    "LLR-002,SR-001,sub impl,src/demo.py,sub,sub() returns a - b.,TC-002,"
    "Drafted,,P1,\n"
    "LLR-003,SR-001,diff impl,src/demo.py,diff,diff() returns a - b.,TC-003,"
    "Drafted,,P1,\n"
    "LLR-004,,neg impl,src/demo.py,neg,neg() returns -a.,TC-004,Drafted,,P1,"
    "LLR-003\n"
)
# The child design row's verdict: LLR-002 and the child LLR-004 accepted,
# LLR-004's parent design row LLR-003 returned.
CHILD_WAITING = (
    "- [ACCEPT] LLR-002 -> sub -> chain holds -> ready\n"
    "- [ACCEPT] LLR-004 -> neg -> chain of LLR-003 -> ready\n"
    "- [RETURN] LLR-003 -> diff -> no evidence -> not ready\n\n"
    "OUTCOME: RETURN rows=3\n"
)


def test_the_wait_is_read_from_the_parent_first_rules_one_predicate():
    """Implements: TC-368"""
    # The hold asks the commit hook's own question, over the hook's own rows:
    # no second statement of the rule's edges in the act assembler.
    source = inspect.getsource(act)
    assert "kspine.parent_first_findings(" in source
    assert "landing_rules.parent_first_tiers(" in source
    for edge in ("PARENT_EDGES", '"SR-Refs"', '"Parent"', '"Verifies"', '"SN-Refs"'):
        assert edge not in source, edge
