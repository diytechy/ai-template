"""Policy behaviours that had more than one home and disagreed on some input,
each walked to one home with the disputed inputs pinned (WI-1004).

The OI-130 re-score (`docs/plans/2026-11-11-oi130-rescore/README.md`, "One
home per behaviour") found eleven policy behaviours whose copies disagreed.
Each section below is one behaviour: the inputs on which its copies
disagreed, each named in a test with the answer the one home keeps, and a
check that no former holder still carries a copy. The kept answers and their
reasons are the spec's (`WI-1004`, "The eleven, in landing order"). B3's and
B5's pins repair the vacuous ones in `tests/test_rule_sync.py` and live there.

Implements: TC-439, TC-440, TC-441, TC-442, TC-443, TC-444, TC-445, TC-446, TC-447
"""

import tomllib

import pytest
from conftest import load_script

pytestmark = pytest.mark.smoke

migrate_carrier = load_script("migrate_carrier")
wi_convert = load_script("wi_convert")
check_docs = load_script("check_docs")
check_flows = load_script("check_flows")
consolidate = load_script("consolidate")
adjudicate_brief = load_script("adjudicate_brief")
intake = load_script("intake")
agent_common = load_script("agent_common")
integrate = load_script("integrate")
handback = load_script("handback")
agent_policy = load_script("agent_policy")
check = load_script("check")
agent_session = load_script("agent_session")
check_doc_refs = load_script("check_doc_refs")
check_need_form = load_script("check_need_form")
trace = load_script("trace")
trajectory_arch = load_script("trajectory_arch")

import kitlib.config as kitlib_config  # noqa: E402  (after load_script)
import kitlib.decisions as kitlib_decisions  # noqa: E402
import kitlib.done_when as kitlib_done_when  # noqa: E402
import kitlib.registry as kitlib_registry  # noqa: E402
import kitlib.spine as kitlib_spine  # noqa: E402


# --- 2. B12 the module key -----------------------------------------------------
# `migrate_carrier._short_module` folded an id-typed IF owner through its LLR's
# one module by stripping only a `.py` suffix; `kitlib.spine.norm_module`, the
# key the endpoint check compares an owner through, also strips any source
# extension and a trailing `/__init__`. Kept: `norm_module`'s, so the owner the
# migration writes names a module the check resolves.


def _old_shape_if_repo(tmp_path, modules):
    req = tmp_path / "docs" / "requirements"
    req.mkdir(parents=True)
    llrs, ifs = [], []
    for n, module in enumerate(modules, start=1):
        llrs.append(
            '[design.LLR-{0}]\nsr_refs = ["SR-1"]\nmodule = "{1}"\n'.format(n, module)
        )
        ifs.append(
            '[interface.IF-{0}]\nowner = "LLR-{0}"\nsignal = "a retired cell"\n'
            'consumers = ["scripts/far"]\nstatus = "Drafted"\n'.format(n)
        )
    (req / "low-level-requirements.toml").write_text("\n".join(llrs), encoding="utf-8")
    (req / "interfaces.toml").write_text("\n".join(ifs), encoding="utf-8")
    return req / "interfaces.toml"


def test_the_if_shape_migration_folds_an_owner_through_the_one_module_key(tmp_path):
    """Implements: TC-439"""
    assert not hasattr(migrate_carrier, "_short_module")
    registry = _old_shape_if_repo(
        tmp_path,
        [
            "project-trajectory/scripts/kitlib/__init__.py",  # disputed: __init__.py
            "hooks/pre-commit.sh",  # disputed: a non-.py source path
            "project-trajectory/scripts/plain.py",  # control: both agreed
        ],
    )
    migrate_carrier.convert_if_shape(tmp_path, write=True)
    owners = {
        rid: row["owner"]
        for rid, row in tomllib.loads(registry.read_text(encoding="utf-8"))[
            "interface"
        ].items()
    }
    assert owners == {
        "IF-1": "scripts/kitlib",
        "IF-2": "hooks/pre-commit",
        "IF-3": "scripts/plain",
    }


# --- 3. the id number read from an id --------------------------------------------
# `kitlib.spine._id_number` and `kitlib.decisions._id_number` read the digits
# after the last dash (0 when that tail is not all digits);
# `kitlib.registry.spec_id_number` and `wi_convert._id_number` read the first
# run of digits. Every id a supported route mints reads the same either way.
# Kept: the digits after the last dash, which the open-item coverage rule
# matches covered numbers through; the other answer reads `OI-35abc` as OI-35.


def test_an_id_number_is_the_digits_after_the_last_dash():
    """Implements: TC-440"""
    for absent in (
        (kitlib_registry, "spec_id_number"),
        (kitlib_decisions, "_id_number"),
        (kitlib_spine, "_id_number"),
        (wi_convert, "_id_number"),
    ):
        assert not hasattr(*absent), absent
    cases = {
        "X2-5": 5,  # disputed: the first digit run read 2
        "WI-12a": 0,  # disputed: the first digit run read 12
        "OI-35abc": 0,
        "WI-0012": 12,
        "OI-98": 98,
        "D-001": 1,
        "WI-": 0,
        "": 0,
    }
    for rid, number in cases.items():
        assert kitlib_spine.id_number(rid) == number, rid


def _spec(work, folder, wid, extra=""):
    path = work / folder / "{}-x.md".format(wid)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        '+++\nid = "{}"\ntitle = "t"\n{}+++\n'.format(wid, extra),
        encoding="utf-8",
        newline="\n",  # the converter reads newline="", as a checkout holds it
    )
    return path


def test_both_spec_folder_orderings_read_the_one_id_number(tmp_path):
    """Implements: TC-440"""
    work = tmp_path / "docs" / "work"
    for wid in ("WI-3", "WI-12a", "WI-20"):
        _spec(work, "queued", wid)
    expected = ["WI-12a", "WI-3", "WI-20"]  # WI-12a reads 0, so it sorts first
    assert [r["WI-ID"] for r in kitlib_registry.read_spec_rows(work)] == expected
    assert [row["WI-ID"] for row, _o, _r in wi_convert.read_specs(work)] == expected


def test_the_decisions_record_reads_the_one_id_number():
    # The review queue and the overrule listing sort by the module's own
    # binding, so that binding is the shared reader itself.
    assert kitlib_decisions.id_number is kitlib_spine.id_number


# --- 4. B5 the SN-id universe ------------------------------------------------------
# `check_docs._registry_needs` (the README inventory's existence set) and
# `check_flows.load_ids` (the ids a runtime flow may cite) each scraped every
# `SN-###` token out of the whole needs file; `kitlib.spine.sn_all_ids` reads
# the need tables only under TOML and drops `-000`. On a TOML needs file the
# scrapes counted an id written only in a comment or a stakeholder description
# as a need, and `check_flows` counted `SN-000`. Kept: the home's answer, the
# rule SR-189 states and the gate derivation already reads.

NEEDS_TOML = """# SN-098 is named in a comment and is no need.
[need.SN-000]
status = "Accepted"
need = "The template's example need."
priority = "M"

[need.SN-001]
status = "Accepted"
need = "A real need, which cites SN-002 in its own text."
priority = "M"

[need.SN-002]
status = "Accepted"
need = "A second real need."
priority = "C"

[stakeholder.STK-01]
name = "Operator"
description = "Owns SN-099, which no need table declares."
status = "Accepted"
"""


def _needs_repo(tmp_path):
    req = tmp_path / "docs" / "requirements"
    req.mkdir(parents=True)
    path = req / "stakeholder-needs.toml"
    path.write_text(NEEDS_TOML, encoding="utf-8")
    return path


def test_the_readme_inventory_reads_the_one_sn_universe_on_a_toml_needs_file(
    tmp_path,
):
    """Implements: TC-441"""
    path = _needs_repo(tmp_path)
    all_ids, must_should = check_docs._registry_needs(path)
    # The comment's SN-098 and the stakeholder description's SN-099 are no need.
    assert all_ids == {"SN-001", "SN-002"}
    assert all_ids == kitlib_spine.sn_all_ids(path.read_text(encoding="utf-8"), ".toml")
    assert must_should == {"SN-001"}


def test_the_flow_check_reads_the_one_sn_universe_on_a_toml_needs_file(tmp_path):
    """Implements: TC-441"""
    _needs_repo(tmp_path)
    known = check_flows.load_ids(tmp_path / "docs")
    # Neither the comment's nor the description's id is a need, and the
    # template's -000 placeholder is not counted either.
    assert known["SN"] == {"SN-001", "SN-002"}


# --- 5. B10 the ref split ----------------------------------------------------------
# `kitlib.spine.refs` splits a ref cell on `;`, `,` or whitespace, and
# `split_pred_edges` partitions a `Predecessors` cell over it: the reading the
# scheduler, the validator and the dashboard take. `consolidate`,
# `adjudicate_brief` and `intake` split their ref cells on `;` only, so a
# hand-written `SR-1, SR-2` read as one token naming nothing, and
# `consolidate._commissioning_docs` missed open-item edges and counted `OI-5x`
# as one. `agent_common._refs` was an agreeing copy. Kept: the home's reading.

PREDECESSOR_CELLS = (
    "OI-5",
    "WI-1;OI-5",
    "WI-1, OI-5",  # disputed: a comma
    "WI-1 OI-5",  # disputed: whitespace
    "OI-5;OI-6, OI-8\tOI-9",
    "~OI-7",  # a soft marker on an open item is ignored: OI edges are hard
    "OI-5x",  # disputed: not an open-item token, a hard work-item token
    "~WI-2;WI-3",
    "",
)


def test_consolidate_finds_every_open_item_edge_split_pred_edges_finds():
    """Implements: TC-442"""
    for cell in PREDECESSOR_CELLS:
        _spec, ois = consolidate._commissioning_docs(
            {"Predecessors": cell, "SpecRef": "docs/x.md"}
        )
        assert ois == set(kitlib_spine.split_pred_edges(cell)[1]), cell


def test_every_ref_cell_read_splits_through_the_one_home(tmp_path):
    """Implements: TC-442"""
    assert agent_common._refs is kitlib_spine.refs
    pair = "SR-1, SR-2"  # the disputed input: a comma-separated ref cell
    assert consolidate._superseded({"Supersedes": "WI-1 WI-2"}) == {"WI-1", "WI-2"}
    model = consolidate._model([{"WI-ID": "WI-9", "SR-Refs": pair}])
    assert model[0]["srs"] == ["SR-1", "SR-2"]
    llrs = [{"LLR-ID": "LLR-1", "SR-Refs": "SR-2 SR-3"}]
    index = {"LLR-1": ["a/one.py"]}
    assert consolidate._llr_modules({"SR-3"}, llrs, index) == {"one.py"}
    assert consolidate.touched_modules(
        tmp_path, {"SR-Refs": "SR-9, SR-3"}, llrs=llrs, index=index
    ) == {"one.py"}
    assert intake._owning_srs(
        [{"id": "LLR-1", "routed": {"SR-Refs": ("SR-1, SR-2", "SR-4")}}]
    ) == ["SR-1", "SR-2"]

    req = tmp_path / "docs" / "requirements"
    req.mkdir(parents=True)
    (req / "low-level-requirements.toml").write_text(
        '[design.LLR-1]\nsr_refs = "SR-2, SR-3"\n',
        encoding="utf-8",
    )
    wanted = adjudicate_brief._cited_spine(
        tmp_path, ["WI-9"], {"WI-9": {"SR-Refs": pair}}
    )
    assert wanted == {"SR-1", "SR-2", "LLR-1"}


# --- 6. B8b the spec parse ----------------------------------------------------------
# `kitlib.registry.parse_spec_row` (every registry reader) and
# `wi_convert.parse_spec` (the converter) each parsed a spec file. The registry
# wrote a non-string scalar as its text and refused an id its filename does not
# carry and an `adjudicates` value its one parser refuses; the converter refused
# the first and accepted the other two. Kept: refused, all three. The converter
# keeps only its own precondition, the `active/` refusal, and calls the home.
# A list element carrying `;` (`["a;b"]`) was refused only for `adjudicates`,
# and flattened into two references for every other list key. Kept: refused
# for every list the parse reads, one case per key below; no spec on the tree
# writes one.

SPEC_REFUSALS = {
    "title = 5": (
        '+++\nid = "WI-7"\ntitle = 5\n+++\n',
        "queued/WI-7-x.md",
        "`title` must be a string",
    ),
    "a non-string list element": (
        '+++\nid = "WI-7"\nsr_refs = [5]\n+++\n',
        "queued/WI-7-x.md",
        "`sr_refs` must be a string",
    ),
    "a non-string supersedes element": (
        '+++\nid = "WI-7"\nsupersedes = [5]\n+++\n',
        "queued/WI-7-x.md",
        "`supersedes` must be a string",
    ),
    "an id the filename does not carry": (
        '+++\nid = "WI-7"\ntitle = "t"\n+++\n',
        "queued/WI-8-x.md",
        "filename does not carry its own id",
    ),
    'adjudicates = ["a;b"]': (
        '+++\nid = "WI-7"\nadjudicates = ["a;b"]\n+++\n',
        "queued/WI-7-x.md",
        "`adjudicates` is",
    ),
    'adjudicates = "a"': (
        '+++\nid = "WI-7"\nadjudicates = "a"\n+++\n',
        "queued/WI-7-x.md",
        "`adjudicates` is",
    ),
}


def test_the_converter_parses_a_spec_through_the_one_parser():
    """Implements: TC-443"""
    for name in ("split_spec", "parse_deliverable", "status_from_location", "_text"):
        assert not hasattr(wi_convert, name), name
    # The control: an integer priority is the one non-string scalar both read.
    good = '+++\nid = "WI-7"\ntitle = "t"\npriority = 4\n+++\n'
    for parse in (kitlib_registry.parse_spec_row, wi_convert.parse_spec):
        row, _order = parse(good, "queued/WI-7-x.md")
        assert (row["Title"], row["Priority"]) == ("t", "4")
    for label, (text, rel, words) in SPEC_REFUSALS.items():
        with pytest.raises(ValueError) as reg:
            kitlib_registry.parse_spec_row(text, rel)
        assert words in str(reg.value), label
        with pytest.raises(wi_convert.ConvertError) as conv:
            wi_convert.parse_spec(text, rel)
        assert words in str(conv.value), label


@pytest.mark.parametrize(
    "key", ("sr_refs", "needs", "adopted", "authoring_tags", "supersedes")
)
def test_a_list_element_carrying_the_cell_join_is_refused(key):
    """Implements: TC-443"""
    text = '+++\nid = "WI-7"\n{} = ["SR-1;SR-2"]\n+++\n'.format(key)
    words = "`{}` element 'SR-1;SR-2' carries `;`".format(key)
    with pytest.raises(ValueError) as reg:
        kitlib_registry.parse_spec_row(text, "queued/WI-7-x.md")
    assert words in str(reg.value)
    with pytest.raises(wi_convert.ConvertError) as conv:
        wi_convert.parse_spec(text, "queued/WI-7-x.md")
    assert words in str(conv.value)
    # The control: the same references written one element each are read.
    good = text.replace('"SR-1;SR-2"', '"SR-1", "SR-2"')
    row, _order = kitlib_registry.parse_spec_row(good, "queued/WI-7-x.md")
    assert "SR-1;SR-2" in row.values()


def test_the_schedule_keys_keep_their_list_and_integer_spellings():
    """The readiness format (IF-054) offers `exclusive` (a set of mutex keys)
    and `est_tokens` (a number) beside `priority`. Before WI-1004 both read
    through `str()`; its stricter parse refused them as non-text, which
    emptied the scheduler's registry for any spec carrying one (the
    unfiltered suite's open-item readiness fixtures). Kept: `exclusive` reads
    like `supersedes` (a list joins into the cell, a bare string as before)
    and `est_tokens` and `critique_budget` like `priority` (an integer as its
    digits). A `;` inside an `exclusive` element is still refused.

    Implements: TC-443"""
    text = (
        '+++\nid = "WI-7"\ntitle = "t"\nexclusive = ["shared", "dial"]\n'
        "est_tokens = 5000\ncritique_budget = 3\n+++\n"
    )
    for parse in (kitlib_registry.parse_spec_row, wi_convert.parse_spec):
        row, _order = parse(text, "queued/WI-7-x.md")
        assert (row["Exclusive"], row["EstTokens"], row["CritiqueBudget"]) == (
            "shared;dial",
            "5000",
            "3",
        )
    bare = text.replace('["shared", "dial"]', '"shared"')
    row, _order = kitlib_registry.parse_spec_row(bare, "queued/WI-7-x.md")
    assert row["Exclusive"] == "shared"
    joined = text.replace('["shared", "dial"]', '["shared;dial"]')
    with pytest.raises(ValueError) as reg:
        kitlib_registry.parse_spec_row(joined, "queued/WI-7-x.md")
    assert "`exclusive` element 'shared;dial' carries `;`" in str(reg.value)


def test_a_spec_with_a_non_string_title_is_reported_and_skipped(tmp_path):
    """Implements: TC-443"""
    work = tmp_path / "docs" / "work"
    _spec(work, "queued", "WI-8")
    bad = work / "queued" / "WI-7-x.md"
    bad.write_text('+++\nid = "WI-7"\ntitle = 5\n+++\n', encoding="utf-8")
    errors = []
    rows = kitlib_registry.read_spec_rows(work, on_error=errors.append)
    assert [r["WI-ID"] for r in rows] == ["WI-8"]
    assert len(errors) == 1 and "WI-7-x.md" in errors[0], errors
    assert "`title` must be a string" in errors[0]


# --- 7. the queued-spec lookup ------------------------------------------------------
# `integrate._queued_spec` (claim), `handback._queued_spec` (the edge and return
# writes) and the inline glob in `consolidate._archive_plan` (the consolidation
# close) each found an id's queued spec. Given two queued specs carrying one id,
# the claim refused while handback and the close acted on the first. Kept:
# refused, everywhere: each caller writes or moves the file, and acting on one
# copy leaves the other standing as a live queued row of the same id. None
# matching: every caller refused already, each in its own words.


def _two_queued(tmp_path, wid="WI-401"):
    work = tmp_path / "docs" / "work"
    first = _spec(work, "queued", wid)
    second = first.with_name("{}-y.md".format(wid))
    second.write_bytes(first.read_bytes())
    return work


def test_the_queued_spec_lookup_refuses_two_specs_of_one_id(tmp_path):
    """Implements: TC-444"""
    assert not hasattr(handback, "_queued_spec")
    work = _two_queued(tmp_path)
    with pytest.raises(ValueError) as exc:
        kitlib_registry.queued_spec(work, "WI-401")
    assert "2 queued specs carry WI-401" in str(exc.value)
    assert kitlib_registry.queued_spec(work, "WI-402") is None
    (work / "queued" / "WI-401-y.md").unlink()
    assert kitlib_registry.queued_spec(work, "WI-401").name == "WI-401-x.md"
    assert kitlib_registry.queued_spec(tmp_path / "absent", "WI-401") is None


def test_every_act_on_a_queued_spec_refuses_two_of_one_id(tmp_path):
    """Implements: TC-444"""
    _two_queued(tmp_path)
    before = sorted(p.name for p in (tmp_path / "docs/work/queued").iterdir())
    # The claim (it already refused; the wording is now the home's).
    with pytest.raises(ValueError) as exc:
        integrate._queued_spec(tmp_path, "WI-401")
    assert "2 queued specs carry WI-401" in str(exc.value)
    # A handback edge write: refused, nothing planned.
    plan, refusal = handback._enact_plan(
        tmp_path, {"edges": [("WI-401", "WI-399")], "returns": [], "finding": ""}
    )
    assert plan == [] and "2 queued specs carry WI-401" in refusal, refusal
    # The consolidation close archiving an absorbed row: refused, nothing planned.
    plan, refusal = consolidate._archive_plan(tmp_path, [("WI-500", ["WI-401"])])
    assert plan == [] and "2 queued specs carry WI-401" in refusal, refusal
    after = sorted(p.name for p in (tmp_path / "docs/work/queued").iterdir())
    assert before == after
    # None matching: each still refuses in its own words.
    with pytest.raises(ValueError):
        integrate._queued_spec(tmp_path, "WI-402")
    _plan, refusal = handback._enact_plan(
        tmp_path, {"edges": [("WI-402", "WI-399")], "returns": [], "finding": ""}
    )
    assert "is not a queued spec on this lane" in refusal
    _plan, refusal = consolidate._archive_plan(tmp_path, [("WI-500", ["WI-402"])])
    assert "no longer a queued spec" in refusal


def test_the_lookup_names_each_copy_and_the_notice_and_return_write_read_it(
    tmp_path,
):
    """Implements: TC-444"""
    work = _two_queued(tmp_path)
    with pytest.raises(ValueError) as exc:
        kitlib_registry.queued_spec(work, "WI-401")
    assert "WI-401-x.md, WI-401-y.md" in str(exc.value)
    # The claim's Done-when notice finds the spec through the same lookup.
    with pytest.raises(ValueError, match="2 queued specs carry WI-401"):
        integrate._done_when_warning(tmp_path, "WI-401")
    # A handback return write: refused with the lookup's reason, nothing planned.
    plan, refusal = handback._enact_plan(
        tmp_path, {"edges": [], "returns": ["WI-401"], "finding": "a finding"}
    )
    assert plan == [] and "2 queued specs carry WI-401" in refusal, refusal
    names = sorted(p.name for p in (work / "queued").iterdir())
    assert names == ["WI-401-x.md", "WI-401-y.md"]


# --- 8. rolling review §13.13: which copy of a spec governs ---------------------------
# `agent_policy.authoritative_spec` ranked `docs/archive/work` before
# `docs/work`, then sorted by path; `kitlib.done_when.spec_at` took the copy in
# the last of `active/<branch>`, `archive/complete`, `work/complete`,
# `archive/partial`, `work/partial`, `archive/cancelled`, `work/cancelled`.
# Kept, one key: a terminal copy before an active one, the archive before the
# legacy `docs/work` home, then the path. `adoption_record`'s refusal on several
# copies is a strict check and is not a precedence; it stays.

ARCHIVED = "docs/archive/work/complete/WI-1-a.md"
LEGACY = "docs/work/complete/WI-1-a.md"
ACTIVE = "docs/work/active/lane-1/WI-1-a.md"
PARTIAL = "docs/archive/work/partial/WI-1-a.md"
GOVERNING = (
    ([LEGACY, ARCHIVED], ARCHIVED),  # disputed: spec_at took the legacy copy
    ([ACTIVE, LEGACY], LEGACY),  # disputed: the path tie-break took the active one
    ([PARTIAL, ARCHIVED], ARCHIVED),  # disputed: spec_at took the later folder
    ([ACTIVE, ARCHIVED], ARCHIVED),  # both agreed: a closed copy over the claim
    (["docs/work/queued/WI-1-a.md", ACTIVE], ACTIVE),
)


def test_one_key_says_which_copy_of_a_spec_governs():
    """Implements: TC-445"""
    assert not hasattr(agent_policy, "_spec_home_rank")
    for paths, governing in GOVERNING:
        for order in (paths, paths[::-1]):
            assert kitlib_registry.governing_spec(order) == governing, order
            assert agent_policy.authoritative_spec(order) == governing, order
    assert kitlib_registry.governing_spec([]) is None


def test_the_done_when_hold_reads_the_governing_copy(tmp_path):
    """Implements: TC-445"""
    import subprocess

    def git(*args):
        subprocess.run(
            ["git", "-C", str(tmp_path), *args], check=True, capture_output=True
        )

    git("init", "-q")
    git("config", "user.email", "t@example.com")
    git("config", "user.name", "T")
    for paths, governing in GOVERNING[:4]:
        for rel in paths:
            path = tmp_path / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(rel + "\n", encoding="utf-8", newline="\n")
        git("add", "-A")
        git("commit", "-q", "-m", "copies")
        found, text, why = kitlib_done_when.spec_at(tmp_path, "HEAD", "lane-1", "WI-1")
        assert (found, text, why) == (governing, governing + "\n", None), paths
        git("rm", "-q", "-r", "docs")
        git("commit", "-q", "-m", "clear")


def _copies(root, rels):
    for rel in rels:
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(rel + "\n", encoding="utf-8", newline="\n")


def test_every_caller_reads_the_governing_copy_through_the_one_key(tmp_path):
    """Implements: TC-445"""
    import subprocess
    from pathlib import Path

    agent_brief = load_script("agent_brief")
    review_brief = load_script("review_brief")
    adoption_record = load_script("adoption_record")
    assert agent_policy.authoritative_spec is kitlib_registry.governing_spec
    assert agent_common.authoritative_spec is kitlib_registry.governing_spec
    # The path order and the key disagree on this pair: the claim sorts first.
    # A second claim copy beside the first leaves the choice to the path.
    _copies(tmp_path, [ACTIVE, LEGACY, ACTIVE.replace("-a.md", "-b.md")])
    assert agent_brief.lane_spec_text(tmp_path, "WI-1") == LEGACY + "\n"
    assert review_brief.spec_path(tmp_path, "WI-1") == LEGACY
    for args in (
        ("init", "-q", "-b", "lane-1"),
        ("config", "user.email", "t@example.com"),
        ("config", "user.name", "T"),
        ("add", "-A"),
        ("commit", "-q", "-m", "copies"),
    ):
        subprocess.run(["git", "-C", str(tmp_path), *args], check=True)
    # The merge slot's verdict-owed check reads the branch's copy by the key.
    text = integrate._branch_spec_text(tmp_path, "lane-1", "WI-1-a.md")
    assert text.strip() == LEGACY
    # The Done-when claim-copy read chooses among the claim copies by the key.
    claimed, why = kitlib_done_when.claim_copy(tmp_path, "HEAD", "lane-1", "WI-1")
    assert (claimed, why) == (ACTIVE + "\n", None)
    # The adoption record refuses several copies and does not ask the key.
    with pytest.raises(ValueError, match="2 specs carry one id"):
        adoption_record._spec_at(tmp_path, "HEAD", [ACTIVE, LEGACY])
    source = Path(adoption_record.__file__).read_text(encoding="utf-8")
    assert "governing_spec" not in source and "authoritative_spec" not in source


# --- 9. rolling review §13.22: the command tokenizer -------------------------------
# `check._split_template` (every `docs/stack.ini` step command) and
# `agent_session.split_cmd` (agent command templates, the product test command)
# tokenized one grammar. Only the second cleared shlex's comment character, so
# `check.py` dropped an unquoted `#` and every token after it, a shorter command
# than the one declared and than the one the loop runs; and only the second
# read a JSON array. Kept: `split_cmd`'s answer on both, from `kitlib.config`,
# which `check.py` may import (it stays runnable on `kitlib` alone).


def test_a_command_template_has_one_tokenizer():
    """Implements: TC-446"""
    assert not hasattr(check, "_split_template")
    assert agent_session.split_cmd is kitlib_config.split_cmd
    subs = {"py": "python3"}
    # The disputed input: an unquoted `#` token is a word, not a comment.
    assert check._expand("{py} -m pytest -q # fast tier", subs) == [
        "python3",
        "-m",
        "pytest",
        "-q",
        "#",
        "fast",
        "tier",
    ]
    # The disputed input: a JSON array is read as its tokens.
    assert check._expand('["{py}", "-c", "print(1)"]', subs) == [
        "python3",
        "-c",
        "print(1)",
    ]
    # Both agreed, and still do: a Windows path keeps its separators and a
    # quoted argument keeps its space.
    assert check._expand('{py} .venv\\Scripts\\eslint "a b"', subs) == [
        "python3",
        ".venv\\Scripts\\eslint",
        "a b",
    ]
    assert kitlib_config.split_cmd("claude -p # x") == ["claude", "-p", "#", "x"]


def test_the_tokenizer_splits_before_substituting_and_splits_the_test_command(
    tmp_path,
):
    """Implements: TC-446"""
    # Split first, then substitute: an interpreter path holding a space stays
    # one token.
    spaced = {"py": "C:/Program Files/py.exe"}
    assert check._expand("{py} -m pytest", spaced) == [
        "C:/Program Files/py.exe",
        "-m",
        "pytest",
    ]
    with pytest.raises(ValueError, match="non-string"):
        kitlib_config.split_cmd('["codex", 3]')
    # The product test command splits through the same tokenizer.
    assert agent_common.split_cmd is kitlib_config.split_cmd
    ini = tmp_path / "stack.ini"
    ini.write_text(
        '[product]\ntest = {py} .venv\\Scripts\\pytest "a b" # fast\n',
        encoding="utf-8",
    )
    assert agent_common._declared_test_command(ini, py="python3") == [
        "python3",
        ".venv\\Scripts\\pytest",
        "a b",
        "#",
        "fast",
    ]


# --- 10. rolling review §13.16: the declared-file grammar ---------------------------
# Five readers walked `<key> — <reason>` files line by line:
# `check_need_form.read_need_form_allow`, `trace.read_provenance_allow`,
# `trajectory_arch._parse_kernel_allow`, and the two readers of
# `docs/declared-absences`, `check_doc_refs.read_declared_absences` and
# `trace._declared_absences`. The last two read a byte-order mark into the
# first key; `check_doc_refs` raised on an undecodable byte, where `trace` read
# no entry at all; and on the one file they share, `check_doc_refs` also took a
# hyphen separator and `trace` an em dash with no spaces. Kept: the mark
# stripped, the byte replaced, and ` — ` (the file's header, IF-072's data
# cell and the other files' grammar) the only separator.

_DECLARED = (
    "﻿{first} — the first entry\n"
    "# a comment declares nothing\n"
    "{second} - a hyphen separator\n"
    "{third}—an em dash with no spaces\n"
)


def _declared_file(path, first, second, third, tail=b""):
    path.parent.mkdir(parents=True, exist_ok=True)
    text = _DECLARED.format(first=first, second=second, third=third)
    path.write_bytes(text.encode("utf-8") + tail)


def test_the_declared_absences_file_is_read_one_way_by_both_readers(tmp_path):
    """Implements: TC-447"""
    path = tmp_path / "docs" / "declared-absences"
    _declared_file(
        path,
        "docs/first",
        "docs/hyphen",
        "docs/tight",
        b"docs/dir/ \xe2\x80\x94 a trailing slash\ndocs/b\xffd \xe2\x80\x94 a bad byte\n",
    )
    declared, unparsed = check_doc_refs.read_declared_absences(path)
    assert declared == {
        "docs/first": "the first entry",  # disputed: the mark hid it
        "docs/dir": "a trailing slash",
        "docs/b�d": "a bad byte",  # disputed: check_doc_refs raised
    }
    assert [n for n, _line in unparsed] == [3, 4]  # disputed: hyphen, no spaces
    assert trace._declared_absences(tmp_path) == frozenset(declared)


def test_every_declared_file_reader_strips_the_mark_and_refuses_a_hyphen(tmp_path):
    """Implements: TC-447"""
    _declared_file(tmp_path / check_need_form.ALLOW, "first-token", "hyphen", "tight")
    tokens, unparsed = check_need_form.read_need_form_allow(tmp_path)
    assert tokens == {"first-token"}
    assert [n for n, _line in unparsed] == [3, 4]

    _declared_file(
        tmp_path / trace.PROVENANCE_ALLOW,
        "SR-001 Title first",
        "SR-002 Title hyphen",
        "SR-003 Title tight",
    )
    entries, unparsed = trace.read_provenance_allow(tmp_path)
    assert [(e["line"], e["rid"], e["token"]) for e in entries] == [
        (1, "SR-001", "first")
    ]
    assert [n for n, _line in unparsed] == [3, 4]

    _declared_file(
        tmp_path / trajectory_arch.KERNEL_ALLOW,
        "project-trajectory/scripts/kitlib/first.py",
        "project-trajectory/scripts/kitlib/hyphen.py",
        "project-trajectory/scripts/kitlib/tight.py",
    )
    entries, unparsed = trajectory_arch._parse_kernel_allow(tmp_path)
    assert entries == [("scripts/kitlib/first", "the first entry", 1)]
    assert [n for n, _line in unparsed] == [3, 4]

    assert kitlib_config.declared_entries(tmp_path / "absent") == ([], [])


def test_the_one_walk_returns_each_entry_whole_and_each_other_line_by_number(tmp_path):
    """Implements: TC-447"""
    path = tmp_path / "declared"
    _declared_file(path, "first", "second", "third")
    entries, unparsed = kitlib_config.declared_entries(path)
    assert entries == [(1, "first", "the first entry", "first — the first entry")]
    assert unparsed == [
        (3, "second - a hyphen separator"),
        (4, "third—an em dash with no spaces"),
    ]
