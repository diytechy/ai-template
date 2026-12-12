"""The prompt templates as FILES, and the strict fill (plan §8).

Three things are pinned here, and each one is a defect this repo has already
paid for:

  * **The move is byte-preserving.** The worker / reviewer / critique briefs
    moved out of `agent_loop.py` string constants into `prompts/*.template.md`,
    and the text a session receives did not change by one byte. Several phrases
    in those briefs are asserted as CONTIGUOUS substrings elsewhere in the
    suite, and the fake-CLI harness tells a reviewer session from a worker one
    by matching `Write your verdict to (\\S+)` — so a re-wrap fails a dozen
    tests in confusing ways rather than with a prompt-text message.

  * **The fill is strict in both directions.** An unknown key and an unfilled
    slot both raise. A brief never ships with a hole where a redacted input
    belongs, and a template edit that drops a slot fails loudly instead of
    silently sending a session less context than its author believes.

  * **The authoring rules are enforced, not hoped** — every judging template
    ends in a machine-typed verdict line drawn from a closed enum, and no
    judging template carries the judged party's self-assessment. Both rules are
    measured: a magic substring in free prose once selected a review tier (so a
    typo downgraded the judgement), and derived prose injected at claim time
    once opened a judge's brief with the defendant's own verdict.

The downstream path the declared-absence line promises (a bootstrapped
scaffold gets every template, and `prompts.py` loads them from there) is
driven in test_prompts_driven.py.

Implements: TC-157
"""

import operator
import re

import pytest
from conftest import KIT, ROOT, load_script, run_py

pytestmark = pytest.mark.smoke

pr = load_script("prompts")
plan_briefs = load_script("plan_briefs")
review_brief = load_script("review_brief")
amendment_brief = load_script("amendment_brief")
adjudicate_brief = load_script("adjudicate_brief")
wi_convert = load_script("wi_convert")
from kitlib import sitting as ksitting  # noqa: E402  (scripts/ is on the path)


# --- the catalogue ------------------------------------------------------------


def test_disposition_brief_makes_the_successor_the_open_items_placeholder():
    # WI-790: the minted id lands in the successor's `needs`, the successor is
    # the item's placeholder on the queue, and the ruling updates it in the
    # same commit (OI-102 Q1: its Done-when gains the decided criteria).
    text = pr.load(pr.ADJUDICATE_DISPOSITION)
    assert "writes its id into the successor's `needs`" in text
    assert "the successor is the open item's PLACEHOLDER on the queue" in text
    assert "queued but blocked until the operator rules" in text
    assert "`docs/requirements/open-items.toml#OI-NNN`" in text
    assert "Ruling the item updates the successor in the same commit" in text
    assert "`wi_refs`" not in text


def test_every_declared_prompt_key_has_a_shipped_file():
    # The map is the contract: a key with no file is a session that cannot
    # launch, and a file with no key is prose nothing sends.
    for key, filename in pr.KIT_PROMPTS.items():
        assert (KIT / "prompts" / filename).is_file(), key
    shipped = {p.name for p in (KIT / "prompts").glob("*.template.md")}
    mapped = set(pr.KIT_PROMPTS.values()) | set(plan_briefs.HAT_KEYS.values())
    assert shipped == mapped, "every shipped template must be reachable by a key"


def test_preflight_is_clean_and_bites_on_a_missing_file(tmp_path, monkeypatch):
    assert pr.preflight() == []
    # The bite: point the loader at an empty dir and every key must refuse BY
    # NAME. A guard nobody has seen fail is not a guard.
    monkeypatch.setattr(pr, "PROMPTS", tmp_path)
    refusals = pr.preflight()
    assert len(refusals) == len(pr.KIT_PROMPTS)
    assert all("cannot read" in r for r in refusals)
    assert any(pr.WORKER in r for r in refusals)


def test_an_operator_override_is_loaded_in_place_of_the_shipped_template(tmp_path):
    """A key given an operator override loads the override's body, not the
    shipped template's; a missing override refuses by name."""
    override = tmp_path / "worker.md"
    override.write_text("the operator's own brief, {slot}\n", encoding="utf-8")
    assert pr.load(pr.WORKER, override) == "the operator's own brief, {slot}"
    assert pr.load(pr.WORKER) != pr.load(pr.WORKER, override)
    with pytest.raises(pr.PromptError):
        pr.load(pr.WORKER, tmp_path / "absent.md")


def test_the_catalogue_rows_give_each_prompt_its_file_slots_and_digest_in_key_order():
    """The catalogue's row source: one row per shipped prompt, sorted by key,
    giving its file, its slots and its digest, and one row per composed
    fragment giving its file, the slot it fills and its digest."""
    rows = pr.catalog_rows()
    assert [r[0] for r in rows] == sorted(pr.KIT_PROMPTS)
    for key, filename, slots, digest in rows:
        text = pr.load(key)
        assert filename == pr.KIT_PROMPTS[key], key
        assert slots == ";".join(sorted(pr.slots(text))), key
        assert digest == pr.digest(text), key
    fragments = pr.fragment_rows()
    assert [(f, s) for f, s, _d in fragments] == sorted(pr.KIT_FRAGMENTS.items())
    for name, _slot, digest in fragments:
        assert digest.startswith("sha256:"), name


def test_an_unknown_key_refuses_by_name():
    with pytest.raises(pr.PromptError) as exc:
        pr.load("NO-SUCH-PROMPT")
    assert "unknown prompt key" in str(exc.value)


# --- the byte-preserving move -------------------------------------------------


def test_the_three_engine_briefs_load_and_carry_their_load_bearing_clauses():
    worker = pr.load(pr.WORKER)
    reviewer = pr.load(pr.REVIEWER)
    critique = pr.load(pr.CRITIQUE)

    # The worker's structural lines — the fake CLIs parse these with regexes.
    assert "- WI: {wi} — {title}" in worker
    assert (
        "- Branch: {train} (its claim is docs/work/active/{train}/; integration "
        in worker
    )
    assert "base {base})" in worker
    assert "    WI: {wi}" in worker

    # The reviewer's two byte-exact "bones" (they span source-concatenation
    # boundaries in the constant this replaced — a re-wrap breaks them).
    assert (
        "a leaked self-assessment collapses review finding-rates several-fold"
        in reviewer
    )
    assert "VERDICT: APPROVE|CHANGES-REQUESTED findings=N" in reviewer
    assert "REAL shipped code paths" in reviewer
    assert "worst failure classes THIS change admits" in reviewer

    assert "INDEPENDENT critic" in critique
    assert "{brief}" in critique and "{verdict}" in critique


def test_the_briefs_finding_grammar_names_the_parsers_severities():
    # WI-888: the severities a brief tells its reviewer to write are the set
    # the one finding parser reads, so the two cannot drift: the grammar is
    # composed here from `score_reviews.SEVERITIES`, never retyped. The two
    # briefs whose verdicts that parser reads carry it, and so does the method's
    # own statement of the review block.
    severities = load_script("score_reviews").SEVERITIES
    grammar = "- [{}] ".format("|".join(severities))
    for key in (pr.REVIEWER, pr.CRITIQUE):
        assert grammar in pr.load(key), key
    assert grammar in (KIT / "PROCESS.md").read_text(encoding="utf-8")


def test_the_reviewer_brief_carries_the_construction_first_clause():
    # WI-567: the finding contract requires, for any remedy that ADDS a check,
    # guard, warn, or invariant, one clause naming why the defect cannot be made
    # unrepresentable instead — citing the vendored `antidote` skill rather than
    # restating it (CLAUDE.md, "Dogfood the philosophy"). Warn-first: it binds
    # the remedy's WORDING, never the verdict, and the MINOR/`for clarity` arm
    # and trust-boundary validation are exempt. Pinned here the same way the
    # other reviewer load-bearing clauses are, so an edit that quietly drops the
    # discipline fails a test instead of a review round.
    reviewer = pr.load(pr.REVIEWER)
    assert "cannot be made UNREPRESENTABLE instead" in reviewer
    assert "the `antidote` skill" in reviewer
    # The exemptions are load-bearing — dropping either re-opens the failure the
    # plan's §2 warns against (a gate, or over-reach onto every MINOR).
    assert "MINOR `for clarity`" in reviewer
    assert "validation at a genuine trust boundary" in reviewer
    assert "REACHABLE bad state the design could have made unreachable" in reviewer


def test_the_reviewer_brief_names_the_work_items_own_spec_as_the_spec_of_record():
    # Specs live in the work-item files under docs/work/; `docs/specs/` holds
    # only its README and inert example in a scaffold, so a brief sending the
    # reviewer there sends it to an empty folder. No shipped prompt may still
    # point at `docs/specs` as where open work lives.
    reviewer = pr.load(pr.REVIEWER)
    assert "each work item's own spec file under docs/work/" in reviewer
    assert "`specref` target where that points elsewhere" in reviewer
    for key in sorted(pr.KIT_PROMPTS):
        assert "docs/specs" not in pr.load(key), key


def test_the_reviewer_and_worker_briefs_link_the_guard_rule_and_restate_nothing():
    # The rule for when a guard is owed has one home, PROCESS.md §3. Both the
    # judge and the builder are pointed at it by its bullet name; neither copies
    # its trust-boundary list, which is what would drift.
    heading = '§3 "When a guard is owed"'
    process = (KIT / "PROCESS.md").read_text(encoding="utf-8")
    assert process.count("**When a guard is owed.**") == 1
    for key in (pr.REVIEWER, pr.WORKER):
        text = pr.load(key)
        assert heading in text, key
        assert "a file on disk, the network" not in text, key


# The shipped briefs that judge a review finding: the reviewer's, and the
# adjudicator's dispute brief that rules a contested one (WI-865).
FINDING_JUDGING_BRIEFS = (pr.REVIEWER, pr.ADJUDICATE_DISPUTE)

# The convergence stance's severity bound on a new finding (WI-911).
CONVERGENCE_BOUND = (
    "count a new finding as BLOCKER or MAJOR only when it is a fail-open "
    "path, data loss or a Done-when gap that a supported workflow or the "
    "kit's own routes reach, and every other new finding as MINOR"
)


def test_the_reviewer_brief_links_the_review_threat_model_and_restates_nothing():
    """Implements: TC-332"""
    # The review threat model has one home, PROCESS.md §6: a finding whose
    # reproduction needs a compromised or contrived host is dismissed, never
    # answered with code. The reviewer brief points at it by its bold-lead
    # name; no shipped brief copies its example list, which is what would
    # drift from the home.
    process = (KIT / "PROCESS.md").read_text(encoding="utf-8")
    lead = "**Review threat model.**"
    assert process.count(lead) == 1
    start = process.index(lead)
    end = process.find("\n\n", start)
    paragraph = " ".join(process[start : end if end != -1 else None].split())
    for clause in (
        "the content agents write into the repository",
        "supported configurations",
        "regressions of supported behavior",
        "the host itself compromised or contrived",
        "is out of scope",
        "dismissed in one recorded line",
        "by whoever rules the finding",
        "in the response to the review verdict",
        "never answered with code",
    ):
        assert clause in paragraph, clause
    # WI-1013: a dismissal selects no design, so the decisions record's
    # routing table does not record it and this paragraph no longer sends it
    # there.
    assert "delegated-decisions record" not in paragraph
    for key in FINDING_JUDGING_BRIEFS:
        assert '§6 "Review threat model"' in pr.load(key), key
    examples = (
        "fake or hostile binary",
        "depends on the working directory",
        "changed by another process mid-call",
        "a tampered OS or tool",
    )
    for key in sorted(pr.KIT_PROMPTS):
        brief = " ".join(pr.load(key).split())
        for example in examples:
            assert example not in brief, (key, example)


def test_the_review_threat_model_dismisses_contrived_scenarios_and_gates_every_class():
    """Implements: TC-332"""
    # The operator's ruling of 2026-10-13: a contrived, improbable scenario is
    # dismissed like a contrived host, severity tracks plausibility and
    # impact, and reachability gates a fail-open, data-loss or security path
    # as it gates any other; whoever rules a finding re-grades a mislabel.
    process = (KIT / "PROCESS.md").read_text(encoding="utf-8")
    start = process.index("**Review threat model.**")
    paragraph = " ".join(process[start : process.find("\n\n", start)].split())
    for clause in (
        "A finding whose reproduction needs a contrived, improbable scenario is "
        "dismissed the same way (operator ruling 2026-10-13)",
        "a hand act the process forbids (rewinding the trunk branch, skipping "
        "or disabling a hook, hand-editing a generated view or a ruled record)",
        "or ordinary tools run in an order no supported workflow or kit route produces",
        "Severity tracks plausibility and impact, not ingenuity, and "
        "reachability gates every class: a fail-open, data-loss or security "
        "path counts only when a supported workflow or the kit's own routes "
        "reach it; a rare or contrived path is MINOR at most, or dismissed as "
        "above.",
        "Whoever rules a finding re-grades a mislabelled BLOCKER or MAJOR.",
    ):
        assert clause in paragraph, clause


def test_a_spec_promise_reaches_only_what_supported_routes_produce():
    """Implements: TC-332"""
    # The operator's ruling of 2026-10-15: a spec's promise over an input space
    # is bounded by what supported workflows and the kit's own routes
    # produce, stated once in the review threat model; the dispute brief
    # weighs a scenario's plausibility under it, and a cheap fix for a
    # contrived scenario is still dismissed.
    process = (KIT / "PROCESS.md").read_text(encoding="utf-8")
    start = process.index("**Review threat model.**")
    paragraph = " ".join(process[start : process.find("\n\n", start)].split())
    assert (
        "A spec's promise over an input space reaches only what supported "
        "workflows and the kit's own routes produce: hand-edited kit-written "
        "state, a hand-chosen name alias (case, trailing dots and the like) "
        "and a sub-second timing window lie outside it unless the spec names "
        "them as inside, so a finding that needs one is not stated behaviour."
    ) in paragraph
    dispute = " ".join(pr.load(pr.ADJUDICATE_DISPUTE).split())
    assert (
        "Weigh how plausible each finding's scenario is under that paragraph, "
        "a spec's promise included: whether a supported workflow or the kit's "
        "own routes reach it, not only whether the host is compromised or the "
        "fix is cheap. A cheap fix for a contrived scenario is still DISMISS."
    ) in dispute


def test_the_coordinator_skill_gates_the_confirming_round_by_reachability():
    # The coordinator's own copy of the confirming-round rule carries the same
    # reachability gate, and its triage step dismisses a contrived scenario
    # and re-grades a mislabel as the review threat model rules.
    skill = (KIT / "skills" / "coordinator-cycle" / "SKILL.md").read_text(
        encoding="utf-8"
    )
    flat = " ".join(skill.split())
    for clause in (
        "A new finding blocks the claim only if it is fail-open, data loss or a "
        "Done-when gap, and a supported workflow or the kit's own routes reach "
        "it;",
        "compromised or contrived host, or a contrived scenario, in one recorded line",
        "re-grade a mislabelled BLOCKER or MAJOR there too.",
    ):
        assert clause in flat, clause


def test_the_coordinator_skill_sends_the_runs_conduct_to_its_commits():
    # WI-1013: the coordinator records a call in a decisions record only when
    # the routing table's one home routes it there. A dismissal, a re-grade, a
    # dispute ruling, the convergence map, a reviewer stand-in, a failed check
    # round and a lane keeping an older order are the run's conduct: they go
    # to its commits and log fragment, and the convergence map and a finding's
    # outcome to a commit message, which a convergence reviewer does not read.
    cycle = KIT / "skills" / "coordinator-cycle"
    skill = " ".join(
        word
        for name in ("SKILL.md", "references/recipes.md")
        for word in (cycle / name).read_text(encoding="utf-8").split()
    )
    for clause in (
        "only when the routing table in `project-trajectory/PROCESS_OPTIONS.md`, "
        '"Delegated decisions record", routes it there',
        "Record the map in a commit message on the lane (an empty commit will "
        "do), which a convergence reviewer does not read.",
        "in one recorded line, in the response to the review",
    ):
        assert clause in skill, clause
    for gone in (
        "in the lane's `docs/decisions/<branch>.toml`, and never answer it",
        "Record each ruling in the lane's decisions record",
        "Record the map in the lane's decisions",
        "as a failed round in the lane's decisions record",
        "record that as a decision in its decisions record",
        "in the lane's decisions record and under the new handoff",
        "record the same-family relaxation in the decisions record",
        "recorded as a substitution in the lane's decisions",
        "Record the stand-in in the lane's decisions",
        "Re-grade it in the lane's decisions",
        "Record the substitution in every lane's decisions record",
        "Record calls not already settled by the spec or a ruled item",
    ):
        assert gone not in skill, gone


def test_a_lane_writes_its_tc_rows_and_tests_before_its_code():
    # WI-955: Terra's change set, TC rows included, precedes build round 1,
    # whose first deliverable is the tests under one evidence class each; the
    # old order (rows after the first build, a single plan owing no intent
    # turn) is gone from the skill and its recipes, and the spine-authoring
    # reference states the same order.
    cycle = KIT / "skills" / "coordinator-cycle"
    skill = " ".join(
        word
        for name in ("SKILL.md", "references/recipes.md")
        for word in (cycle / name).read_text(encoding="utf-8").split()
    )
    for clause in (
        "TC rows included, before build round 1",
        "Build round 1's first deliverable is the tests, committed alone before "
        "the code",
        "@pytest.mark.xfail(strict=True, raises=(AssertionError, "
        "pytest.fail.Exception))",
        "The code commit removes the marks",
        "with a stated adequacy witness, the wrong implementation it would "
        "catch, written in the test itself (its docstring or a comment)",
        "The intent set, committed before build round 1, already names it",
        "the independently checkable evidence its declared method names",
        "A test that fits none is named, with its disposition, in the "
        "tests-first commit and the log fragment",
        # WI-996: the order runs through `record-checks`, which judges the mark
        # `[product] expected_failure_marker` declares, and the refresh refuses
        # a landing mark.
        "a strict expected assertion failure, the mark `[product] "
        "expected_failure_marker` declares",
        "The mark is written as the declared text verbatim, with no added "
        "arguments: `record-checks` and the refresh count only that text",
        "The tests-first commit goes through `integrate.py record-checks` with a test "
        "set that names each marked file",
        "The code commit that removes the marks names the same set",
        "A refresh or a hand landing (recipes §3) refused for a mark ends in "
        "the code commit or a quarantine.",
        "A test the checks skip takes no mark, because a skip is never evidence: "
        "it is named, with its disposition, in its commit and the log fragment",
    ):
        assert clause in skill, clause
    for gone in (
        "after the first build",
        "owes no intent turn",
        "in the lane's decisions record before the code commit",
        "it is named, with its disposition, in the lane's decisions record.",
        "wi-918 D-002",
        "The builder builds the first round",
        "was drafted at intent, no round proposed row text",
        "the rest of the set follows the round",
    ):
        assert gone not in skill, gone
    # The order is the point: the author's set, then the tests, then the code.
    assert (
        skill.index("Dispatch the spine author once to write the **whole change set**")
        < skill.index("Build round 1's first deliverable")
        < skill.index("The builder then builds the code")
    )
    in_lane = " ".join(
        (KIT / "skills" / "spine-authoring" / "references" / "in-lane.md")
        .read_text(encoding="utf-8")
        .split()
    )
    assert "TC rows are authored with their LLRs before the build" in in_lane
    # WI-1023: a design row names no file or symbol; the code the build
    # creates points up to it.
    assert "An LLR names no file or symbol" in in_lane
    assert "LLR `Module` and symbols name what the build will create" not in in_lane
    assert "Write the row text against settled code" not in in_lane
    assert in_lane.index("**Author it before the build.**") < in_lane.index(
        "**Amend the row text against settled code.**"
    )
    # WI-996: the method states the same proof once, in DevStg-Impl.
    process = " ".join((KIT / "PROCESS.md").read_text(encoding="utf-8").split())
    assert (
        "(red → green → refactor). In a lane, the failing test is proven by the "
        "marker `[product] expected_failure_marker` declares, recorded before the "
        "code and removed by it, and never landed." in process
    )


def test_the_hand_landing_checks_the_staged_squash_for_an_expected_failure_marker():
    # WI-996: the landing arm runs inside the refresh, and the coordinator's
    # hand landing squashes without one, so recipes §3 runs the same arm on
    # the staged squash before the commit checks and resets the squash on a
    # refusal. Adequacy witness: a recipe that lands the squash on the smoke
    # checks alone, where a strictly marked failing test passes, lacks the step.
    recipes = " ".join(
        (KIT / "skills" / "coordinator-cycle" / "references" / "recipes.md")
        .read_text(encoding="utf-8")
        .split()
    )
    step = (
        "**Check the staged squash for the expected-failure marker** before the "
        "landing commit"
    )
    for clause in (
        step,
        '"$PY" -c "import sys; sys.path.insert(0, \'$SCRIPTS\'); from '
        "kitlib.expected_failure import landing_refusal; r = landing_refusal('.'); "
        "print(r or 'no expected-failure marker staged'); sys.exit(1 if r else 0)\"",
        "reset the squash with `git reset --hard HEAD`, never a stash",
        "a hand landing (§3) refused for a mark ends in the code commit or a "
        "quarantine",
    ):
        assert clause in recipes, clause
    assert (
        recipes.index("**Squash** on trunk with `git merge --squash <lane>`")
        < recipes.index(step)
        < recipes.index(
            "**Run the landing checks on the staged squash before the landing commit**"
        )
    )


def test_the_cycle_reviews_only_a_recorded_tip():
    # Pins WI-957's Done-when item on the coordinator-cycle skill text: the
    # pre-review check is the commit checks' record on the tip, not a moved
    # `git log -1`, and the skill and its recipes commit lane work through the
    # record-checks route. Adequacy witness: a cycle that still
    # checks only that the commit landed keeps the old phrase.
    cycle = KIT / "skills" / "coordinator-cycle"
    texts = {
        name: " ".join((cycle / name).read_text(encoding="utf-8").split())
        for name in ("SKILL.md", "references/recipes.md")
    }
    step = texts["SKILL.md"].replace("*", "").casefold()
    assert "the tip carries the commit checks' record" in step
    for name, flat in texts.items():
        assert "integrate.py record-checks" in flat, name
        assert "`git log -1` moved" not in flat, name


def test_no_cycle_copy_types_a_review_test_list():
    # No TC row names this case; it pins WI-995's Done-when item on the
    # coordinator-cycle text in all three copies: every `--tests` is gone, the
    # trap about it is retired, and the spine-step order and each refusal's fix
    # are stated. Adequacy witness: a copy still typing the list fails here.
    for copy in CYCLE_COPIES:
        text = (copy / "SKILL.md").read_text(encoding="utf-8")
        text += (copy / "references" / "recipes.md").read_text(encoding="utf-8")
        assert not re.search(r"--tests\b(?!-for)", text), copy
        flat = " ".join(text.split())
        assert "names test files that exist" not in flat, copy
        assert "must hold their tagged tests, or it refuses as partial" in flat, copy
        for refusal in ("`partial`", "`names no SR`", "`empty`", "`malformed`"):
            assert refusal in flat, (copy, refusal)


def test_coordinator_cycle_states_the_failure_cap_citing_the_key():
    # No TC row names this case yet; it pins WI-958's Done-when item on the
    # coordinator-cycle skill text. Its section on rounds and the cap counts
    # each failed record-checks run as a failed round and, at the declared key, closes the lane
    # partial by the recipe. test_skills_sync keeps the copies byte-identical.
    skill = (KIT / "skills" / "coordinator-cycle" / "SKILL.md").read_text(
        encoding="utf-8"
    )
    start = skill.index("### Rounds, the cap and the convergence round")
    section = skill[start : skill.index("\n### ", start + 1)]
    flat = " ".join(section.split())
    assert "[build] stop_lane_after_consecutive_commit_check_failures" in flat
    assert "Close a lane partial" in flat


CYCLE_COPIES = tuple(
    base / "coordinator-cycle"
    for base in (
        KIT / "skills",
        ROOT / ".claude" / "skills",
        ROOT / ".agents" / "skills",
    )
)


def test_the_landing_files_every_stale_row_finding_the_lane_recorded():
    # No TC row names this case; it pins WI-1018's first Done-when item on the
    # coordinator-cycle recipes in all three copies: at a landing, a
    # stale-row finding the lane recorded and did not fix is filed, from three
    # named sources, by a closed route that defaults to filing, at a lane's
    # landing and any other branch's merge to trunk alike, bounded to what the lane
    # recorded; and the gate-MINOR rule, which stated the post-gate route,
    # points at it. Adequacy witness: a recipe that still sends every gate
    # MINOR to status.md's unfiled list lacks the rule's lead.
    lead = "**A stale-row finding is filed at the landing, never left**"
    minor = "**A gate MINOR** whose fix would move the tip off the gated one"
    for copy in CYCLE_COPIES:
        text = (copy / "references" / "recipes.md").read_text(encoding="utf-8")
        flat = " ".join(text.split())
        landing = flat[flat.index("## 3. Landing") : flat.index("## 4. Rebasing")]
        assert lead in landing, copy
        assert minor in landing, copy
        assert landing.index(lead) < landing.index(minor), copy
        for clause in (
            "(a) a gate or review verdict's finding;",
            "(b) a decisions-record entry that names a row's text as stale and "
            "leaves it;",
            "The landing reads three sources over the landed range:",
            '(c) a Deliverable\'s "Found, not fixed" or "Left undone" line '
            "naming a row's text as behind its code.",
            "Any other stale-row finding the lane recorded is filed too.",
            "into an existing queued row, or a claimed row not yet past its "
            "gate, whose spec names that registry row, as a Done-when item of "
            "its spec;",
            "else into a queued row filed on trunk citing where the finding "
            "was recorded",
            "The default is to file.",
            "at a lane's landing and at any other branch's merge to trunk,",
            "reaches only findings the lane recorded, not stale text nobody "
            "wrote down",
            "a stale-row one is filed as above, and any other goes to "
            "status.md's unfiled list",
        ):
            assert clause in landing, (copy, clause)


def test_the_cycle_says_sol_and_terra_calls_are_refused_in_the_blackout_window():
    """Implements: TC-385"""
    # Pins WI-960's Done-when item on the coordinator-cycle skill text: the
    # skill's roles and its recipes name the entry point every author, critic
    # and REVIEW-A call runs through (the Sol and Terra routes when WI-960
    # landed), and say the blackout window refuses those calls before launch.
    # Since WI-1037 the text names the call by its entry point, not by the
    # model its route resolves to. test_skills_sync keeps the copies
    # byte-identical. Adequacy witness: a cycle that still launches through
    # the shell wrappers never names the entry point or the refusal.
    cycle = KIT / "skills" / "coordinator-cycle"
    for name in ("SKILL.md", "references/recipes.md"):
        text = (cycle / name).read_text(encoding="utf-8")
        flat = " ".join(text.replace("*", "").split()).casefold()
        assert "codex_call.py" in flat, name
        assert (
            "inside the blackout window, a `codex_call.py` call is refused before "
            "launch" in flat
        ), name


_RETIRED_LAUNCHERS = ("sol_review", "terra_author", "luna_review")
_SOL_OR_TERRA = ("gpt-6.1-sol", "gpt-5.6-terra", "resume")


def test_no_recipe_launches_sol_or_terra_outside_the_entry_point():
    """Implements: TC-385"""
    # Pins WI-960's Done-when item: no recipe or skill text launches `codex
    # exec` for Sol or Terra, or a resume, outside the entry point, and none
    # names a retired shell launcher, in any of the three skill copies.
    # Adequacy witness: the hand-typed `codex exec resume <id>` recipe or a
    # `sol_review.sh` launch line left in place is named here.
    found = []
    for copy in CYCLE_COPIES:
        for path in sorted(copy.rglob("*.md")):
            text = path.read_text(encoding="utf-8")
            spans = re.findall(r"`[^`]*`", text) + text.splitlines()
            for span in spans:
                if "codex exec" in span and any(w in span for w in _SOL_OR_TERRA):
                    found.append("{}: {}".format(path, span.strip()))
            found += [
                "{}: {}".format(path, name)
                for name in _RETIRED_LAUNCHERS
                if name in text
            ]
    assert found == []


# The prose names of the models that have filled a coordinator role, the shape
# of a model id, and the effort levels. Which model and effort fill a role is a
# setting, the route the role resolves to (WI-1037).
_MODEL_NAME = re.compile(
    r"\b(?:Terra|Sol|Luna|Opus|Sonnet|Fable|Gemini|Argon|Claude|GPT)\b"
)
_MODEL_ID = re.compile(r"\b(?:gpt|gemini)-\d|\bclaude-(?:opus|sonnet|fable)\b")
_EFFORT = re.compile(r"\b(?:low|medium|high|xhigh)\b")


def test_the_cycle_names_each_role_never_the_model_that_fills_it():
    # Pins WI-1037's Done-when on the coordinator-cycle skill, its recipes and
    # the coordinator tools' README, and WI-1044's on the author's prompt
    # template: they name the role (the builder, the author, the critic, the
    # code reviewers, the adjudicator), and a model only where an observation
    # is labelled "observed with <model>"; no model id appears; the Roles
    # table states no model or effort and points at the route setting.
    # Checked in all three copies; test_skills_sync keeps them
    # byte-identical. Adequacy witness: the text before WI-1037 ("Dispatch
    # Terra once", the Roles table's "Codex 6.1 Sol (`gpt-6.1-sol`, medium)")
    # fails every clause, and the template before WI-1044 ("GPT Terra,
    # gpt-5.6-terra", "a Claude Opus builder") fails the first two.
    paths = [
        copy / name
        for copy in CYCLE_COPIES
        for name in ("SKILL.md", "references/recipes.md")
    ] + [ROOT / "scripts" / "coordinator" / "README.md", TERRA_TEMPLATE]
    found = []
    for path in paths:
        flat = " ".join(path.read_text(encoding="utf-8").split())
        found += [
            "{}: ...{}".format(path, flat[max(0, m.start() - 40) : m.end()])
            for m in _MODEL_NAME.finditer(flat)
            if not flat[: m.start()].endswith("observed with ")
        ]
        found += [
            "{}: ...{}".format(path, flat[max(0, m.start() - 40) : m.end() + 20])
            for m in _MODEL_ID.finditer(flat)
        ]
    assert found == []
    for copy in CYCLE_COPIES:
        text = (copy / "SKILL.md").read_text(encoding="utf-8")
        start = text.index("## Roles")
        roles = text[start : text.index("\n## ", start + 1)]
        rows = [line for line in roles.splitlines() if line.startswith("| ")]
        assert len(rows) >= 7, copy  # the header and six roles
        assert [row for row in rows if _EFFORT.search(row)] == [], copy
        flat = " ".join(roles.split())
        for setting in (
            "`ROLE_ROUTES`",
            "`docs/agents.toml`",
            "`docs/agents-enabled`",
            "`--route`",
            "`.claude/agents/kit-builder.md`",
            "coordinator-2026-10-16 D-008",
        ):
            assert setting in flat, (copy, setting)


def _cycle_section(text, number):
    """The body of the cycle skill's `## <number>.` section, up to the next
    `## ` heading."""
    match = re.search(r"^## {}\. .*?(?=^## )".format(number), text, re.M | re.S)
    assert match, number
    return match.group(0)


def test_the_close_out_and_headless_leg_run_the_usage_ingest():
    """Implements: TC-395"""
    # Pins WI-961's Done-when item on the coordinator-cycle skill text: the
    # close-out (section 6) and a headless leg's end (section 7) run the usage
    # ingest for this session and, with `--session`, for the session the
    # replaced handoff names; the handoff of each names its own session id.
    # Checked in all three copies; test_skills_sync keeps them
    # byte-identical. Adequacy witness: a cycle that never runs the command,
    # runs it only for its own session, or leaves a leg's handoff without
    # its session id, fails here.
    for copy in CYCLE_COPIES:
        text = (copy / "SKILL.md").read_text(encoding="utf-8")
        close_out, leg = _cycle_section(text, 6), _cycle_section(text, 7)
        for name, section in (("close-out", close_out), ("headless leg", leg)):
            assert "usage_ingest.py" in section, (copy, name)
            assert re.search(r"usage_ingest\.py\"?\s+--session", section), (copy, name)
            flat = " ".join(section.split())
            assert re.search(
                r"handoff names this session's id \(`\$CLAUDE_CODE_SESSION_ID`\)",
                flat,
                re.I,
            ), (copy, name)


def test_the_close_out_and_headless_leg_ingest_before_the_handoff_is_written():
    """Implements: TC-395"""
    # The cycle skill's close-out (section 6) and a headless leg's end
    # (section 7) order the usage ingest BEFORE the handoff is written, so
    # the handoff can record the run's exit and lines. Checked in all three
    # copies. Adequacy witness: a cycle that ingests after writing the
    # handoff, or states no order at all, fails here.
    for copy in CYCLE_COPIES:
        text = (copy / "SKILL.md").read_text(encoding="utf-8")
        close_out = " ".join(_cycle_section(text, 6).split())
        leg = " ".join(_cycle_section(text, 7).split())
        assert re.search(
            r"\*\*Record the session's usage\*\* before the handoff is written",
            close_out,
        ), copy
        assert re.search(
            r"Before it writes its handoff and ends its reply, a leg runs the "
            r"same pair as §6's close-out",
            leg,
        ), copy
        for section in (close_out, leg):
            assert not re.search(
                r"after (it writes|writing) (its|the) handoff", section
            )


def test_a_tests_evidence_arrives_with_its_tag_stated_at_one_home():
    """The rule that a test case's `Evidence` cell names a test only from the
    commit that writes the test and its tag has one home, the shipped in-lane
    reference, and each procedure beside it points there.

    Adequacy: a site still telling the intent turn to name the build's tests
    sends a lane to a commit the strict check refuses, one `evidence without a
    tag` per part; a site restating the rule is a second home that can drift.
    """

    def flat(path):
        return " ".join(path.read_text(encoding="utf-8").split())

    home = flat(KIT / "skills" / "spine-authoring" / "references" / "in-lane.md")
    for clause in (
        "A TC's `Evidence` cell names a test only from the commit that writes that "
        "test and its `Implements:` tag",
        "a new row's cell holds a parenthetical note",
        "the tests commit replaces the note with the node, beside the tag",
    ):
        assert clause in home, clause
    assert "name the tests and symbols the build will create" not in home
    cycle = KIT / "skills" / "coordinator-cycle"
    brief = flat(ROOT / "scripts" / "coordinator" / "terra-spine-prompt.template.md")
    for site in (
        flat(cycle / "SKILL.md"),
        flat(cycle / "references" / "recipes.md"),
        brief,
    ):
        assert 'in-lane.md`, "Author it before the build"' in site
        assert "names a test only from the commit" not in site
    assert "the tests and code your rows name" not in brief
    assert "the tests and symbols your rows name" not in brief


def test_the_terra_brief_has_an_intent_form_before_build_round_1():
    # The spine author's brief serves the intent turn, before any build, as
    # well as the checkpoint: at intent it presumes no built code, no change
    # list and no diff, and its `code_symbol` cells name what the build will
    # create.
    # The checkpoint form keeps its slots, so its fill is unchanged.
    path = ROOT / "scripts" / "coordinator" / "terra-spine-prompt.template.md"
    text = path.read_text(encoding="utf-8")
    brief = " ".join(text.split())
    for clause in (
        "At the intent turn (the change list below reads `none`), before build "
        "round 1, no code, tests or docs are built yet",
        "There is no builder's change list and no code diff to read",
        "At a checkpoint turn, the builder has built the code, tests and docs "
        "in this lane",
        "an LLR's `code_symbol` names the symbols the build will create",
        "they bind at the checkpoint's reconcile",
        "At a checkpoint, a test-case row's evidence names test functions that exist",
        "`check_doc_refs --strict` binds the symbol and fails on a row none of "
        "whose symbols exists yet, so an intent set binds by the checkpoint's "
        "reconcile",
    ):
        assert clause in brief, clause
    assert "A Claude Opus builder has built the code" not in brief
    assert "only WARNs on a symbol not yet written" not in brief
    slots = set(re.findall(r"@([A-Z_]+)@", text))
    assert slots == {
        "WI",
        "LANE",
        "BASE",
        "SPEC",
        "CHANGES",
        "WTROOT",
        "PY",
        "LANE_SLUG",
        "TESTS",
        "HATS",
        "RESERVED",
    }
    recipes = " ".join(
        (KIT / "skills" / "coordinator-cycle" / "references" / "recipes.md")
        .read_text(encoding="utf-8")
        .split()
    )
    assert "At the intent turn fill `CHANGES=none`" in recipes


def test_the_terra_brief_drafts_new_ids_only_from_its_reserved_ranges():
    # The spine author draws a new id from the ranges the coordinator reserved
    # on the id carrier for this turn, never from its lane's copy of the
    # watermark, and never runs the watermark's bump: an author short of ids
    # stops and reports the count, and the coordinator reserves again.
    text = TERRA_TEMPLATE.read_text(encoding="utf-8")
    brief = " ".join(text.split())
    for clause in (
        "Draft a new id only from the reserved ranges this turn names: @RESERVED@.",
        "Never count a new id up from `docs/id-watermark`'s mark or the live maximum",
        "and never touch `docs/id-watermark`",
        "stop and report how many more ids you need in each space",
        "the coordinator reserves again",
    ):
        assert clause in brief, clause
    assert "--bump-ids" not in brief


@pytest.mark.parametrize("copy", CYCLE_COPIES, ids=["kit", "claude", "agents"])
def test_the_cycle_reserves_before_drafting_and_folds_the_watermark(copy):
    # The coordinator reserves a draft's counts on the id carrier before it
    # dispatches the spine author and names the ranges in the brief; a rebase
    # or a hand squash settles the watermark by the fold, not by a bump.
    recipes = " ".join(
        (copy / "references" / "recipes.md").read_text(encoding="utf-8").split()
    )
    assert "**Reserve before drafting.**" in recipes
    assert '"$PY" "$SCRIPTS/trace.py" --reserve-ids WI-NNN SR=n,LLR=n,TC=n' in recipes
    assert "as a floor" not in recipes
    assert (
        '| `docs/id-watermark` | `"$PY" "$SCRIPTS/trace.py" --fold-ids`, then '
        "`git add docs/id-watermark` |" in recipes
    )
    squash = re.search(
        r"- \*\*Squash\*\* on trunk with `git merge --squash <lane>`.*?- \*\*Regenerate",
        recipes,
    )
    assert squash, "no squash bullet"
    assert '"$PY" "$SCRIPTS/trace.py" --fold-ids' in squash.group(0)
    assert "reserved-ids" in squash.group(0)
    first_turn = re.search(r"- \*\*The author, first turn:\*\*.*?(?=- \*\*)", recipes)
    assert first_turn and "RESERVED" in first_turn.group(0)
    skill = " ".join((copy / "SKILL.md").read_text(encoding="utf-8").split())
    assert "so its acts pull up as each lane lands" in skill
    assert "acts and the id watermark pull up" not in skill


# --- the perspectives slot of the spine sitting and author briefs ------------
#
# A decomposition round's sitting brief carries the applicable hats' questions
# through an optional `{hats}` slot the two spine sitting templates declare;
# the spine author's prompt carries the same block through `@HATS@`, which the
# prompt filler computes from the lane's work item and the needs the turn's
# sitting reaches, or fills with the stated no-round line for `none`.


@pytest.mark.parametrize(
    "key", [pr.ADJUDICATE_FIRST_ACCEPTANCE, pr.ADJUDICATE_AMENDMENT]
)
def test_the_two_spine_sitting_templates_declare_the_hats_slot(key):
    assert "hats" in pr.slots(pr.load(key))


MKPROMPT = ROOT / "scripts" / "coordinator" / "mkprompt.py"
TERRA_TEMPLATE = ROOT / "scripts" / "coordinator" / "terra-spine-prompt.template.md"

_LANE_ROSTER = """
[hat.ALWAYS-ON]
applies_when = "always"
asks = "always-on question?"
listens_for = "always-on failure"

[hat.NEED-A]
applies_when = 'tags contains "need-a"'
asks = "need-a question?"
listens_for = "need-a failure"

[hat.NEED-B]
applies_when = 'tags contains "need-b"'
asks = "need-b question?"
listens_for = "need-b failure"

[hat.UNREACHED]
applies_when = 'tags contains "nobody"'
asks = "unreached question?"
listens_for = "unreached failure"
"""

# SN-001 carries tag need-a; SN-002 carries need-b and is the parent of the
# accepted SR-001 a work item may name in its SR-Refs.
_LANE_NEEDS = (
    '[need.SN-001]\nstatus = "Accepted"\ntags = ["need-a"]\n\n'
    '[need.SN-002]\nstatus = "Accepted"\ntags = ["need-b"]\n'
)
_LANE_SRS = (
    "SR-ID,Title,SN-Refs,Requirement,Rationale,AcceptanceCriteria,Priority,"
    "Verification,Status,Phase,Area\n"
    "SR-001,Subtracts,SN-002,The system shall subtract two numbers.,r,a,Must,"
    "Test,Accepted,P1,core\n"
)


def _mkprompt_lane(tmp_path, sr_refs=""):
    """A lane under a stand-in `.wt` root holding a roster, a needs registry,
    a system-requirements registry and the work item's spec, whose SR-Refs
    are `sr_refs`."""
    lane = tmp_path / "wt" / "wi-001"
    req = lane / "docs" / "requirements"
    req.mkdir(parents=True)
    (req / "hats.toml").write_text(_LANE_ROSTER, encoding="utf-8")
    (req / "stakeholder-needs.toml").write_text(_LANE_NEEDS, encoding="utf-8")
    (req / "system-requirements.csv").write_text(_LANE_SRS, encoding="utf-8")
    row = {column: "" for column in wi_convert.COLUMNS}
    row.update(
        {"WI-ID": "WI-001", "Title": "a lane", "Status": "queued", "SR-Refs": sr_refs}
    )
    wi_convert.write_spec_file(lane / "docs" / "work", row)
    return tmp_path / "wt"


def _mkprompt(tmp_path, *extra, sr_refs=""):
    wtroot = _mkprompt_lane(tmp_path, sr_refs)
    out = tmp_path / "prompt.md"
    proc = run_py(
        [
            MKPROMPT,
            TERRA_TEMPLATE,
            out,
            "WI=WI-001",
            "LANE=wi-001",
            "BASE=0000000",
            "SPEC=docs/work/WI-001-a-lane.md",
            "CHANGES=none",
            "TESTS=",
            "WTROOT=" + wtroot.as_posix(),
            "PY=python",
            "RESERVED=none",
            *extra,
        ],
        cwd=tmp_path,
    )
    text = out.read_text(encoding="utf-8") if out.exists() else ""
    return proc, text


def test_mkprompt_expands_hats_for_a_decomposition_turn(tmp_path):
    proc, text = _mkprompt(tmp_path, "HATS=SN-001")
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "always-on question?" in text
    assert "need-a question?" in text  # the named need reaches its own hat
    assert "unreached question?" not in text


def test_mkprompt_says_no_decomposition_round_for_hats_none(tmp_path):
    proc, text = _mkprompt(tmp_path, "HATS=none")
    assert proc.returncode == 0, proc.stdout + proc.stderr
    line = getattr(plan_briefs, "NOT_A_ROUND", None)
    assert isinstance(line, str) and line.strip(), "plan_briefs states no NOT_A_ROUND"
    assert line in text
    assert "always-on question?" not in text


def test_mkprompt_refuses_without_hats(tmp_path):
    proc, _text = _mkprompt(tmp_path)
    assert proc.returncode == 2, proc.stdout + proc.stderr
    assert "HATS" in proc.stderr


def test_mkprompt_asks_only_the_hats_of_the_needs_the_turn_names(tmp_path):
    # The work item's SR-Refs reach SN-002 (need-b); the turn amends only
    # SN-001, so its sitting puts need-a's hat and never need-b's, and the
    # author's block is the same set.
    proc, text = _mkprompt(tmp_path, "HATS=SN-001", sr_refs="SR-001")
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "always-on question?" in text
    assert "need-a question?" in text
    assert "need-b question?" not in text


@pytest.mark.parametrize(
    "value", ["", " ", ";", " ; "], ids=["empty", "blank", "sep", "seps"]
)
def test_mkprompt_refuses_a_hats_value_naming_no_need(tmp_path, value):
    proc, text = _mkprompt(tmp_path, "HATS=" + value)
    assert proc.returncode == 2, proc.stdout + proc.stderr
    assert "HATS" in proc.stderr
    assert text == ""


def _intent_or_checkpoint_step_1(text, heading):
    match = re.search(r"^### {}.*?^1\. (.*?)^2\. ".format(heading), text, re.M | re.S)
    assert match, heading
    return match.group(1)


@pytest.mark.parametrize("copy", CYCLE_COPIES, ids=["kit", "claude", "agents"])
def test_the_cycle_names_the_hats_slot_at_dispatch(copy):
    skill = (copy / "SKILL.md").read_text(encoding="utf-8")
    for heading in ("Intent:", "Checkpoint:"):
        assert "HATS" in _intent_or_checkpoint_step_1(skill, heading), heading
    recipes = (copy / "references" / "recipes.md").read_text(encoding="utf-8")
    match = re.search(
        r"^- \*\*The author, first turn:\*\*.*?(?=^- \*\*)", recipes, re.M | re.S
    )
    assert match, "no author first-turn bullet"
    assert "HATS" in match.group(0)
    # A round's sitting also reaches the need each amended SR names, so the
    # author's value must name it too.
    assert "each need an SR it amends names" in " ".join(match.group(0).split())


def test_both_builder_briefs_search_before_minting_a_file_or_function():
    # WI-955: the producer side of the reviewer's duplication question.
    sentence = (
        "Search for an existing home before creating a file or function, and "
        "name the nearest existing home you considered"
    )
    worker = " ".join(pr.load(pr.WORKER).split())
    builder = " ".join(
        (ROOT / ".claude" / "agents" / "kit-builder.md")
        .read_text(encoding="utf-8")
        .split()
    )
    assert sentence in worker
    assert sentence in builder


def test_the_dispute_brief_offers_successor_and_never_for_a_convergence_class_finding():
    """Implements: TC-332, TC-334"""
    # WI-911: the sitting may move a real finding to a row of its own, filed
    # on trunk at the landing, but never a convergence-class one.
    text = " ".join(pr.load(pr.ADJUDICATE_DISPUTE).split())
    assert (
        "RULING: <id> SUCCESSOR <what the successor row must do, on the same line>"
        in text
    )
    assert (
        "A convergence-class finding (a fail-open path, data loss or a gap in the "
        "work item's Done-when) is never ruled SUCCESSOR: rule it FIX, or "
        "ESCALATE it." in text
    )
    assert _RECORD_ID.findall(pr.load(pr.ADJUDICATE_DISPUTE)) == []


def test_the_reviewer_brief_ties_severity_to_reachability_and_classifies_out_of_set_inputs():
    """Implements: TC-332"""
    # WI-911 (review-churn rulings 1 and 4): a BLOCKER or MAJOR needs a
    # reachable scenario, and the reviewer, not the set's author, decides
    # whether an out-of-set input is a note (fail-closed) or a finding.
    text = " ".join(pr.load(pr.REVIEWER).split())
    for clause in (
        "Tie severity to reachability: a BLOCKER or MAJOR states a scenario "
        "reachable in normal use, and a fail-open, data-loss or security path "
        "counts only when a supported workflow or the kit's own routes reach "
        "it; a rare or contrived path is MINOR at most, or dismissed under "
        '{process_doc} §6 "Review threat model".',
        "An input outside the spec's declared set is yours to classify, not "
        "the set author's: one the change fails closed on is a "
        "coverage-extension note, written as prose outside the finding lines "
        "with no severity tag, so it never moves the count; one the change "
        "fails open on stays a finding at its severity.",
    ):
        assert clause in text, clause
    # Beside the threat-model sentence, restating none of its examples.
    threat = '§6 "Review threat model" sets. Tie severity to reachability'
    assert threat in text


def test_the_reviewer_brief_states_the_convergence_stance():
    """Implements: TC-332"""
    # WI-911 (revisions 8 and 33): a convergence round reads no earlier
    # verdict, confirms each fix by its pre-fix-failing test or checkable
    # evidence, checks Done-when coverage and regressions, and tags each new
    # BLOCKER or MAJOR; the verdict grammar is unchanged.
    text = " ".join(pr.load(pr.REVIEWER).split())
    for clause in (
        "CONVERGENCE STANCE, only for a round whose round facts below say it "
        "runs in the convergence stance:",
        "read no earlier verdict and no record of one (nothing under "
        "docs/reviews/ or docs/decisions/, no filed plan critique, and no lane "
        "commit message, since those cite earlier rounds), and find each fix's "
        "pre-fix code from the diff and its test files' own history, through a "
        "command that prints no commit message (`git log -p --format=%h "
        "{trunk}..{head} -- <paths>`, each patch under its short hash alone), "
        "never from commit subjects;",
        "confirm each fix through its regression test failing on the pre-fix "
        "code, or, for a fix with no executable test, through independently "
        "checkable evidence (the corrected text at the cited site, or an "
        "inspection record)",
        "check each Done-when item's coverage, and look for regressions",
        "end each new BLOCKER or MAJOR finding line with "
        "`convergence-class: yes` (a fail-open path, data loss or a Done-when "
        "gap) or `convergence-class: no`",
        "The tag is advice to the dispute sitting, which alone defers a finding.",
        "The verdict's grammar, its word and its findings count are unchanged.",
    ):
        assert clause in text, clause
    # A new finding blocks only when it is a reachable convergence class; the
    # bound sits inside the convergence paragraph, not in the ordinary text.
    lead = "CONVERGENCE STANCE, only for a round whose round facts below say"
    assert CONVERGENCE_BOUND in text, CONVERGENCE_BOUND
    assert text.index(CONVERGENCE_BOUND) > text.index(lead)
    # A history command that prints commit messages would show the reviewer
    # the records the same sentence sets aside.
    assert "`git log -p`" not in text
    assert len(MACHINE_LINE.findall(pr.load(pr.REVIEWER))) == 1
    assert pr.load(pr.REVIEWER).count("Write your verdict to") == 1


def test_the_convergence_render_excludes_every_record_of_earlier_findings():
    """Implements: TC-332"""
    # WI-911 (review-churn revision 8): the records that
    # summarize earlier findings are outside a convergence brief's own diff
    # command, the way the round files are outside every round's, so a
    # convergence round cannot read them by running it; the template's
    # command, which ordinary and loop rounds read, keeps the decisions record
    # and the plan's critiques. The rendered and git-driven arms are in
    # test_review_brief.py and test_review_brief_git.py.
    text = pr.load(pr.REVIEWER)
    command = re.search(r"`(git diff \{trunk\}\.\.\.\{head\} -- [^`]+)`", text)
    assert command, "the reviewer brief states no reading-scope command"
    ordinary = command.group(1)
    records = ("docs/decisions", "docs/plans/*/critique-*")
    assert ordinary.count(review_brief._RECORDS_EXCLUDE) == 1
    assert [r for r in records if r in ordinary] == []
    converging = ordinary.replace(
        review_brief._RECORDS_EXCLUDE, review_brief._CONVERGENCE_EXCLUDES
    )
    for record in ("docs/reviews",) + records:
        assert "':(exclude){}'".format(record) in converging, record


def test_the_llr_questions_ask_for_contract_voice_and_name_no_trace_cell():
    # WI-911 (review-churn ruling 5, revisions 35 and 36): section 3 asks for
    # an LLR's contract and names no implementation carrier; since WI-1023 the
    # row has no file, symbol or component cell to keep.
    home = (KIT / "prompts" / "spine-questions.md").read_text(encoding="utf-8")
    section = home[home.index("## 3. At LLR and TC") :]
    flat = " ".join(section.split())
    assert "LLRs name modules and symbols by design" not in home
    for clause in (
        "**An LLR states its contract in words that survive a refactor.**",
        "the inputs it takes, the outcome it produces and where it refuses",
        "It names no implementation carrier (a code file, function or symbol), "
        "and §0's naming rule says which tiers may name a shipped boundary "
        "artifact.",
        "Do not launder a concrete name upward into the SR",
        "A row has no file, symbol or component cell: the code points up to "
        "it with an `Implements:` tag and its placement is derived from the "
        "interfaces its `constrains` cell names and those its verifying TCs "
        "name, so never ask a row to name where it lives.",
        "No `shall` in an LLR",
    ):
        assert clause in flat, clause
    bullet = section[: section.index("- **A child adds detail.**")]
    assert _RECORD_ID.findall(bullet) == [] and "item 5" not in bullet


NAMING_RULE = (
    "may be named at the LLR and TC tiers only; SN and SR rows name no file in "
    "any cell, acceptance and rationale included."
)


def test_every_tier_receives_the_one_naming_rule():
    # WI-911 (review-churn ruling 5): the file-naming
    # rule is held once, in the every-tier section, so the real composer hands
    # an SN or SR sitting the same rule as an LLR or TC one, and no tier is
    # still told to keep a file name in acceptance or behind a waiver.
    home = (KIT / "prompts" / "spine-questions.md").read_text(encoding="utf-8")
    flat_home = " ".join(home.split())
    assert flat_home.count(NAMING_RULE) == 1
    every_row = flat_home[flat_home.index("## 0. Every row") : flat_home.index("## 1.")]
    assert NAMING_RULE in every_row
    for tier in ("SN", "SR", "LLR", "TC"):
        text, why = amendment_brief.tier_questions({tier})
        assert why is None, why
        flat = " ".join(text.split())
        assert NAMING_RULE in flat, tier
        for stale in ("current-carrier evidence", "the waiver goes in `why`"):
            assert stale not in flat, (tier, stale)


def test_the_arch_section_points_at_the_rubric_and_restates_nothing():
    """The architecture stage's section of the tier-questions home is one line
    pointing at the shared rubric, served to LLR sittings only, and appended
    so sections 0 to 3 keep the numbers other kit text cites. The line states
    in its own sentence which LLR sittings it judges, and that elsewhere an
    absent decomposition record is not supplied, never a return.

    Adequacy: a section that copied the rubric's anchors would be a second
    home for them; one inserted before section 3 would renumber it; one
    declaring `*` would reach SN and SR sittings that judge no scope; a line
    with no applies-when would put the rubric's stopping-record question to
    every LLR sitting, including an amendment inside an existing leaf."""
    home = (KIT / "prompts" / "spine-questions.md").read_text(encoding="utf-8")
    body = pr.strip_dispatcher_block(home)
    heads = [line for line in body.splitlines() if line.startswith("## ")]
    assert [h.split(" ", 2)[1] for h in heads[:5]] == ["0.", "1.", "2.", "3.", "4."]
    assert heads[4].startswith("## 4. At DevStg-Arch")
    section = body[body.index(heads[4]) :].split("\n## ", 1)[0]
    lines = section.splitlines()
    assert lines[1] == "<!-- tiers: LLR -->"
    content = [line for line in lines[2:] if line.strip()]
    assert len(content) == 1, content
    assert "docs/rubrics/architecture-decomposition.md" in content[0]
    line = " ".join(content[0].split())
    for applies_when in (
        "the first LLR sitting at a component scope",
        "or one that re-cuts it",
        "*not supplied*",
        "A4",
        "never a ground for `RETURN`",
    ):
        assert applies_when in line, applies_when
    llr, why = amendment_brief.tier_questions({"LLR"})
    assert why is None, why
    assert content[0] in llr
    sr, why = amendment_brief.tier_questions({"SR"})
    assert why is None, why
    assert content[0] not in sr and "## 4." not in sr


DESIGN_RULE = "an llr records the current design, not a commitment"
# A reader restates the rule when it speaks of bending the design to a row, or
# lists the re-cut's verbs, in whatever words; a copied phrase is caught by the
# five-word runs it shares with the statement.
BENT_DESIGN = re.compile(
    r"\bben(?:d|ds|ding|t)\b\W+(?:\w+\W+){0,2}?design\b|\bdesign\W+bent\b"
)
RECUT_VERBS = re.compile(r"\bsplit\w*\W+merg", re.IGNORECASE)


def _flat(path):
    return " ".join(path.read_text(encoding="utf-8").split())


def _runs(text, size=5):
    words = re.findall(r"[\w§'-]+", text.lower().replace("`", ""))
    return {" ".join(words[i : i + size]) for i in range(len(words) - size + 1)}


def test_the_design_replacement_rule_has_one_home_and_every_reader_points_at_it():
    """WI-1017: PROCESS.md §5's change intake says once that an LLR yields to a
    sustainable design, and its chart routes a re-cut from a violated row and
    from a new scope's solution. Every reader names §5's design replacement
    and restates none of it: no five-word run of the statement, no talk of
    bending the design to a row, no list of the re-cut's verbs.

    Adequacy: a second copy of the opening sentence would be a second home; a
    reader with no pointer leaves its author fitting code under the rows that
    exist, which the evidence sample found (WI-1007's split minted no design
    row); a builder told to tag new code with the LLR whose `module` is the
    file grows that row instead of re-cutting it."""
    process = (KIT / "PROCESS.md").read_text(encoding="utf-8")
    intake = process[process.index("### Change intake") : process.index("## 6.")]
    flat = " ".join(intake.split())
    assert " ".join(process.split()).lower().count(DESIGN_RULE) == 1
    assert DESIGN_RULE in flat.lower()
    for clause in (
        "the LLRs are split, merged, moved or retired (`retire.py`) under their "
        "tier's acceptance authority, never the design bent to fit them",
        "the parent SR keeps its acceptance, and the enduring behavioral "
        "regression tests and parent constraints stay",
        "Moving code that keeps every row's stated behavior moves trace cells "
        "only; a design that divides the behavior differently re-cuts the rows.",
        "Keeping an unsuitable row, or bending the design to fit it, to avoid an "
        "acceptance act is a finding.",
    ):
        assert clause in flat, clause
    for edge in (
        '-->|"parent sound; design re-cut"| RD[',
        'S -->|"existing LLRs do not fit"| RD',
        "RD --> W",
    ):
        assert edge in intake, edge
    skill = KIT / "skills" / "spine-authoring"
    readers = [
        skill / "SKILL.md",
        skill / "references" / "in-lane.md",
        KIT / "prompts" / "spine-questions.md",
        KIT / "prompts" / "worker.template.md",
        KIT / "prompts" / "reviewer.template.md",
        ROOT / ".claude" / "agents" / "kit-builder.md",
        ROOT / "docs" / "rubrics" / "kit-change-review.md",
        ROOT / "docs" / "rubrics" / "scope-critique.md",
    ]
    statement = intake[
        intake.index("- **Design replacement**") : intake.index("- **Requirement gap**")
    ]
    restated = []
    for path in readers:
        text = _flat(path)
        assert "§5" in text and "design replacement" in text, path
        assert "LLR whose `module` is that file" not in text, path
        shared = sorted(_runs(statement) & _runs(text))
        bent = BENT_DESIGN.findall(text) + RECUT_VERBS.findall(text)
        if shared or bent or DESIGN_RULE in text.lower():
            restated.append((path.name, shared[:3], bent))
    assert restated == [], restated
    assert "Keep IDs where meaning remains; where it does not," in _flat(
        skill / "SKILL.md"
    )


def test_the_record_at_event_rule_has_one_home():
    # WI-911 (review-churn ruling 2): PROCESS.md §3 states it once, directly
    # after "When a guard is owed".
    process = (KIT / "PROCESS.md").read_text(encoding="utf-8")
    lead = "- **Record a decision where it is made.**"
    assert process.count(lead) == 1
    guard = process.index("- **When a guard is owed.**")
    after = process.index("\n- **", guard + 1)
    assert process[after + 1 :].startswith(lead)
    rule = " ".join(process[after:].split("\n- **")[1].split())
    assert "recorded by the step that makes it, in the commit where it is made" in rule
    assert "checked against that commit's parent" in rule
    assert "never recomputes the decision from history or from current state" in rule


def test_the_fan_out_rule_has_one_home_and_no_brief_or_skill_restates_it():
    # PROCESS.md §6 keeps both delegation kinds, names tiers, and forbids
    # fan-out from the judging sessions. A copy in a prompt or a shipped skill
    # would be a second home, and the first edit to the rule would miss it.
    process = (KIT / "PROCESS.md").read_text(encoding="utf-8")
    assert process.count("**Fan-out — two kinds, both kept, named by tier.**") == 1
    rule = "adjudication session never fans"
    assert process.count(rule) == 1
    texts = {key: pr.load(key) for key in pr.KIT_PROMPTS}
    for skill in sorted((KIT / "skills").glob("*/SKILL.md")):
        texts[skill.parent.name] = skill.read_text(encoding="utf-8")
    for name, text in texts.items():
        assert "never fans out" not in text and rule not in text, name


# The ids of this repository's own records. A kit-shipped brief that cites one
# sends an adopter to a record that does not exist in their repository.
_RECORD_ID = re.compile(r"\b(?:WI|SN|SR|LLR|TC|IF|OI|CMP|PB|PART|ASSET|REPO)-\d+\b")


def test_the_worker_brief_sent_body_cites_no_record_of_this_repository():
    # What survives the comment strip is what an adopter's session reads; the
    # measured evidence behind its rules lives in the dispatcher notes, where
    # the kit keeps its own history.
    raw = (KIT / "prompts" / pr.KIT_PROMPTS[pr.WORKER]).read_text(encoding="utf-8")
    body = pr.load(pr.WORKER)
    assert _RECORD_ID.findall(body) == []
    assert "concurrency-restructure" not in body
    notes = raw[: raw.find("-->")]
    assert "WI-540" in notes and "WI-538" in notes


def test_the_worker_close_checks_point_at_their_homes_instead_of_restating_them():
    # The checks are declared in two homes every scaffold carries: the step table
    # check.py selects at the rung in docs/stage, and the test tier selector in
    # docs/stack.ini [tiers]. A restatement naming a wall-time budget told a
    # scaffold's worker to run a budget its repo does not declare.
    worker = pr.load(pr.WORKER)
    assert "`check.py`'s step table" in worker
    assert "`docs/stack.ini` `[tiers]`" in worker
    assert "wall-time budget" not in worker
    template = (KIT / "stack.ini.template").read_text(encoding="utf-8")
    assert "\n[tiers]\n" in template


def test_the_worker_brief_carries_the_standing_state_ritual():
    # WI-506 (OI-57 ruled (b)): the worker gains a standing-state contract —
    # write the log.d fragment + the spec's own Context/Deliverable edits
    # BEFORE heavy verification, so a session killed or reaped mid-verification
    # leaves a resumable record rather than silent, uncommitted residue. Pinned
    # here the same way the reviewer/critique load-bearing clauses are, so an
    # edit that quietly drops the instruction fails a test instead of a review.
    worker = pr.load(pr.WORKER)
    assert "Standing-state discipline" in worker
    assert "before spending effort on heavy verification" in worker
    assert "not a one-shot write at the end" in worker


def test_the_worker_brief_points_at_the_spine_linked_tests_and_the_checks():
    # The inner loop and the checks are two different runs: while iterating, the
    # tests the spine links to the module being changed (derived by `trace.py
    # --tests-for`, never a hand-kept map or a file-name guess); before every
    # commit, the commit checks, whatever the inner loop said.
    worker = pr.load(pr.WORKER)
    assert "While iterating, run the tests the spine links to the module" in worker
    assert "{scripts}/trace.py --tests-for <module>" in worker
    assert "run the commit checks before every commit" in worker


def test_the_worker_brief_never_leaks_into_a_judge_brief():
    # The negative assertion the review/critique suites make from the other
    # side: no shared preamble may put the worker's framing in a judge's brief.
    worker_only = "assume no human is watching"
    assert worker_only in pr.load(pr.WORKER)
    for key in (pr.REVIEWER, pr.CRITIQUE):
        assert worker_only not in pr.load(key), key


def test_dispatcher_notes_are_stripped_and_the_body_starts_the_prompt():
    raw = (KIT / "prompts" / pr.KIT_PROMPTS[pr.REVIEWER]).read_text(encoding="utf-8")
    assert "DISPATCHER NOTES" in raw
    body = pr.load(pr.REVIEWER)
    assert "DISPATCHER NOTES" not in body
    assert body.startswith("You are an INDEPENDENT reviewer")


# --- the strict fill ----------------------------------------------------------


def test_fill_is_strict_in_both_directions():
    tmpl = "hello {name}, see {place}"
    assert pr.fill("T", tmpl, {"name": "a", "place": "b"}) == "hello a, see b"

    with pytest.raises(pr.PromptError) as unfilled:
        pr.fill("T", tmpl, {"name": "a"})
    assert "unfilled slot(s) place" in str(unfilled.value)

    with pytest.raises(pr.PromptError) as unknown:
        pr.fill("T", tmpl, {"name": "a", "place": "b", "extra": "c"})
    assert "unknown slot(s) extra" in str(unknown.value)


def test_a_slot_value_containing_braces_passes_through_verbatim():
    # The unfilled check reads the TEMPLATE's slot set, never the output, so a
    # value that happens to look like a slot is data, not a hole.
    out = pr.fill("T", "x {name}", {"name": "{place}"})
    assert out == "x {place}"


def test_doubled_braces_are_not_slots():
    assert pr.slots("literal {{not_a_slot}} and a real {one}") == {"one"}


# --- the authoring rules (plan §8, prompts/README.md) -------------------------

JUDGING = (
    pr.REVIEWER,
    pr.CRITIQUE,
    pr.ADJUDICATE_AMENDMENT,
    pr.ADJUDICATE_DISPOSITION,
    pr.ADJUDICATE_CONSOLIDATE,
    pr.ADJUDICATE_EVIDENCE_GAP,
    pr.ADJUDICATE_REJUDGE,
)

# A machine line: one closed enum, on its own line, with a typed counter. The
# rule exists because a magic substring in free prose (`NEEDS-OPERATOR`) was once
# the ONLY input selecting a disposition's review tier — no constant, no
# validation, and a typo silently downgraded the judgement.
MACHINE_LINE = re.compile(r"^\s*(VERDICT|OUTCOME): [A-Z-]+(\|[A-Z-]+)+ [a-z]+=", re.M)


@pytest.mark.parametrize("key", JUDGING)
def test_every_judging_brief_ends_in_one_machine_typed_verdict_line(key):
    text = pr.load(key)
    hits = MACHINE_LINE.findall(text)
    assert len(hits) == 1, "{}: expected exactly one machine line, found {}".format(
        key, len(hits)
    )


# Every brief whose verdict closes on one machine line, with the grammar its
# reader holds that line to: each adjudication class's own (`VERDICT_GRAMMAR`,
# which takes a sitting kind's from `kitlib.sitting.GRAMMAR`), and the review
# line the reviewer and critique verdicts are filed by. The dispute brief asks
# for one ruling line per finding instead, read by its own parser.
VERDICT_GRAMMARS = [
    (key, adjudicate_brief.VERDICT_GRAMMAR[brief])
    for brief, key in sorted(adjudicate_brief.BRIEF_PROMPTS.items())
    if brief in adjudicate_brief.VERDICT_GRAMMAR
] + [(pr.REVIEWER, ksitting.REVIEW), (pr.CRITIQUE, ksitting.REVIEW)]
_SPAN = re.compile(r"`([^`]+)`")
_ROW_TAGS = re.compile(r"-\s*\[([A-Z][A-Z+|-]*)\]")
_VERDICT_WORD = re.compile(r"[A-Z][A-Z-]*[A-Z]")


def _spans(text):
    """Every inline code span of `text`, paired one line at a time, a run of
    three or more backticks (a fence named in prose) dropped first."""
    out = []
    for line in text.splitlines():
        out.extend(_SPAN.findall(re.sub(r"`{3,}", " ", line)))
    return out


def _machine_forms(text, keyword):
    """`(own lines, quoted)`: each `keyword:` machine line `text` writes out on
    a line of its own, and each it quotes inline."""
    head = keyword + ":"
    own = [ln.strip() for ln in text.splitlines() if ln.strip().startswith(head)]
    quoted = [s.strip() for s in _spans(text) if s.strip().startswith(head)]
    return own, quoted


def _form_refusal(form, grammar, fits):
    """Why one machine-line form's labels or fields do not `fits` its
    grammar's (`operator.eq` for a line written out whole, `operator.le` for
    one quoted inline), or None."""
    keyword, labels, fields = grammar
    tokens = form[len(keyword) + 1 :].split()
    asked = set(tokens[0].split("|")) if tokens else set()
    named = {t.partition("=")[0] for t in tokens[1:] if "=" in t}
    if not fits(asked, set(labels)):
        return "`{}` offers {}, its grammar reads {}".format(
            form, sorted(asked), "|".join(labels)
        )
    if not fits(named, set(fields)):
        return "`{}` names {}, its grammar reads {}".format(
            form, sorted(named), ", ".join(fields)
        )
    return None


def _row_tags(text):
    """Every tag of a `- [A|B] ...` row line `text` lays out, written out or
    quoted inline."""
    groups = [g for source in [text] + _spans(text) for g in _ROW_TAGS.findall(source)]
    return {tag for group in groups for tag in group.split("|")}


def test_every_brief_is_paired_with_the_grammar_its_verdict_is_read_by():
    keys = [key for key, _grammar in VERDICT_GRAMMARS]
    assert len(keys) == len(set(keys)), keys
    assert pr.ADJUDICATE_FIRST_ACCEPTANCE in keys and pr.ADJUDICATE_COMBINED in keys


@pytest.mark.parametrize(
    "key,grammar", VERDICT_GRAMMARS, ids=[key for key, _g in VERDICT_GRAMMARS]
)
def test_every_machine_line_word_a_brief_asks_for_is_one_its_grammar_reads(
    key, grammar
):
    # WI-1051: the first-acceptance brief asked for `APPROVE` when every row is
    # accepted, a word its grammar refuses (`OUTCOME: ACCEPT|RETURN`), and two
    # sittings had to correct it in a preface. So the words a brief asks for
    # are read against the grammar its verdict is parsed with. The machine
    # line it writes out on a line of its own offers exactly the grammar's
    # labels and fields; one it quotes inline (`OUTCOME: ACCEPT rows=N`) names
    # only labels and fields the grammar reads. A verdict word quoted in its
    # prose is one of those labels, the keyword, or a tag of a row line the
    # brief itself lays out (`- [ACCEPT|RETURN] ...`, `- [BLOCKER|MAJOR|MINOR]
    # ...`).
    keyword, labels, _fields = grammar
    text = pr.load(key)
    own_lines, quoted = _machine_forms(text, keyword)
    assert own_lines, "{}: writes out no `{}:` machine line".format(key, keyword)
    refusals = [_form_refusal(form, grammar, operator.eq) for form in own_lines]
    refusals += [_form_refusal(form, grammar, operator.le) for form in quoted]
    assert not any(refusals), "{}: {}".format(key, "; ".join(filter(None, refusals)))
    admitted = set(labels) | _row_tags(text) | {keyword}
    stray = sorted({w for w in _spans(text) if _VERDICT_WORD.fullmatch(w)} - admitted)
    assert not stray, (
        "{}: asks for {}, which its grammar ({}: {}) does not read".format(
            key, ", ".join(stray), keyword, "|".join(labels)
        )
    )


@pytest.mark.parametrize("key", JUDGING)
def test_no_judging_brief_asks_for_the_judged_partys_self_assessment(key):
    # The generalized WI-418 rule. A judge's brief may NAME these surfaces to
    # forbid them (the reviewer brief does); what it must never do is slot one
    # in. So the check is on the SLOTS, which are what actually carry content.
    text = pr.load(key)
    for slot in pr.slots(text):
        assert slot not in {
            "status",
            "log",
            "notes",
            "self_assessment",
            "session_log",
        }, "{}: slot {{{}}} would carry a self-assessment into a judge's brief".format(
            key, slot
        )


@pytest.mark.parametrize("key", sorted(pr.KIT_PROMPTS))
def test_every_template_declares_its_slots_in_its_dispatcher_notes(key):
    # Rule 1: a slot is NAMED and BOUNDED. The notes block is where a clip is
    # declared, so every slot the body uses must at least appear there — a
    # brief whose caller silently truncates is one whose author cannot know
    # what the session read.
    raw = (KIT / "prompts" / pr.KIT_PROMPTS[key]).read_text(encoding="utf-8")
    notes = raw[: raw.find("-->")] if "-->" in raw else ""
    for slot in sorted(pr.slots(pr.load(key))):
        assert "{" + slot + "}" in notes, "{}: slot {{{}}} is undeclared".format(
            key, slot
        )


def test_the_worker_template_carries_no_stray_brace():
    # Rule 7: worker.template.md is filled with str.format, so a literal brace
    # raises at session-composition time — after preflight, inside a live run.
    text = pr.load(pr.WORKER)
    stripped = pr.SLOT_RE.sub("", text).replace("{{", "").replace("}}", "")
    assert "{" not in stripped and "}" not in stripped


# --- provenance ----------------------------------------------------------------


def test_digest_is_stable_across_line_endings():
    # The telemetry field must not report a model change on every clone: the
    # same template checked out CRLF and LF is the same prompt.
    lf = "line one\nline two\n"
    crlf = "line one\r\nline two\r\n"
    assert pr.digest(lf) == pr.digest(crlf)
    assert pr.digest(lf) != pr.digest("line one\nline three\n")
    assert pr.digest(lf).startswith("sha256:")


def test_catalog_rows_cover_every_key():
    rows = pr.catalog_rows()
    assert [r[0] for r in rows] == sorted(pr.KIT_PROMPTS)
    for _key, filename, _slots, dig in rows:
        assert filename.endswith(".template.md")
        assert dig.startswith("sha256:")


def test_cli_list_and_check(capsys):
    assert pr.main(["check"]) == 0
    assert pr.main(["list"]) == 0
    out = capsys.readouterr().out
    assert pr.WORKER in out and "worker.template.md" in out


# --- the downstream path the declared-absence line promises --------------------
# It bootstraps a real scaffold, so it lives in test_prompts_driven.py, outside
# the per-commit smoke tier.


CONTRACT_VOICE = "**Contract voice, at every requirement tier.**"


def test_the_sitting_brief_and_the_skill_state_contract_voice_for_every_tier():
    # WI-1028 (review-churn item 5, layer 3): §0 of the tier-questions home
    # states contract voice once for every requirement tier, so every tier's
    # sitting brief carries it; §1(e), §2(b) and §3 point at it; the
    # spine-authoring skill states the frame and points at the home rather
    # than calling a design row solution-specific by design.
    home = (KIT / "prompts" / "spine-questions.md").read_text(encoding="utf-8")
    flat_home = " ".join(home.split())
    assert flat_home.count(CONTRACT_VOICE) == 1
    every_row = flat_home[flat_home.index("## 0. Every row") : flat_home.index("## 1.")]
    assert CONTRACT_VOICE in every_row
    assert "never the mechanism that carries it out" in every_row
    for tier in ("SN", "SR", "LLR", "TC"):
        text, why = amendment_brief.tier_questions({tier})
        assert why is None, why
        assert " ".join(text.split()).count(CONTRACT_VOICE) == 1, tier
    for start, end in (
        ("**(e)", "## 2."),
        ("**(b) Voice", "**(b2)"),
        ("## 3.", "**A child"),
    ):
        section = flat_home[flat_home.index(start) : flat_home.index(end)]
        assert "contract-voice rule" in section, start
    skill = " ".join(
        (KIT / "skills" / "spine-authoring" / "SKILL.md")
        .read_text(encoding="utf-8")
        .split()
    )
    assert "## The frame: one voice rule, held in the spine questions" in skill
    assert "solution-specific by design" not in skill
    assert "naming design elements at LLR tier is the expected shape" not in skill
    assert "`prompts/spine-questions.md`" in skill
    assert CONTRACT_VOICE not in skill
    # The skill points at §0 and restates neither of its two rules: no
    # five-word run of the contract-voice bullet or the naming rule's bullet.
    for lead in (CONTRACT_VOICE, "**Name only what the row's tier may name.**"):
        start = flat_home.index(lead)
        bullet = flat_home[start : flat_home.index(" - **", start + 1)]
        assert sorted(_runs(bullet) & _runs(skill)) == [], lead


def test_the_recipe_rewrites_a_code_name_in_place_and_cites_the_design_replacement():
    # WI-1028 (Done-when 5): an accepted row is amended by addition, except
    # that removing a code name is an in-place rewrite keeping every
    # obligation, checked sentence by sentence; a row that no longer fits goes
    # to PROCESS.md §5's design replacement, cited and not restated.
    recipes = KIT / "skills" / "coordinator-cycle" / "references" / "recipes.md"
    text = recipes.read_text(encoding="utf-8")
    start = text.index("- Brief the author to amend an accepted row by addition")
    bullet = " ".join(text[start : text.index("\n- ", start + 1)].split())
    for clause in (
        "keep the accepted cell verbatim and append the new text in contract voice",
        "is the one in-place rewrite",
        "keeping every obligation it states, checked sentence by sentence",
        "`docs/process.md` §5's design replacement",
    ):
        assert clause in bullet, clause
    assert "function names included" not in bullet
    # The exception keeps every obligation: it never removes one on the
    # grounds that code no longer enforces it (a removal is §5's).
    assert "no longer enforces" not in bullet
    assert "keep the accepted symbol" not in text
    process = (KIT / "PROCESS.md").read_text(encoding="utf-8")
    intake = process[process.index("### Change intake") : process.index("## 6.")]
    statement = intake[
        intake.index("- **Design replacement**") : intake.index("- **Requirement gap**")
    ]
    assert sorted(_runs(statement) & _runs(bullet)) == []
    assert BENT_DESIGN.findall(bullet) + RECUT_VERBS.findall(bullet) == []
