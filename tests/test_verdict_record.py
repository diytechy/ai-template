"""The verdict record (OI-76): tree identity, the round evidence, the trailer,
and the `adjudication_review` dial.

WHAT THIS MODULE IS FOR. The ruling of 2026-08-31 replaced a hand-authored
rollup and a commit-TIME comparison with two things a test can actually pin: a
verdict is EVIDENCE a logged reviewer session produced, and it counts only while
it NAMES the tree it judged. Both halves are failure-shaped — a rule that only
ever answers "yes" on the happy path is not a rule — so every case below is
asserted alongside its opposite:

  * the identity ignores record paths AND notices work paths;
  * a round from a logged reviewer session counts AND an implementer-authored
    file in the same directory does not (the plan's finding K);
  * a verdict that names this tree clears the gate AND one that named an
    earlier tree does not;
  * the `Review-Verdict:` trailer is a CROSS-CHECK, so one that contradicts the
    rounds refuses — the trailer alone never clears anything;
  * the dial's three values, and the case the whole row exists for: an
    adjudication lane merging with NO verdict file anywhere.

Implements: TC-205
"""

import sys
import types

import pytest
from conftest import SCRIPTS, load_script
from integrate_fixtures import (
    T_BASE,
    T_CODE,
    T_LATER,
    _commit,
    _git,
    _rev,
    claim_lane,
    git_repo,
    write_spec,
)

if str(SCRIPTS) not in sys.path:  # the kit's script-sibling import idiom
    sys.path.insert(0, str(SCRIPTS))

from kitlib import station as ks  # noqa: E402
from kitlib import verdict as kv  # noqa: E402

ac = load_script("agent_common")
integ = load_script("integrate")
score = load_script("score_reviews")

APPROVE = "# Review A\n\nModel: test/reviewer\n\nVERDICT: APPROVE findings=0\n"
CHANGES = (
    "# Review A\n\nModel: test/reviewer\n\n"
    "- [MAJOR] src/widget.py:1 -> wrong -> fix it -> @owner\n\n"
    "VERDICT: CHANGES-REQUESTED findings=1\n"
)

LOG = "# agent-loop session log\n# session: {ordinal:03d}\n# train: {train}\n# phase: {phase}\n# outcome: COMMITTED\n"
# What the loop's log adds for a REVIEW session it MINTED (WI-884): the scope
# it routed the round under, and the service's empty retained-session column.
SCOPE = "# review-scope: {kind} {base}..{sha}\n# session-gen: {gen}\n"


# --- 1. the identity, as a pure fold -----------------------------------------


def _listing(*paths):
    """Raw, split `git ls-tree -r -z` entries — `fold_listing`'s input."""
    return [
        "100644 blob {:040x}\t{}".format(i, p).encode() for i, p in enumerate(paths, 1)
    ]


def test_the_identity_ignores_every_record_path():
    """Implements: TC-205"""
    # The three record directories are the process writing about ITSELF. If a
    # round file, a log fragment or a session log could change the identity,
    # the very act of recording a verdict would invalidate it — which is
    # precisely the double-identical-round defect measured on WI-547.
    work = _listing("src/widget.py")
    with_records = work + _listing(
        "docs/reviews/wi-401/003-REVIEW-A-abc1234.md",
        "docs/log.d/WI-401-widget.md",
        "docs/iteration/wi-401-003-20260101-000000.log",
    )
    assert kv.fold_listing(work) == kv.fold_listing(with_records)


def test_the_identity_notices_work_and_notices_docs_work():
    """Implements: TC-205"""
    # The other answer, without which the test above would pass on a fold that
    # ignored everything. `docs/work/` is IN the identity deliberately (WI-378
    # measured the price): a spec's safety_class, needs and Deliverable are the
    # claims a verdict is ABOUT, and letting them move unseen after an APPROVE
    # is the case the exclusion would have bought.
    base = _listing("src/widget.py", "docs/work/active/wi-401/WI-401-widget.md")
    changed_code = [entry.replace(b"00001", b"00009") for entry in base]
    changed_spec = [entry.replace(b"00002", b"00009") for entry in base]
    assert kv.fold_listing(base) != kv.fold_listing(changed_code)
    assert kv.fold_listing(base) != kv.fold_listing(changed_spec), (
        "the spec's own blob MOVING is what `docs/work/` being in the identity "
        "means; the dropped-entry assertion below is a weaker claim a fold that "
        "merely counted entries would also satisfy"
    )
    assert kv.fold_listing(base) != kv.fold_listing(_listing("src/widget.py"))


def test_a_record_path_is_excluded_whatever_characters_it_holds(tmp_path):
    """Implements: TC-205"""
    # ROUND 007, FINDING 3, driven through git rather than asserted about it.
    # Without `-z`, git QUOTES a path holding a non-ASCII character
    # (`"docs/log.d/WI-401-café.md"`), the leading quote defeats every
    # RECORD_PREFIXES test, and one accented log fragment silently stales every
    # governing verdict on the branch — the exact class the exclusion exists to
    # prevent. The identity must not move when such a file lands.
    root = git_repo(tmp_path)
    (root / "src").mkdir(exist_ok=True)
    (root / "src" / "widget.py").write_text(
        "VALUE = 1\n", encoding="utf-8", newline="\n"
    )
    _commit(root, "feat: the widget", when=T_CODE)
    before = kv.tree_identity(root, "HEAD")

    frag = root / "docs" / "log.d" / "WI-401-café.md"
    frag.parent.mkdir(parents=True, exist_ok=True)
    frag.write_text("## 2026-01-01 — café\n", encoding="utf-8", newline="\n")
    _commit(root, "log: an accented fragment", when=T_LATER)
    assert "\\303" in _git(root, "ls-tree", "-r", "HEAD"), (
        "the fixture must actually reproduce git's quoting, or it proves nothing"
    )
    assert kv.tree_identity(root, "HEAD") == before

    # ...and the other answer: an accented WORK path still moves it.
    (root / "src" / "café.py").write_text("VALUE = 2\n", encoding="utf-8", newline="\n")
    _commit(root, "feat: an accented module", when=T_LATER + 100)
    assert kv.tree_identity(root, "HEAD") != before


def test_distinct_invalid_utf8_work_paths_have_distinct_identities(monkeypatch):
    """Implements: TC-205"""
    # ROUND 019: replacement-decoding the complete NUL stream made one blob at
    # byte-distinct work paths look identical, so a R100 rename could leave a
    # stale APPROVE governing. Drive the exact collision without asking a
    # Windows filesystem to represent POSIX's arbitrary filename bytes.
    meta = b"100644 blob 078e25798f331e5d407065dc9c0725f8ad166332d\t"
    listings = {"before": meta + b"src/\x80\0", "after": meta + b"src/\x81\0"}
    assert listings["before"].decode(errors="replace") == listings["after"].decode(
        errors="replace"
    ), "the fixture must reproduce the replacement-decoding collision"
    monkeypatch.setattr(kv, "git_bytes", lambda _root, args: listings[args[-1]])

    assert kv.tree_identity("unused", "before") != kv.tree_identity("unused", "after")


# --- 2. the trailer grammar ---------------------------------------------------


def test_the_trailer_round_trips_and_the_last_one_governs():
    """Implements: TC-205"""
    tree = "a" * 64
    line = kv.format_trailer("APPROVE", 2, tree)
    assert line == "Review-Verdict: APPROVE rounds=2 tree=" + tree
    # A rework commit that QUOTES the round it answers must not have the
    # quotation read as its own trailer; the kit's convention puts a
    # commit's own trailers last.
    quoted = (
        "rework\n\nanswering Review-Verdict: APPROVE rounds=1 tree={}\n\n{}".format(
            "b" * 64, kv.format_trailer("CHANGES-REQUESTED", 3, tree)
        )
    )
    assert kv.parse_trailer(quoted) == ("CHANGES-REQUESTED", 3, tree)


@pytest.mark.parametrize(
    "line",
    [
        "Review-Verdict: MAYBE rounds=1 tree=" + "a" * 64,  # not in the enum
        "Review-Verdict: APPROVE rounds=1 tree=" + "a" * 40,  # a git tree sha
        "Review-Verdict: APPROVE tree=" + "a" * 64,  # no round count
    ],
)
def test_a_malformed_trailer_is_no_trailer(line):
    """Implements: TC-205"""
    # Fail to PARSE rather than parse to something. An unrecognized verdict word
    # arriving downstream as a third outcome is a state nobody wrote a rule for.
    assert kv.parse_trailer("subject\n\n" + line) is None


def test_round_and_session_names_parse_including_the_relaxed_tag():
    """Implements: TC-205"""
    assert kv.round_file("docs/reviews/wi-401/003-REVIEW-A-abc1234.md") == (
        "wi-401",
        3,
        "REVIEW-A",
        "abc1234",
    )
    # C5 records a relaxed-heterogeneity draw in the NAME; it is still a round.
    assert kv.round_file("docs/reviews/wi-401/007-REVIEW-B-abc1234-relaxed.md") == (
        "wi-401",
        7,
        "REVIEW-B",
        "abc1234",
    )
    # The pre-train flat layout has no train directory.
    assert kv.round_file("docs/reviews/003-REVIEW-A-abc1234.md") == (
        "",
        3,
        "REVIEW-A",
        "abc1234",
    )
    # The hand-authored rollup is NOT a round file — it names no reviewed sha,
    # which is exactly why it could never be bound to a tree.
    assert kv.round_file("docs/reviews/WI-401-REVIEW-A.md") is None
    assert kv.session_log("docs/iteration/wi-401-003-20260101-000000.log") == (
        "wi-401",
        3,
    )


def test_round_count_counts_cycles_not_reviewers():
    """Implements: TC-205"""
    entries = [
        ("REVIEW-A", 3, "CHANGES-REQUESTED"),
        ("REVIEW-B", 4, "CHANGES-REQUESTED"),
        ("REVIEW-A", 5, "APPROVE"),
        ("REVIEW-B", 6, "APPROVE"),
    ]
    assert kv.round_count(entries[:2]) == 1
    assert kv.round_count(entries) == 2


# --- 3. the gate over round evidence ------------------------------------------


def rounds_repo(tmp_path, policy="1"):
    """A trunk with the review dial on, and `wi-401` carrying one code commit.

    The TRUNK is left checked out, as it is when the station runs: the gate
    resolves the branch's own commits against `merge-base(HEAD, branch)`, and a
    fixture sitting on the branch would hand it an empty range."""
    root = git_repo(tmp_path)
    docs = root / "docs"
    docs.mkdir(exist_ok=True)
    (docs / "review-policy").write_text(policy + "\n", encoding="utf-8", newline="\n")
    _commit(root, "declare the review policy", when=T_BASE)
    # The trunk's CLAIM commit, which the gate binds a full-lane round to.
    claim_lane(root, "wi-401", when=T_BASE)
    _git(root, "checkout", "-q", "-b", "wi-401")
    (root / "src").mkdir(exist_ok=True)
    (root / "src" / "widget.py").write_text(
        "VALUE = 1\n", encoding="utf-8", newline="\n"
    )
    _commit(root, "feat: the widget", when=T_CODE)
    _git(root, "checkout", "-q", "main")
    return root


def claim(root):
    """The lane's claim commit, found independently of the reader under test:
    the newest first-parent commit of `wi-401` carrying the claim subject, or
    None for a lane with no claim."""
    subject = "claim: WI-401 -> active/wi-401 (bookkeeping)"
    out = _git(root, "log", "--first-parent", "--format=%H%x09%s", "wi-401")
    hits = [ln.split("	")[0] for ln in out.splitlines() if ln.endswith(subject)]
    return hits[0] if hits else None


def add_round(
    root,
    ordinal,
    text=APPROVE,
    session_phase=None,
    round_phase="REVIEW-A",
    when=T_LATER,
    extra_phases=(),
    extra_files=(),
    kind="full",
    base=None,
    gen="",
    reviewed=True,
):
    """Commit one round on `wi-401` in the loop's own two steps: the reviewer's
    verdict file, named for the code HEAD it read, in the session's commit; then
    the coordinator's session log, recording that session's exact commit range
    in its `# commits:` header, in a telemetry commit of its own.

    `extra_phases` writes FURTHER round files into the same commit behind the
    same single session log — the shape a session that names its own second
    phase produces, which is what the log-owns-the-phase join must refuse.
    `extra_files` commits further paths in the SESSION's own commit - a review
    session writing outside its verdict, which the merge ladder must refuse.

    WI-884: the log records the round's scope, by default the FULL lane from
    the claim base (`base`) to the reviewed head, from a session the service
    minted (`gen` empty); `kind="narrow"` is an iteration round. The verdict
    opens `Reviewed: <full sha>` unless `reviewed` is False; a string
    `reviewed` is the opener's own template (`{}` the full sha), for an opener
    the filing check must refuse."""
    _git(root, "checkout", "-q", "wi-401")
    before = _rev(root, "wi-401")
    sha = (before or "")[:7]
    if reviewed:
        opener = reviewed if isinstance(reviewed, str) else "Reviewed: {}\n\n"
        text = opener.format(before) + text
    rnd = (
        root
        / "docs"
        / "reviews"
        / "wi-401"
        / "{:03d}-{}-{}.md".format(ordinal, round_phase, sha)
    )
    rnd.parent.mkdir(parents=True, exist_ok=True)
    rnd.write_text(text, encoding="utf-8", newline="\n")
    for phase in extra_phases:
        (rnd.parent / "{:03d}-{}-{}.md".format(ordinal, phase, sha)).write_text(
            text, encoding="utf-8", newline="\n"
        )
    for rel in extra_files:
        (root / rel).parent.mkdir(parents=True, exist_ok=True)
        (root / rel).write_text("a reviewer's edit\n", encoding="utf-8", newline="\n")
    _commit(root, "review: round {}".format(ordinal), when=when)
    log = (
        root
        / "docs"
        / "iteration"
        / "wi-401-{:03d}-20260101-000000.log".format(ordinal)
    )
    log.parent.mkdir(parents=True, exist_ok=True)
    log.write_text(
        LOG.format(
            ordinal=ordinal,
            train="wi-401",
            phase=session_phase or round_phase,
        )
        + "# commits: {}..{}\n".format(before, _rev(root, "wi-401"))
        + SCOPE.format(kind=kind, base=base or claim(root), sha=before, gen=gen),
        encoding="utf-8",
        newline="\n",
    )
    _commit(root, "telemetry: session wi-401-{:03d}".format(ordinal), when=when + 1)
    _git(root, "checkout", "-q", "main")
    return sha


def test_a_logged_reviewer_round_naming_this_tree_clears_the_gate(tmp_path):
    """Implements: TC-205"""
    # The whole point of the row: no hand-authored rollup exists anywhere, and
    # the branch merges anyway. Before this, `docs/reviews/WI-401-REVIEW-A.md`
    # was required and nothing in the kit wrote it, so every mechanized lane
    # stopped at an operator.
    root = rounds_repo(tmp_path)
    add_round(root, 3)
    assert not (root / "docs" / "reviews" / "WI-401-REVIEW-A.md").exists()
    assert integ._verdict_gate(root, "wi-401", {"WI-401": "merged"}) is None


def test_policy_two_requires_both_independent_verdicts(tmp_path):
    """Implements: TC-205"""
    root = rounds_repo(tmp_path, policy="2")
    add_round(root, 3)

    refusal = integ._verdict_gate(root, "wi-401", {"WI-401": "merged"})
    assert refusal is not None
    assert "not an APPROVE" in refusal and "REVIEW-B" in refusal

    add_round(root, 4, round_phase="REVIEW-B", when=T_LATER + 100)
    assert integ._verdict_gate(root, "wi-401", {"WI-401": "merged"}) is None


def test_a_half_drawn_round_owes_its_missing_phase_and_only_that(tmp_path):
    """Implements: TC-205"""
    # THE WEDGE the round-022 fix opened, driven from both sides. Making the
    # gate demand every declared phase left the loop's derivation still reading
    # "any entry at this tree means the round was served" — and the phase queue
    # is in-memory, so a run that died between REVIEW-A and REVIEW-B left
    # exactly that state: nothing scheduled, and a merge refused for a phase
    # nobody would ever draw. The two readers must agree on what is outstanding.
    al = _al()
    root = rounds_repo(tmp_path, policy="2")
    # The train's WI trailer is what makes the lane BUILT; without it nothing is
    # owed for a reason that has nothing to do with the verdict.
    _git(root, "checkout", "-q", "wi-401")
    (root / "src" / "widget.py").write_text(
        "VALUE = 2\n", encoding="utf-8", newline="\n"
    )
    _commit(root, "WI-401: close\n\nWI: WI-401", when=T_CODE + 50)
    _git(root, "checkout", "-q", "main")
    add_round(root, 3)  # REVIEW-A served; the run dies before REVIEW-B
    _git(root, "checkout", "-q", "wi-401")
    base = _rev(root, "main")
    worker = {"train": "wi-401", "assigned": ["WI-401"], "base": base, "rework": ""}
    worker["claim"] = claim(root)
    assert al.review_owed_by_evidence(root, worker, 1) == [], (
        "the fixture must be a lane the POLICY-1 reader considers served, or "
        "the policy-2 answer below proves nothing about the declared count"
    )

    # ONLY the missing phase: redrawing the served REVIEW-A would re-run a
    # reviewer that already spoke at this identity, and a dissent redrawn to an
    # APPROVE is what `_round_refusal` escalates as a reroll-until-green.
    assert al.review_owed_by_evidence(root, worker, 2) == ["REVIEW-B"]
    _git(root, "checkout", "-q", "main")
    assert integ._verdict_gate(root, "wi-401", {"WI-401": "merged"}) is not None

    add_round(root, 4, round_phase="REVIEW-B", when=T_LATER + 100)
    _git(root, "checkout", "-q", "wi-401")
    assert al.review_owed_by_evidence(root, worker, 2) == []
    _git(root, "checkout", "-q", "main")
    assert integ._verdict_gate(root, "wi-401", {"WI-401": "merged"}) is None


def test_the_declared_phase_span_is_read_the_same_length_by_both_readers():
    """Implements: TC-205"""
    # The pure half: a policy the gate and the scheduler slice to different
    # lengths is a lane that draws what cannot clear, or refuses what will
    # never be drawn. Includes the values neither caller can reach today — a
    # bare `REVIEW_PHASES[:required]` answers -1 with ("REVIEW-A",), slicing
    # from the END, and an over-dialled 5 with a phase no reviewer is routed to.
    assert kv.declared_phases(0) == []
    assert kv.declared_phases(1) == ["REVIEW-A"]
    assert kv.declared_phases(2) == ["REVIEW-A", "REVIEW-B"]
    assert kv.declared_phases(5) == ["REVIEW-A", "REVIEW-B"]
    assert kv.declared_phases(-1) == []

    # phases_owed asks whether a phase was drawn WITH A VERDICT, so a dissent
    # is served (the gate refuses it; redrawing it is a reroll). An invalid
    # round file is no verdict of either kind (WI-884's Trust ruling): it is
    # owed again AND it is a non-approval at the gate, and as the phase's
    # LATEST word no older APPROVE at the same tree stands in for it.
    unparseable = [("REVIEW-A", 3, None)]
    assert kv.phases_owed(unparseable, 2) == ["REVIEW-A", "REVIEW-B"]
    assert kv.phases_owed([("REVIEW-A", 3, "CHANGES-REQUESTED")], 1) == []
    latest, _flipped = score.latest_phase_verdicts(unparseable, 2)
    assert latest.get("REVIEW-A") == "" and latest.get("REVIEW-B") == "", (
        "a drawn-but-mangled phase must still be a non-approval at the gate"
    )
    over_an_approve = [("REVIEW-A", 3, "APPROVE"), ("REVIEW-A", 5, None)]
    assert kv.phases_owed(over_an_approve, 1) == ["REVIEW-A"]
    latest, _flipped = score.latest_phase_verdicts(over_an_approve, 1)
    assert latest["REVIEW-A"] == "", "no fallback to the older APPROVE"
    assert kv.phases_owed([], 2) == ["REVIEW-A", "REVIEW-B"]
    assert kv.phases_owed([("REVIEW-A", 3, "APPROVE")], 1) == []


def test_an_implementer_authored_file_in_the_review_path_is_not_a_round(tmp_path):
    """Implements: TC-205"""
    # THE PLAN'S FINDING K, closed. A BUILD session on WI-538 really did write
    # `010-REVIEW-A-e26ab03.md` — an implementer authoring its own approval.
    # Harmless while the gate ignored round files; a counted round under a naive
    # compile. The join is to the COORDINATOR's committed session log, which the
    # session cannot write for itself.
    root = rounds_repo(tmp_path)
    add_round(root, 3, session_phase="BUILD")
    refusal = integ._verdict_gate(root, "wi-401", {"WI-401": "merged"})
    assert refusal is not None
    assert "no fresh full-lane review round" in refusal


def test_one_session_cannot_serve_a_phase_its_log_does_not_declare(tmp_path):
    """Implements: TC-205"""
    # THE CROSS-PHASE CLASS, sibling of the implementer-authored round above and
    # not reached by it: the file's session log DOES declare a review phase, so
    # the provenance join is satisfied — it just declares a DIFFERENT one. While
    # the round's phase came from its own FILENAME, one logged REVIEW-A session
    # could name a `REVIEW-B` file beside its own and clear a policy-2 gate on a
    # single reviewer, which is the entire content of the declared count.
    root = rounds_repo(tmp_path, policy="2")
    sha = add_round(root, 3, extra_phases=["REVIEW-B"])
    listed = integ.ac.git(root, "ls-tree", "-r", "--name-only", "wi-401", "docs")[1]
    assert "docs/reviews/wi-401/003-REVIEW-B-{}.md".format(sha) in listed, (
        "the fixture must really commit both files behind one session log"
    )
    assert listed.count("docs/iteration/wi-401-003-") == 1, "one session log"

    # The evidence carries the LOG's phase for both files, so the second one
    # adds no independent verdict and REVIEW-B is still outstanding.
    base = _rev(root, "main")
    want = kv.governing_identity(root, "wi-401")
    entries = kv.branch_entries(root, "wi-401", base, want, score.parse_verdict)
    assert {phase for phase, _o, _v in entries} == {"REVIEW-A"}
    assert kv.phases_owed(entries, 2) == ["REVIEW-B"]

    refusal = integ._verdict_gate(root, "wi-401", {"WI-401": "merged"})
    assert refusal is not None and "REVIEW-B" in refusal

    # ...and a REVIEW-B whose OWN session log declares it clears the gate, so
    # the rule is a phase binding and not a ban on the second file.
    add_round(root, 4, round_phase="REVIEW-B", when=T_LATER + 100)
    assert integ._verdict_gate(root, "wi-401", {"WI-401": "merged"}) is None


def test_two_logs_at_one_key_declaring_two_phases_serve_no_round(tmp_path):
    """Implements: TC-205"""
    # THE OTHER SIDE OF THE JOIN, and the one no fixture reached: the file's
    # phase comes from the LOG, so a key whose logs disagree has no phase to
    # give and `logged_rounds` yields nothing rather than letting the last log
    # scanned win. A relaxed guard reads a REVIEW-B session log that never
    # judged this round as the round's own phase.
    root = rounds_repo(tmp_path)
    sha = add_round(root, 3)
    base = _rev(root, "main")
    want = kv.governing_identity(root, "wi-401")
    served = kv.branch_entries(root, "wi-401", base, want, score.parse_verdict)
    assert {phase for phase, _o, _v in served} == {"REVIEW-A"}, (
        "the single-log arm beside it: one log, one phase, one round"
    )
    assert integ._verdict_gate(root, "wi-401", {"WI-401": "merged"}) is None

    # A SECOND session log at the same (train, ordinal), declaring the other
    # review phase — a record path, so it cannot move the tree under judgement.
    _git(root, "checkout", "-q", "wi-401")
    (root / "docs" / "iteration" / "wi-401-003-20260101-010000.log").write_text(
        LOG.format(ordinal=3, train="wi-401", phase="REVIEW-B"),
        encoding="utf-8",
        newline="\n",
    )
    _commit(root, "telemetry: a second session at ordinal 003", when=T_LATER + 100)
    _git(root, "checkout", "-q", "main")

    listed = integ.ac.git(root, "ls-tree", "-r", "--name-only", "wi-401", "docs")[1]
    assert listed.count("docs/iteration/wi-401-003-") == 2, (
        "the fixture must really commit TWO logs at one key"
    )
    assert "docs/reviews/wi-401/003-REVIEW-A-{}.md".format(sha) in listed, (
        "and the round file must still be there, so an empty answer below is "
        "the ambiguity rule and not an empty scan"
    )
    assert kv.governing_identity(root, "wi-401") == want, "record-only commit"

    assert kv.branch_entries(root, "wi-401", base, want, score.parse_verdict) == []
    refusal = integ._verdict_gate(root, "wi-401", {"WI-401": "merged"})
    assert refusal is not None
    assert "no fresh full-lane review round" in refusal


def test_a_round_that_judged_an_earlier_tree_does_not_count(tmp_path):
    """Implements: TC-205"""
    # Identity, not ordering: the round is the LATEST thing on the branch by
    # commit time and still does not count, because the tree it named is gone.
    root = rounds_repo(tmp_path)
    add_round(root, 3)
    _git(root, "checkout", "-q", "wi-401")
    (root / "src" / "widget.py").write_text(
        "VALUE = 2\n", encoding="utf-8", newline="\n"
    )
    _commit(root, "feat: rework after the round", when=T_LATER + 100)
    _git(root, "checkout", "-q", "main")
    refusal = integ._verdict_gate(root, "wi-401", {"WI-401": "merged"})
    assert refusal is not None
    assert "no fresh full-lane review round" in refusal


def test_a_record_only_commit_after_the_round_leaves_it_governing(tmp_path):
    """Implements: TC-205"""
    # The other answer to the test above, and the defect it retires: the loop's
    # own telemetry, the scoreboard and a log fragment all land AFTER a round
    # and none of them changed the work. Under the retired time comparison each
    # one re-owed a round; under identity they cannot.
    root = rounds_repo(tmp_path)
    add_round(root, 3)
    _git(root, "checkout", "-q", "wi-401")
    frag = root / "docs" / "log.d" / "WI-401-widget.md"
    frag.parent.mkdir(parents=True, exist_ok=True)
    frag.write_text("## 2026-01-01 — widget\n", encoding="utf-8", newline="\n")
    (root / "docs" / "reviews" / "wi-401" / "scoreboard.txt").write_text(
        "rounds 1\n", encoding="utf-8", newline="\n"
    )
    _commit(root, "telemetry: session 004 review scoreboard", when=T_LATER + 100)
    _git(root, "checkout", "-q", "main")
    assert integ._verdict_gate(root, "wi-401", {"WI-401": "merged"}) is None


def test_the_governing_round_can_refuse(tmp_path):
    """Implements: TC-205"""
    root = rounds_repo(tmp_path)
    add_round(root, 3, text=CHANGES)
    refusal = integ._verdict_gate(root, "wi-401", {"WI-401": "merged"})
    assert refusal is not None
    assert "not an APPROVE" in refusal


def test_a_later_session_rewriting_a_round_cannot_change_what_the_gate_counts(
    tmp_path,
):
    """Implements: TC-257"""
    # WI-608 (review pack C4), REPRODUCED FIRST. The round files sit under
    # `docs/reviews/`, a record path, so a commit that only rewrites one moves
    # neither the governing identity nor the implementer-touch tripwire (which
    # excludes the train's own review folder) - and the gate used to read each
    # round at the BRANCH TIP. A later session turning the reviewer's
    # CHANGES-REQUESTED into an APPROVE therefore made the gate pass, with no
    # trailer on the lane to contradict it. A round is now read as its review
    # session COMMITTED it: at the end of the range that session's log records.
    root = rounds_repo(tmp_path)
    sha = add_round(root, 3, text=CHANGES)
    want = kv.governing_identity(root, "wi-401")
    refusal = integ._verdict_gate(root, "wi-401", {"WI-401": "merged"})
    assert refusal is not None and "not an APPROVE" in refusal

    _git(root, "checkout", "-q", "wi-401")
    rnd = root / "docs" / "reviews" / "wi-401" / "003-REVIEW-A-{}.md".format(sha)
    rnd.write_text(APPROVE, encoding="utf-8", newline="\n")
    _commit(root, "WI-401: a later session rewrites the round", when=T_LATER + 100)
    _git(root, "checkout", "-q", "main")
    assert integ.ac.git(root, "show", "wi-401:" + rnd.relative_to(root).as_posix())[
        1
    ].startswith("# Review A"), "the fixture must really commit the rewrite"
    assert kv.governing_identity(root, "wi-401") == want, "a record-only rewrite"

    refusal = integ._verdict_gate(root, "wi-401", {"WI-401": "merged"})
    assert refusal is not None, "the rewritten round cleared the gate (WI-608)"
    assert "not an APPROVE" in refusal


def test_a_verdict_its_session_did_not_commit_is_not_a_round(tmp_path):
    """Implements: TC-257"""
    # The other half of "as its session committed it": a reviewer that wrote its
    # file and committed NOTHING records an empty range, and a later session
    # committing the file for it does not make it that reviewer's round.
    root = rounds_repo(tmp_path)
    _git(root, "checkout", "-q", "wi-401")
    sha = _rev(root, "wi-401")[:7]
    log = root / "docs" / "iteration" / "wi-401-003-20260101-000000.log"
    log.parent.mkdir(parents=True, exist_ok=True)
    log.write_text(
        LOG.format(ordinal=3, train="wi-401", phase="REVIEW-A") + "# commits: \n",
        encoding="utf-8",
        newline="\n",
    )
    rnd = root / "docs" / "reviews" / "wi-401" / "003-REVIEW-A-{}.md".format(sha)
    rnd.parent.mkdir(parents=True, exist_ok=True)
    rnd.write_text(APPROVE, encoding="utf-8", newline="\n")
    _commit(root, "WI-401: the next session sweeps the verdict in", when=T_LATER)
    _git(root, "checkout", "-q", "main")
    refusal = integ._verdict_gate(root, "wi-401", {"WI-401": "merged"})
    assert refusal is not None and "no fresh full-lane review round" in refusal


def test_a_later_session_rewriting_a_session_log_cannot_launder_its_round(tmp_path):
    """Implements: TC-257"""
    # THE LOG IS EVIDENCE TOO, and it is append-only. A reviewer commits a
    # CHANGES-REQUESTED verdict AND an edit to the work in one range, and its
    # session log records that range. A later session then commits a
    # verdict-only rewrite (to APPROVE) and rewrites the earlier log's
    # `# commits:` header to name that clean commit instead. Read at the tip,
    # the log vouches for the later commit: the scope rung sees a clean range
    # and the gate reads the rewritten APPROVE. Read as the commit that ADDED it
    # recorded it, the log still names the reviewer's own range - and the rung
    # refuses the later commit that modified the log, by name.
    root = rounds_repo(tmp_path)
    sha = add_round(root, 3, text=CHANGES, extra_files=["src/helper.py"])
    _git(root, "checkout", "-q", "wi-401")
    rnd = root / "docs" / "reviews" / "wi-401" / "003-REVIEW-A-{}.md".format(sha)
    before = _rev(root, "wi-401")
    rnd.write_text(APPROVE, encoding="utf-8", newline="\n")
    _commit(root, "WI-401: a verdict-only rewrite", when=T_LATER + 100)
    clean = _rev(root, "wi-401")
    log = root / "docs" / "iteration" / "wi-401-003-20260101-000000.log"
    text = log.read_text(encoding="utf-8")
    forged = "\n".join(
        "# commits: {}..{}".format(before, clean) if ln.startswith("# commits:") else ln
        for ln in text.split("\n")
    )
    assert forged != text, "the fixture must really rewrite the recorded range"
    log.write_text(forged, encoding="utf-8", newline="\n")
    _commit(root, "WI-401: tidy the session log", when=T_LATER + 200)
    forger = _rev(root, "wi-401")
    _git(root, "checkout", "-q", "main")

    refusal = integ._review_scope_refusal(root, "wi-401")
    assert refusal is not None, "the rewritten log laundered the review range"
    assert "docs/iteration/wi-401-003-20260101-000000.log" in refusal
    assert forger[:10] in refusal, "the commit that modified the log is named"
    # ...and the gate does not clear on the rewritten APPROVE either: the round
    # is read at the range the log recorded when it was ADDED.
    assert integ._verdict_gate(root, "wi-401", {"WI-401": "merged"}) is not None


def test_the_merge_ladder_refuses_a_review_range_beyond_its_verdict(tmp_path):
    """Implements: TC-257"""
    # S9 at the merge slot, RE-DERIVED from the committed session logs rather
    # than trusted from the loop's live check: a REVIEW session's recorded range
    # may change exactly its own verdict file. Asserted beside the clean round,
    # which passes the same rung, so the rung is a rule and not a blanket stop.
    (tmp_path / "clean").mkdir()
    (tmp_path / "bad").mkdir()
    clean = rounds_repo(tmp_path / "clean")
    add_round(clean, 3)
    assert integ._review_scope_refusal(clean, "wi-401") is None

    root = rounds_repo(tmp_path / "bad")
    add_round(root, 3, extra_files=["src/helper.py", "docs/log.d/WI-401-note.md"])
    refusal = integ._review_scope_refusal(root, "wi-401")
    assert refusal is not None
    assert "wi-401-003-" in refusal, "the session log is named"
    assert "src/helper.py" in refusal and "docs/log.d/WI-401-note.md" in refusal
    assert "nothing was merged" in refusal
    # ...and it is the merge LADDER's rung: `_merge_refusal` reaches it on a
    # branch whose claimed spec (the fixture's claim commit) closed cleanly,
    # before the verdict gate.
    _git(root, "checkout", "-q", "wi-401")
    _git(root, "mv", "docs/work/active/wi-401/WI-401-widget.md", "docs/work/")
    (root / "docs" / "work" / "complete").mkdir(parents=True, exist_ok=True)
    _git(
        root,
        "mv",
        "docs/work/WI-401-widget.md",
        "docs/work/complete/WI-401-widget.md",
    )
    _commit(root, "WI-401: close\n\nWI: WI-401", when=T_LATER + 60)
    _git(root, "checkout", "-q", "main")
    _outcomes, ladder = integ._merge_refusal(root, "wi-401", ["WI-401"])
    assert ladder == refusal


def test_a_trailer_contradicting_the_rounds_refuses(tmp_path):
    """Implements: TC-205"""
    # The trailer is the machine half and a CROSS-CHECK, never an admission path.
    # A merge slot that saw a trailer disagreeing with the evidence and
    # merged anyway would be trusting the summary over the evidence all over
    # again — the exact inversion OI-76 was filed about.
    root = rounds_repo(tmp_path)
    add_round(root, 3)
    _git(root, "checkout", "-q", "wi-401")
    tree = kv.tree_identity(root, "wi-401")
    _git(
        root,
        "commit",
        "-q",
        "--allow-empty",
        "-m",
        "telemetry: session 004 review scoreboard\n\n"
        + kv.format_trailer("CHANGES-REQUESTED", 1, tree),
    )
    _git(root, "checkout", "-q", "main")
    refusal = integ._verdict_gate(root, "wi-401", {"WI-401": "merged"})
    assert refusal is not None
    assert "trailer claims what the evidence does not" in refusal


def _count_stamped(root, tree, rounds):
    """A trailer naming `tree` with a count the evidence does not carry."""
    _git(
        root,
        "commit",
        "-q",
        "--allow-empty",
        "-m",
        "telemetry: session 004 review scoreboard\n\n"
        + kv.format_trailer("APPROVE", rounds, tree),
    )


def test_a_trailer_OVERSTATING_the_governing_round_count_refuses(tmp_path):
    """Implements: TC-205"""
    root = rounds_repo(tmp_path)
    add_round(root, 3)
    _git(root, "checkout", "-q", "wi-401")
    _count_stamped(root, kv.tree_identity(root, "wi-401"), 2)
    _git(root, "checkout", "-q", "main")
    refusal = integ._verdict_gate(root, "wi-401", {"WI-401": "merged"})
    assert refusal is not None
    assert "APPROVE rounds=2" in refusal
    assert "APPROVE rounds=1" in refusal


def test_a_trailer_UNDERSTATING_the_governing_round_count_does_not(tmp_path):
    """Implements: TC-205"""
    # ROUND 033, FINDING 4 — the opposite direction, and the asymmetry is the
    # rule. The cross-check refused any inequality, so a second honest round at
    # one governing tree whose trailer FAILED TO LAND left the newest stamp
    # at N-1 against evidence N and the gate accused an approved lane of
    # forgery: the OI-76 supervisor stop, re-created by the check meant to
    # prevent it. The writer is `commit_telemetry`, documented best-effort ("a
    # hook veto ... never fatal"), so a missing stamp is a NORMAL state and
    # `branch_trailers` says so. Understating cannot buy a merge that the round
    # files do not already buy; only claiming rounds nobody drew can.
    root = rounds_repo(tmp_path)
    add_round(root, 3)
    _git(root, "checkout", "-q", "wi-401")
    tree = kv.tree_identity(root, "wi-401")
    _count_stamped(root, tree, 0)
    _git(root, "checkout", "-q", "main")
    assert integ._verdict_gate(root, "wi-401", {"WI-401": "merged"}) is None
    # ...and the WORD is still checked in both directions: an understated count
    # is forgiven, a dissenting trailer at this tree is not.
    _git(root, "checkout", "-q", "wi-401")
    _git(
        root,
        "commit",
        "-q",
        "--allow-empty",
        "-m",
        "telemetry: session 005 review scoreboard\n\n"
        + kv.format_trailer("CHANGES-REQUESTED", 1, tree),
    )
    _git(root, "checkout", "-q", "main")
    assert integ._verdict_gate(root, "wi-401", {"WI-401": "merged"}) is not None


def _stamp(root, tree, word, rounds, when):
    """One coordinator trailer, on the telemetry commit shape that carries
    it: record-only, so the commit's own non-record identity IS `tree`."""
    (root / "docs" / "reviews" / "wi-401" / "scoreboard.txt").write_text(
        "rounds {}\n".format(rounds), encoding="utf-8", newline="\n"
    )
    _commit(
        root,
        "telemetry: session {:03d} review scoreboard\n\n".format(rounds)
        + kv.format_trailer(word, rounds, tree),
        when=when,
    )


def test_the_newest_trailer_at_a_tree_governs_the_cross_check(tmp_path):
    """Implements: TC-205"""
    # ROUND 007, FINDING 1. `git log` is NEWEST-first, so a last-write-wins map
    # handed the gate the OLDEST stamp: two honest rounds at one governing tree
    # (`rounds=1`, then `rounds=2`) made the cross-check report the trailer
    # and the evidence as disagreeing and park an approved lane at a supervisor
    # stop — the OI-76 failure mode, re-created by the check meant to prevent
    # it, and reachable on any re-drawn round.
    root = rounds_repo(tmp_path)
    add_round(root, 3)
    _git(root, "checkout", "-q", "wi-401")
    tree = kv.governing_identity(root, "wi-401")
    _stamp(root, tree, "APPROVE", 1, T_LATER + 100)
    _git(root, "checkout", "-q", "main")
    add_round(root, 5, when=T_LATER + 200)  # a second round, same tree
    _git(root, "checkout", "-q", "wi-401")
    assert kv.governing_identity(root, "wi-401") == tree, (
        "record-only commits must not have moved the tree under judgement"
    )
    _stamp(root, tree, "APPROVE", 2, T_LATER + 300)
    _git(root, "checkout", "-q", "main")

    assert kv.branch_trailers(root, "wi-401", _rev(root, "main"))[tree] == [
        ("APPROVE", 1),
        ("APPROVE", 2),
    ], "the trailers arrive as a sequence, oldest first — not one per tree"
    assert integ._verdict_gate(root, "wi-401", {"WI-401": "merged"}) is None


def test_a_trailer_riding_a_commit_that_changed_the_work_is_not_read(tmp_path):
    """Implements: TC-205"""
    # THE ANTI-FORGERY HALF of "the trailer cannot create an approval", which
    # every other trailer case leaves unexercised by stamping only on carriers
    # whose identity already matches. The words are copyable: nothing stops a
    # commit from repeating a trailer that was true one tree ago. What
    # stops it counting is that the carrier is asked for its OWN governing
    # identity, so a commit that changed the work describes a tree its words do
    # not name and is dropped.
    root = rounds_repo(tmp_path)
    add_round(root, 3)
    _git(root, "checkout", "-q", "wi-401")
    tree = kv.governing_identity(root, "wi-401")
    _stamp(root, tree, "APPROVE", 1, T_LATER + 100)
    _git(root, "checkout", "-q", "main")
    base = _rev(root, "main")
    assert kv.branch_trailers(root, "wi-401", base)[tree] == [("APPROVE", 1)], (
        "the arm beside it: on a carrier whose identity IS this tree, read"
    )

    # The same words, on a commit that moved the work under them.
    _git(root, "checkout", "-q", "wi-401")
    (root / "src" / "widget.py").write_text(
        "VALUE = 2\n", encoding="utf-8", newline="\n"
    )
    _commit(
        root,
        "feat: the widget, changed under the words\n\n"
        + kv.format_trailer("APPROVE", 2, tree),
        when=T_LATER + 200,
    )
    moved = kv.governing_identity(root, "wi-401")
    _git(root, "checkout", "-q", "main")
    assert moved is not None and moved != tree, (
        "the fixture must really change the tree its trailer still names"
    )

    trailers = kv.branch_trailers(root, "wi-401", base)
    assert trailers[tree] == [("APPROVE", 1)], (
        "the forged carrier adds nothing at the tree it NAMES..."
    )
    assert moved not in trailers, "...and nothing at the tree it actually rode"


def _refresh_commit(root, branch, when):
    """A GENUINE station refresh commit on `branch`: trunk content folded in,
    with the `Checks-Passed:` trailer naming its own tree and its work parent, which
    is what `refresh_passed_checks` verifies. Written by hand rather than through
    `integrate.refresh` because the lane worktree/checks machinery is not what is
    under test here — the peel is."""
    work = _rev(root, branch)
    (root / "trunk.txt").write_text("from trunk\n", encoding="utf-8", newline="\n")
    _commit(root, "placeholder", when=when)
    tree = _rev(root, "HEAD^{tree}")
    _git(
        root,
        "commit",
        "-q",
        "--amend",
        "--no-edit",
        "-m",
        "{}0123456789\n\n{}".format(
            kv.refresh_subject(branch),
            kv.format_passed_checks(tree, work, "landing", "none", "checks passed"),
        ),
    )
    assert kv.refresh_passed_checks(root, branch) == (work, "checks passed")
    return work


def test_a_station_refresh_owes_no_round_and_the_two_readers_agree(tmp_path):
    """Implements: TC-205"""
    # ROUND 007, FINDING 2. The gate measured the identity at the PEELED work
    # tip and the loop's derivation at HEAD, so "one definition, two readers"
    # (WI-560 DW1) held for every commit class except the one the peel exists
    # for. On a refreshed branch the loop answered "owed" while the gate was
    # already satisfied, and the resumed lane drew a strong-tier round whose
    # file the gate would not even read.
    al = _al()
    root = rounds_repo(tmp_path)
    _git(root, "checkout", "-q", "wi-401")
    (root / "src" / "widget.py").write_text(
        "VALUE = 2\n", encoding="utf-8", newline="\n"
    )
    _commit(root, "WI-401: close\n\nWI: WI-401", when=T_CODE + 50)
    _git(root, "checkout", "-q", "main")
    add_round(root, 3)
    _git(root, "checkout", "-q", "wi-401")
    base = _rev(root, "main")
    worker = {"train": "wi-401", "assigned": ["WI-401"], "base": base, "rework": ""}
    worker["claim"] = claim(root)
    assert al.review_owed_by_evidence(root, worker) == []

    work = _refresh_commit(root, "wi-401", T_LATER + 100)
    # The refresh REALLY moved the tree — without this the test would pass on a
    # peel that did nothing.
    assert kv.tree_identity(root, "HEAD") != kv.tree_identity(root, work)
    assert kv.governing_identity(root, "wi-401") == kv.tree_identity(root, work)

    assert al.review_owed_by_evidence(root, worker) == [], (
        "a mechanical refresh must not re-owe a round the lane already served"
    )
    _git(root, "checkout", "-q", "main")
    assert integ._verdict_gate(root, "wi-401", {"WI-401": "merged"}) is None


def _record_commit(root, ordinal, when):
    """One coordinator telemetry commit — a RECORD path and nothing else."""
    _git(root, "checkout", "-q", "wi-401")
    log = (
        root
        / "docs"
        / "iteration"
        / "wi-401-{:03d}-20260101-000001.log".format(ordinal)
    )
    log.parent.mkdir(parents=True, exist_ok=True)
    log.write_text("# phase: BUILD\n", encoding="utf-8", newline="\n")
    _commit(root, "telemetry: session wi-401-{:03d} BUILD".format(ordinal), when=when)


def test_a_record_commit_stacked_on_a_refresh_does_not_bury_the_peel(tmp_path):
    """Implements: TC-205"""
    # The peel used to be TIP-ONLY, because it is shared with the `reset --hard`
    # in `integrate.refresh`, where peeling one commit too far destroys work. So
    # a telemetry commit landing on top of a refresh made the tip stop being a
    # refresh commit, the peel stopped applying, and the identity flipped to the
    # post-refresh tree. The fold already ignores `docs/iteration/`, so the
    # commit could not move the identity by itself — it moved it by HIDING the
    # refresh. An APPROVE served before the refresh then named nothing, and both
    # readers agreed on the wrong answer: the OI-76 failure mode, one commit
    # further down than the round-007 fix reached.
    al = _al()
    root = rounds_repo(tmp_path)
    _git(root, "checkout", "-q", "wi-401")
    (root / "src" / "widget.py").write_text(
        "VALUE = 2\n", encoding="utf-8", newline="\n"
    )
    _commit(root, "WI-401: close\n\nWI: WI-401", when=T_CODE + 50)
    _git(root, "checkout", "-q", "main")
    add_round(root, 3)
    base = _rev(root, "main")
    worker = {"train": "wi-401", "assigned": ["WI-401"], "base": base, "rework": ""}
    worker["claim"] = claim(root)
    _git(root, "checkout", "-q", "wi-401")
    served = kv.governing_identity(root, "wi-401")

    work = _refresh_commit(root, "wi-401", T_LATER + 100)
    _record_commit(root, 4, T_LATER + 200)
    assert kv.tree_identity(root, "HEAD") != kv.tree_identity(root, work), (
        "the refresh must really have moved the tree, or this proves nothing"
    )
    gov = kv.governing_rev(root, "wi-401")
    assert gov != _rev(root, "wi-401"), "the walk must not stop at the tip"
    assert kv.tree_identity(root, gov) == kv.tree_identity(root, work), (
        "the governing rev names the PRE-refresh work tree, not the tree the "
        "telemetry commit left on the tip"
    )
    assert kv.governing_identity(root, "wi-401") == served
    assert al.review_owed_by_evidence(root, worker) == [], (
        "the coordinator's own telemetry must not re-owe a served round"
    )
    _git(root, "checkout", "-q", "main")
    assert integ._verdict_gate(root, "wi-401", {"WI-401": "merged"}) is None

    # ...and the OTHER carrier, which is the one the coordinator actually
    # writes for a trailer (ROUND 012, FINDING 1). `commit_telemetry`
    # commits EMPTY when a `Review-Verdict:` trailer must land on unchanged
    # bookkeeping — a zero-path commit, which is precisely what a walk that
    # CLASSIFIES PATHS cannot classify and so used to stop at, burying the
    # refresh under it exactly as the non-empty case above once did. Driven
    # through the producer rather than a hand-made lookalike, so the two stay
    # tied: if `commit_telemetry` ever stops writing this shape the test says
    # so instead of quietly testing a shape nothing emits.
    _git(root, "checkout", "-q", "wi-401")
    ac.commit_telemetry(
        root,
        "wi-401-005",
        "REVIEW-A COMMITTED",
        [],
        trailer=kv.format_trailer("APPROVE", 1, served),
    )
    assert not _git(root, "show", "--format=", "--name-only", "HEAD").strip(), (
        "the fixture must really reproduce the EMPTY carrier, or it proves "
        "nothing about the shape that produced the finding"
    )
    assert kv.governing_identity(root, "wi-401") == served, (
        "an empty commit changes no tree, so it cannot move the identity — and "
        "it must not move it by hiding the refresh either"
    )
    assert al.review_owed_by_evidence(root, worker) == []
    _git(root, "checkout", "-q", "main")
    assert integ._verdict_gate(root, "wi-401", {"WI-401": "merged"}) is None

    # The opposite, without which the walk could peel everything and pass: a
    # WORK commit above the refresh is not walked through, and it does re-owe.
    _git(root, "checkout", "-q", "wi-401")
    (root / "src" / "widget.py").write_text(
        "VALUE = 3\n", encoding="utf-8", newline="\n"
    )
    _commit(root, "WI-401: more work\n\nWI: WI-401", when=T_LATER + 300)
    _record_commit(root, 5, T_LATER + 400)
    assert kv.governing_identity(root, "wi-401") != served
    assert al.review_owed_by_evidence(root, worker) == ["REVIEW-A"]
    _git(root, "checkout", "-q", "main")
    assert integ._verdict_gate(root, "wi-401", {"WI-401": "merged"}) is not None


def test_the_empty_carrier_commits_its_own_paths_and_never_the_index(tmp_path):
    """Implements: TC-205"""
    # ROUND 015, FINDING 2. The empty-carrier arm SWAPPED the commit's pathspec
    # for `--allow-empty`, and a `git commit` with no pathspec reads THE INDEX.
    # So one unrelated staged file — a state this function's own `pre_staged`
    # restore already treats as reachable — landed inside a commit labelled
    # `telemetry:`, carrying a `Review-Verdict:` trailer on a commit that
    # changed the work tree. Silent wrong content under a bookkeeping label,
    # and a trailer whose "an empty commit changes no tree" premise was
    # simply false. The pre-diff form was immune by construction, so the fix is
    # to keep the path scope on BOTH arms rather than to guard the index.
    root = rounds_repo(tmp_path)
    _git(root, "checkout", "-q", "wi-401")
    scoreboard = root / "docs" / "reviews" / "wi-401" / "scoreboard.txt"
    scoreboard.parent.mkdir(parents=True, exist_ok=True)
    scoreboard.write_text("rounds 1\n", encoding="utf-8", newline="\n")
    _commit(root, "telemetry: the scoreboard, already current", when=T_LATER)

    # UNRELATED work, staged and uncommitted, with the bookkeeping unchanged —
    # the exact state that produced the finding.
    (root / "src" / "unrelated.py").write_text(
        "VALUE = 9\n", encoding="utf-8", newline="\n"
    )
    _git(root, "add", "--", "src/unrelated.py")
    ac.commit_telemetry(
        root,
        "wi-401-002",
        "REVIEW-A COMMITTED",
        [scoreboard],
        trailer=kv.format_trailer("APPROVE", 1, "0" * 64),
    )
    assert _git(root, "log", "-1", "--format=%s").strip() == (
        "telemetry: session wi-401-002 REVIEW-A COMMITTED"
    )
    assert not _git(root, "show", "--format=", "--name-only", "HEAD").strip(), (
        "the trailer's carrier must be EMPTY — an unrelated staged file "
        "swept into it is work landing under a bookkeeping label"
    )
    assert _git(root, "diff", "--cached", "--name-only").split() == [
        "src/unrelated.py"
    ], "the caller's index must be left exactly as it was found"

    # ...AND WITH NO PATHS AT ALL, which is the arm the round-015 fix did not
    # reach: it kept the pathspec on both arms of the `dirty` test, but the
    # pathspec is appended only `if rels`, so `paths=[]` still emitted a
    # pathspec-less `git commit --allow-empty` — the very shape the finding was
    # about. Not a hypothetical call: this suite makes it twice, and it is what
    # a caller with nothing to record but a trailer writes.
    ac.commit_telemetry(
        root,
        "wi-401-003",
        "REVIEW-A COMMITTED",
        [],
        trailer=kv.format_trailer("APPROVE", 1, "0" * 64),
    )
    assert not _git(root, "show", "--format=", "--name-only", "HEAD").strip(), (
        "a carrier with no paths must commit NOTHING — reading the index here "
        "is the same work-under-a-bookkeeping-label defect, one branch over"
    )
    assert _git(root, "diff", "--cached", "--name-only").split() == [
        "src/unrelated.py"
    ], "and the index is still left exactly as it was found"


def test_a_round_drawn_after_a_refresh_is_visible_to_both_readers(tmp_path):
    """Implements: TC-205"""
    # ROUND 015, THE BLOCKER — and the OTHER ORDER of the test above, which is
    # the whole reason it was invisible. That one refreshes AFTER the round;
    # this one draws the round AFTER the refresh, which is what the shipped
    # path actually produces: `dispatch._advance` spawns a lane's refresh as
    # soon as its worker is DONE and BEFORE `integrate.integrate` runs, so any
    # slot refusal parks the branch with a refresh commit and no round, and the
    # next launch's `resume_owed_round` draws the round on top of it.
    #
    # The reviewer then reads — and its round file cites — the POST-refresh sha,
    # while both readers govern by the PEELED pre-refresh tree. Binding the
    # round with a raw `tree_identity` made those two permanently unequal: no
    # commit on the branch could make them match short of new work, the gate
    # refused "no logged review round names its current tree", and the loop
    # re-owed the round it had just served — an identical round every tick,
    # which is the double-identical-round class WI-560 DW1 claims to have made
    # unrepresentable. A round is now bound by the SAME composed definition the
    # gate governs by.
    al = _al()
    root = rounds_repo(tmp_path)
    _git(root, "checkout", "-q", "wi-401")
    (root / "src" / "widget.py").write_text(
        "VALUE = 2\n", encoding="utf-8", newline="\n"
    )
    _commit(root, "WI-401: close\n\nWI: WI-401", when=T_CODE + 50)
    base = _rev(root, "main")
    worker = {"train": "wi-401", "assigned": ["WI-401"], "base": base, "rework": ""}
    worker["claim"] = claim(root)

    work = _refresh_commit(root, "wi-401", T_LATER + 100)
    assert kv.tree_identity(root, "HEAD") != kv.tree_identity(root, work), (
        "the refresh must really have moved the tree, or this proves nothing"
    )
    refresh_sha = _rev(root, "wi-401")
    _git(root, "checkout", "-q", "main")
    reviewed = add_round(root, 3)
    assert reviewed == refresh_sha[:7] != work[:7], (
        "the fixture must draw the round at the POST-refresh tip — the whole "
        "finding is that the reviewed sha is not the governing one"
    )

    _git(root, "checkout", "-q", "wi-401")
    assert al.review_owed_by_evidence(root, worker) == [], (
        "a round drawn after the refresh SERVED the lane; re-owing it is the "
        "double-identical-round class re-entered through the binding"
    )
    # ...and the trailer the coordinator stamps for that round lands under the
    # key the cross-check looks it up by (round 015, finding 5): writer and both
    # readers name ONE value, so the cross-check cross-checks instead of
    # silently standing down.
    want = kv.governing_identity(root, "wi-401")
    trailer = al.review_verdict_trailer(root, "APPROVE", worker)
    assert kv.parse_trailer(trailer) == ("APPROVE", 1, want)
    ac.commit_telemetry(root, "wi-401-004", "REVIEW-A COMMITTED", [], trailer=trailer)
    assert kv.branch_trailers(root, "wi-401", base).get(want) == [("APPROVE", 1)]

    _git(root, "checkout", "-q", "main")
    assert integ._verdict_gate(root, "wi-401", {"WI-401": "merged"}) is None

    # The opposite, without which a binding that peeled everything would pass:
    # rework after the round still re-owes one.
    _git(root, "checkout", "-q", "wi-401")
    (root / "src" / "widget.py").write_text(
        "VALUE = 3\n", encoding="utf-8", newline="\n"
    )
    _commit(root, "WI-401: rework\n\nWI: WI-401", when=T_LATER + 300)
    assert al.review_owed_by_evidence(root, worker) == ["REVIEW-A"]
    _git(root, "checkout", "-q", "main")
    assert integ._verdict_gate(root, "wi-401", {"WI-401": "merged"}) is not None


# --- 4. the adjudication_review dial ------------------------------------------


def _docs(tmp_path, mode):
    docs = tmp_path / "docs"
    docs.mkdir(parents=True, exist_ok=True)
    (docs / "process.toml").write_text(
        '[authority]\nadjudication_review = "{}"\n'.format(mode),
        encoding="utf-8",
        newline="\n",
    )
    return docs


@pytest.mark.parametrize(
    "mode,brief,drafts,owed",
    [
        # never: not even a consolidation earns a second opinion.
        ("never", "consolidate", ["spine"], False),
        # when-minting: the verdict creates exclusive work, or moves scope.
        ("when-minting", "amendment", ["spine"], True),
        ("when-minting", "evidence-gap", ["high-risk"], True),
        ("when-minting", "consolidate", [], True),
        # ...and the cases the policy exists to SKIP: a flip recommendation, a
        # evidence-gap drafting ordinary fix rows, a clean-close spot check.
        ("when-minting", "amendment", [], False),
        ("when-minting", "evidence-gap", ["ordinary", "ordinary"], False),
        ("when-minting", "", [], False),
        # always: the intended-but-broken behaviour, made real.
        ("always", "", [], True),
    ],
)
def test_the_dial_decides_when_an_adjudication_owes_a_round(
    tmp_path, mode, brief, drafts, owed
):
    """Implements: TC-205"""
    assert ac.adjudication_review_owed(_docs(tmp_path, mode), brief, drafts) is owed


def test_an_unreadable_dial_falls_to_when_minting_not_to_never(tmp_path):
    """Implements: TC-205"""
    # The failure that matters is silently reviewing NOTHING. A typo is a `str`,
    # so the type check cannot see it; `config_conflicts` refuses it loudly
    # upstream and this reader falls back conservatively for anyone who did not
    # run that gate.
    assert ac.adjudication_review(_docs(tmp_path, "nevr")) == "when-minting"
    assert ac.adjudication_review_owed(_docs(tmp_path, "nevr"), "", ["spine"]) is True


def adjudication_repo(tmp_path, mode, drafts_class="ordinary", block=None):
    """A closed ADJUDICATION lane whose verdict drafts one successor, or carries
    `block` as its one `## Dispositions` block's body instead."""
    root = rounds_repo(tmp_path)
    (root / "docs" / "process.toml").write_text(
        '[authority]\nadjudication_review = "{}"\n'.format(mode),
        encoding="utf-8",
        newline="\n",
    )
    spec = write_spec(
        root, "active/wi-401", "WI-401", safety="adjudication", brief="amendment"
    )
    _commit(root, "claim: WI-401", when=T_CODE)
    _git(root, "checkout", "-q", "wi-401")
    _git(root, "merge", "-q", "main", "-m", "merge trunk")
    landed = root / "docs" / "archive" / "work" / "complete" / spec.name
    landed.parent.mkdir(parents=True, exist_ok=True)
    landed.write_text(
        spec.read_text(encoding="utf-8")
        + "\n## Dispositions\n\n```toml\n"
        + (
            block
            or 'title = "the successor"\nworkstream = "process"\n'
            'safety_class = "{}"\n'.format(drafts_class)
        )
        + "```\n\nThe successor's scope.\n",
        encoding="utf-8",
        newline="\n",
    )
    (root / "docs" / "work" / "active" / "wi-401" / spec.name).unlink()
    # The `WI:` completion trailer is what makes the lane BUILT — the round
    # scheduler reads it through `train_evidence` before it queues anything.
    _commit(root, "WI-401: rule and close\n\nWI: WI-401", when=T_LATER)
    _git(root, "checkout", "-q", "main")
    return root


@pytest.mark.parametrize("mode", ["never", "when-minting"])
def test_an_adjudication_lane_owing_no_round_merges_with_no_verdict_file(
    tmp_path, mode
):
    """Implements: TC-205"""
    # THE MEASUREMENT THE WHOLE ROW EXISTS FOR (OI-76's acceptance). Before the
    # dial, `_verdict_gate` demanded `docs/reviews/WI-401-REVIEW-A.md` from a
    # lane whose phase is in NON_BUILD_PHASES — so nothing produced one, and
    # every adjudication merge was a supervisor stop. Here the lane holds NO
    # verdict artifact of any kind and the gate is satisfied.
    root = adjudication_repo(tmp_path, mode, drafts_class="ordinary")
    assert integ._verdict_gate(root, "wi-401", {"WI-401": "merged"}) is None


@pytest.mark.parametrize(
    "block,owed",
    [
        # A well-formed adoption mints and amends nothing: no spine review.
        pytest.param('adopts = "WI-450"\n', False, id="well-formed"),
        # A malformed one keeps the fail-toward-review rule (already true).
        pytest.param('adopts = "WI-450"\ntitle = "x"\n', True, id="malformed"),
    ],
)
def test_the_scheduler_and_the_gate_read_an_adoption_by_its_shape(
    tmp_path, block, owed
):
    """WI-969: both read the block's shape only, never the adopted row or the
    record. The `well-formed` case is new behaviour (trunk's unknown-key
    refusal reads as review owed). The `malformed` case is a characterization.
    Adequacy witness: a reader that took any parsed section as drafting
    nothing (an `adopts` key beside `title` treated as a clean adoption)
    would answer no review owed and fail it.

    Implements: TC-360
    """
    al = _al()
    root = adjudication_repo(tmp_path, "when-minting", block=block)
    _git(root, "checkout", "-q", "wi-401")
    assert al.dispositions_drafted(root, "WI-401") == (["spine"] if owed else [])
    _git(root, "checkout", "-q", "main")
    got, _why = integ._verdict_owed(
        root, "wi-401", integ._claimed_spec_frontmatters(root, "wi-401")[0]
    )
    assert got is owed


def test_the_peel_still_refuses_a_close_whose_relink_leaves_docs_work(tmp_path):
    """WI-969 keeps the peel as it is: a real `close_adjudication` whose
    inbound relink rewrites a review file outside `docs/work/` is not peeled
    (the adoption-record rule admits that relink; the peel does not).

    A characterization, passing before and after the shared close shape lands.
    Adequacy witness: a peel that handed the shared close shape the relink
    oracle (`spec_move.exact_relink`), widening the peel, would return the
    close's parent here and fail it.

    Implements: TC-205
    """
    import test_handback as thb

    root = thb.adjudication_repo(tmp_path)
    review = thb.link_the_active_spec_from_a_review(root)
    ids, refusal = thb.hb.close_adjudication(root, "wi-401")
    assert refusal is None, refusal
    assert ids == ["WI-401"]
    close = _git(root, "rev-parse", "wi-401").strip()
    changed = _git(root, "diff", "--name-only", close + "^", close).split()
    assert review in changed  # the case is real: the close rewrote the review
    assert kv.mechanical_close_peel(root, close) is None


def _loop_ctx(al, root, rp_int=1, **over):
    """A REAL `LoopContext` on `wi-401`, every field it does not need left None.

    The dataclass rather than a stand-in, so a field this lane adds or renames
    breaks the fixture instead of being silently absent from it."""
    import dataclasses

    _git(root, "checkout", "-q", "wi-401")
    fields = {f.name: None for f in dataclasses.fields(al.LoopContext)}
    return dataclasses.replace(
        al.LoopContext(**fields),
        root=root,
        docs=root / "docs",
        rp_int=rp_int,
        worker={
            "train": "wi-401",
            "assigned": ["WI-401"],
            "base": _rev(root, "main"),
            "claim": claim(root),
            "rework": "",
        },
        run=al.LoopRun(routing=al.RoutingState(rp_int, 900, set(), 3, {})),
        **over,
    )


def _adjudication_ctx(root, plan_brief="amendment"):
    """A LoopContext + plan positioned exactly where `build_bookkeeping` finds a
    committing ADJUDICATE session: on the lane's own branch, at its close."""
    al = _al()
    ctx = _loop_ctx(al, root)
    plan = {
        "phase": "ADJUDICATE",
        "route_id": "judge",
        "route_family": "anthropic",
        "brief": plan_brief,
    }
    return al, ctx, plan


@pytest.mark.parametrize(
    "mode,drafts_class,brief,queued",
    [
        # never: not even a spine mint buys a round.
        ("never", "spine", "amendment", False),
        # when-minting: the drafted successor's class is the whole question.
        ("when-minting", "ordinary", "amendment", False),
        ("when-minting", "spine", "amendment", True),
        # always: the value no repo fixture had ever driven.
        ("always", "ordinary", "amendment", True),
    ],
)
def test_a_committing_adjudication_schedules_its_round_under_the_dial(
    tmp_path, mode, drafts_class, brief, queued
):
    """Implements: TC-205"""
    # WI-559 DW2's SCHEDULING half, driven through the shipped arm rather than
    # asserted about it. `adjudication_review_owed` and `_verdict_owed` were
    # each covered; the loop path that consults the dial and then queues the
    # round — `build_bookkeeping`'s `phase == "ADJUDICATE"` branch — was not, so
    # "exactly as a committing BUILD does" rested on reading the code.
    al, ctx, plan = _adjudication_ctx(
        adjudication_repo(tmp_path, mode, drafts_class=drafts_class), brief
    )
    after = _rev(ctx.root, "HEAD")
    al.build_bookkeeping(ctx, plan, "COMMITTED", 0, ["deadbeef"], after, "WI-401", 0.0)

    st = ctx.run.routing
    assert st.review_queue == (["REVIEW-A"] if queued else [])
    # "exactly as a committing BUILD does": the round is scoped to the train
    # diff and the judging family is recorded as the one a reviewer must avoid.
    assert st.last_impl_family == ("anthropic" if queued else None)
    assert (st.impl_range or "") == (
        "{}..{}".format(ctx.worker["base"], after) if queued else ""
    )


def test_the_scheduler_and_the_gate_read_one_spec_copy(tmp_path):
    """Implements: TC-205"""
    # The dial has ONE reader, but its INPUT did not: the drafts came from a
    # `## Dispositions` block each side looked up in its own home order — the
    # loop `docs/work` first, the gate `docs/archive/work` first. A branch
    # carrying the spec in both homes therefore answered them differently and
    # reproduced the come-apart WI-559 exists to close. Here the terminal copy
    # drafts a SPINE successor (a round is owed) and a stale `active/` copy
    # drafts an ordinary one (none is).
    al = _al()
    root = adjudication_repo(tmp_path, "when-minting", drafts_class="spine")
    _git(root, "checkout", "-q", "wi-401")
    terminal = next((root / "docs" / "archive" / "work" / "complete").iterdir())
    stale = root / "docs" / "work" / "active" / "wi-401" / terminal.name
    stale.parent.mkdir(parents=True, exist_ok=True)
    stale.write_text(
        terminal.read_text(encoding="utf-8").replace('"spine"', '"ordinary"'),
        encoding="utf-8",
        newline="\n",
    )
    _commit(root, "WI-401: leave a stale active copy behind", when=T_LATER + 50)

    assert al.dispositions_drafted(root, "WI-401") == ["spine"]
    _git(root, "checkout", "-q", "main")
    owed, _why = integ._verdict_owed(
        root, "wi-401", integ._claimed_spec_frontmatters(root, "wi-401")[0]
    )
    assert owed is True, "the gate must read the same copy the scheduler read"

    # ...and the shared precedence is the reason, stated where both callers ask.
    assert (
        ac.authoritative_spec(
            [
                "docs/work/active/wi-401/WI-401-a.md",
                "docs/archive/work/complete/WI-401-a.md",
            ]
        )
        == "docs/archive/work/complete/WI-401-a.md"
    )
    assert ac.authoritative_spec([]) is None


def test_a_minting_adjudication_still_owes_its_round(tmp_path):
    """Implements: TC-205"""
    # The other answer: a spine successor runs exclusive and touches the
    # registries, which is where a second opinion earns its cost.
    root = adjudication_repo(tmp_path, "when-minting", drafts_class="spine")
    refusal = integ._verdict_gate(root, "wi-401", {"WI-401": "merged"})
    assert refusal is not None
    assert "no fresh full-lane review round" in refusal


# --- 5. the loop side: the honest banner, the shared derivation, the rollup ---


def _al():
    return load_script("agent_loop")


def test_the_done_banner_states_the_rounds_it_actually_drew(tmp_path):
    """Implements: TC-205"""
    # WI-559 DW2's second half. The banner used to read "review round approved"
    # whenever managed routing ran at policy >= 1 — true of a build, false of
    # every adjudication, which drew no round at all. Three lanes on the
    # 2026-08-31 run exited DONE claiming an approval nobody had given.
    #
    # ROUND 007, FINDING 4: and it must not claim N APPROVALS either. Every
    # completed round is appended to the tally whatever its merged verdict, so a
    # lane that took a CHANGES-REQUESTED round, reworked and then passed drew
    # two rounds and was approved once. The banner says what the tally carries.
    al = _al()
    root = git_repo(tmp_path)
    base = _rev(root, "HEAD")
    _git(root, "checkout", "-q", "-b", "t1")
    (root / "work.txt").write_text("work\n", encoding="utf-8", newline="\n")
    _git(root, "add", "-A")
    _git(
        root,
        "commit",
        "-q",
        "-m",
        "build\n\nWI: WI-401\nTrain: t1\nBase: {}\n".format(base),
    )
    worker = {"train": "t1", "assigned": ["WI-401"], "base": base, "rework": ""}

    reworked = [{"verdict": "CHANGES-REQUESTED"}, {"verdict": "APPROVE"}]
    _code, _label, drew = al.worker_endstate(
        str(root), worker, False, True, 1, rounds=reworked
    )
    assert "2 review round(s) drawn this run, latest verdict APPROVE" in drew
    assert "approved" not in drew, "two rounds were drawn; one of them approved"
    _code, _label, none = al.worker_endstate(
        str(root), worker, False, True, 1, rounds=[]
    )
    assert "no review round was drawn this run" in none
    assert "approved" not in none


def test_the_trailer_count_is_derived_at_the_governing_tree(tmp_path):
    """Implements: TC-205"""
    al = _al()
    root = rounds_repo(tmp_path)
    add_round(root, 3)
    _git(root, "checkout", "-q", "wi-401")
    worker = {
        "train": "wi-401",
        "assigned": ["WI-401"],
        "base": _rev(root, "main"),
        "claim": claim(root),
        "rework": "",
    }
    first = kv.parse_trailer(al.review_verdict_trailer(root, "APPROVE", worker))
    assert first is not None and first[1] == 1

    (root / "src" / "widget.py").write_text(
        "VALUE = 2\n", encoding="utf-8", newline="\n"
    )
    _commit(root, "feat: rework", when=T_LATER + 100)
    add_round(root, 5, when=T_LATER + 200)
    _git(root, "checkout", "-q", "wi-401")
    second = kv.parse_trailer(al.review_verdict_trailer(root, "APPROVE", worker))
    assert second is not None and second[1] == 1


def test_the_review_owed_derivation_and_the_gate_share_one_definition(tmp_path):
    """Implements: TC-205"""
    # WI-560 DW1, driven on the class it exists to kill. The loop's own
    # telemetry and log fragments moved HEAD past a verdict on WI-547 and this
    # derivation re-owed a round it had already been served, drawing two
    # identical `APPROVE findings=0` rounds. Both readers now compare the SAME
    # non-record tree identity, so the record commits below cannot re-owe it.
    al = _al()
    root = rounds_repo(tmp_path)
    add_round(root, 3)
    _git(root, "checkout", "-q", "wi-401")
    base = _rev(root, "main")
    worker = {"train": "wi-401", "assigned": ["WI-401"], "base": base, "rework": ""}
    worker["claim"] = claim(root)
    reviews = root / "docs" / "reviews" / "wi-401"

    # The train's WI trailer is what makes the lane BUILT; without it no round
    # is owed for a reason that has nothing to do with the verdict. This commit
    # also REWORKS the code, so the round drawn above no longer names this tree
    # and one is genuinely owed; a fresh round then serves it.
    (root / "src" / "widget.py").write_text(
        "VALUE = 2\n", encoding="utf-8", newline="\n"
    )
    _commit(root, "WI-401: rework and close\n\nWI: WI-401", when=T_LATER + 100)
    assert al.review_owed_by_evidence(root, worker) == ["REVIEW-A"]
    add_round(root, 4, session_phase="BUILD")
    _git(root, "checkout", "-q", "wi-401")
    assert al.review_owed_by_evidence(root, worker) == ["REVIEW-A"]
    _git(root, "checkout", "-q", "main")
    assert integ._verdict_gate(root, "wi-401", {"WI-401": "merged"}) is not None
    add_round(root, 5)
    _git(root, "checkout", "-q", "wi-401")
    assert al.review_owed_by_evidence(root, worker) == []

    # THE CLASS ITSELF: record-only commits after the verdict re-owe nothing.
    frag = root / "docs" / "log.d" / "WI-401-widget.md"
    frag.parent.mkdir(parents=True, exist_ok=True)
    frag.write_text("## 2026-01-01 — widget\n", encoding="utf-8", newline="\n")
    (reviews / "scoreboard.txt").write_text(
        "rounds 1\n", encoding="utf-8", newline="\n"
    )
    _commit(root, "telemetry: session 006 review scoreboard", when=T_LATER + 200)
    assert al.review_owed_by_evidence(root, worker) == []


def test_the_rollup_is_generated_and_its_check_has_two_answers(tmp_path):
    """Implements: TC-206"""
    # DW3: the rollup dies as an INPUT and is reborn generated. `--check` is
    # what keeps it honest — a generated artifact nobody regenerates is a
    # document that lies, and this one is read by the operator deciding whether a
    # lane was reviewed.
    gen = load_script("gen_verdict_rollup")
    root = rounds_repo(tmp_path)
    add_round(root, 3)
    _git(root, "checkout", "-q", "wi-401")
    # The checkout is the lane branch, never the declared trunk, so each write
    # here is the trunk step's own invocation, the one writer allowed off it.

    assert gen.main(["--root", str(root), "--check"]) == 1  # absent is stale
    assert gen.main(["--root", str(root), "--trunk-step"]) == 0
    rollup = root / "docs" / "reviews" / "rollup" / "wi-401.md"
    assert "REVIEW-A" in rollup.read_text(encoding="utf-8")
    # The gate never reads it, and the file says so where a human will see it.
    assert "The merge gate does\nnot read this file." in rollup.read_text(
        encoding="utf-8"
    )
    assert gen.main(["--root", str(root), "--check"]) == 0

    add_round(root, 5, text=CHANGES)
    _git(root, "checkout", "-q", "wi-401")
    assert gen.main(["--root", str(root), "--check"]) == 1

    # THE THIRD ANSWER, and the arm that was UNCOVERED while it was broken
    # (round 015). A retired review scope leaves an EXTRA rollup behind; the
    # `--check` arm reported it and the write path never removed it, so the
    # remedy the failure message names could not clear the failure — an
    # unbreakable failure on the pre-commit floor and in `_TRUNK_FRESHNESS_STEPS`,
    # under a misleading instruction. The generator OWNS the directory now, so
    # what matters is not that STALE is reported but that regenerating clears
    # it.
    assert gen.main(["--root", str(root), "--trunk-step"]) == 0
    assert gen.main(["--root", str(root), "--check"]) == 0

    # THE FLAT PRE-TRAIN LAYOUT, which `round_file` supports and the DIRECTORY
    # enumeration silently skipped: an adopter on it got an empty rollup
    # directory AND a pass `--check`, because the check compared against the
    # same empty target set. The scope set is now the round files' own `train`.
    flat = root / "docs" / "reviews" / "004-REVIEW-A-abc1234.md"
    flat.write_text(APPROVE, encoding="utf-8", newline="\n")
    assert gen.main(["--root", str(root), "--check"]) == 1
    assert gen.main(["--root", str(root), "--trunk-step"]) == 0
    flat_rollup = root / "docs" / "reviews" / "rollup" / (gen.FLAT_SCOPE + ".md")
    assert "004-REVIEW-A-abc1234.md" in flat_rollup.read_text(encoding="utf-8")
    assert gen.main(["--root", str(root), "--check"]) == 0

    # ...and the one collision that naming leaves is REFUSED, not resolved by a
    # last-write-wins that would leave the other scope stale forever.
    clashing = root / "docs" / "reviews" / gen.FLAT_SCOPE / "006-REVIEW-A-abc1234.md"
    clashing.parent.mkdir(parents=True, exist_ok=True)
    clashing.write_text(APPROVE, encoding="utf-8", newline="\n")
    assert gen.main(["--root", str(root), "--check"]) == 1
    assert gen.main(["--root", str(root), "--trunk-step"]) == 1
    clashing.unlink()
    flat.unlink()
    assert gen.main(["--root", str(root), "--trunk-step"]) == 0
    assert not flat_rollup.exists(), "a retired scope's rollup is pruned"

    assert gen.main(["--root", str(root), "--check"]) == 0
    retired = root / "docs" / "reviews" / "rollup" / "wi-999.md"
    retired.write_text("# a scope that no longer exists\n", encoding="utf-8")
    assert gen.main(["--root", str(root), "--check"]) == 1, "an extra is stale"
    assert gen.main(["--root", str(root), "--trunk-step"]) == 0
    assert not retired.exists(), (
        "the regenerator the failure message names must be able to clear it"
    )
    assert gen.main(["--root", str(root), "--check"]) == 0

    # Ownership covers the whole output subtree, not only its direct children.
    # Otherwise a hand-authored or obsolete nested output survives both the
    # freshness check and the remedy it names.
    nested = root / "docs" / "reviews" / "rollup" / "nested" / "stale.md"
    nested.parent.mkdir()
    nested.write_text("# stale nested output\n", encoding="utf-8")
    assert gen.main(["--root", str(root), "--check"]) == 1
    assert gen.main(["--root", str(root), "--trunk-step"]) == 0
    assert not nested.exists(), "the generator prunes stale outputs recursively"
    assert gen.main(["--root", str(root), "--check"]) == 0


def _one_scope(root, *rounds):
    """docs/reviews/wi-401/ holding the named round files, no git needed."""
    scope = root / "docs" / "reviews" / "wi-401"
    scope.mkdir(parents=True, exist_ok=True)
    for name, text in rounds:
        (scope / name).write_text(text, encoding="utf-8", newline="\n")


def test_each_rollup_row_states_one_round_files_facts_and_no_governing_verdict(
    tmp_path,
):
    """Implements: TC-206"""
    # One row per round file: ordinal, phase, reviewed sha, the parsed verdict
    # word, the finding count and the filename - and the table has no column
    # for a governing verdict, so every row is a fact about one file.
    gen = load_script("gen_verdict_rollup")
    _one_scope(
        tmp_path,
        ("003-REVIEW-A-abc1234.md", CHANGES),
        ("004-REVIEW-B-def5678.md", APPROVE),
    )
    [(path, text)] = gen.targets(tmp_path)
    assert path == tmp_path / "docs" / "reviews" / "rollup" / "wi-401.md"
    lines = text.splitlines()
    assert "| # | phase | reviewed | verdict | findings | file |" in lines
    rows = [ln for ln in lines if ln.startswith("| ") and ln[2].isdigit()]
    assert rows == [
        "| 3 | REVIEW-A | `abc1234` | CHANGES-REQUESTED | 1 | `003-REVIEW-A-abc1234.md` |",
        "| 4 | REVIEW-B | `def5678` | APPROVE | 0 | `004-REVIEW-B-def5678.md` |",
    ], rows


def test_a_crlf_checkout_of_a_fresh_rollup_is_not_stale(tmp_path):
    """Implements: TC-206"""
    # The freshness check compares on normalized line endings: the written
    # rollup checked out with CRLF line endings is fresh, while a changed row
    # is still stale.
    gen = load_script("gen_verdict_rollup")
    _one_scope(tmp_path, ("003-REVIEW-A-abc1234.md", APPROVE))
    assert gen.main(["--root", str(tmp_path), "--trunk-step"]) == 0
    rollup = tmp_path / "docs" / "reviews" / "rollup" / "wi-401.md"
    lf = rollup.read_bytes()
    assert b"\r\n" not in lf
    rollup.write_bytes(lf.replace(b"\n", b"\r\n"))
    assert gen.main(["--root", str(tmp_path), "--check"]) == 0
    rollup.write_bytes(lf.replace(b"APPROVE", b"REJECTED"))
    assert gen.main(["--root", str(tmp_path), "--check"]) == 1


def test_the_check_arm_never_writes(tmp_path):
    """Implements: TC-206"""
    # The check arm answers and touches nothing: an absent rollup is reported
    # stale and stays absent, and a retired scope's extra file is reported and
    # stays where it is - only the write arm prunes.
    gen = load_script("gen_verdict_rollup")
    _one_scope(tmp_path, ("003-REVIEW-A-abc1234.md", APPROVE))
    rollup = tmp_path / "docs" / "reviews" / "rollup" / "wi-401.md"
    assert gen.main(["--root", str(tmp_path), "--check"]) == 1
    assert not rollup.exists()
    retired = rollup.parent / "wi-999.md"
    retired.parent.mkdir(parents=True, exist_ok=True)
    retired.write_text("# retired\n", encoding="utf-8")
    assert gen.main(["--root", str(tmp_path), "--check"]) == 1
    assert retired.exists() and not rollup.exists()


def test_a_work_branch_cannot_write_the_rollup_but_the_trunk_step_can(tmp_path, capsys):
    """Implements: TC-206"""
    # LLR-208's exclusive-writer clause, DRIVEN in the shape that broke it
    # (WI-590 round 005, 2026-09-04): in a LINKED worktree on a claimed branch
    # the generator wrote `docs/reviews/rollup/` and returned 0, and the
    # work-branch freshness stand-down then hid the write. The refusal keys on
    # the declared trunk (`agent_common.trunk_name`), in any worktree: with the
    # primary checkout switched to another branch, a linked worktree on the
    # trunk still writes. `--check` never writes and is never refused; the
    # trunk step's own invocation (`--trunk-step`, which the station's refresh
    # runs INSIDE the lane worktree) is the one writer allowed off the trunk.
    gen = load_script("gen_verdict_rollup")
    root = rounds_repo(tmp_path)
    add_round(root, 3)
    lane = tmp_path / "lane"
    on_trunk = tmp_path / "on-trunk"
    _git(root, "worktree", "add", "-q", str(lane), "wi-401")
    _git(root, "checkout", "-q", "-b", "side")
    _git(root, "worktree", "add", "-q", str(on_trunk), "main")
    try:
        rollup = lane / "docs" / "reviews" / "rollup" / "wi-401.md"
        capsys.readouterr()
        assert gen.main(["--root", str(lane)]) == 2
        assert "trunk is main" in capsys.readouterr().err
        assert not rollup.exists(), "a work branch wrote the rollup"
        assert gen.main(["--root", str(lane), "--check"]) == 1  # absent, unrefused
        assert gen.main(["--root", str(lane), "--trunk-step"]) == 0
        assert rollup.exists()
        assert gen.main(["--root", str(on_trunk)]) == 0
        assert "REFUSED" not in capsys.readouterr().err
    finally:
        _git(root, "worktree", "remove", "--force", str(lane))
        _git(root, "worktree", "remove", "--force", str(on_trunk))


def test_the_coordinator_lands_the_trailer_on_the_round_s_own_commit(tmp_path, capsys):
    """Implements: TC-205"""
    # WI-558 DONE-WHEN 2's WRITER, end to end — the arm no test had ever
    # reached (ROUND 033, FINDING 1). Every trailer test above calls
    # `review_verdict_trailer` with a hand-built worker dict and then commits
    # the string itself, so the whole path between a round COMPLETING and its
    # trailer LANDING — the merge/score/record ladder, the scoreboard
    # write, `commit_telemetry`'s pathspec and message assembly — was untested,
    # and a trailer that never lands is invisible by construction: the
    # gate's cross-check stands down on absence (it must; the trailer is
    # additive), so nothing anywhere reports a writer that stopped writing.
    al = _al()
    root = rounds_repo(tmp_path)
    add_round(root, 3)
    base = _rev(root, "main")
    reviews = root / "docs" / "reviews" / "wi-401"
    ctx = _loop_ctx(al, root, scoreboard=reviews / "scoreboard.txt")
    before = kv.governing_identity(root, "wi-401")
    ctx.run.routing.round_verdicts = [
        ("REVIEW-A", score.parse_verdict(APPROVE), "anthropic", "model-a")
    ]

    assert al.complete_review_round(ctx, "004") is None

    # The round's own record commit carries the machine half, naming the tree
    # the round judged, and the two readers key on that same value.
    _code, message = ac.git(root, "log", "-1", "--format=%B", "wi-401")
    assert kv.parse_trailer(message) == ("APPROVE", 1, before)
    assert kv.branch_trailers(root, "wi-401", base)[before] == [("APPROVE", 1)]
    assert kv.governing_identity(root, "wi-401") == before, (
        "the carrier is a record-path commit; writing the trailer must not "
        "move the tree the trailer names"
    )
    assert ctx.scoreboard.exists(), "the commit's own payload was written too"
    # ...and the gate reads the pair as agreeing, which is what the whole
    # cross-check is for.
    _git(root, "checkout", "-q", "main")
    assert integ._verdict_gate(root, "wi-401", {"WI-401": "merged"}) is None
    assert "no Review-Verdict trailer" not in capsys.readouterr().err

    # A round that derives NO trailer SAYS SO. Nothing else in the system
    # can: a missing trailer is never a refusal (it is additive), so absence is
    # precisely the state the cross-check must stand down on, and a writer that
    # quietly stops writing would otherwise be invisible everywhere. Driven with
    # an evidence range that names nothing, and asserted to be a LINE and not a
    # stop — the round still records and still commits its scoreboard.
    blind = _loop_ctx(al, root, scoreboard=reviews / "scoreboard.txt")
    blind.worker["claim"] = _rev(root, "wi-401")  # binds no round
    blind.run.routing.round_verdicts = [
        ("REVIEW-A", score.parse_verdict(APPROVE), "anthropic", "model-a")
    ]
    assert al.complete_review_round(blind, "005") is None
    assert "no Review-Verdict trailer" in capsys.readouterr().err


def test_a_stale_owed_marker_over_served_evidence_redraws_nothing(tmp_path):
    """Implements: TC-205, TC-082"""
    # ROUND 033, FINDING 2. `resume_owed_round` proceeded when the marker
    # existed OR the evidence owed a phase, and `schedule_review_round` then
    # read the empty owed list as "the caller named nothing" and queued EVERY
    # declared phase — the duplicate-round class WI-560 Done-when 1 claims to
    # make unrepresentable, re-entered through an optional argument.
    #
    # The state is reachable, not contrived: `clear_review_owed` fires inside
    # `complete_review_round`, which runs only AFTER the last reviewer session
    # has committed its verdict file, so a run killed in that window — or a
    # final reviewer session that commits and then times out — leaves exactly
    # marker-present with evidence-complete.
    al = _al()
    root = rounds_repo(tmp_path, policy="2")
    # The train's own BUILD trailer, without which this test's premise is
    # hollow: `review_owed_by_evidence` scans `base..HEAD` for the assigned
    # WIs' trailers first, so a fixture that commits no `WI: WI-401` makes it
    # answer off an EMPTY scan. Written that way, the `== []` below asserted
    # "both phases served" against evidence the derivation never read — the
    # round-033 defect reproduced inside the regression written to close it,
    # and the reason `resume_owed_round` could invert its C2 contract with
    # this test still passing (ROUND 034).
    _git(root, "checkout", "-q", "wi-401")
    (root / "src" / "widget.py").write_text(
        "VALUE = 2\n", encoding="utf-8", newline="\n"
    )
    _commit(root, "WI-401: close\n\nWI: WI-401", when=T_CODE + 50)
    _git(root, "checkout", "-q", "main")
    add_round(root, 3)
    add_round(root, 4, round_phase="REVIEW-B", when=T_LATER + 100)
    _git(root, "checkout", "-q", "wi-401")
    ctx = _loop_ctx(al, root, rp_int=2)
    setup = types.SimpleNamespace(
        worker=ctx.worker,
        routing=types.SimpleNamespace(managed=True, registry={}),
    )
    assert al.review_owed_by_evidence(root, ctx.worker, 2) == [], (
        "both declared phases were served at this tree — the premise, and it "
        "is now READ: `[]` here is the derivation's answer, not its silence"
    )
    al.write_review_owed(root, ctx.worker, ctx.run.routing, "reviewer outage")
    assert al.read_review_owed(root), "the stale marker survived, as it does"

    al.resume_owed_round(root, setup, ctx.run.routing, 2, root / "docs" / "iteration")
    assert ctx.run.routing.review_queue == [], (
        "the evidence decides alone; a surviving marker contributes advisory "
        "fields and never a round"
    )

    # The opposite, without which "schedule nothing" would pass vacuously: a
    # rework re-owes the round, one served phase is redrawn at the new tree,
    # and the resume queues the other one and ONLY that one.
    (root / "src" / "widget.py").write_text(
        "VALUE = 9\n", encoding="utf-8", newline="\n"
    )
    _commit(root, "WI-401: rework\n\nWI: WI-401", when=T_LATER + 200)
    add_round(root, 6, when=T_LATER + 300)
    _git(root, "checkout", "-q", "wi-401")
    al.resume_owed_round(root, setup, ctx.run.routing, 2, root / "docs" / "iteration")
    assert ctx.run.routing.review_queue == ["REVIEW-B"]


def test_a_resume_that_cannot_read_its_evidence_still_draws_the_parked_round(
    tmp_path,
):
    # ROUND 034, and the other half of round 033 finding 2. Making the evidence
    # the only trigger exposed the case where there is no evidence to trigger
    # on: `default_base` merge-bases to HEAD whenever the primary checkout IS
    # the lane branch (its own docstring names the single-checkout run and the
    # fixtures), so a RESUMED run of that shape scans an empty `base..HEAD`,
    # every assigned WI reads unbuilt, and the derivation cannot say. Reading
    # that silence as "nothing owed" dropped a genuinely parked round and ran
    # another BUILD — the C2 contract inverted.
    #
    # IN-PROCESS, and that is the point. The end-to-end test that caught this
    # lives in `test_agent_loop_review`, which `conftest.SLOW_MODULES` drops
    # from the smoke tier — so the inversion kept failing on the branch for five
    # commits under passing commit checks. The guard belongs where the checks run.
    al = _al()
    root = rounds_repo(tmp_path)
    _git(root, "checkout", "-q", "wi-401")
    (root / "src" / "widget.py").write_text(
        "VALUE = 2\n", encoding="utf-8", newline="\n"
    )
    _commit(root, "WI-401: close\n\nWI: WI-401", when=T_CODE + 50)

    # The run that PARKED the round: a real base, evidence it can read, and a
    # round genuinely owed (no verdict file exists at this tree).
    parked = _loop_ctx(al, root)
    assert al.review_owed_by_evidence(root, parked.worker) == ["REVIEW-A"]
    al.write_review_owed(root, parked.worker, parked.run.routing, "reviewer outage")

    # The RESUMED run, blind: its base is the branch tip, so the range holding
    # the train's own trailer is empty.
    blind = dict(parked.worker, base=_rev(root, "wi-401"))
    assert al.review_owed_by_evidence(root, blind) is None, (
        "cannot say — the three answers are distinct, and this is not `[]`"
    )
    setup = types.SimpleNamespace(
        worker=blind,
        routing=types.SimpleNamespace(managed=True, registry={}),
    )
    resumed = al.RoutingState(1, 900, set(), 3, {})
    al.resume_owed_round(root, setup, resumed, 1, root / "docs" / "iteration")
    assert resumed.review_queue == ["REVIEW-A"], (
        "the marker's advisory base re-points the SAME derivation at the range "
        "that holds the trailer; the committed facts still give the answer"
    )

    # The opposite arm, without which the fix would just be the old OR: with no
    # marker there is nothing that says a round was ever parked, and a train
    # whose build evidence is simply not in range yet must draw NOTHING.
    al.clear_review_owed(root)
    still_building = al.RoutingState(1, 900, set(), 3, {})
    al.resume_owed_round(root, setup, still_building, 1, root / "docs" / "iteration")
    assert still_building.review_queue == []


# --- the MECHANICAL adjudication close, the second disposable commit -----------
# Measured 2026-09-03 on WI-586. An adjudication lane cannot obey "close before
# the final verdict round": the round is drawn while the row is still in
# `active/`, and `handback.close_adjudication` moves the spec afterwards, at the
# worker's DONE. `docs/work/` is IN the identity, so that machine-authored move
# staled the APPROVE that had just judged the row, the merge slot refused "no
# logged review round names its current tree", and a supervisor hand-compiled a
# legacy rollup. The close is peeled on exactly the refresh commit's argument.


#: The one claimed row every peel arm uses, and the second row the no-peel arms
#: add (a second lane's claim, or a second row in the lane's own claim). Both are `(WI id, spec filename)`, the pair shape the real writer path
#: (`integrate._claimed_specs` -> `handback.close_adjudication`) carries.
_ROW = ("WI-401", "WI-401-dispose.md")
_ROW_2 = ("WI-402", "WI-402-adjacent.md")
#: The SECOND lane a two-branch close reaches into — the shape no real close
#: has, since a close only ever holds its own branch's claims.
_OTHER_LANE = "wi-402"


def _write_file(root, rel, text="touched\n"):
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")
    return path


def _claim_commit(root, when=T_CODE + 10, rows=(_ROW,), seed=(), foreign=()):
    """The lane carrying its claimed adjudication spec(s) in `active/<branch>/` —
    the tree the round judges.

    `seed` writes further files in the same commit, so a later close can be
    driven DESTROYING one of them; `foreign` puts rows under a SECOND lane's
    `active/` directory, a second deletion the one-row clause refuses."""
    _git(root, "checkout", "-q", "wi-401")
    body = '+++\nid = "{}"\n+++\n\n## Dispositions\n\nthe judged drafts.\n'
    for lane, lane_rows in (("wi-401", rows), (_OTHER_LANE, foreign)):
        for wi_id, name in lane_rows:
            _write_file(
                root, "docs/work/active/{}/{}".format(lane, name), body.format(wi_id)
            )
    for rel in seed:
        _write_file(root, rel, "an earlier, already-judged record.\n")
    _commit(root, "adjudicate: the verdict\n\nWI: WI-401", when=when)
    _git(root, "checkout", "-q", "main")


def _mechanical_close(
    root,
    when=T_LATER + 200,
    subject=None,
    also=None,
    remove=None,
    rows=(_ROW,),
    foreign=(),
):
    """The machinery's own close commit: the spec(s) move `active/` ->
    `complete/` under the composed subject.

    The keyword arms drive one verification each: `subject` a message the
    machinery would not have composed, `also` a path the close ADDED (outside
    `docs/work/`, or an unpaired one inside it), `remove` a path it DESTROYED,
    `rows` a close moving more than the lane's one row, and `foreign` the rows
    moved out of a SECOND lane's `active/` directory. The subject is the one
    the one-item writer composes, for the lane's first row."""
    _git(root, "checkout", "-q", "wi-401")
    for lane, lane_rows in (("wi-401", rows), (_OTHER_LANE, foreign)):
        for _wi_id, name in lane_rows:
            src = root / "docs" / "work" / "active" / lane / name
            _write_file(
                root,
                "docs/work/complete/{}".format(name),
                src.read_text(encoding="utf-8"),
            )
            src.unlink()
    if also:
        _write_file(root, also)
    if remove:
        (root / remove).unlink()
    composed = ks.mechanical_close_subject(rows[0][0])
    _commit(
        root,
        (subject or composed)
        + "\n\nthe machinery archives the judged row.\n\nWI: WI-401",
        when=when,
    )
    _git(root, "checkout", "-q", "main")


def test_the_mechanical_close_does_not_stale_the_round_it_follows(tmp_path):
    """Implements: TC-205"""
    root = rounds_repo(tmp_path)
    _claim_commit(root)
    add_round(root, 3)
    judged = _rev(root, "wi-401")
    # The gate is satisfied at the tree the round actually read.
    assert integ._verdict_gate(root, "wi-401", {"WI-401": "merged"}) is None

    _mechanical_close(root)
    # The close REALLY moved the non-record tree — without this the test would
    # pass on a peel that had nothing to do.
    assert kv.tree_identity(root, "wi-401") != kv.tree_identity(root, judged)
    assert kv.governing_identity(root, "wi-401") == kv.tree_identity(root, judged)
    assert integ._verdict_gate(root, "wi-401", {"WI-401": "merged"}) is None
    # ...and with NO legacy rollup anywhere: the migration window is not what
    # cleared it.
    assert not (root / "docs" / "reviews" / "WI-401-REVIEW-A.md").exists()

    # The station's refresh stacks on top exactly as it does elsewhere, and the
    # two peels compose.
    _git(root, "checkout", "-q", "wi-401")
    work = _refresh_commit(root, "wi-401", T_LATER + 300)
    assert kv.governing_identity(root, "wi-401") == kv.tree_identity(root, judged)
    assert kv.tree_identity(root, work) != kv.tree_identity(root, judged)
    _git(root, "checkout", "-q", "main")
    assert integ._verdict_gate(root, "wi-401", {"WI-401": "merged"}) is None


def test_only_the_machinerys_own_close_subject_peels(tmp_path):
    """Implements: TC-205"""
    # A hand-written close is an ordinary work commit: it moved the tree and the
    # round no longer names it. Fails toward MORE review, which is the direction
    # every unverified step here takes.
    root = rounds_repo(tmp_path)
    _claim_commit(root)
    add_round(root, 3)
    _mechanical_close(root, subject="close: WI-401 -> complete/")
    refusal = integ._verdict_gate(root, "wi-401", {"WI-401": "merged"})
    assert refusal is not None and "names its current tree" in refusal


def test_a_forged_mechanical_close_middle_does_not_peel(tmp_path):
    """Implements: TC-205"""
    # The outer vocabulary is public and therefore forgeable. The owning
    # peel binds its middle to the WI id the real active/ -> complete/ move
    # carries, so affix-shaped prose cannot turn an ordinary work commit into a
    # disposable machinery close.
    root = rounds_repo(tmp_path)
    _claim_commit(root)
    add_round(root, 3)
    _mechanical_close(root, subject=ks.mechanical_close_subject("NOT-A-WI-ID"))
    forged = _rev(root, "wi-401")
    assert kv.mechanical_close_peel(root, forged) is None
    refusal = integ._verdict_gate(root, "wi-401", {"WI-401": "merged"})
    assert refusal is not None and "names its current tree" in refusal


def test_a_close_that_reached_outside_docs_work_does_not_peel(tmp_path):
    """Implements: TC-205"""
    # The path confinement: a close whose relink (or anything else) touched a
    # product file changed something a reviewer could conclude differently
    # about, so it is not disposable.
    root = rounds_repo(tmp_path)
    _claim_commit(root)
    add_round(root, 3)
    _mechanical_close(root, also="src/widget.py")
    refusal = integ._verdict_gate(root, "wi-401", {"WI-401": "merged"})
    assert refusal is not None and "names its current tree" in refusal


def test_a_close_that_smuggles_a_new_spec_in_does_not_peel(tmp_path):
    """Implements: TC-205"""
    # INSIDE docs/work/ is not enough. An addition that is not one half of the
    # move is a brand-new spec entering the tree, and peeling would measure it
    # at the parent, where no reviewer ever saw it.
    root = rounds_repo(tmp_path)
    _claim_commit(root)
    add_round(root, 3)
    _mechanical_close(root, also="docs/work/queued/WI-999-smuggled.md")
    assert kv.mechanical_close_peel(root, _rev(root, "wi-401")) is None
    refusal = integ._verdict_gate(root, "wi-401", {"WI-401": "merged"})
    assert refusal is not None and "names its current tree" in refusal


def test_a_close_that_destroys_an_archived_record_does_not_peel(tmp_path):
    """Implements: TC-205"""
    # The same clause on the destructive side, which is the sharper one: the
    # close deletes an ALREADY-TERMINAL row that no part of this move is
    # about, so peeling would carry unreviewed data loss past the gate.
    root = rounds_repo(tmp_path)
    terminal = "docs/work/complete/WI-300-terminal.md"
    _claim_commit(root, seed=(terminal,))
    add_round(root, 3)
    _mechanical_close(root, remove=terminal)
    assert kv.mechanical_close_peel(root, _rev(root, "wi-401")) is None
    refusal = integ._verdict_gate(root, "wi-401", {"WI-401": "merged"})
    assert refusal is not None and "names its current tree" in refusal


def test_a_close_reaching_into_a_second_lanes_claims_does_not_peel(tmp_path):
    """Implements: TC-205"""
    # A close that also archived ANOTHER lane's claimed row: every path is
    # under docs/work/, every deletion is paired with its own addition, and
    # the subject is the one the writer composes for the lane's own row. It is
    # refused by the one-row clause (two deletions), which implies the one
    # source branch, so a row this branch never held a claim over cannot ride
    # the peel past the gate.
    root = rounds_repo(tmp_path)
    _claim_commit(root, foreign=(_ROW_2,))
    add_round(root, 3)
    _mechanical_close(root, foreign=(_ROW_2,))
    assert kv.mechanical_close_peel(root, _rev(root, "wi-401")) is None
    refusal = integ._verdict_gate(root, "wi-401", {"WI-401": "merged"})
    assert refusal is not None and "names its current tree" in refusal


def test_a_mechanical_close_moving_two_rows_does_not_peel(tmp_path):
    """Implements: TC-205"""
    # The peel admits a mechanical close moving exactly one row. A close that
    # archived two rows out of the lane's own claim, under the joined subject
    # the earlier multi-row writer composed, is not one the one-item writer
    # composes, so it declines to peel and the gate fails toward more review:
    # the round no longer names the lane's tree. The subject is that writer's
    # literal output, which the one-id composer cannot produce, so this case
    # pins the historical shape; the case below pins the row count alone.
    root = rounds_repo(tmp_path)
    rows = (_ROW, _ROW_2)
    _claim_commit(root, rows=rows)
    add_round(root, 3)
    judged = _rev(root, "wi-401")
    joined = "adjudicate: WI-401, WI-402 -> complete/ (mechanical close)"
    _mechanical_close(root, rows=rows, subject=joined)

    closed = _rev(root, "wi-401")
    assert kv.tree_identity(root, closed) != kv.tree_identity(root, judged)
    assert kv.mechanical_close_peel(root, closed) is None
    refusal = integ._verdict_gate(root, "wi-401", {"WI-401": "merged"})
    assert refusal is not None and "names its current tree" in refusal


def test_a_two_row_close_under_the_one_id_subject_does_not_peel(tmp_path):
    """Implements: TC-205"""
    # The same two-row move out of the lane's own claim, now under the subject
    # the current writer composes for the lane's first row. The subject
    # matches what the one-id composer writes, so the row count is the only
    # rule that can refuse it: a pairing rule that admitted any number of
    # paired moves would peel this close past the gate.
    root = rounds_repo(tmp_path)
    rows = (_ROW, _ROW_2)
    _claim_commit(root, rows=rows)
    add_round(root, 3)
    judged = _rev(root, "wi-401")
    _mechanical_close(root, rows=rows)

    closed = _rev(root, "wi-401")
    message = _git(root, "log", "-1", "--format=%s", closed).strip()
    assert message == ks.mechanical_close_subject("WI-401")
    assert kv.tree_identity(root, closed) != kv.tree_identity(root, judged)
    assert kv.mechanical_close_peel(root, closed) is None
    refusal = integ._verdict_gate(root, "wi-401", {"WI-401": "merged"})
    assert refusal is not None and "names its current tree" in refusal


def _empty_close(root, when=T_LATER + 300):
    """The composed close subject on a commit that moved NOTHING. Real git, via
    `--allow-empty`, because an empty diff is the one close shape a fixture
    cannot reach by writing files."""
    import os

    env = dict(os.environ)
    stamp = "@{} +0000".format(when)
    env["GIT_AUTHOR_DATE"] = stamp
    env["GIT_COMMITTER_DATE"] = stamp
    _git(root, "checkout", "-q", "wi-401")
    _git(
        root,
        "commit",
        "-q",
        "--allow-empty",
        "-m",
        ks.mechanical_close_subject("WI-401")
        + "\n\nthe machinery archives the judged row.\n\nWI: WI-401",
        env=env,
    )
    rev = _rev(root, "wi-401")
    _git(root, "checkout", "-q", "main")
    return rev


def test_an_empty_close_is_refused_and_the_walk_covers_it_regardless(tmp_path):
    """Implements: TC-205"""
    root = rounds_repo(tmp_path)
    _claim_commit(root)
    add_round(root, 3)
    judged = _rev(root, "wi-401")
    _mechanical_close(root)
    assert kv.governing_identity(root, "wi-401") == kv.tree_identity(root, judged)

    empty = _empty_close(root)
    # THE BOUNDARY, and the one-row clause owns its refusal: a commit that
    # moved nothing deletes no `active/` row, and a close must delete exactly
    # one, so the shape is refused before any subject is compared. No empty-id
    # subject is ever composed either: the subject composer takes one id and
    # refuses anything else. There is deliberately no separate non-emptiness
    # clause: it could only fire where the one-row clause already had, which
    # is the definition of untestable.
    assert kv.mechanical_close_peel(root, empty) is None
    # AND THE REFUSAL STRANDS NOTHING, which is why it is safe to make it: an
    # empty commit preserves the identity by construction, so `governing_rev`'s
    # walk-through step reaches the real close underneath either way.
    assert kv.governing_identity(root, "wi-401") == kv.tree_identity(root, judged)
    assert integ._verdict_gate(root, "wi-401", {"WI-401": "merged"}) is None


# --- the MINOR-only rule, and the round no unchanged tree earns ---------------
#
# Two 2026-09-03/04 measurements, one for each half. Four review rounds refused
# a lane over a single `[MINOR]` finding each (WI-586 rounds 006 and 010, WI-590
# round 013), every refusal costing a rework session AND another round; and a
# rework that DECLINED a finding committed only its `docs/reviews/` answer, so
# the tree identity never moved, the next round approved the same tree, and the
# merge slot refused the pair as a reroll-until-green.

MINOR_ONLY = (
    "# Review A\n\nModel: test/reviewer\n\n"
    "- [MINOR] src/widget.py:1 -> a wording nit -> reword it -> @owner\n\n"
    "VERDICT: CHANGES-REQUESTED findings=1\n"
)
MINOR_AND_MAJOR = (
    "# Review A\n\nModel: test/reviewer\n\n"
    "- [MINOR] src/widget.py:1 -> a wording nit -> reword it -> @owner\n"
    "- [MAJOR] src/widget.py:1 -> wrong -> fix it -> @owner\n\n"
    "VERDICT: CHANGES-REQUESTED findings=2\n"
)
NO_FINDINGS_REFUSAL = (
    "# Review A\n\nModel: test/reviewer\n\nVERDICT: CHANGES-REQUESTED findings=0\n"
)


@pytest.mark.parametrize(
    "word,severities,expected",
    [
        # The rule itself.
        ("CHANGES-REQUESTED", ["MINOR"], "APPROVE"),
        ("CHANGES-REQUESTED", ["MINOR", "MINOR"], "APPROVE"),
        # Mixed severity: one non-MINOR anywhere keeps the refusal.
        ("CHANGES-REQUESTED", ["MINOR", "MAJOR"], "CHANGES-REQUESTED"),
        ("CHANGES-REQUESTED", ["BLOCKER"], "CHANGES-REQUESTED"),
        # A refusal naming NOTHING is a different defect and stays a refusal —
        # `all()` over an empty sequence would otherwise promote it silently.
        ("CHANGES-REQUESTED", [], "CHANGES-REQUESTED"),
        # Every other word is returned untouched, unparseable ones included.
        ("APPROVE", ["MINOR"], "APPROVE"),
        (None, ["MINOR"], None),
    ],
)
def test_effective_verdict_reads_the_findings_not_only_the_word(
    word, severities, expected
):
    assert kv.effective_verdict(word, severities) == expected


def test_a_minor_only_refusal_clears_the_gate_and_the_file_is_untouched(tmp_path):
    # The GATE arm of the rule (`round_entries` -> `_round_refusal`). Without it
    # a lane the loop routed as APPROVE would still be refused at the merge slot
    # — the same wasted round with one extra hop.
    root = rounds_repo(tmp_path)
    sha = add_round(root, 3, text=MINOR_ONLY)
    assert integ._verdict_gate(root, "wi-401", {"WI-401": "merged"}) is None
    # THE RECORD STAYS WHAT THE REVIEWER WROTE: the rule transforms what the
    # readers DO with a verdict, never the round file.
    path = "docs/reviews/wi-401/003-REVIEW-A-{}.md".format(sha)
    assert "VERDICT: CHANGES-REQUESTED findings=1" in _git(
        root, "show", "wi-401:" + path
    )


def test_a_minor_beside_a_major_still_refuses(tmp_path):
    root = rounds_repo(tmp_path)
    add_round(root, 3, text=MINOR_AND_MAJOR)
    refusal = integ._verdict_gate(root, "wi-401", {"WI-401": "merged"})
    assert refusal is not None and "not an APPROVE" in refusal


def test_a_refusal_naming_no_finding_at_all_still_refuses(tmp_path):
    root = rounds_repo(tmp_path)
    add_round(root, 3, text=NO_FINDINGS_REFUSAL)
    refusal = integ._verdict_gate(root, "wi-401", {"WI-401": "merged"})
    assert refusal is not None and "not an APPROVE" in refusal


def _built_lane_with_a_round(tmp_path, text=CHANGES):
    """`wi-401` BUILT (its `WI:` trailer committed) and carrying one logged
    round at the tree that trailer left — the state a rework session starts in.
    """
    root = rounds_repo(tmp_path)
    _git(root, "checkout", "-q", "wi-401")
    (root / "src" / "widget.py").write_text(
        "VALUE = 2\n", encoding="utf-8", newline="\n"
    )
    _commit(root, "WI-401: the widget\n\nWI: WI-401", when=T_CODE + 5)
    _git(root, "checkout", "-q", "main")
    add_round(root, 3, text=text)
    return root


def _rework(root, path, body, when=T_LATER + 50):
    """One rework commit on `wi-401`; returns its sha (the loop's `after`)."""
    _git(root, "checkout", "-q", "wi-401")
    target = root / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(body, encoding="utf-8", newline="\n")
    _commit(root, "rework: answer the finding", when=when)
    after = _rev(root, "wi-401")
    _git(root, "checkout", "-q", "main")
    return after


def _drive_committing_build(root, after):
    """`build_bookkeeping` at exactly the point a committing rework reaches it.
    Returns (agent_loop module, LoopContext, its return value)."""
    al = _al()
    ctx = _loop_ctx(al, root)
    plan = {"phase": "BUILD", "route_id": "b", "route_family": "anthropic"}
    code = al.build_bookkeeping(
        ctx, plan, "COMMITTED", 0, ["deadbeef"], after, "WI-401", 0.0
    )
    return al, ctx, code


def test_a_record_only_rework_draws_no_round_and_pages(tmp_path, capsys):
    # The measured 2026-09-03 waste: the rework DECLINED the finding and
    # committed only its answer under `docs/reviews/` — a record path the
    # identity is built to ignore — so a second round would have judged the very
    # tree the first one already judged, and `_round_refusal` would have read
    # the pair as a reroll-until-green.
    root = _built_lane_with_a_round(tmp_path)
    after = _rework(
        root, "docs/reviews/wi-401/dispositions.md", "The finding is declined.\n"
    )
    _al_mod, ctx, code = _drive_committing_build(root, after)

    st = ctx.run.routing
    assert st.review_queue == []  # no round drawn on the unchanged tree
    out = capsys.readouterr().out
    assert "rework changed no non-record path" in out
    assert "a round on the same tree would be refused as a reroll" in out
    # The existing ladder, at a loop-held hold: the run does not stop, the next
    # session is the DESIGN-CHECK the page degrades to (operator ruling
    # 2026-09-03 leaves that degrade uncapped).
    assert code is None
    assert st.next_phase == "DESIGN-CHECK"


def test_a_rework_that_moves_the_spec_draws_its_round(tmp_path, capsys):
    # The other answer, and the one that must not regress: a rework touching a
    # NON-record path moves the identity, so the round is owed and drawn exactly
    # as before. `docs/work/` is deliberately inside the identity (WI-378).
    root = _built_lane_with_a_round(tmp_path)
    after = _rework(
        root, "docs/work/active/wi-401/WI-401-widget.md", "# WI-401\n\nreworked\n"
    )
    _al_mod, ctx, code = _drive_committing_build(root, after)

    st = ctx.run.routing
    assert st.review_queue == ["REVIEW-A"]
    assert code is None
    assert "scheduling review round" in capsys.readouterr().out
    assert st.next_phase != "DESIGN-CHECK"


# --- WI-884: only the fresh full-lane round from the claim base gates ---------
#
# The three gate hazards WI-847's builder found, each driven on the real gate:
# a lane whose only rounds are NARROW fell through to the legacy hand-rollup
# window; a narrow APPROVE at the tip raised the unchanged-rework page; and the
# gate's base was the merge-base with trunk, which a refresh moves. Then the
# Trust ruling's invalid evidence: a partial or refusable round file.


def _gate(root):
    return integ._verdict_gate(root, "wi-401", {"WI-401": "merged"})


def test_a_lane_with_only_narrow_rounds_does_not_clear_the_gate(tmp_path):
    """Implements: TC-205"""
    root = rounds_repo(tmp_path)
    add_round(root, 3, kind="narrow")
    # The legacy window it used to fall through to: a hand-authored APPROVE
    # naming this tree, which must not clear it either.
    _git(root, "checkout", "-q", "wi-401")
    rollup = root / "docs" / "reviews" / "WI-401-REVIEW-A.md"
    rollup.write_text(APPROVE, encoding="utf-8", newline="\n")
    _commit(root, "a hand-compiled rollup", when=T_LATER + 50)
    _git(root, "checkout", "-q", "main")

    refusal = _gate(root)
    assert refusal is not None, "a narrow verdict (or the legacy rollup) cleared"
    assert "no fresh full-lane review round" in refusal
    assert "narrow round never clears" in refusal
    # ...and the schedulers' reading of the same evidence owes the full round.
    want = kv.governing_identity(root, "wi-401")
    entries = kv.branch_entries(root, "wi-401", claim(root), want, score.parse_verdict)
    assert entries == [] and kv.phases_owed(entries, 1) == ["REVIEW-A"]

    add_round(root, 4, when=T_LATER + 100)  # the fresh full-lane round
    assert _gate(root) is None


def test_a_full_round_from_a_retained_session_does_not_clear_the_gate(tmp_path):
    """Implements: TC-205"""
    # "From a session minted for that review": the service records a retained
    # session's generation, and such a session is not fresh.
    root = rounds_repo(tmp_path)
    add_round(root, 3, gen="2")
    assert "no fresh full-lane review round" in _gate(root)


def _final_reviewer(root, body):
    """Declare `[reviewer]` on the trunk the gate reads (WI-887)."""
    (root / "docs" / "process.toml").write_text(body, encoding="utf-8", newline="\n")
    _commit(root, "declare the final reviewer", when=T_CODE + 5)


PERSISTED = '[reviewer]\ncontext_reset_pct = 50\nfinal_reviewer = "persisted"\n'


def test_in_persisted_mode_the_final_reviewers_resumed_round_clears_the_gate(
    tmp_path,
):
    """Implements: TC-205"""
    # WI-887's Trust ruling: in persisted mode the gate accepts a session
    # resumed from the persisted final reviewer's own scope. The coordinator
    # records that fact itself: the loop renders the `final` kind only for a
    # full round its draw kept under the final stage (D-001).
    root = rounds_repo(tmp_path)
    _final_reviewer(root, PERSISTED)
    add_round(root, 3, kind="final", gen="2")
    assert _gate(root) is None
    want = kv.governing_identity(root, "wi-401")
    entries = kv.branch_entries(root, "wi-401", claim(root), want, score.parse_verdict)
    assert kv.phases_owed(entries, 1) == []


def test_a_retained_full_round_never_clears_the_gate_in_persisted_mode(tmp_path):
    """Implements: TC-205"""
    # Review 001 F1: a `full` round from a retained session is not the final
    # reviewer's by inference from the mode word; only the recorded `final`
    # kind says so. A fresh full round still clears it in either mode.
    root = rounds_repo(tmp_path)
    _final_reviewer(root, PERSISTED)
    add_round(root, 3, gen="2")
    assert "no fresh full-lane review round" in _gate(root)
    add_round(root, 4, when=T_LATER + 100)
    assert _gate(root) is None


@pytest.mark.parametrize(
    "body",
    [
        '[reviewer]\nfinal_reviewer = "persisted"\n',  # retention off: fresh
        '[reviewer]\ncontext_reset_pct = 0\nfinal_reviewer = "persisted"\n',
        "[reviewer]\ncontext_reset_pct = 50\n",  # fresh mode
    ],
)
def test_a_final_round_clears_the_gate_only_with_both_dials_on(tmp_path, body):
    """Implements: TC-205"""
    root = rounds_repo(tmp_path)
    _final_reviewer(root, body)
    add_round(root, 3, kind="final", gen="2")
    assert "no fresh full-lane review round" in _gate(root)


def test_a_resumed_iteration_sessions_verdict_does_not_clear_the_gate(tmp_path):
    """Implements: TC-205"""
    # In either mode: an iteration reviewer's resumed session serves a narrow
    # round, and a narrow verdict steers iteration and never gates.
    root = rounds_repo(tmp_path)
    _final_reviewer(root, PERSISTED)
    add_round(root, 3, kind="narrow", gen="3")
    assert "no fresh full-lane review round" in _gate(root)
    assert not kv.tree_already_judged(root, "wi-401", claim(root), score.parse_verdict)


@pytest.mark.parametrize(
    "body",
    [
        "[reviewer]\ncontext_reset_pct = 50\n",  # fresh, the default
        '[reviewer]\nfinal_reviewer = "Persisted"\n',  # malformed: reads fresh
        "[reviewer]\nfinal_reviewer = true\n",  # not a word: reads fresh
    ],
)
def test_in_fresh_mode_a_resumed_full_round_still_holds_the_gate(tmp_path, body):
    """Implements: TC-205"""
    root = rounds_repo(tmp_path)
    _final_reviewer(root, body)
    add_round(root, 3, gen="2")
    assert "no fresh full-lane review round" in _gate(root)
    add_round(root, 4, when=T_LATER + 100)  # a fresh full-lane round clears it
    assert _gate(root) is None


def test_a_lane_with_no_claim_commit_holds_and_names_it(tmp_path):
    """Implements: TC-205"""
    root = git_repo(tmp_path)
    docs = root / "docs"
    docs.mkdir(exist_ok=True)
    (docs / "review-policy").write_text("1\n", encoding="utf-8", newline="\n")
    _commit(root, "declare the review policy", when=T_BASE)
    _git(root, "checkout", "-q", "-b", "wi-401")
    (root / "src").mkdir(exist_ok=True)
    (root / "src" / "widget.py").write_text("V = 1\n", encoding="utf-8", newline="\n")
    _commit(root, "feat: the widget", when=T_CODE)
    _git(root, "checkout", "-q", "main")
    add_round(root, 3, base=_rev(root, "main"))  # a full round over the merge-base

    refusal = _gate(root)
    assert refusal is not None and "no readable claim commit" in refusal


def test_the_gate_range_survives_a_trunk_refresh(tmp_path):
    """Implements: TC-205"""
    root = rounds_repo(tmp_path)
    claimed = claim(root)
    # Trunk moves on (another lane lands), and the lane refreshes onto it.
    (root / "other.txt").write_text("another lane\n", encoding="utf-8", newline="\n")
    _commit(root, "feat: another lane lands", when=T_CODE + 20)
    _git(root, "checkout", "-q", "wi-401")
    _git(root, "merge", "-q", "--no-edit", "main")
    _git(root, "checkout", "-q", "main")
    moved = _git(root, "merge-base", "main", "wi-401").strip()
    assert moved != claimed, "the refresh must really move the merge-base"
    assert claim(root) == claimed, "the claim base is not moved by a refresh"

    # A "full" round whose range starts at the MOVED merge-base covers only
    # part of the lane, so it does not gate...
    add_round(root, 3, base=moved)
    refusal = _gate(root)
    assert refusal is not None and claimed[:10] in refusal
    # ...and the round over the whole lane, claim base to tip, does.
    add_round(root, 4, when=T_LATER + 100)
    assert _gate(root) is None


@pytest.mark.parametrize(
    "text, reviewed",
    [
        ("# Review A\n\nModel: test/reviewer\n\n- [MAJOR] src/w", True),  # partial
        (APPROVE, False),  # no `Reviewed: <sha>` opener
        ("# Review A\n\nVERDICT: APPROVE findings=2\n", True),  # count mismatch
        ("# Review A\n\nVERDICT: CHANGES-REQUESTED findings=0\n", True),
        (APPROVE, "\nReviewed: {}\n\n"),  # the opener is not the first line
        (APPROVE, "  Reviewed: {}\n\n"),  # leading whitespace on the opener
        (APPROVE, "Reviewed: {} \n\n"),  # trailing whitespace on the opener
    ],
)
def test_a_partial_or_refusable_round_file_does_not_clear_the_gate(
    tmp_path, text, reviewed
):
    """Implements: TC-205"""
    root = rounds_repo(tmp_path)
    add_round(root, 3)  # an earlier APPROVE at the same tree
    assert _gate(root) is None
    add_round(root, 4, text=text, reviewed=reviewed, when=T_LATER + 100)

    refusal = _gate(root)
    assert refusal is not None, "invalid evidence cleared, or an older APPROVE did"
    assert "REVIEW-A has no valid verdict" in refusal
    # Invalid evidence is no verdict of either kind: the round is owed again.
    want = kv.governing_identity(root, "wi-401")
    entries = kv.branch_entries(root, "wi-401", claim(root), want, score.parse_verdict)
    assert kv.phases_owed(entries, 1) == ["REVIEW-A"]


def test_the_filing_check_is_the_one_the_gate_applies():
    """Implements: TC-205"""
    sha = "a" * 40
    good = "Reviewed: {}\n\n{}".format(sha, APPROVE)
    assert kv.filing_refusal(good, sha, score.parse_verdict) is None
    assert "Reviewed:" in kv.filing_refusal(APPROVE, sha, score.parse_verdict)
    garbled = "Reviewed: {}\n\nVERDICT: APPROVE\n".format(sha)
    assert kv.filing_refusal(garbled, sha, score.parse_verdict)
    # The opener is the FIRST PHYSICAL LINE, exactly: its line ending (LF or
    # CRLF) is not part of it, but no line is skipped and nothing is stripped.
    crlf = good.replace("\n", "\r\n")
    assert kv.filing_refusal(crlf, sha, score.parse_verdict) is None
    trailing = good.replace(sha, sha + " ", 1)
    feed = "Reviewed: {}\x0cx\n\n{}".format(sha, APPROVE)
    for bad in ("\n" + good, "\r\n" + good, " " + good, "\t" + good, trailing, feed):
        assert "Reviewed:" in kv.filing_refusal(bad, sha, score.parse_verdict)


def test_a_narrow_approve_at_the_tip_does_not_raise_the_unchanged_rework_page(
    tmp_path, capsys
):
    """Implements: TC-205"""
    # A full round refused; the rework moved the tree; a NARROW round approved
    # the rework at the tip. The fresh full-lane round is now owed and must be
    # drawn: no page, and nothing reads the narrow APPROVE as a served tree.
    root = _built_lane_with_a_round(tmp_path)
    _rework(root, "src/widget.py", "VALUE = 3\n")
    add_round(root, 4, kind="narrow", when=T_LATER + 100)
    assert not kv.tree_already_judged(root, "wi-401", claim(root), score.parse_verdict)

    _al_mod, ctx, code = _drive_committing_build(root, _rev(root, "wi-401"))
    st = ctx.run.routing
    assert code is None
    assert st.review_queue == ["REVIEW-A"], "the full-lane round was not drawn"
    assert "rework changed no non-record path" not in capsys.readouterr().out


def test_an_invalid_round_file_at_the_tip_raises_no_page_either(tmp_path):
    """Implements: TC-205"""
    root = _built_lane_with_a_round(tmp_path, text="# Review A\n\n- [MAJOR] x")
    assert not kv.tree_already_judged(root, "wi-401", claim(root), score.parse_verdict)


@pytest.mark.parametrize("text", [APPROVE, CHANGES, "# Review A\n\n- [MAJOR] x"])
def test_with_no_base_nothing_is_judged_and_only_a_verdict_judges(tmp_path, text):
    """Implements: TC-205"""
    # LLR-207's two arms, each beside its opposite: a logged round sits at the
    # lane's current tree in every case. With the claim base, the tree reads
    # judged exactly when that round's entry CARRIES a verdict (APPROVE or
    # CHANGES-REQUESTED) and not for an entry whose file parses to none. With
    # no base - None or empty - it never reads judged, whatever sits there.
    root = _built_lane_with_a_round(tmp_path, text=text)
    want = kv.governing_identity(root, "wi-401")
    entries = kv.branch_entries(root, "wi-401", claim(root), want, score.parse_verdict)
    assert len(entries) == 1, "the round is an entry at this tree in every case"
    carries = entries[0][2] is not None
    assert carries == (text != "# Review A\n\n- [MAJOR] x")

    judged = kv.tree_already_judged
    assert judged(root, "wi-401", claim(root), score.parse_verdict) is carries
    for no_base in (None, ""):
        assert judged(root, "wi-401", no_base, score.parse_verdict) is False


def test_the_loop_draws_narrow_rounds_and_then_the_fresh_full_lane_round(tmp_path):
    """Implements: TC-082"""
    # The loop's iteration, driven through its own round ladder: a refused
    # FULL round leaves its reviewed sha and round file, so the round after the
    # rework is NARROW over the rework, briefed through the narrow renderer; a
    # narrow APPROVE owes the fresh full-lane round at once.
    al = _al()
    root = rounds_repo(tmp_path)
    reviews = root / "docs" / "reviews" / "wi-401"
    ctx = _loop_ctx(al, root, scoreboard=reviews / "scoreboard.txt")
    st = ctx.run.routing
    reviewed = _rev(root, "wi-401")
    st.set_train_range("{}..{}".format(ctx.worker["base"], reviewed))
    findings = "docs/reviews/wi-401/003-REVIEW-A-{}.md".format(reviewed[:7])
    st.schedule_review_round(["REVIEW-A"])
    verdict = score.parse_verdict(CHANGES)
    st.record_review_verdict("REVIEW-A", verdict, "anthropic", "m", findings)
    assert al.complete_review_round(ctx, "004") is None
    assert st.narrow_from == (reviewed, findings)
    assert st.review_queue == []

    tip = _rev(root, "wi-401")
    brief, scope = al.review_round_brief(
        {},
        "REVIEW-A",
        "v.md",
        root=root,
        worker=ctx.worker,
        sha=tip,
        narrow_from=st.narrow_from,
    )
    assert scope == kv.format_scope(kv.NARROW, reviewed, tip)
    assert "a NARROW round" in brief and findings in brief
    narrow_log = "# review-scope: {}\n# session-gen:\n".format(scope)
    assert kv.gating_span(narrow_log) is None

    st.set_train_range("{}..{}".format(ctx.worker["base"], tip))
    st.schedule_review_round(["REVIEW-A"])
    st.record_review_verdict("REVIEW-A", score.parse_verdict(APPROVE), "openai", "m")
    assert al.complete_review_round(ctx, "005") is None
    assert st.narrow_from is None
    assert st.review_queue == ["REVIEW-A"], "the narrow APPROVE owes the full round"

    brief, scope = al.review_round_brief(
        {},
        "REVIEW-A",
        "v.md",
        root=root,
        worker=ctx.worker,
        sha=tip,
        narrow_from=st.narrow_from,
    )
    assert scope == kv.format_scope(kv.FULL, claim(root), tip)
    assert "FULL-LANE round" in brief and "Reviewed: {}".format(tip) in brief
    full_log = "# review-scope: {}\n# session-gen:\n".format(scope)
    assert kv.gating_span(full_log) == (claim(root), tip)


def test_only_a_full_round_drawn_under_the_final_stage_records_the_final_kind(
    tmp_path,
):
    """Implements: TC-205, TC-082"""
    # WI-887 D-001: the `final` kind is derived from the stage the loop's draw
    # settled (`session_keep.review_retention`), never composed by hand, so a
    # narrow round, and a full round drawn under no stage, cannot carry it.
    al = _al()
    root = rounds_repo(tmp_path)
    ctx = _loop_ctx(al, root)
    tip = _rev(root, "wi-401")

    def scope(narrow_from, stage):
        return al.review_round_brief(
            {},
            "REVIEW-A",
            "v.md",
            root=root,
            worker=ctx.worker,
            sha=tip,
            narrow_from=narrow_from,
            stage=stage,
        )[1]

    assert scope(None, "final") == "final {}..{}".format(claim(root), tip)
    assert scope(None, "") == kv.format_scope(kv.FULL, claim(root), tip)
    narrow = scope((claim(root), "f.md"), "final")
    assert narrow == kv.format_scope(kv.NARROW, claim(root), tip)
    log = "# review-scope: {}\n# session-gen: 2\n".format(scope(None, "final"))
    assert kv.gating_span(log, persisted=True) == (claim(root), tip)
    assert kv.gating_span(log, persisted=False) is None


def test_the_round_brief_expands_a_short_reviewed_sha_before_it_records(tmp_path):
    """Implements: TC-082"""
    al = _al()
    root = rounds_repo(tmp_path)
    ctx = _loop_ctx(al, root)
    tip = _rev(root, "wi-401")
    brief, scope = al.review_round_brief(
        {},
        "REVIEW-A",
        "v.md",
        root=root,
        worker=ctx.worker,
        sha=tip[:7],
        narrow_from=None,
    )
    assert scope == kv.format_scope(kv.FULL, claim(root), tip)
    assert "Reviewed: {}".format(tip) in brief


def _next_brief_kind(al, root, st, worker):
    """The kind of round the loop would brief next at the lane tip, `FULL` only
    when its recorded scope binds the claim base to that tip exactly."""
    tip = _rev(root, "wi-401")
    _brief, scope = al.review_round_brief(
        {},
        "REVIEW-A",
        "v.md",
        root=root,
        worker=worker,
        sha=tip,
        narrow_from=st.narrow_from,
    )
    if scope == kv.format_scope(kv.FULL, claim(root), tip):
        return kv.FULL
    return scope.split(" ", 1)[0]


@pytest.mark.parametrize(
    "narrow_first, text",
    [
        (True, "# Review A\n\n- [MAJOR] x"),  # a narrow round with no verdict
        (False, APPROVE),  # a full-lane APPROVE: it owes no further round
        (False, "# Review A\n\n- [MAJOR] x"),  # a full round with no verdict
    ],
)
def test_another_verdict_and_a_resume_draw_a_full_lane_round(
    tmp_path, narrow_first, text
):
    """Implements: TC-082"""
    # LLR-045's "another verdict draws full next, and a resume draws full":
    # neither a CHANGES-REQUESTED (which draws NARROW) nor a narrow APPROVE
    # (which queues the full round at once). Driven through the loop's own
    # round close and the resume path, and briefed through review_round_brief.
    al = _al()
    root = rounds_repo(tmp_path)
    ctx = _loop_ctx(al, root, scoreboard=root / "docs" / "reviews" / "sb.txt")
    st = ctx.run.routing
    st.set_train_range("{}..{}".format(ctx.worker["base"], _rev(root, "wi-401")))
    if narrow_first:  # a refused full round leaves the next one NARROW
        st.schedule_review_round(["REVIEW-A"])
        changes = score.parse_verdict(CHANGES)
        st.record_review_verdict("REVIEW-A", changes, "anthropic", "m", "f.md")
        assert al.complete_review_round(ctx, "004") is None
        assert _next_brief_kind(al, root, st, ctx.worker) == kv.NARROW
    st.schedule_review_round(["REVIEW-A"])
    st.record_review_verdict("REVIEW-A", score.parse_verdict(text), "openai", "m")
    assert al.complete_review_round(ctx, "005") is None
    assert st.narrow_from is None and st.review_queue == []
    assert _next_brief_kind(al, root, st, ctx.worker) == kv.FULL

    # A RESUMED run over a lane that owes its round (built, no verdict at the
    # tree) draws the round full, whatever the parked run's state was.
    _git(root, "checkout", "-q", "wi-401")
    (root / "src" / "widget.py").write_text("V = 7\n", encoding="utf-8", newline="\n")
    _commit(root, "WI-401: rework\n\nWI: WI-401", when=T_LATER + 200)
    setup = types.SimpleNamespace(
        worker=ctx.worker,
        routing=types.SimpleNamespace(managed=True, registry={}),
    )
    resumed = al.RoutingState(1, 900, set(), 3, {})
    al.resume_owed_round(root, setup, resumed, 1, root / "docs" / "iteration")
    assert resumed.review_queue == ["REVIEW-A"] and resumed.narrow_from is None
    assert _next_brief_kind(al, root, resumed, ctx.worker) == kv.FULL


def test_the_session_log_records_the_review_scope(tmp_path):
    """Implements: TC-082, TC-205"""
    meta = {"session": "007", "stamp": "20260101-000000", "train": "t1"}
    meta["review-scope"] = kv.format_scope(kv.FULL, "a" * 40, "b" * 40)
    ac.write_session_log(tmp_path, meta, "transcript")
    (log,) = tmp_path.glob("*.log")
    assert kv.gating_span(log.read_text(encoding="utf-8")) == ("a" * 40, "b" * 40)
