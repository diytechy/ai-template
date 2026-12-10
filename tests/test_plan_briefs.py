"""plan_briefs.py — the redacted dual-plan brief assembler (WI-195).

The P2 done-condition: an assembled planner/critic/arbiter brief carries only
allowlisted material (the SR surface + IF registry excerpt from the two
registries, plus the caller-passed goal/coverage/plan/rubric strings) and NEVER
status.md / log.md content — redaction BY CONSTRUCTION. Also covers the strict
slot-fill errors, dispatcher-block stripping, and each hat's brief strictly
filling the operator's override template, or the shipped template without one.

Implements: TC-071
"""

import csv
import inspect
import re

import pytest
from conftest import SCRIPTS, load_script, reserved_watermark, run_py

pytestmark = pytest.mark.smoke

pb = load_script("plan_briefs")
hats_roster = load_script("hats")

from kitlib import sitting as ksitting  # noqa: E402  (scripts/ is on the path)
from kitlib import verdict as kverdict  # noqa: E402

# A string planted in status.md/log.md — the leak the redaction boundary must
# never let through into any assembled brief.
SENTINEL = "TOPSECRET-SELF-ASSESSMENT-LEAK-42"

SR_TITLE = "Redacted brief assembler"
SR_REQ = "The system shall assemble briefs from an allowlist only."
IF_CONTRACT = "plan_briefs Consumes system-requirements.toml and interfaces.toml"
# WI-443: the why has its own column now, and it must NOT reach a brief — the
# surface is the seam and its contract, not the row.
IF_RATIONALE = "RATIONALE-THAT-MUST-NOT-REACH-A-BRIEF"
# The example rows' markers, each in a cell the allowlist carries for a real
# row: the example requirement's text and the example interface's data. An
# example row contributes nothing, so neither marker, nor either example id,
# reaches a brief.
SR_EXAMPLE_MARK = "ignored stub"
IF_EXAMPLE_MARK = "example stub"


def _assert_no_example_row(brief):
    assert SR_EXAMPLE_MARK not in brief and "SR-000" not in brief
    assert IF_EXAMPLE_MARK not in brief and "IF-000" not in brief


def _write_csv(path, header, rows):
    with path.open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(header)
        for r in rows:
            w.writerow(r)


def _fixture_repo(root):
    """A repo whose status.md/log.md hold the SENTINEL and whose registries hold
    known SR-061 / IF-059 rows (plus inert `-000` example rows, each holding
    its marker, that must be dropped from the surface and from every brief)."""
    docs = root / "docs"
    req = docs / "requirements"
    req.mkdir(parents=True)
    (docs / "status.md").write_text(
        "# status\ncurrent focus: " + SENTINEL + "\n", encoding="utf-8"
    )
    (docs / "log.md").write_text(
        "## session\nself-assessment: " + SENTINEL + "\n", encoding="utf-8"
    )
    _write_csv(
        req / "system-requirements.csv",
        [
            "SR-ID",
            "Title",
            "SN-Refs",
            "Requirement",
            "Rationale",
            "AcceptanceCriteria",
            "Permutations",
            "Priority",
            "VerificationMethod",
            "Status",
            "Phase",
            "Area",
        ],
        [
            [
                "SR-061",
                SR_TITLE,
                "SN-001",
                SR_REQ,
                "rationale",
                "ac",
                "",
                "M",
                "Test",
                "Accepted",
                "4",
                "Dual-plan",
            ],
            [
                "SR-000",
                "example placeholder",
                "SN-000",
                SR_EXAMPLE_MARK,
                "",
                "",
                "",
                "M",
                "Test",
                "Proposed",
                "",
                "",
            ],
        ],
    )
    # The IF tier is TOML since WI-443. `notes = "note"` and `component` are
    # here deliberately: they are cells the surface must NOT carry.
    (req / "interfaces.toml").write_text(
        "[interface.IF-059]\n"
        'owner = "docs/requirements/interfaces.toml"\n'
        'consumers = ["scripts/plan_briefs"]\n'
        'channel = "file"\n'
        'data = "{}"\n'
        'rationale = "{}"\n'
        'version = "v1"\n'
        'status = "Drafted"\n'
        'component = "CMP-004"\n'
        'notes = "note"\n\n'
        "[interface.IF-000]\n"
        'owner = "scripts/example"\n'
        'consumers = ["scripts/other"]\n'
        'channel = "call"\n'
        'data = "{}"\n'
        'version = "v1"\n'
        'status = "Drafted"\n'.format(IF_CONTRACT, IF_RATIONALE, IF_EXAMPLE_MARK),
        encoding="utf-8",
    )
    return root


# --- the goal/coverage/plan/rubric strings a real caller passes in (all sourced
# from allowlisted material; none carry the sentinel) --------------------------
GOAL = "C1: assemble redacted briefs; the surface must expose SR-061 and IF-059."
RUBRIC = "DevStg-Reqs: solvability. DevStg-Tests: completeness."
COVERAGE = "coverage: SR-061 covered by P2; IF-059 resolves; neither: (none)."
PLAN_A = "| Plan-WI | Title |\n|---|---|\n| P2 | brief assembler (SR-061) |"
PLAN_B = "| Plan-WI | Title |\n|---|---|\n| P2 | assembler covering SR-061 |"


def _slots_for(hat, surface):
    """The exact slot set each stripped kit template needs (strict fill: an
    unknown or missing key would raise). No hats roster is declared here: the
    planner's perspective and component-context slots are filled empty (the
    whole round below declares a roster and fills them)."""
    if hat == pb.HAT_PLANNER:
        return {
            "GOAL_BRIEF": GOAL,
            "SR_SURFACE": surface["SR_SURFACE"],
            "IF_REGISTRY": surface["IF_REGISTRY"],
            "OWN_PLAN": "",
            "CRITIQUE": "",
            # WI-446: the hats roster (SN-036) rides the DECOMPOSITION brief.
            # It is not part of `build_surface`'s two-file allowlist — that
            # contract is unchanged — so it is filled from its own producer
            # (`pb.hat_surface`) and named here as its own slot.
            pb.HAT_QUESTIONS_SLOT: "",
            # WI-1029: the planner template declares the component-context slot.
            "COMPONENT_CONTEXT": "",
        }
    if hat == pb.HAT_CRITIC:
        return {
            "GOAL_BRIEF": GOAL,
            "SR_SURFACE": surface["SR_SURFACE"],
            "IF_REGISTRY": surface["IF_REGISTRY"],
            "RUBRIC": RUBRIC,
            "COVERAGE_REPORT": COVERAGE,
            "PLAN": PLAN_A,
        }
    return {
        "OPERATOR_PROMPT": GOAL,
        "GOAL_BRIEF": GOAL,
        "RUBRIC": RUBRIC,
        "COVERAGE_REPORT": COVERAGE,
        "PLAN_A": PLAN_A,
        "PLAN_B": PLAN_B,
    }


# --- build_surface: the allowlist boundary ------------------------------------
def test_build_surface_reads_only_the_two_registries(tmp_path):
    """Implements: TC-171"""
    root = _fixture_repo(tmp_path)
    surface = pb.build_surface(root)
    assert set(surface) == {"SR_SURFACE", "IF_REGISTRY"}
    # Registry material is present...
    assert "SR-061" in surface["SR_SURFACE"]
    assert SR_TITLE in surface["SR_SURFACE"]
    assert SR_REQ in surface["SR_SURFACE"]
    assert "IF-059" in surface["IF_REGISTRY"]
    assert IF_CONTRACT in surface["IF_REGISTRY"]
    # ...the inert -000 example rows are dropped...
    assert "SR-000" not in surface["SR_SURFACE"]
    assert "IF-000" not in surface["IF_REGISTRY"]
    # ...and status.md / log.md content is unreachable by construction.
    assert SENTINEL not in surface["SR_SURFACE"]
    assert SENTINEL not in surface["IF_REGISTRY"]


def test_if_surface_no_longer_hands_a_planner_the_retired_status_column():
    """WI-443 / OI-14 part B — the change that made part B urgent rather than
    tidy.

    Every cell in this tuple is fed VERBATIM to a planning model as authority
    (process.md §8). `Status` was an UNDECLARED column: absent from §8's field
    list, validated by no check, and carrying `Stable` while the same row's
    `Stability` cell said something different with the same word. It retired
    with the ruling, and it must not come back through this surface.

    The tuple is pinned WHOLE rather than only asserting Status' absence: a
    surface that silently GAINS a column is the same defect in the other
    direction, and `Signal`/`Rationale`/`Notes` are all cells a brief must not
    carry — the planner needs the seam and its contract, not the row.

    `Owner` JOINED at the 2026-08-15 rework, and the pin is what forced the
    addition to be argued rather than slipped in. It is the one cell that
    answers "who serves this seam"; before it, a planning model was handed
    `Direction` + `ThisProject` + `Counterpart` — three cells whose meanings
    swapped on the first — and told they were fact. WI-455 retired those three
    for `Provider` + `Consumers`; OI-67 made `Owner` the providing thing
    itself, the far side `Requestors` or `Consumers` (the key is the
    direction), and the typed `Channel` + `Data` pair the only statement a
    planner is handed — the prose `Contract` left the surface with the cell."""
    assert pb.IF_SURFACE_COLUMNS == (
        "IF-ID",
        "Owner",
        "Requestors",
        "Consumers",
        "Channel",
        "Data",
    )
    assert "Status" not in pb.IF_SURFACE_COLUMNS


def test_if_surface_carries_no_rationale_notes_or_component_cell(tmp_path):
    # The row-level half of the rule above, driven through a real fixture: the
    # cells exist on IF-059 and must not appear in the assembled excerpt.
    surface = pb.build_surface(_fixture_repo(tmp_path))
    excerpt = surface["IF_REGISTRY"]
    assert "IF-059" in excerpt  # not vacuous — the row IS on the surface
    assert IF_RATIONALE not in excerpt
    assert "CMP-004" not in excerpt
    assert "Stability" not in excerpt and "Experimental" not in excerpt


def test_build_surface_missing_registries_are_empty_not_a_crash(tmp_path):
    (tmp_path / "docs" / "requirements").mkdir(parents=True)
    surface = pb.build_surface(tmp_path)
    assert surface["SR_SURFACE"] == ""
    # The IF excerpt keeps its header row even when there are no data rows.
    assert "IF-ID" in surface["IF_REGISTRY"]


# --- the P2 done-condition: no brief carries a sentinel -----------------------
@pytest.mark.parametrize("hat", [pb.HAT_PLANNER, pb.HAT_CRITIC, pb.HAT_ARBITER])
def test_an_assembled_brief_carries_no_sentinel(tmp_path, hat):
    root = _fixture_repo(tmp_path)
    surface = pb.build_surface(root)
    template = pb.strip_dispatcher_block(pb.load_template(hat))
    brief = pb.assemble(hat, _slots_for(hat, surface), template)

    # The self-assessment leak never reaches a brief — the whole point of the
    # module — and neither does the interface registry's sentinel, held in its
    # rationale cell, which neither the allowlist nor the component context
    # carries.
    assert SENTINEL not in brief
    assert IF_RATIONALE not in brief
    # Neither example row reaches it, though each holds its marker in a cell
    # the allowlist carries for a real row.
    _assert_no_example_row(brief)
    # No placeholder survives a strict fill.
    assert "{{" not in brief


def test_planner_and_critic_embed_the_if_registry(tmp_path):
    root = _fixture_repo(tmp_path)
    surface = pb.build_surface(root)
    for hat in (pb.HAT_PLANNER, pb.HAT_CRITIC):
        template = pb.strip_dispatcher_block(pb.load_template(hat))
        brief = pb.assemble(hat, _slots_for(hat, surface), template)
        assert "IF-059" in brief
        assert SR_TITLE in brief


# --- the allowlist through a whole round (LLR-071) -----------------------------
# A round composes each brief from the allowlisted registry cells and its own
# texts (the goal brief, the rubric, the coverage report, the plans, the
# critiques, the work item's title); the planner's brief alone also carries the
# perspective block (LLR-168) and the work item's component context (LLR-639).
# Every other source, a registry cell outside the allowlist among them, stays
# out of all three. Each registry's sentinel sits in a cell neither the
# allowlist nor the component context carries: the context renders a
# component's name, ancestry, interfaces, forms, files and the ids of the rows
# at its interfaces, never a row's prose.

plan_runner = load_script("plan_runner")

CELL_SENTINEL = "CELL-OUTSIDE-THE-ALLOWLIST-77"
HAT_ASKS = "PERSPECTIVE-QUESTION-MARK?"
ROUND_WI = "WI-9"
ROUND_TITLE = "ROUND-TITLE-MARK"
ROUND_ROW = {
    "WI-ID": ROUND_WI,
    "Title": ROUND_TITLE,
    "SR-Refs": "SR-001",
    "Predecessors": "",
    "SpecRef": "docs/goal.md",
    "Workstream": "",
    "SafetyClass": "",
}
ROUND_PLAN = (
    "| Plan-WI | Title | Covers | Interfaces | Predecessors |\n"
    "|---|---|---|---|---|\n"
    "| P1 | parse unit | C1 | intra-module | |\n"
    "| P2 | render unit | C2 | intra-module | P1 |\n\n"
    "## Notes\n- no exclusions.\n"
)
ROUND_CONTEXT = "Component context of WI-9, derived from its requirements SR-001:"
# The component the work item's requirement reaches: the context's line after
# its opening, which a context reaching no component does not have.
ROUND_REACHED = "\nCMP-001 the first: holds 1 of the work item's requirements"


def _allowlist_repo(root):
    """A repository whose work item cites SR-001, whose design row LLR-001
    reaches the first component through IF-001, with a hats roster whose one
    hat applies to every work item, the goal brief, the plan rubric and the id
    watermark; SENTINEL in the status surface, the log and a self-assessment,
    and CELL_SENTINEL on every registry the round reads, in a cell neither the
    allowlist nor the planner's component context carries: the requirement's
    and the components' rationale, the design row's detail, the test case's
    expected outcome and the interface's notes. The requirement and interface
    registries also hold an example row each, SR-000 and IF-000, with its
    marker in the cell the allowlist carries for a real row: the requirement
    text and the interface's data."""
    files = {
        "docs/status.md": "# status\n" + SENTINEL + "\n",
        "docs/log.md": "# log\n" + SENTINEL + "\n",
        "docs/reviews/self-assessment.md": SENTINEL + "\n",
        "docs/goal.md": "# Goal\n\n- C1: the widget parses.\n- C2: it renders.\n",
        plan_runner.PLAN_RUBRIC: "# Rubric\n",
        "docs/id-watermark": reserved_watermark({}),
        "docs/stack.ini": "[paths]\nsrc = scripts\n",
        "scripts/a.py": '"""A module.\n\nComponent: CMP-001\n"""\nX = 1\n',
        "docs/requirements/hats.toml": (
            '[hat.ALWAYS]\napplies_when = "always"\nasks = "{}"\n'
            'listens_for = "a failure"\n'.format(HAT_ASKS)
        ),
        "docs/requirements/system-requirements.toml": (
            '[requirement.SR-001]\ntitle = "{}"\nrequirement = "{}"\n'
            'rationale = "{}"\n\n'
            '[requirement.SR-000]\ntitle = "example placeholder"\n'
            'requirement = "{}"\n'.format(
                SR_TITLE, SR_REQ, CELL_SENTINEL, SR_EXAMPLE_MARK
            )
        ),
        "docs/requirements/low-level-requirements.toml": (
            '[design.LLR-001]\nsr_refs = ["SR-001"]\nconstrains = ["IF-001"]\n'
            'detail = "{}"\n'.format(CELL_SENTINEL)
        ),
        "docs/test/test-cases.toml": (
            '[test.TC-001]\nverifies = ["LLR-001"]\nexpected = "{}"\n'.format(
                CELL_SENTINEL
            )
        ),
        "docs/requirements/interfaces.toml": (
            '[interface.IF-001]\nowner = "CMP-001"\nrequestors = ["CMP-002"]\n'
            'channel = "call"\ndata = "the cell form"\nnotes = "{}"\n\n'
            '[interface.IF-000]\nowner = "CMP-001"\nrequestors = ["CMP-002"]\n'
            'channel = "call"\ndata = "{}"\n'.format(CELL_SENTINEL, IF_EXAMPLE_MARK)
        ),
        "docs/requirements/components.toml": "".join(
            '[component.{}]\nname = "{}"\ncategory = "software"\n'
            'status = "Accepted"\nrationale = "{}"\n\n'.format(cid, name, CELL_SENTINEL)
            for cid, name in (("CMP-001", "the first"), ("CMP-002", "the second"))
        ),
    }
    for rel, text in files.items():
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(text.encode("utf-8"))
    return root


def _round_briefs(root, monkeypatch):
    """Every brief a dual-plan round composes, by role: each planner session
    answers one plan, each critic approves, each arbiter selects plan A."""
    briefs = {"planner": [], "critic": [], "arbiter": []}

    def session(_template, _model, prompt, *_a, **_k):
        if "You are the arbiter" in prompt:
            briefs["arbiter"].append(prompt)
            return True, "VERDICT: SELECT A ports=0"
        if "You are a plan critic" in prompt:
            briefs["critic"].append(prompt)
            return True, "VERDICT: APPROVE findings=0"
        briefs["planner"].append(prompt)
        return True, ROUND_PLAN

    monkeypatch.setattr(plan_runner, "_dp_session", session)
    plan_runner.run_dual_plan_round(root, ROUND_WI, ROUND_ROW, "u", "u", 1)
    return briefs


def test_a_round_composes_each_brief_from_the_allowlist_alone(tmp_path, monkeypatch):
    """The round loads no override: each brief fills the shipped template, the
    hats roster is declared, its one hat applying to the work item, and the
    work item's requirement reaches a component. No brief carries a sentinel
    or either example row. The planner's briefs carry the perspective block,
    holding that hat's question, and the component context, reaching that
    component; the critic's and the arbiter's carry neither."""
    briefs = _round_briefs(_allowlist_repo(tmp_path), monkeypatch)
    assert {role: len(b) for role, b in briefs.items()} == {
        "planner": 2,
        "critic": 2,
        "arbiter": 2,
    }
    for brief in briefs["planner"] + briefs["critic"] + briefs["arbiter"]:
        assert SENTINEL not in brief
        assert CELL_SENTINEL not in brief
        _assert_no_example_row(brief)
    for brief in briefs["planner"]:
        assert SR_REQ in brief and "| IF-001 | CMP-001 |" in brief
        assert HAT_ASKS in brief
        assert ROUND_CONTEXT + ROUND_REACHED in brief
    for brief in briefs["critic"] + briefs["arbiter"]:
        assert HAT_ASKS not in brief
        assert ROUND_CONTEXT not in brief
        assert ROUND_REACHED.strip() not in brief


# --- strict slot fill ---------------------------------------------------------
def test_unfilled_placeholder_raises_and_names_it():
    template = "A {{ALPHA}} and a {{BETA}}."
    with pytest.raises(ValueError, match="BETA"):
        pb.assemble(pb.HAT_PLANNER, {"ALPHA": "x"}, template)


def test_unknown_slot_key_raises_and_names_it():
    template = "Only {{ALPHA}} here."
    with pytest.raises(ValueError, match="GHOST"):
        pb.assemble(pb.HAT_PLANNER, {"ALPHA": "x", "GHOST": "y"}, template)


def test_assemble_fills_every_placeholder():
    template = "{{ALPHA}}-{{BETA}}"
    assert pb.assemble(pb.HAT_CRITIC, {"ALPHA": "1", "BETA": "2"}, template) == "1-2"


def test_slot_value_containing_brace_pair_is_passed_through():
    # A slot value that itself looks like a placeholder is content, not a hole.
    out = pb.assemble(pb.HAT_PLANNER, {"ALPHA": "literal {{X}} text"}, "{{ALPHA}}")
    assert out == "literal {{X}} text"


# --- dispatcher-block stripping -----------------------------------------------
def test_strip_dispatcher_block_removes_leading_comment():
    raw = pb.load_template(pb.HAT_PLANNER)
    assert "DISPATCHER NOTES" in raw
    body = pb.strip_dispatcher_block(raw)
    assert "DISPATCHER NOTES" not in body
    assert body.startswith("You are an independent planner")


def test_strip_dispatcher_block_noop_without_leading_comment():
    assert pb.strip_dispatcher_block("plain body, no comment") == (
        "plain body, no comment"
    )


# --- each brief strictly fills its own template: an override or the shipped ----
# The opening line of each hat's shipped template.
SHIPPED_OPENING = {
    pb.HAT_PLANNER: "You are an independent planner",
    pb.HAT_CRITIC: "You are a plan critic",
    pb.HAT_ARBITER: "You are the arbiter",
}


@pytest.mark.parametrize("hat", [pb.HAT_PLANNER, pb.HAT_CRITIC, pb.HAT_ARBITER])
def test_each_brief_strictly_fills_its_own_override_or_the_shipped_template(
    tmp_path, hat
):
    """The operator's override template for the hat declares exactly the
    slots the hat's shipped template declares, the planner's perspective and
    component-context slots among them, filled empty: no hats roster is
    declared. The brief fills that override; with no override, it fills the
    hat's shipped template. Through either, a slot left unfilled and an
    unknown slot each fail, naming the slot."""
    surface = pb.build_surface(_fixture_repo(tmp_path))
    slots = _slots_for(hat, surface)
    head = "OPERATOR OVERRIDE FOR {}\n".format(hat)
    override = tmp_path / "override-{}.md".format(hat)
    override.write_text(
        head + "".join("{{" + name + "}}\n" for name in sorted(slots)),
        encoding="utf-8",
    )
    overridden = pb.strip_dispatcher_block(
        pb.load_template(hat, override=str(override))
    )
    brief = pb.assemble(hat, slots, overridden)
    assert brief == head + "".join(str(slots[n]) + "\n" for n in sorted(slots))
    assert SENTINEL not in brief and IF_RATIONALE not in brief
    _assert_no_example_row(brief)
    shipped = pb.strip_dispatcher_block(pb.load_template(hat))
    assert pb.assemble(hat, slots, shipped).startswith(SHIPPED_OPENING[hat])
    for template in (overridden, shipped):
        unfilled = {k: v for k, v in slots.items() if k != "GOAL_BRIEF"}
        with pytest.raises(ValueError, match="GOAL_BRIEF"):
            pb.assemble(hat, unfilled, template)
        with pytest.raises(ValueError, match="GHOST"):
            pb.assemble(hat, dict(slots, GHOST="x"), template)


# --- CLI (documentation aid) --------------------------------------------------
def test_cli_surface_prints_registry_material_not_sentinel(tmp_path):
    _fixture_repo(tmp_path)
    proc = run_py(
        [SCRIPTS / "plan_briefs.py", "--root", tmp_path, "surface"], cwd=tmp_path
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "SR-061" in proc.stdout
    assert "IF-059" in proc.stdout
    assert SENTINEL not in proc.stdout


# --- the perspectives a sitting brief carries ---------------------------------
#
# A sitting that judges an SR awaiting its first acceptance, or an amended
# accepted need, is a decomposition round: its brief carries the question of
# every declared hat applicable to the round's parent needs and asks the
# verdict for one outcome line per hat. Any other sitting says it is no
# decomposition round and reads no roster. Each parent need is one context,
# widened by the work item's tags and never merged with a sibling need.

ROUND_ROSTER = """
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

[hat.OTHER]
applies_when = 'tags contains "other"'
asks = "other question?"
listens_for = "other failure"

[hat.BOTH]
applies_when = 'tags contains "a" and tags contains "b"'
asks = "both question?"
listens_for = "both failure"
"""

# SR-1 names SN-1 and SR-2 names SN-3; SN-2 is named by no SR, so only a
# round that amends it reaches it; SN-4 and SN-5 each carry half of BOTH's
# conjunction.
ROUND_SRS = """
[requirement.SR-1]
sn_refs = ["SN-1"]

[requirement.SR-2]
sn_refs = ["SN-3"]
"""

ROUND_NEEDS = """
[need.SN-1]
tags = ["need-a"]

[need.SN-2]
tags = ["need-b"]

[need.SN-3]
tags = ["other"]

[need.SN-4]
tags = ["a"]

[need.SN-5]
tags = ["b"]
"""

MALFORMED_ROSTER = "[hat.BROKEN\n"


def _round_repo(root, roster=ROUND_ROSTER):
    req = root / "docs" / "requirements"
    req.mkdir(parents=True, exist_ok=True)
    (req / "system-requirements.toml").write_text(ROUND_SRS, encoding="utf-8")
    (req / "stakeholder-needs.toml").write_text(ROUND_NEEDS, encoding="utf-8")
    if roster is not None:
        (req / "hats.toml").write_text(roster, encoding="utf-8")
    return root


def _round_fn(name):
    fn = getattr(pb, name, None)
    assert callable(fn), "plan_briefs has no {}".format(name)
    return fn


def _not_a_round():
    line = getattr(pb, "NOT_A_ROUND", None)
    assert isinstance(line, str) and line.strip(), "plan_briefs states no NOT_A_ROUND"
    return line


def test_a_sitting_with_no_first_acceptance_sr_and_no_amended_need_says_it_is_no_decomposition_round(
    tmp_path,
):
    """Implements: TC-399"""
    # The work item's own SR-Refs do not make a sitting a round: only the
    # judged SRs and amended needs passed in do.
    root = _round_repo(tmp_path)
    block = _round_fn("sitting_hat_block")(
        root, {"WI-ID": "WI-1", "SR-Refs": "SR-1"}, [], []
    )
    assert block == _not_a_round()
    assert "always-on question?" not in block


def test_outside_a_round_the_roster_is_not_read(tmp_path):
    """Implements: TC-399"""
    root = _round_repo(tmp_path, roster=MALFORMED_ROSTER)
    block = _round_fn("sitting_hat_block")(root, {"WI-ID": "WI-1"}, [], [])
    assert block == _not_a_round()


def test_an_amended_need_is_a_parent_the_work_items_refs_do_not_reach(tmp_path):
    """Implements: TC-399"""
    root = _round_repo(tmp_path)
    surface = pb.hat_surface_for_work_item
    assert "needs" in inspect.signature(surface).parameters, (
        "the applicability function takes no amended needs"
    )
    row = {"WI-ID": "WI-1", "SR-Refs": "SR-1"}
    without = surface(root, row)[pb.HAT_QUESTIONS_SLOT]
    with_need = surface(root, row, needs=("SN-2",))[pb.HAT_QUESTIONS_SLOT]
    assert "need-b question?" not in without
    assert "need-b question?" in with_need
    # The work item's own parents still reach their hats beside it.
    assert "need-a question?" in with_need


def test_a_judged_sr_reaches_hats_through_the_need_it_names(tmp_path):
    """Implements: TC-399"""
    # The row's own SR-Refs (SR-2) and its SpecRef (SN-3) both reach OTHER; the
    # judged SR-1 reaches NEED-A. The judged SRs replace the row's anchors.
    root = _round_repo(tmp_path)
    row = {
        "WI-ID": "WI-1",
        "SR-Refs": "SR-2",
        "SpecRef": "docs/requirements/stakeholder-needs.toml#SN-3",
    }
    block = _round_fn("sitting_hat_block")(root, row, ["SR-1"], [])
    assert "always-on question?" in block
    assert "need-a question?" in block
    assert "other question?" not in block


def test_the_work_items_tags_widen_each_need_and_sibling_needs_never_merge(tmp_path):
    """Implements: TC-399"""
    root = _round_repo(tmp_path)
    fn = _round_fn("sitting_hat_block")
    apart = fn(root, {"WI-ID": "WI-1"}, [], ["SN-4", "SN-5"])
    assert "always-on question?" in apart
    assert "both question?" not in apart, "sibling needs' tags were merged"
    widened = fn(root, {"WI-ID": "WI-1", "Workstream": "b"}, [], ["SN-4", "SN-5"])
    assert "both question?" in widened


def test_the_authoring_cell_widens_each_need_and_sibling_needs_never_merge(tmp_path):
    """The authoring cell reaches each parent need as the row's own tags do:
    `b` beside SN-4's `a` makes BOTH applicable, while the two needs alone
    still never merge.

    Implements: TC-399"""
    root = _round_repo(tmp_path)
    fn = _round_fn("sitting_hat_block")
    minted = {"WI-ID": "WI-1", "Workstream": "process", "SafetyClass": "adjudication"}
    apart = fn(root, minted, [], ["SN-4", "SN-5"])
    assert "both question?" not in apart, "sibling needs' tags were merged"
    widened = fn(root, dict(minted, AuthoringTags="b"), [], ["SN-4", "SN-5"])
    assert "both question?" in widened


def test_an_absent_roster_yields_the_opt_out_line_in_a_round(tmp_path):
    """Implements: TC-399"""
    root = _round_repo(tmp_path, roster=None)
    block = _round_fn("sitting_hat_block")(root, {"WI-ID": "WI-1"}, [], ["SN-1"])
    assert hats_roster.NO_HATS in block
    assert "- HAT " not in block


def test_a_malformed_roster_refuses_a_round_naming_the_roster(tmp_path):
    """Implements: TC-399"""
    root = _round_repo(tmp_path, roster=MALFORMED_ROSTER)
    fn = _round_fn("sitting_hat_block")
    with pytest.raises(pb.HatsError) as caught:
        fn(root, {"WI-ID": "WI-1"}, [], ["SN-1"])
    assert hats_roster.ROSTER_REL in str(caught.value).replace("\\", "/")


def test_the_round_block_asks_one_outcome_line_per_hat_in_a_non_ruling_form(
    tmp_path,
):
    """Implements: TC-399, TC-178"""
    root = _round_repo(tmp_path)
    block = _round_fn("round_hat_block")(root, {"WI-ID": "WI-1"}, needs=("SN-1",))
    assert "always-on question?" in block and "need-a question?" in block
    forms = re.findall(r"- HAT [^`\n]*", block)
    assert forms, "the block states no `- HAT <NAME> -> ...` outcome line form"
    row_tags = [tag for tags, _wins in kverdict.ROW_RULINGS.values() for tag in tags]
    keywords = [grammar[0] for grammar in ksitting.GRAMMAR.values()]
    for form in forms:
        assert not any(form.startswith(tag) for tag in row_tags), form
        assert not any(re.search(r"\b{}:".format(k), form) for k in keywords), form
        for kind in kverdict.ROW_RULINGS:
            assert kverdict.row_rulings(form, kind) == {}, form


# --- the stopping-boundary line a decomposition round's brief carries ---------
#
# A round's verdict states, for each chain it retains, why further splitting
# would only paraphrase or duplicate. The tests match the line's literal form,
# as the tests above match `- HAT `, so a missing symbol cannot stand in for a
# failure.

_STOPPING_FORM = "- STOPPING BOUNDARY "

# OTHER is the only hat, and SN-1 carries no `other` tag.
_UNAPPLIED_ROSTER = """
[hat.OTHER]
applies_when = 'tags contains "other"'
asks = "other question?"
listens_for = "other failure"
"""


def test_a_round_block_asks_a_stopping_boundary_line_beside_the_hat_outcome_lines(
    tmp_path,
):
    """A round's block asks each retained chain's stopping reason once, after
    the hat outcome instruction.

    Implements: TC-399"""
    root = _round_repo(tmp_path)
    block = _round_fn("round_hat_block")(root, {"WI-ID": "WI-1"}, needs=("SN-1",))
    assert "- HAT " in block
    assert block.count(_STOPPING_FORM) == 1
    assert block.index(_STOPPING_FORM) > block.rindex("- HAT ")
    assert "each chain" in block
    assert "paraphrase or duplicate" in block


@pytest.mark.parametrize(
    "roster", [None, _UNAPPLIED_ROSTER], ids=["no-roster", "no-applicable-hat"]
)
def test_a_round_with_no_applicable_hat_still_carries_the_stopping_boundary_line(
    tmp_path, roster
):
    """The stopping decision rests on no hat, so a round with no hat to name
    carries the line beside the no-hats line, and still asks no hat outcome.

    Implements: TC-399"""
    root = _round_repo(tmp_path, roster=roster)
    block = _round_fn("sitting_hat_block")(root, {"WI-ID": "WI-1"}, [], ["SN-1"])
    assert hats_roster.NO_HATS in block
    assert "- HAT " not in block
    assert block.count(_STOPPING_FORM) == 1


def test_a_stopping_boundary_form_is_no_row_line_and_no_machine_line(tmp_path):
    """The line's stated form opens with no row tag, holds no machine keyword
    and reads as no ruling for any kind.

    Implements: TC-399"""
    root = _round_repo(tmp_path)
    block = _round_fn("round_hat_block")(root, {"WI-ID": "WI-1"}, needs=("SN-1",))
    forms = re.findall(r"- STOPPING BOUNDARY [^`\n]*", block)
    assert forms, "the block states no `- STOPPING BOUNDARY ...` line form"
    row_tags = [tag for tags, _wins in kverdict.ROW_RULINGS.values() for tag in tags]
    keywords = [grammar[0] for grammar in ksitting.GRAMMAR.values()]
    for form in forms:
        assert not any(form.startswith(tag) for tag in row_tags), form
        assert not any(re.search(r"\b{}:".format(k), form) for k in keywords), form
        for kind in kverdict.ROW_RULINGS:
            assert kverdict.row_rulings(form, kind) == {}, form


@pytest.mark.parametrize(
    "key, parents",
    [
        (pb.prompts.ADJUDICATE_FIRST_ACCEPTANCE, (("SR-1",), (), ())),
        (pb.prompts.ADJUDICATE_AMENDMENT, ((), ("SN-1",), ())),
    ],
    ids=["first-acceptance", "amendment"],
)
def test_each_shipped_sitting_template_carries_the_stopping_boundary_line(
    tmp_path, key, parents
):
    """The real shipped template, its `{hats}` slot filled for a round and its
    other slots stubbed, carries the line: a template that lost the slot
    composes without it.

    Implements: TC-399"""
    root = _round_repo(tmp_path)
    base = pb.prompts.load(key)
    values = {pb.HAT_PARENTS: parents}
    pb.fill_hat_slot(root, {"WI-ID": "WI-1"}, base, values)
    stubs = dict.fromkeys(pb.prompts.slots(base) - set(values), "stub")
    text = pb.prompts.fill(key, base, {**stubs, **values})
    assert text.count(_STOPPING_FORM) == 1


def test_a_non_round_carries_no_stopping_boundary_line(tmp_path):
    """A sitting that is no round keeps its one line. Adequacy witness: the
    instruction appended in `sitting_hat_block` ahead of its round test puts
    the line in this block.

    Implements: TC-399"""
    root = _round_repo(tmp_path)
    block = _round_fn("sitting_hat_block")(root, {"WI-ID": "WI-1"}, [], [])
    assert block == _not_a_round()
    assert _STOPPING_FORM not in block
