"""Pin the duplicated POLICY across the kit's scripts — or, where it has been
consolidated, pin that there is nothing left to hold equal.

THE FILE'S ORIGINAL SUBJECT — the gate policy `trace.py` and `spine_rules.py`
each carried a copy of — IS GONE (WI-448 slice 3). Which SR verification methods
are LLR-exempt, what "Drafted"/"Accepted"/"Founded" mean, what a `Phase` cell
parses to, which SN ids exist and which are cited: nine duplicated bodies, nine
equality pins, one home now (`kitlib.spine`). Policy disagreement between the
module that ENFORCES the spine and the module that DERIVES its stage is a false
pass or false failure at a gate — the exact failure class the kit exists to prevent
(repo-review-2026-07-12b.md M1 -> WI-099) — and it is now unrepresentable rather
than detected. The block below the imports records the deletion and keeps the
half of those batteries that was about VALUES, not sameness.

WI-448 SLICE 4 TOOK THE REST OF THE CENSUS TO ZERO. The `[checks]` reader's two
copies, `is_example`'s third home, all six homes of the multi-ref split, all
four of the module-path key, and the two root-relative need-row wrappers are
gone; their equality pins are replaced by identity assertions plus the value
batteries those pins also carried. What is still pinned by equality here is the
policy the kit genuinely still states twice: the carrier reader/writer inverse,
and `subagent_gate`'s separate WORD-valued dial reader, whose values can never
be equal to the bool reader's and whose aligned DIRECTION is what is held.

THE F5 RULE'S LIVE HOME, AND THE ANTI-DRIFT TOOL OF RECORD (operator ruling
2026-08-10, repo-lock D-7; executed WI-426). F5 is the kit's standing ruling
(operator, 2026-07-12) that a shared `_kitcommon.py` is REJECTED: each kit script
must stay stdlib-only and independently copy-able, so small stable helpers —
`_utf8_console`, the one-line declared-policy readers, argparse/exit
scaffolding, the spec-folder registry reader — were duplicated on purpose. Read
that list as HISTORY: operator ruling D-8 (`OI-16`) superseded F5 for three of the
four, and the console guard was the last to go (WI-448 slice 2, 2026-08-22) —
all 34 copies now resolve to `kitlib.config.utf8_console`, so nothing is left
for a pin here to hold equal. See the D-8 note above the declared-line pins. That
ruling used to be stated in the duplication census's header (`docs/dupes-allow`,
read by `check_dupes.py`), which BOUNDED the duplication by fingerprinting every
sanctioned block. D-7 tore the census down: one real catch at the one-time
triage and none since, structurally blind to a DIVERGED copy (which is the
dangerous case, and no longer an identical token block), and 93% of its lines
registering accepted idioms.

So the ruling now reads, in full:

  * duplicated PLUMBING is accepted UNBOUNDED — no census, no allowlist, no
    count. This was its de-facto state anyway; the census recorded it rather
    than restraining it.
  * duplicated POLICY requires a BEHAVIOURAL PIN IN THIS FILE. A second copy of
    a decision — what counts as Drafted, which methods are LLR-exempt, what a
    tier's table looks like — is licensed only once these tests assert the
    copies agree BY VALUE. Equality alone can be vacuous — the `_sn_fields`
    case proved it — so pin the value, not just the sameness.

`tests/test_wi_loader_sync.py` is the same instrument aimed at the WI-registry
readers; extend either rather than reaching for a new census.
"""

import pytest

from conftest import KIT, ROOT, load_script

pytestmark = pytest.mark.smoke

TRACE = load_script("trace")
GATE = load_script("spine_rules")


# --- the spine ROW vocabulary: WAS a duplicated PAIR, now ONE home (WI-448) ----
# EIGHT EQUALITY TESTS STOOD HERE AND THEY ARE GONE, which is the point of this
# block. `test_llr_exempt_sets_agree`, `test_is_drafted_agrees`,
# `test_is_accepted_agrees`, `test_is_founded_agrees`, `test_llr_exempt_agrees`,
# `test_sn_all_ids_agrees`, `test_sn_cited_ids_agrees` and
# `test_sn_draft_ids_agrees` each imported both modules and asserted one
# predicate answered identically in each, over a casing/whitespace/None battery.
# They were the D-7 bar's whole content for this pair: F5 licensed the
# duplication, so the best a test could do was CONTAIN the drift.
#
# Operator ruling D-8 (`OI-16`) moved the rules into `kitlib.spine`; `trace.py`,
# `trace_text.py` and `spine_rules.py` re-export them, so "the copies agree" is
# no longer a property that can FAIL — there are no copies. A test asserting a
# function equals itself is not a weaker pin, it is a VACUOUS one, and this
# file's `_sn_fields` lesson is that vacuous agreement passes while checking
# nothing. Drift is now UNREPRESENTABLE rather than DETECTED, which is this
# repo's stated preference (the declared-line precedent, further down).
#
# THE COPIES DID DISAGREE, once, in a way every one of those batteries was blind
# to: `trace.LLR_EXEMPT` was a `tuple` and `spine_rules.LLR_EXEMPT` a `set`. The
# pin compared `set(...) == set(...)`, so the type never entered the assertion —
# the same structural blindness the spec-folder extraction found in a comment.
# The one home is a `frozenset`.
#
# What survives is what was never about sameness: the VALUES. Each battery
# carried absolute expectations — the retired spellings must answer False, a
# whitespace-padded valid method IS exempt, the SN scrape is whole-text — and
# those are claims about the rule, not about the copies, so they are kept below
# on the one home. The identity test is what warrants deleting the rest.
import kitlib.spine as KITSPINE  # noqa: E402  (after the load_script calls above)


def test_the_spine_row_vocabulary_is_one_home():
    """Implements: TC-193"""
    # The deletion's warrant, asserted by IDENTITY rather than by value: a value
    # battery over one shared function is exactly the vacuous shape above.
    # `is_drafted`/`is_example`/`refs` reach trace.py through `trace_text`, which
    # re-exports the same objects, so the chain is asserted end to end.
    for name in (
        "is_accepted",
        "is_founded",
        "llr_exempt",
        "phase_num",
        "sn_all_ids",
        "sn_cited_ids",
        "load_csv",
    ):
        want = getattr(KITSPINE, name)
        assert getattr(TRACE, name) is want, name
        assert getattr(GATE, name) is want, name
    TEXT = load_script("trace_text")
    for name in ("is_drafted", "is_example", "refs"):
        want = getattr(KITSPINE, name)
        assert getattr(TEXT, name) is want, name
        assert getattr(TRACE, name) is want, name
        assert getattr(GATE, name) is want, name
    assert TRACE.LLR_EXEMPT is GATE.LLR_EXEMPT is KITSPINE.LLR_EXEMPT
    # THE TENTH DUPLICATE, retired the other way: `sn_draft_ids` was a one-line
    # delegation in both modules and CANNOT live in `kitlib` (that package may
    # import no sibling of scripts/, or the whole graph follows it into the
    # scaffolder). Both now bind the carrier's function directly, so the pin is
    # still an identity — just onto `spine_carrier` instead.
    # Asserted against the carrier module EACH ONE ITSELF IMPORTED, not against a
    # `load_script("spine_carrier")` of our own: `load_script` builds a fresh
    # module object per call, so a cross-instance `is` would compare two distinct
    # copies of the same source and fail for a reason that is about the fixture.
    assert TRACE.sn_draft_ids is TRACE.spine_carrier.draft_ids_from_text
    assert GATE.sn_draft_ids is GATE.spine_carrier.draft_ids_from_text


def test_the_status_predicates_answer_by_value():
    """Implements: TC-193"""
    # The half of the deleted batteries that was never about sameness: what the
    # rules ANSWER. The RETIRED SPELLINGS ARE IN HERE DELIBERATELY (D-9 step 5 /
    # step 7 / OI-30 D1) — `Draft`, `Verified`, `Planned` and `Modified` must all
    # read False everywhere, so a half-migrated tree fails here rather than
    # honouring a word the closed enum no longer holds.
    for row, want in [
        ({"Status": "Drafted"}, True),
        ({"Status": "drafted"}, True),
        ({"Status": "  DRAFTED  "}, True),
        ({"Status": "Draft"}, False),  # RETIRED spelling
        ({"Status": "Accepted"}, False),
        ({"Status": ""}, False),
        ({"Status": None}, False),
        ({}, False),
    ]:
        assert KITSPINE.is_drafted(row) is want, row
    for row, want in [
        ({"Status": "Accepted"}, True),
        ({"Status": "accepted"}, True),
        ({"Status": "  ACCEPTED  "}, True),
        ({"Status": "Verified"}, False),  # RETIRED — folded, not honoured
        ({"Status": "Planned"}, False),  # RETIRED — folded (OI-30 D1)
        ({"Status": "Modified"}, False),  # RETIRED at step 7
        ({"Status": "Drafted"}, False),
        ({"Status": None}, False),
        ({}, False),
    ]:
        assert KITSPINE.is_accepted(row) is want, row
    for row, want in [
        ({"Status": "Founded"}, True),
        ({"Status": "founded"}, True),
        ({"Status": "  FOUNDED  "}, True),
        ({"Status": "Accepted"}, False),
        ({"Status": "Modified"}, False),
        ({"Status": None}, False),
        ({}, False),
    ]:
        assert KITSPINE.is_founded(row) is want, row


def test_the_llr_exemption_answers_by_value():
    """Implements: TC-193"""
    # Review 017's case, kept: the two former copies disagreed on a
    # whitespace-padded valid method (one stripped, one did not), which is a
    # false pass on one surface and a false failure on the other for ONE registry
    # state. The direction is pinned, not merely the sameness.
    assert set(KITSPINE.LLR_EXEMPT) == {"Analysis", "Inspection", "Vouch"}
    for row, want in [
        ({"VerificationMethod": "Analysis"}, True),
        ({"VerificationMethod": " Analysis "}, True),  # the 017 case itself
        ({"VerificationMethod": "Vouch  "}, True),
        ({"VerificationMethod": "Inspection"}, True),
        (
            {"VerificationMethod": "analysis"},
            False,
        ),  # closed vocab stays case-sensitive
        ({"VerificationMethod": "Test"}, False),
        ({"VerificationMethod": ""}, False),
        ({"VerificationMethod": None}, False),
        ({}, False),
    ]:
        assert KITSPINE.llr_exempt(row) is want, row
    # A FROZENSET, and the type is now part of the pin: the tuple/set divergence
    # the equality batteries could not see is closed by making the shared
    # kernel's closed vocabulary immutable — a caller that mutated it would move
    # the gate for every other reader in the process.
    assert isinstance(KITSPINE.LLR_EXEMPT, frozenset)


def test_is_modified_is_GONE_from_both_copies():
    # D-9 STEP 7. `Modified` was the TRANSITIONAL marker for "accepted text that
    # has since moved" and its own docstring named this commit: the predicate
    # survived step 5's rename only so the kit never had a commit with no drift
    # detector at all, and it retired once its successor — the
    # `baseline_snapshot` comparison — had run live alongside it through the
    # operator's signing act. Deleted, not re-keyed: a surviving copy would be a
    # second reader of a retired word, which is exactly what the grep below
    # forbids for every module at once.
    assert not hasattr(TRACE, "is_modified")
    assert not hasattr(GATE, "is_modified")
    # ...and not on the one home either, since WI-448 slice 3: a re-export can
    # only hand back what the shared module defines, so this is where a
    # resurrected predicate would actually have to appear.
    assert not hasattr(KITSPINE, "is_modified")
    # ...and the SPINE_MATURITY row went with it, per the registry-status
    # unification §5B. A ladder table that still mapped the word would be a
    # third reader of it, one the predicate grep below cannot see (it is a dict
    # KEY, not a comparison).
    assert "modified" not in GATE.SPINE_MATURITY
    assert set(GATE.SPINE_MATURITY) == {"drafted", "accepted", "founded"}


def test_is_planned_is_GONE_from_both_copies():
    # `is_planned` was step-2 INSURANCE and D-9 step 5 DELETED it, which is what
    # its own docstring promised — deleted, not re-keyed. OI-30 D1 folded
    # `Planned` into `Accepted`, so the predicate had nothing left to answer for,
    # and a surviving copy would be a second reader of a retired word.
    assert not hasattr(TRACE, "is_planned")
    assert not hasattr(GATE, "is_planned")
    assert not hasattr(KITSPINE, "is_planned")  # the one home, WI-448 slice 3


def test_the_three_recognized_status_values_are_mutually_exclusive():
    # EXACTLY ONE predicate answers for each declared value.
    # IT USED TO SAY "IN BOTH COPIES" and looped over `(TRACE, GATE)`; WI-448
    # slice 3 gave the three predicates one home, so that loop ran the same
    # objects twice — the vacuous shape this file refuses. The claim it makes is
    # untouched and is about the ENUM, not about copies.
    # This is the assertion that makes `trace.STATUS_VALUES` — the closed enum
    # the integrity floor now enforces — a truthful declaration rather than a
    # list of words: the enum-close-first rule the D-9 migration runs under says
    # the declared set equals the set at least one live predicate recognizes,
    # and this is where "at least one" and "at most one" are both checked.
    # THE END STATE, since step 7 retired `Modified` and step 8 armed `Founded`
    # in one act: D-9's ruled ladder, {Drafted, Accepted, Founded}. The enum
    # never held four values and never held two — the rule is that it equals the
    # live predicate set at EVERY commit, which is why the two moved together.
    predicates = ("is_drafted", "is_founded", "is_accepted")
    assert TRACE.STATUS_VALUES == frozenset({"Drafted", "Accepted", "Founded"})
    for val in sorted(TRACE.STATUS_VALUES):
        row = {"Status": val}
        hits = [name for name in predicates if getattr(KITSPINE, name)(row)]
        assert hits == ["is_" + val.lower()], "{}: {} matched {}".format(
            KITSPINE.__name__, val, hits or "nothing"
        )
    # ...and the declared enum has no member no predicate answers for, which is
    # the direction that actually bit: a value can be added to a registry cell
    # and to this set while every surface stays blind to it.
    assert {p[len("is_") :] for p in predicates} == {
        v.lower() for v in TRACE.STATUS_VALUES
    }


# The words D-9 retired. `Draft` and `Verified` were renamed; `Planned` was
# FOLDED (OI-30 D1); `Modified` was TRANSITIONAL and retired at step 7 once the
# snapshot comparison had run live in its place. None of the four may be
# honoured by any predicate in any shipped script again.
#
# `draft` MATCHES `drafted` AS A PREFIX and that is not a bug in this list — the
# grep below anchors the retired word between quotes, so `"drafted"` cannot be
# hit by `"draft"`. Spelled out because the next reader will check.
_RETIRED_STATUS_WORDS = ("draft", "verified", "planned", "modified")


def test_no_predicate_anywhere_still_honours_a_RETIRED_status_word():
    # THE NEGATIVE ASSERTION the migration plan §F3 asks for, and it is a GREP
    # over the source rather than a call over the two copies above, for the same
    # reason the id-watermark seed pin is: the failure this guards against is a
    # THIRD copy — a module that kept comparing `Status` to a retired literal
    # while `trace` and `spine_rules` moved. A predicate-level battery cannot see
    # a module it does not import.
    #
    # The rule is narrow on purpose: a retired word inside a COMMENT is history
    # and is welcome (this file is full of it). What is forbidden is a retired
    # word being COMPARED to a Status-shaped value in running code.
    import re as _re
    from pathlib import Path as _Path

    scripts = _Path(__file__).resolve().parents[1] / "project-trajectory" / "scripts"
    # `<something>status<something> == "draft"` and its `in (...)`/`in {...}`
    # set-membership sibling, in either argument order, case-insensitive.
    pat = _re.compile(
        r"status[a-z_]*\s*(?:==|!=|\bin\b)[^\n#]*?[\"'](?:%s)[\"']"
        % "|".join(_RETIRED_STATUS_WORDS),
        _re.IGNORECASE,
    )
    offenders = []
    for path in sorted(scripts.glob("*.py")):
        for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            code = line.split("#", 1)[0]
            if pat.search(code):
                offenders.append("{}:{}: {}".format(path.name, n, line.strip()))
    assert not offenders, "retired Status words still compared in code:\n" + "\n".join(
        offenders
    )


def test_no_declared_status_vocabulary_still_lists_a_RETIRED_word():
    # The declaration half of the same rule: the closed enum and every
    # acceptance-claim set must speak only live words. `_ACCEPTANCE_CLAIMED` is here
    # because it is the set `baseline_snapshot` reads INSTEAD of importing a
    # predicate (it cannot: `trace` imports it), so it is exactly the third copy
    # the grep above exists to catch, and it is worth pinning by value too.
    snap = load_script("baseline_snapshot")
    assert snap._ACCEPTANCE_CLAIMED == frozenset({"accepted"})
    # The OTHER two sets keyed on Status words that the source grep above CANNOT
    # see, because neither is a comparison — one is a dict's KEYS, the other a
    # bare frozenset with no `status` token on its line. Both were live readers
    # of `Modified` until step 7, so both are pinned by value here; that is the
    # whole reason this test exists beside the grep rather than inside it.
    # `_GAP_EXEMPT_STATUSES` left `dispatch` with the whole registry-gap census at
    # WI-483 slice 2 (it now lives in `census.py`, below the census's three
    # readers); the pin follows the set, not the module it used to sit in.
    census = load_script("census")
    lowered = {v.lower() for v in TRACE.STATUS_VALUES}
    assert set(GATE.SPINE_MATURITY) == lowered
    assert census._GAP_EXEMPT_STATUSES == lowered
    for word in _RETIRED_STATUS_WORDS:
        assert word.title() not in TRACE.STATUS_VALUES
        assert word not in snap._ACCEPTANCE_CLAIMED
        assert word not in GATE.SPINE_MATURITY
        assert word not in census._GAP_EXEMPT_STATUSES


def test_status_enum_is_declared_for_every_spine_tier():
    # D-9 step 1: the SR, LLR and TC tiers each declare the SAME closed Status
    # vocabulary. LLR had no ENUM_FIELDS entry AT ALL before this, which is how
    # its Status cell came to be the one spine vocabulary nothing validated.
    # SN joined at the registry status unification (2026-08-17k).
    for tier in ("SN", "SR", "LLR", "TC"):
        assert TRACE.ENUM_FIELDS[tier]["Status"] == TRACE.STATUS_VALUES, tier


def test_status_findings_ride_the_integrity_floor_not_the_schema_gate():
    # Correction C1 of the migration plan, mechanized. `--strict-schema` runs
    # only at DevStg-Impl (check.py), so a Status closure routed through
    # `schema_findings` would be INERT for every repo below the top stage — which
    # is every repo the closure exists for. Assert BOTH directions: the
    # integrity producer sees a retired word, and the schema producer does not
    # (a double report would make one of the two pipes a duplicate rather than
    # a floor).
    row = {
        "SR-ID": "SR-001",
        "Status": "Verified",  # RETIRED by the step-5 rename — out of vocabulary
        "Title": "t",
        "Requirement": "r",
        "Rationale": "why",
        "AcceptanceCriteria": "ac",
        "VerificationMethod": "Test",
        "Priority": "P1",
        "SN-Refs": "SN-001",
    }
    integrity = TRACE.enum_integrity_findings("SR", [row])
    assert len(integrity) == 1 and "Verified" in integrity[0], integrity
    assert not [f for f in TRACE.schema_findings("SR", [row]) if "Status" in f]
    # A placeholder row is nobody's integrity failure — that is the -000 rule.
    assert TRACE.enum_integrity_findings("SR", [dict(row, **{"SR-ID": "SR-000"})]) == []


# The --require-verified check's method-blind pin, which drives trace.py over a
# bootstrapped scaffold, lives in test_rule_sync_driven.py, outside the
# per-commit smoke tier.


def test_the_sn_scrapes_answer_by_value():
    """Implements: TC-193"""
    # The surviving half of `test_sn_all_ids_agrees` (WI-408),
    # `test_sn_cited_ids_agrees` (WI-401) and `test_sn_draft_ids_agrees`. Their
    # equality loops retired with the copies; these are the SEMANTICS each
    # battery also pinned, which are claims about the RULE, not about the copies.
    #
    # The scrape is a TOKEN scrape: a prose-mentioned id is in the universe
    # exactly like a table row (the registry-machinery-reference §2.1 sharp edge
    # — accepted + uncited caps the derived stage through the coverage rung).
    # Drafted-section ids are INCLUDED; the draft/coverage split happens later,
    # on sn_draft_ids. Only -000 placeholders are excluded.
    assert KITSPINE.sn_all_ids("prose SN-010\n## Drafted\nSN-011 and SN-000\n") == {
        "SN-010",
        "SN-011",
    }
    assert KITSPINE.sn_all_ids("") == set()
    assert KITSPINE.sn_all_ids("no ids here\n") == set()
    assert KITSPINE.sn_all_ids("SN-004 twice SN-004, then SN-005. SN-006#frag.\n") == {
        "SN-004",
        "SN-005",
        "SN-006",
    }
    # ...over the NEED TABLES only under TOML (SR-189): the stakeholder list
    # shares the file, and a need id quoted in a stakeholder's description is
    # not a need, while one quoted inside a need still is.
    toml = (
        '[stakeholder.STK-01]\ndescription = "raised SN-777"\n\n'
        '[need.SN-005]\nneed = "supersedes SN-004"\n'
    )
    assert KITSPINE.sn_all_ids(toml) == {"SN-004", "SN-005"}
    # THE CARRIER IS DECIDED BY THE FILE, NOT BY SNIFFING ITS TEXT. A TOML needs
    # file that is empty or holds only comments is still TOML: an id named in a
    # comment is not a need. Sniffed, such a file parses to nothing and read as
    # the markdown carrier, whose whole-text scrape counted the comment.
    assert KITSPINE.sn_all_ids("# mentioned SN-777 only\n", ".toml") == set()
    assert KITSPINE.sn_all_ids("", ".toml") == set()
    assert KITSPINE.sn_all_ids(toml, ".toml") == {"SN-004", "SN-005"}
    # ...and the markdown carrier keeps its whole-text reading even where its
    # text happens to parse as TOML (headings are TOML comments).
    assert KITSPINE.sn_all_ids("## SN-005 is a heading\n", ".md") == {"SN-005"}
    # Every separator splits, and the function filters NOTHING itself: -000 rows
    # are excluded by the CALLER's row filter, and a Drafted SR's citation is
    # deliberately IN the set — the raw-view exemption the double-counting seam
    # manages (the ex-draft view re-runs the same parse on the non-draft subset
    # instead of special-casing it here).
    assert KITSPINE.sn_cited_ids([{"SN-Refs": "SN-001;SN-002 SN-003,SN-000"}]) == {
        "SN-001",
        "SN-002",
        "SN-003",
        "SN-000",
    }
    assert KITSPINE.sn_cited_ids([{"SN-Refs": " SN-004  SN-005 "}]) == {
        "SN-004",
        "SN-005",
    }
    assert KITSPINE.sn_cited_ids([{"SN-Refs": ""}, {"SN-Refs": None}, {}]) == set()
    assert KITSPINE.sn_cited_ids([{"SN-Refs": "SN-006", "Status": "Drafted"}]) == {
        "SN-006"
    }


def test_the_carrier_draft_scrape_reads_sections_as_state():
    # Split out of the SN-scrape test above: TC-193 states where the need
    # tier's draft-id reader lives, not what it reads, so this battery is
    # not that case's evidence.
    #
    # The draft scrape's section-as-state battery, kept on the CARRIER that owns
    # it now that both wrappers bind straight to it. The heading match is
    # case-insensitive and substring ("## DRAFT (in review)" counts), it resets
    # at the next heading, and -000 is excluded here too.
    CARRIER = load_script("spine_carrier")
    for text, want in [
        ("## Drafted\nSN-010 x\n## Accepted\nSN-011 done\n", {"SN-010"}),
        (
            "# Needs\nSN-001\n### Drafted candidates\nSN-020\nSN-021\n",
            {"SN-020", "SN-021"},
        ),
        ("## DRAFT (in review)\nSN-030 SN-000 SN-031\n", {"SN-030", "SN-031"}),
        ("## Accepted only\nSN-040\n", set()),
        ("SN-050 no heading at all\n", set()),
        ("", set()),
    ]:
        assert CARRIER.draft_ids_from_text(text, ".md") == want, text


def test_each_gate_policy_word_lands_the_three_dials_it_always_meant():
    """Implements: TC-152"""
    # SN-029. A `--gate-policy` word is a preset: bootstrap writes the three
    # dials it means, and folds a `docs/gate-policy` file holding it into the
    # same three (`_migrate_gate_policy`), from the one table. The core scripts
    # read the dials only (D11), so no other copy exists to keep equal; what is
    # pinned is what each word always meant, stated here so a future edit has
    # to argue with a named expectation. If the preset and the fold disagreed
    # about what `single-approve` meant, a repo would scaffold with one posture
    # and run with another, the shadowing defect SN-029 removed.
    # RE-KEYED AT WI-493 (folded into WI-498 slice 5): the dial is a rung, not a
    # 0-4 ordinal. The two ends still mean what the words always meant — the top
    # of the ladder holds everything, and the sentinel below it holds nothing.
    BOOT = load_script("bootstrap")
    assert BOOT.GATE_POLICY_DIALS == {
        "attended": {
            "operator_accepts_through": "DevStg-Release",
            "keep_nondependent": False,
            "final_review": "always",
        },
        "single-approve": {
            "operator_accepts_through": "DevStg-Below",
            "keep_nondependent": True,
            "final_review": "always",
        },
        "autonomous": {
            "operator_accepts_through": "DevStg-Below",
            "keep_nondependent": True,
            "final_review": "off",
        },
    }


def test_the_retired_enum_key_is_no_longer_shipped():
    """Implements: TC-152"""
    # The shadowing defect, pinned so it cannot come back: the template used to
    # ship BOTH `gate_policy = "attended"` and `operator_accepts_through = 4`,
    # and since `acceptance_through` prefers the explicit dial, every repo that
    # chose a non-default posture scaffolded as fully attended with no
    # diagnostic.
    from conftest import KIT

    text = (KIT / "process.toml.template").read_text(encoding="utf-8")
    declared = [
        ln
        for ln in text.splitlines()
        if ln.strip().startswith("gate_policy") and "=" in ln
    ]
    assert declared == [], declared
    assert 'operator_accepts_through = "DevStg-Release"' in text


def test_the_preset_and_the_fold_write_the_one_tables_three_dials(tmp_path):
    """The scaffolder's gate-policy preset and the fold of a legacy gate-policy
    file holding the same word write that one table's three dials.

    Implements: TC-152"""
    import shutil

    from conftest import process_toml

    boot = load_script("bootstrap")
    for word, dials in sorted(boot.GATE_POLICY_DIALS.items()):
        if word == "attended":
            continue  # the template's own posture: the preset writes nothing
        preset = tmp_path / ("preset-" + word)
        (preset / "docs").mkdir(parents=True)
        shutil.copy(KIT / "process.toml.template", preset / "docs" / "process.toml")
        boot.apply_gate_policy(preset, word, False)
        folded = tmp_path / ("fold-" + word)
        (folded / "docs").mkdir(parents=True)
        shutil.copy(KIT / "process.toml.template", folded / "docs" / "process.toml")
        (folded / "docs" / "gate-policy").write_text(word + "\n", encoding="utf-8")
        moved, _notes = boot.migrate_legacy_config(folded)
        assert moved == ["docs/gate-policy"], word
        for root in (preset, folded):
            authority = process_toml(root)["authority"]
            assert {k: authority[k] for k in dials} == dials, (word, root.name)


def _dict_keyed_by_all(path, words):
    """Whether a module defines a literal mapping keyed by every one of
    `words`."""
    tree = ast.parse(path.read_text(encoding="utf-8"))
    dicts = (n for n in ast.walk(tree) if isinstance(n, ast.Dict))
    return any(
        words <= {k.value for k in d.keys if isinstance(k, ast.Constant)} for d in dicts
    )


def test_no_other_script_holds_a_copy_of_the_gate_policy_dials():
    """The dials table is the one statement of what each gate-policy word
    means: no other kit script holds a mapping keyed by all three words.

    Implements: TC-152"""
    from conftest import SCRIPTS

    words = set(load_script("bootstrap").GATE_POLICY_DIALS)
    scripts = (p for p in sorted(SCRIPTS.rglob("*.py")) if "__pycache__" not in p.parts)
    holders = [
        p.relative_to(SCRIPTS).as_posix()
        for p in scripts
        if _dict_keyed_by_all(p, words)
    ]
    assert holders == ["bootstrap.py"], holders


def test_sn_field_mapping_agrees_across_all_three_readers(tmp_path):
    # THE TWIN, NOW ONE HOME. `traj_parse._sn_rows`, `gen_okf.sn_rows` and
    # `trace._sn_prose` each parsed stakeholder-needs.md independently. They were
    # held equal by a docstring, drifted once already (one kept `-000`, one did
    # not, rendering a phantom SN-000 root in the dashboard icicle), and nothing
    # in tests/ called any of them.
    #
    # WI-448 slice 4 retired the last two WRAPPERS: `_sn_rows` and `sn_rows`
    # were one-line delegations composing the same relpath onto the same call,
    # and both now BIND `spine_carrier.needs_for_root` directly. They could not
    # move to `kitlib` — that package may import no sibling of `scripts/` — so
    # the home is the carrier itself, the way `draft_ids_from_text` was retired
    # at slice 3. The `==` limb below is kept as an IDENTITY assertion (the
    # deletion's warrant); a value comparison between one object and itself is
    # the vacuous shape this file exists to refuse.
    #
    # The VALUES are what the rest of this test always was, and they stay: the
    # three copies were byte-identical AND all three wrong the same way, so
    # `a == b == c` was already True over the real registry while every
    # edge-case row rendered its Lifecycle word as the need.
    PARSE = load_script("traj_parse")
    OKF = load_script("gen_okf")
    TR = load_script("trace")
    # Each module's own carrier instance: `load_script` builds a fresh module
    # object per call, so a cross-instance `is` would compare two copies of one
    # source and fail for a reason that is about the fixture (slice 3's note).
    assert PARSE._sn_rows is PARSE.spine_carrier.needs_for_root
    assert OKF.sn_rows is OKF.spine_carrier.needs_for_root

    reg = tmp_path / "docs" / "requirements"
    reg.mkdir(parents=True)
    (reg / "stakeholder-needs.md").write_text(
        "## Core needs\n"
        "| SN-ID | Need | Why it matters | Priority | Acceptance intent |\n"
        "|---|---|---|---|---|\n"
        "| SN-000 | example | example | M | example |\n"
        "| SN-001 | **The need** | The why | M | The acceptance |\n"
        "\n## Edge-case expectations\n"
        "| SN-ID | Lifecycle | Scenario | Expected behavior |\n"
        "|---|---|---|---|\n"
        "| SN-002 | Provision | The scenario | The expected behavior |\n",
        encoding="utf-8",
    )
    rows = PARSE._sn_rows(tmp_path)
    prose = TR._sn_prose(
        (reg / "stakeholder-needs.md").read_text(encoding="utf-8"), ".md"
    )
    assert prose == {r["id"]: {k: v for k, v in r.items() if k != "id"} for r in rows}

    # The `-000` placeholder is skipped by all three — the drift that happened.
    assert [r["id"] for r in rows] == ["SN-001", "SN-002"]

    # Core shape: four content cells, read at their own offsets.
    assert rows[0] == {
        "id": "SN-001",
        "need": "The need",  # `**` stripped
        "why": "The why",
        "priority": "M",
        "acceptance": "The acceptance",
    }
    # Edge-case shape: THREE content cells and no priority column. Pinned by
    # value because this is the mapping that was wrong — `need` must be the
    # Scenario, never the Lifecycle word, and `acceptance` must not be empty.
    assert rows[1] == {
        "id": "SN-002",
        "need": "The scenario",
        "why": "Provision",
        "priority": "n/a",
        "acceptance": "The expected behavior",
    }


def test_sn_edge_case_rows_are_not_titled_by_their_lifecycle_phase(tmp_path):
    # The live regression, stated as itself: for its whole life the edge-case
    # tier rendered `need` = the Lifecycle word, so SN-013 published as
    # "Provision" in docs/okf/ and PROJECT_STATE.html. A future edit that
    # restores fixed-offset indexing passes the equality test above (all three
    # would move together) but fails here.
    PARSE = load_script("traj_parse")
    reg = tmp_path / "docs" / "requirements"
    reg.mkdir(parents=True)
    (reg / "stakeholder-needs.md").write_text(
        "| SN-ID | Lifecycle | Scenario | Expected behavior |\n"
        "|---|---|---|---|\n"
        "| SN-013 | Provision | No Python 3 on PATH | Probe and fail with a remedy |\n",
        encoding="utf-8",
    )
    (row,) = PARSE._sn_rows(tmp_path)
    assert row["need"] != "Provision"
    assert row["need"] == "No Python 3 on PATH"
    assert row["acceptance"] == "Probe and fail with a remedy"


# --- the spine carrier vocabulary ---------------------------------------------
# THREE modules now encode the same carrier: trace.py and check_trajectory.py
# each carry a reader (the F5 independently-copyable rule), and
# migrate_carrier.py carries the WRITER. A reader that disagrees with the writer
# about which key a column became does not fail loudly — it hands back a row
# missing that cell, which reads downstream as "the cell is empty". That is a
# silent content loss on a registry whose whole job is to be trustworthy, so the
# agreement is pinned rather than promised in a docstring.

CHECK_TRAJ = load_script("check_trajectory")
SPINE = load_script("spine_carrier")
MIGRATE = load_script("migrate_carrier")


def test_the_two_spine_carrier_readers_agree():
    """Implements: TC-160"""
    # trace.py owns the accept brief's baseline read; check_trajectory.py owns
    # the two-tree amendment scan. Both resolve a registry to a tier and a
    # column vocabulary, and both are consulted about the SAME commit.
    assert TRACE.SPINE_TABLE == CHECK_TRAJ.SPINE_TABLE
    assert TRACE.SPINE_COLUMN == CHECK_TRAJ.SPINE_COLUMN
    for rel in ("docs/test/test-cases.csv", "docs/test/test-cases.toml"):
        assert (
            TRACE._spine_stem(rel)
            == CHECK_TRAJ._spine_stem(rel)
            == "docs/test/test-cases"
        )


def test_the_readers_are_the_exact_inverse_of_the_writer():
    """Implements: TC-160"""
    # The reader map is `migrate_carrier.KEY` turned around. Asserting the
    # INVERSE rather than "every reader key is known to the writer" is what
    # catches the asymmetric half: a column the writer emits under a key no
    # reader maps back is a cell that converts and then disappears.
    #
    # Pinned over the WHOLE vocabulary (`REGISTRY_COLUMN`, spine + batch-2),
    # never the spine half alone: batch-2 put `open-items` and `agents` through
    # the same converter, and a rule that checked only the spine would have let
    # exactly those new columns drift — the columns with no history of being
    # right.
    assert SPINE.REGISTRY_COLUMN == {key: col for col, key in MIGRATE.KEY.items()}
    assert len(MIGRATE.KEY) == len(SPINE.REGISTRY_COLUMN), (
        "the writer maps two columns onto one key"
    )
    # ...and the spine half is still exactly the spine's, so widening the
    # vocabulary cannot quietly redefine a tier's column.
    assert TRACE.SPINE_COLUMN == SPINE.SPINE_COLUMN
    assert set(SPINE.SPINE_COLUMN) < set(SPINE.REGISTRY_COLUMN)


def test_the_schema_of_record_covers_every_registry_the_carrier_names():
    # `REGISTRY_KEYS` is what `tests/test_dogfood_sync.py` checks templates and
    # live registries against, so a registry the carrier can READ but the schema
    # does not STATE is a registry whose template is pinned by nothing.
    assert set(SPINE.REGISTRY_KEYS) == set(SPINE.REGISTRY_TABLE)
    for id_col, keys in SPINE.REGISTRY_KEYS.items():
        assert keys, id_col  # an empty schema passes everything
        for key in keys:
            assert key in SPINE.REGISTRY_COLUMN, (id_col, key)


# `test_bootstraps_scaffolded_brief_uses_the_converters_own_keys` WAS HERE, and
# it is DELETED rather than adjusted (WI-448 slice 5). It pinned bootstrap's own
# copy of the open-items key names to the schema, on the stated premise that
# `bootstrap.py` "runs BEFORE the kit is copied and can import no sibling"
# (repo-lock §8.2) — the premise D-8's inversion overturned two slices earlier.
# The scaffolder now READS the schema out of the shipped package
# (`kitlib.spine.REGISTRY_KEYS["OI-ID"]`), emits the brief in the schema's own
# order and RAISES on a key the tier does not declare, so the drift the pin
# detected cannot be written at all. What it protected — a brief filed under an
# unmapped key renders empty while `check_docs` S-3 reports the ask as briefed —
# is now covered from both ends: the refusal is driven to fail below, and
# `tests/test_profile.py::test_the_scaffolded_oi3_brief_is_an_append_not_a_reserialization`
# bootstraps a real node scaffold and reads OI-3 back through the carrier.


def test_the_toml_emitter_is_one_home():
    """Implements: TC-193"""
    # IDENTITY, which is the warrant for deleting the pin above: the two modules
    # that write TOML the same way bind ONE object. `bootstrap`'s former copy
    # escaped the backslash and the quote only, so a control character in a cell
    # produced a file `tomllib` refuses — a value battery over the two would have
    # passed anyway on every input the kit happens to feed them, which is the
    # vacuous-agreement shape this suite exists to refuse.
    BOOTSTRAP = load_script("bootstrap")
    WI_CONVERT = load_script("wi_convert")
    assert BOOTSTRAP._toml_scalar is KITSPINE.toml_value
    assert WI_CONVERT.toml_value is KITSPINE.toml_value
    assert WI_CONVERT.toml_string is KITSPINE.toml_string
    assert WI_CONVERT.render_frontmatter is KITSPINE.toml_fields
    # ...and the schema of record likewise, so "the scaffolder's keys" and "the
    # carrier's keys" are one table rather than two that agree.
    assert SPINE.REGISTRY_KEYS is KITSPINE.REGISTRY_KEYS
    assert SPINE.SPINE_TIER_KEYS is KITSPINE.SPINE_TIER_KEYS
    assert SPINE.OFFSPINE_KEYS is KITSPINE.OFFSPINE_KEYS


def test_the_scaffolded_brief_is_written_through_the_schema():
    # BY VALUE, which is the half the retired pin never checked: not only that
    # the keys are known, but that the row the scaffolder builds is ordered by
    # the schema and refuses an unknown key rather than writing it.
    BOOTSTRAP = load_script("bootstrap")
    keys = {key for key, _cell in BOOTSTRAP.STACK_OI3_ROW}
    assert keys, "the scaffolded brief writes no cells"
    assert BOOTSTRAP.STACK_OI3_ID.startswith("OI-")
    schema = KITSPINE.REGISTRY_KEYS["OI-ID"]
    # The brief's cells in the order the emitter will write them...
    written = [k for k in schema if k in keys]
    assert set(written) == keys, sorted(keys - set(written))
    # ...which is the schema's order, not the literal's — a cell inserted in the
    # wrong place in the tuple below cannot move a column in the output.
    assert written == sorted(written, key=schema.index)


def test_the_scaffolded_brief_refuses_a_key_the_schema_does_not_declare(
    tmp_path, monkeypatch
):
    # DRIVEN TO FAIL, because a refusal nothing exercises is a claim. `check_docs`
    # S-3 reads the brief's cells; a cell under an unmapped key comes back from
    # the carrier as a column no consumer reads, so the ask renders as briefed
    # with an empty brief. The scaffolder now raises instead of writing it.
    BOOTSTRAP = load_script("bootstrap")
    # This fixture is a bare docs/ tree with no scripts/ to run the spec
    # writer in; the placeholder row (WI-790) is test_profile's subject.
    monkeypatch.setattr(BOOTSTRAP, "file_stack_placeholder", lambda dest, stack: None)
    docs = tmp_path / "docs"
    (docs / "requirements").mkdir(parents=True)
    (docs / "requirements" / "open-items.toml").write_text("", encoding="utf-8")
    (docs / "status.md").write_text(
        "  - **In flight** _(driver; no acceptance needed)_:\n"
        "- **Assumptions (unattended):**\n",
        encoding="utf-8",
    )
    # The real row goes through untouched...
    assert BOOTSTRAP.append_stack_checklist(tmp_path, "node", False)
    assert "[open_item.OI-3]" in (docs / "requirements" / "open-items.toml").read_text(
        encoding="utf-8"
    )
    # ...and a drifted key does not.
    BOOTSTRAP.STACK_OI3_ROW = BOOTSTRAP.STACK_OI3_ROW + (("one-line", "drifted"),)
    (docs / "requirements" / "open-items.toml").write_text("", encoding="utf-8")
    with pytest.raises(KeyError) as excinfo:
        BOOTSTRAP.append_stack_checklist(tmp_path, "node", False)
    assert "one-line" in str(excinfo.value)


def test_every_live_spine_column_round_trips_through_the_carrier_vocabulary():
    # The maps above could agree with each other and still both be missing a
    # column that actually exists — the vacuous-agreement failure this suite
    # keeps finding. So drive the LIVE registries' own columns through the pair.
    #
    # Asked through `spine_carrier.columns`, not `csv.DictReader`: over the TOML
    # carrier the reader returns `['[requirement.SR-001]']` as the header, which
    # is not a column, and the loop would then assert a nonsense name into
    # MIGRATE.KEY and fail for the wrong reason — or, had the name happened to
    # be absent from the header, check nothing at all.
    CARRIER = load_script("spine_carrier")
    checked = 0
    for rel, id_col in TRACE.SPINE_FILES:
        columns = CARRIER.columns(ROOT / rel, id_col)
        if not columns:
            continue
        for column in columns:
            if column == id_col:
                continue  # the id is the TABLE KEY, not a field
            assert column in MIGRATE.KEY, "{}: {} has no carrier key".format(
                rel, column
            )
            assert TRACE.SPINE_COLUMN[MIGRATE.KEY[column]] == column
            checked += 1
    # Non-vacuous by construction: the three live tiers carry ~30 columns
    # between them, so a resolver that quietly found nothing fails here.
    assert checked > 20, checked


def test_the_need_reader_agrees_with_the_sn_universe_on_the_toml_needs_file():
    """Implements: TC-441"""
    # The SN tier's id universe and draft set were SIX bespoke scanners over
    # markdown, two of them F5 twins. spine_carrier reads the tier through the
    # carrier, and has to answer identically to the one universe over the live
    # registry, or the readers would move the gate.
    #
    # THIS PIN USED TO CHECK NOTHING (WI-1004): it read only
    # `stakeholder-needs.md` and returned early once the registry was TOML, so
    # it passed over a file it never opened. It now reads the file the carrier
    # actually resolves, with the carrier from its suffix.
    path = ROOT / "docs/requirements/stakeholder-needs.toml"
    assert path.is_file(), "the live needs registry moved — re-aim this pin"
    text = path.read_text(encoding="utf-8")
    needs = SPINE.load_needs(path)
    assert needs, "the registry read no needs — the agreement would be vacuous"
    real = {i for i in SPINE.need_ids(needs) if not KITSPINE.is_example(i)}
    assert real == KITSPINE.sn_all_ids(text, path.suffix)
    assert SPINE.draft_need_ids(needs) == SPINE.draft_ids_from_text(text, ".toml")


def test_the_edge_case_fold_is_not_titled_by_its_lifecycle_phase():
    # The live regression F-6 records, still pinned — but on the fold's NEW
    # home. traj_parse._sn_rows and gen_okf.sn_rows each carried their own copy,
    # held equal by nothing but a docstring saying "change both together"; they
    # drifted, and the dashboard rendered a phantom SN-000 root.
    #
    # The fold MOVED when the `edge` row type retired (2026-08-17j) and `kind`
    # was deleted with the status unification: with no field declaring the type,
    # a downstream projection cannot recognise an edge row, so the shape is
    # resolved at the one boundary that still meets it — the legacy markdown
    # READER. Dropping the fold rather than moving it would have turned a
    # wrongly-titled row into four blank cells, which is the same content loss
    # with less evidence.
    edge = SPINE._edge_folded(
        {
            "id": "SN-013",
            "status": "Accepted",
            "lifecycle": "Provision",
            "scenario": "No Python 3 on PATH",
            "expected": "Probe and fail with a remedy",
        }
    )
    assert SPINE.folded(edge) == {
        "id": "SN-013",
        "need": "No Python 3 on PATH",
        "why": "Provision",
        "priority": "n/a",
        "acceptance": "Probe and fail with a remedy",
    }
    # ...and the reader is what applies it, so the pin is not on a helper
    # nothing calls: an edge TABLE read end-to-end lands on the core four.
    read = SPINE.needs_from_markdown(
        "## Edge-case expectations\n"
        "| SN-ID | Lifecycle | Scenario | Expected behavior |\n"
        "|---|---|---|---|\n"
        "| SN-013 | Provision | No Python 3 on PATH | Probe and fail |\n"
    )
    assert [SPINE.folded(n) for n in read] == [
        {
            "id": "SN-013",
            "need": "No Python 3 on PATH",
            "why": "Provision",
            "priority": "n/a",
            "acceptance": "Probe and fail",
        }
    ]
    # A core need passes through unchanged.
    core = {
        "id": "SN-001",
        "status": "Accepted",
        "need": "n",
        "why": "w",
        "priority": "M",
        "acceptance": "a",
    }
    assert SPINE.folded(core) == {k: core[k] for k in ("id",) + SPINE.SN_CORE}


def test_draft_ness_reads_by_the_rule_the_file_was_written_under():
    # The two carriers are deliberately NOT unified. Under markdown a bare prose
    # mention under a draft heading counts (section-as-state, warts and all);
    # under TOML draft-ness is a FIELD, which is what retires the sharp edge the
    # 2026-08-10 sitting hit. Reading legacy text by the new rule would silently
    # un-draft needs in every un-migrated repo and float the derived gate.
    #
    # THE `TRACE.sn_draft_ids == GATE.sn_draft_ids` HALF IS GONE (WI-448 slice
    # 3): both wrappers were deleted and both names now BIND this very function,
    # so re-asserting them here would have been the same call written three
    # times. The identity is pinned once, in
    # `test_the_spine_row_vocabulary_is_one_home`; what stays here is the
    # carrier's own two-rule claim, which is what this test was ever about.
    legacy = "## Draft needs\nSN-000 SN-005\n"
    assert SPINE.draft_ids_from_text(legacy, ".md") == {"SN-005"}

    # The same claim under the new carrier is a field, and a MENTION does not
    # set it: SN-006 is named in SN-005's prose and stays accepted.
    modern = (
        '[need.SN-005]\nstatus = "Drafted"\nneed = "n"\n\n'
        '[need.SN-006]\nstatus = "Accepted"\nneed = "supersedes SN-005"\n'
    )
    assert SPINE.draft_ids_from_text(modern, ".toml") == {"SN-005"}

    # And the id UNIVERSE keeps working unchanged across both, because the
    # prefixed token survives into the table key — the measured reason D-5 kept
    # the prefix rather than taking a bare numeric one.
    assert KITSPINE.sn_all_ids(modern) == {"SN-005", "SN-006"}


# --- the [checks] enablement readers (WI-432; consolidated WI-448 slice 4) -----
# TWO of the three copies are GONE. `check_trajectory.py` (three dials) and
# `gen_okf.py` (one) each carried a byte-identical local `tomllib` read of
# `docs/process.toml`'s `[checks]` section, and `test_the_three_local_checks_-`
# `readers_agree_by_value` held them equal. Both now re-export
# `kitlib.config.process_check`.
#
# THE COPIES' OWN STATED REASON FOR EXISTING DID NOT DESCRIBE THEM, and that is
# the finding worth keeping. `check_trajectory`'s docstring argued the shared
# package owned the declared-LINE rule but not "this module's `[checks]` POLICY
# — which key, which fail-direction, which residual". Only the key is the
# module's, and it is a PARAMETER; the fail-direction (present-but-broken reads
# ON, loudly) and the residual (undeclared -> None, fall through to the legacy
# one-word file) were hardcoded identically in both bodies. Nothing
# module-specific was ever being encoded, so the pin was holding one decision
# equal to itself with an extra copy in between.
#
# `subagent_gate.read_process_policy` STAYS ITS OWN READER and is not a third
# copy folded in: its dial is a WORD, not a bool, and it answers a distinct
# `UNPARSEABLE` sentinel so `decide()` can fail closed. Same file, different
# question — so its VALUES can never be pinned equal to the other two, and what
# is pinned below is the aligned DIRECTION that OI-46 ruled (1a) (2026-08-20,
# WI-491) gave it.
CT = load_script("check_trajectory")
OKF = load_script("gen_okf")
SGATE = load_script("subagent_gate")

# (contents of docs/process.toml, expected reading) for a BOOL dial. None means
# "this file declares nothing — fall through to the legacy one-word file".
_CHECK_TOML_CASES = [
    ("[checks]\ntrajectory_check = true\n", True),
    ("[checks]\ntrajectory_check = false\n", False),
    # Undeclared, in every shape that is not a declaration.
    ('[policies]\npush = "operator"\n', None),
    ("[checks]\ninterfaces_check = false\n", None),
    ("", None),
    ("# trajectory_check = false\n", None),
    # Declared under the WRONG section: `tomllib` puts it nowhere this reader
    # looks, so it is undeclared — and must be, or the legacy fallback would be
    # skipped on the strength of a key nobody reads.
    ("[policies]\ntrajectory_check = false\n", None),
    # Present but broken, and present-but-wrong-typed: ON. A check that quietly
    # stops running is the failure worth avoiding, so the residual is loud.
    ("[checks]\ntrajectory_check = \n", True),
    ("[checks\ntrajectory_check = false\n", True),
    ('[checks]\ntrajectory_check = "false"\n', True),
    ("[checks]\ntrajectory_check = 0\n", True),
]


def _write_toml(root, text):
    (root / "docs").mkdir(parents=True, exist_ok=True)
    (root / "docs" / "process.toml").write_text(text, encoding="utf-8")


def test_the_checks_reader_is_one_home():
    # The deletion's warrant. Both former copies ARE the shared function — not
    # equal to it, the same object — so "the copies agree" is no longer a
    # property that can fail.
    import kitlib.config as KITCONFIG

    assert CT._process_check is KITCONFIG.process_check
    assert OKF._process_check is KITCONFIG.process_check


def test_the_checks_reader_answers_by_value(tmp_path):
    # The half of the retired equality test that was never about sameness: the
    # literal reading of each file shape, driven on BOTH keys because the key is
    # the only thing a caller supplies and a reader that ignored it would still
    # pass a single-key battery.
    for i, (text, want) in enumerate(_CHECK_TOML_CASES):
        root = tmp_path / "case{}".format(i)
        _write_toml(root, text)
        got_ct = CT._process_check(root, "trajectory_check")
        _write_toml(root, text.replace("trajectory_check", "okf_export"))
        got_okf = OKF._process_check(root, "okf_export")
        assert got_ct is want, (text, got_ct, want)
        assert got_okf is want, (text, got_okf, want)
    # A key the section does not carry is UNDECLARED, never the other key's
    # value — the parameterization the retired copies' docstrings called policy.
    root = tmp_path / "otherkey"
    _write_toml(root, "[checks]\ntrajectory_check = false\n")
    assert CT._process_check(root, "trajectory_check") is False
    assert CT._process_check(root, "okf_export") is None


def test_an_absent_process_toml_is_undeclared_in_both_readers(tmp_path):
    # The migration-window hinge: no file at all must read as "nothing declared"
    # in the shared reader AND in subagent_gate's separate one, or a repo that
    # never adopted process.toml loses its legacy one-word file's declaration.
    assert CT._process_check(tmp_path, "trajectory_check") is None
    assert SGATE.read_process_policy(tmp_path) is None


def test_the_subagent_copy_now_agrees_in_direction_with_its_twins(tmp_path):
    # subagent_gate's dial is a WORD, not a bool, so its VALUES can never be
    # pinned equal to the shared reader -- but OI-46 ruled (1a) (2026-08-20,
    # WI-491) aligned its DIRECTION on a present-but-broken process.toml: it
    # now reads UNPARSEABLE (decide() -> ask, fail-closed), the same
    # loud-not-quiet posture CT/OKF express as True (ON). This replaces the
    # divergence this test used to pin -- a later reader "harmonizing" the
    # three copies now finds them already aligned, not something to guard
    # against re-diverging.
    _write_toml(tmp_path, '[checks]\nsubagent_gate = "deny"\n')
    assert SGATE.read_process_policy(tmp_path) == "deny"
    _write_toml(tmp_path, '[checks]\nSUBAGENT_GATE = "deny"\n')
    assert SGATE.read_process_policy(tmp_path) is None  # wrong key -> undeclared

    broken = tmp_path / "broken"
    _write_toml(broken, '[checks\nsubagent_gate = "deny"\n')
    assert SGATE.read_process_policy(broken) is SGATE.UNPARSEABLE  # present, broken
    assert SGATE.decide("Task", SGATE.UNPARSEABLE, "")[0] == "ask"  # fail-closed
    assert CT._process_check(broken, "trajectory_check") is True  # ON, loudly
    assert OKF._process_check(broken, "okf_export") is True

    # A non-string value is RENDERED, not dropped, so `decide` reaches its
    # "unrecognized … asking" arm rather than reading a garbled dial as off.
    _write_toml(tmp_path, "[checks]\nsubagent_gate = true\n")
    assert SGATE.read_process_policy(tmp_path) == "true"
    assert SGATE.decide("Task", "true", "")[0] == "ask"


def test_every_checks_dial_falls_back_to_its_legacy_file_and_toml_wins(tmp_path):
    # The SN-028 migration window, driven end to end through the PUBLIC readers
    # (not the private `_process_check`): with no process.toml the legacy word
    # still governs, and once the key exists it wins. `config_conflicts` is what
    # refuses that mixed state upstream — these readers cannot refuse, they must
    # answer, so "TOML wins" is the answer pinned here.
    docs = tmp_path / "docs"
    docs.mkdir(parents=True)
    legacy = {
        "trajectory-check": (CT.read_trajectory_enabled, "trajectory_check"),
        "interfaces-check": (CT.read_interfaces_check_enabled, "interfaces_check"),
        "components-check": (CT.read_components_check_enabled, "components_check"),
        "okf-export": (OKF.read_enabled, "okf_export"),
    }
    for name, (reader, key) in legacy.items():
        assert reader(tmp_path) is True  # absent everywhere = on
        (docs / name).write_text("off\n", encoding="utf-8")
        assert reader(tmp_path) is False, name  # legacy file alone still governs
    _write_toml(
        tmp_path,
        "[checks]\n" + "".join("{} = true\n".format(k) for _, k in legacy.values()),
    )
    for name, (reader, _) in legacy.items():
        assert reader(tmp_path) is True, name  # the key wins over the file

    # The subagent gate's own fallback, same two steps.
    (docs / "subagent-gate").write_text("deny\n", encoding="utf-8")
    (docs / "process.toml").unlink()
    assert SGATE.read_process_policy(tmp_path) is None
    assert SGATE.read_declared(docs / "subagent-gate") == "deny"
    _write_toml(tmp_path, '[checks]\nsubagent_gate = "off"\n')
    assert SGATE.read_process_policy(tmp_path) == "off"


def test_the_shipped_template_declares_every_checks_dial_at_todays_default():
    """Implements: TC-043"""
    # The overturn's whole content: the six are VISIBLE. Absence used to be the
    # declaration, which is exactly what the operator called confusing — so the
    # anti-regression here is that a key is not quietly dropped again, and that
    # the two opt-in dials did not get flipped on the way in.
    text = (KIT / "process.toml.template").read_text(encoding="utf-8")
    import tomllib

    checks = tomllib.loads(text)["checks"]
    assert checks == {
        "observation_min_work_items": 10,
        "trajectory_check": True,
        "interfaces_check": True,
        "components_check": True,
        "okf_export": True,
        "live_status": False,
        "subagent_gate": "off",
        # SEVENTH, added by OI-42's ruling (WI-486) and the first one here that
        # is not a yes/no: the reverse back-link coverage MINIMUM, a percentage.
        # `0` is its off position and must stay the shipped value — 50 is the
        # recorded target, and shipping the target as the default would fire
        # the check on its first run in every fresh scaffold, which is the
        # precise defect OI-42 documents about the rule it measures.
        "backlink_coverage_min": 0,
        # EIGHTH, added by SR-217 (WI-640), and the first TEXT value here: the
        # test-first order's declared start, a commit id. Empty declares no
        # start, so a fresh scaffold is judged over its whole history, which
        # is its whole history under the rule.
        "test_first_since": "",
        # NINTH, added by SR-205 (the assumption gate): off by default, because
        # it asks every requirement for a written argument, a cost a project
        # opts into. Shipped on, it would fail every fresh scaffold's
        # requirements at the boundary rung.
        "assumption_gate": False,
    }
    # And this repo's own instance declares the same six KEYS — the structure
    # that must not drift (CLAUDE.md: "VALUES may diverge … STRUCTURE must not").
    live = tomllib.loads((ROOT / "docs" / "process.toml").read_text(encoding="utf-8"))
    assert set(live["checks"]) == set(checks)
    # Every value matches the shipped default except the operator dials listed here,
    # each with its reason. A divergence NOT listed is the finding: it means a
    # dial moved in this repo without anyone recording why.
    OPERATOR_DIALS = {
        # 2026-08-18 operator directive: the LAYER still ships at `true` (asserted
        # above) — this repo stopped exporting its OWN bundle and deleted
        # docs/okf/ (551 files, 27% of the tracked tree). docs/declared-absences
        # carries the absence; docs/log.d/2026-08-18-okf-off.md the decision.
        "okf_export": False,
        # 2026-08-21, WI-487 (OI-42's campaign half): the shipped template stays
        # at `0` for a fresh adopter (nobody has written back-links yet), but
        # this repo just wrote them — 83 of 165 live LLR rows (50.3%), measured
        # by `gen_arch_map.py --backlink-coverage`. The dial rises because the
        # tags landed, never because the minimum came down; docs/process.toml's own
        # comment and docs/log.d/2026-08-20-program-grind.md carry the figure.
        "backlink_coverage_min": 50,
        # WI-640 (SR-217): this repo's history predates the rule. Since
        # 2026-11-19 it declares the start at the merge that brought the
        # vocabulary cut onto trunk (operator ruling 2026-11-16): acceptances
        # before the cut are under a spelling the current reader does not read.
        "test_first_since": "f6dd5b87a182a3b8fc555796ce845221227d6c64",
        # SR-205: on since 2026-11-20, once the operator's act (seq 184)
        # accepted this repo's assumptions and the gate's four steps found
        # nothing; the operator asked for it on when ready (2026-11-18).
        "assumption_gate": True,
    }
    assert live["checks"] == {**checks, **OPERATOR_DIALS}
    # AND THE README'S DIAL TABLE, whose third column is this repo's own value
    # (2026-08-21 review, M-13). The dial was raised 0 -> 50 and both documents
    # that state its value went on saying 0 for the rest of the batch, because
    # nothing compared them: a future worker consulting the declared one-stop
    # tour of the policy home would have been told the minimum is off. The pin is
    # the value's presence in the row, not the row's prose.
    row = [
        ln
        for ln in (ROOT / "README.md").read_text(encoding="utf-8").splitlines()
        if ln.startswith("| `process.toml` `backlink_coverage_min`")
    ]
    assert len(row) == 1, "the README dial table lost its backlink row"
    assert (
        "`{}`".format(OPERATOR_DIALS["backlink_coverage_min"]) in row[0].split("|")[-2]
    ), "README's dial table states a different value than docs/process.toml: " + row[0]


def test_the_backlink_minimum_is_type_checked_where_its_reader_stays_quiet(tmp_path):
    """WI-486 / OI-42: `[checks] backlink_coverage_min` is read by
    `gen_arch_map.read_backlink_min`, which answers 0 — report-only — for
    anything it cannot read as an int in 0..100. That is right for a THRESHOLD
    (a malformed file cannot tell you what minimum the adopter meant) and it is
    exactly the shape that once turned a quoted `review_rounds` into "no review
    required". So the LOUD half must live in `config_conflicts`, and this pins
    the two halves as one decision: the reader degrades, the refusal fires."""
    ac = load_script("agent_common")
    gam = load_script("gen_arch_map")
    assert ac.PROCESS_ONLY_KEYS[("checks", "backlink_coverage_min")] == "int"
    assert ac.PROCESS_KEY_RANGES[("checks", "backlink_coverage_min")] == (0, 100)
    docs = tmp_path / "docs"
    docs.mkdir(parents=True)
    for bad in ('"50"', "101"):
        (docs / "process.toml").write_text(
            "[checks]\nbacklink_coverage_min = {}\n".format(bad), encoding="utf-8"
        )
        assert gam.read_backlink_min(tmp_path) == 0, bad  # quiet
        findings = ac.config_conflicts(docs)
        assert any("backlink_coverage_min" in f for f in findings), bad  # loud
    (docs / "process.toml").write_text(
        "[checks]\nbacklink_coverage_min = 50\n", encoding="utf-8"
    )
    assert gam.read_backlink_min(tmp_path) == 50
    assert ac.config_conflicts(docs) == []


def test_the_test_first_start_is_type_checked_as_text(tmp_path):
    """SR-217's `[checks] test_first_since` is a commit id, so TEXT. Its reader
    (`kitlib.config.process_check_text`) refuses a non-string rather than
    guessing, which reaches only the warn-only step's own output; the loud half
    for the three guarded entry points is `config_conflicts`, exactly as for
    the backlink minimum above."""
    ac = load_script("agent_common")
    assert ac.PROCESS_ONLY_KEYS[("checks", "test_first_since")] == "str"
    docs = tmp_path / "docs"
    docs.mkdir(parents=True)
    for bad in ("true", "20260926"):
        (docs / "process.toml").write_text(
            "[checks]\ntest_first_since = {}\n".format(bad), encoding="utf-8"
        )
        findings = ac.config_conflicts(docs)
        assert any("test_first_since" in f for f in findings), bad
    for good in ('""', '"f537fc531dd37b372259ba84f8836a290d1efddb"'):
        (docs / "process.toml").write_text(
            "[checks]\ntest_first_since = {}\n".format(good), encoding="utf-8"
        )
        assert ac.config_conflicts(docs) == [], good


def test_the_migration_table_and_the_converter_name_the_same_six():
    # Three tables have to agree about these dials or a migration half-happens:
    # agent_common.PROCESS_KEYS (the value reader + the mixed-config refusal),
    # bootstrap.LEGACY_CONFIG (the converter), and the shipped template. A dial
    # migrated in one and forgotten in another is a policy that silently reverts.
    ac = load_script("agent_common")
    boot = load_script("bootstrap")
    six = {
        "trajectory-check": ("checks", "trajectory_check", "bool"),
        "interfaces-check": ("checks", "interfaces_check", "bool"),
        "components-check": ("checks", "components_check", "bool"),
        "okf-export": ("checks", "okf_export", "bool"),
        "live-status": ("checks", "live_status", "bool"),
        "subagent-gate": ("checks", "subagent_gate", "str"),
    }
    for name, row in six.items():
        assert ac.PROCESS_KEYS[name] == row, name
    converter = {n: (s, k) for n, s, k, _ in boot.LEGACY_CONFIG}
    for name, (section, key, _) in six.items():
        assert converter[name] == (section, key), name


# --- the declared-line reader: WAS 5-way, now ONE home (WI-448) ---------------
# "The first non-empty, non-comment line of a one-word policy file" used to be
# written out FIVE times: agent_common.read_declared and
# subagent_gate.read_declared (same name, two different signatures), plus a
# third name for the identical rule — `_first_declared_line` — in
# bootstrap.py, check_privacy.py and check_trajectory.py. Two equality tests
# lived here to hold the copies in step, because F5 licensed the duplication
# and D-7 could only CONTAIN the drift, not remove it.
#
# THOSE TWO TESTS ARE GONE, AND THE REASON IS THE POINT. Operator ruling D-8
# (`OI-16`) moved the rule into `kitlib.config.first_declared_line`; all five
# names now resolve to that one function, so "the copies agree" is no longer a
# property that can FAIL — there are no copies. A test asserting a function
# equals itself is not a weaker pin, it is a VACUOUS one, and this file's own
# `_sn_fields` lesson is that vacuous agreement is worse than no agreement: it
# passes while checking nothing. The drift is now UNREPRESENTABLE rather
# than DETECTED, which is this repo's stated preference.
#
# What survives below is the part that is still a real choice: the subagent
# gate's two DIVERGENCES from the shared rule. They did not disappear into the
# shared function — they became an adapter (`read_declared_lower`) — so they
# are still worth pinning by value. The identity test replaces the equality
# tests: it asserts the five names ARE the one rule, which is what makes the
# deletion of the other two safe rather than merely convenient.
AGENT_COMMON = load_script("agent_common")
SUBAGENT = load_script("subagent_gate")
BOOTSTRAP_DECL = load_script("bootstrap")
CHECK_PRIVACY = load_script("check_privacy")
# The shipped shared-helper package the five names now resolve to. Imported as
# a package (not via `load_script`, which loads a single `scripts/*.py`), and
# `scripts/` is already on sys.path by then — `load_script` puts it there.
import kitlib.config as KITCONFIG  # noqa: E402  (after the loads above)

# (file contents, the declared line every None-sentinel reader returns).
# `want` is what bootstrap/check_privacy/check_trajectory's `_first_declared_line`
# and agent_common.read_declared(path, None) all return; None means "nothing
# declared" (comments-only, blank, or absent), not "the file holds empty text".
_DECLARED_LINE_CASES = [
    ("comments-only", "# nothing here\n# still nothing\n", None),
    ("blank", "", None),
    ("leading-whitespace", "   deny\n", "deny"),
    ("mixed-case-value", "# a leading comment\nDeNy\n", "DeNy"),
    ("trailing-whitespace", "off   \n", "off"),
]


def test_the_five_declared_line_names_are_one_function(tmp_path):
    """Implements: TC-176"""
    # The deletion's warrant: the three `_first_declared_line` copies and
    # agent_common.read_declared are no longer copies at all, so nothing can
    # drift between them. Asserted by IDENTITY, not by value — a value battery
    # over one shared function is the vacuous-agreement shape this file exists
    # to refuse. `is` is the strongest statement available here and the cheapest.
    assert BOOTSTRAP_DECL._first_declared_line is KITCONFIG.first_declared_line
    assert CHECK_PRIVACY._first_declared_line is KITCONFIG.first_declared_line
    assert CT._first_declared_line is KITCONFIG.first_declared_line
    assert AGENT_COMMON.read_declared is KITCONFIG.read_declared
    assert SUBAGENT.read_declared is KITCONFIG.read_declared_lower
    # agent_common's own documented divergence — a caller default rather than a
    # hard-coded None on absence — is the adapter's contract, so it stays pinned
    # by value. This is the one behaviour above that is a CHOICE, not a copy.
    missing = tmp_path / "does-not-exist"
    assert AGENT_COMMON.read_declared(missing, None) is None
    assert AGENT_COMMON.read_declared(missing, "fallback") == "fallback"


def test_the_subagent_copy_diverges_only_where_its_docstring_now_says(tmp_path):
    """Implements: TC-176"""
    # subagent_gate.read_declared's docstring used to call itself "the same
    # declared-policy parse the hooks and agent_loop use" with no further
    # qualification. Measured here: the LINE-SELECTION rule is the same —
    # comments and blank lines are skipped identically — but the RETURN VALUE
    # diverges in TWO ways, not the one the name ("lowercased") advertises:
    #   1. lowercased — deliberate: this module compares the token against a
    #      closed, case-folded vocabulary ("off"/"ask"/"deny").
    #   2. "" instead of None on absent/blank/comments-only — also deliberate:
    #      decide() below documents its own `policy` param as `"" = off`, so
    #      this reader has to hand back "" to compose with that contract.
    # Both are load-bearing (this module's fail-open posture is operator-ruled
    # 2026-08-11 — do NOT "fix" either away), so the docstring was corrected
    # to name divergence 2 rather than leaving the "same parse" claim to imply
    # casing is the only difference.
    for name, text, want in _DECLARED_LINE_CASES:
        path = tmp_path / name
        path.write_text(text, encoding="utf-8")
        expect = "" if want is None else want.lower()
        assert SUBAGENT.read_declared(path) == expect, name
    missing = tmp_path / "does-not-exist"
    assert SUBAGENT.read_declared(missing) == ""  # not None, unlike its siblings
    # And the sentinel is exactly what decide() below needs: "" resolves to
    # the gate's OFF branch, the same branch a bare absent file resolves to.
    assert SUBAGENT.decide("Task", SUBAGENT.read_declared(missing), "")[0] == "allow"


# --- the carrier value cell: WERE COPIES, now ONE HOME (WI-1004) -------------
# migrate_carrier.value_to_cell was the migration's round-trip self-check
# (`compare()` re-derives a cell from the just-written TOML value and diffs it
# against the original CSV cell); spine_carrier.value_to_cell was the READER
# every consumer of the TOML carrier goes through (`rows_from_toml`). The
# equality pin that stood here held them equal on five values and had no `None`
# case, which is where they disagreed: `''` against `'None'`. TOML has no null,
# so the reader never meets `None`; the migration meets it for every absent key.
# Both are deleted and `kitlib.spine.value_to_cell` is the one home, keeping
# `''` (WI-1004). What is pinned now is the value battery, `None` included, and
# that neither former holder keeps a copy.
def test_the_carrier_value_cell_has_one_home_and_reads_none_as_empty():
    """Implements: TC-438"""
    assert not hasattr(MIGRATE, "value_to_cell")
    assert not hasattr(SPINE, "value_to_cell")
    cases = [
        (None, ""),  # an absent key: the disputed input, kept as the empty cell
        ("plain string", "plain string"),
        ("a;b;c", "a;b;c"),  # a string that merely CONTAINS the ref separator
        ([], ""),
        (["a", "b", "c"], "a;b;c"),
        (["a", 2, "c"], "a;2;c"),  # a ref array with a non-str element
        (5, "5"),
    ]
    for value, cell in cases:
        assert KITSPINE.value_to_cell(value) == cell, value

    # The concrete round trip both former docstrings described: a CSV ref cell,
    # converted to a value by cell_to_value and back by the one home, recovers
    # the ORIGINAL cell text, semicolon-joined as the live registries write it.
    original = "a;b;c"
    value = MIGRATE.cell_to_value("SN-Refs", original)
    assert value == ["a", "b", "c"]
    assert KITSPINE.value_to_cell(value) == original

    # Both former callers read through the home. The migration's self-check
    # reports a dropped key as the empty cell it is, not as the text 'None'...
    findings = MIGRATE.compare(
        "x.toml", "need", {"SN-001": {"Title": "kept"}}, "[need.SN-001]\n"
    )
    assert findings == ["x.toml SN-001.Title: 'kept' -> ''"], findings
    # ...and the reader joins a ref array exactly as the migration wrote it.
    rows = SPINE.rows_from_toml(
        '[requirement.SR-001]\nsn_refs = ["SN-001", "SN-002"]\n', "SR-ID"
    )
    assert rows["SR-001"]["SN-Refs"] == "SN-001;SN-002"
    # ...and the need reader writes its cells through the same home.
    (need,) = SPINE.needs_from_text(
        '[need.SN-001]\nneed = "n"\nstakeholders = ["STK-01", "STK-02"]\npriority = 3\n',
        ".toml",
    )
    assert need["stakeholders"] == "STK-01;STK-02"
    assert need["priority"] == "3"


# --- is_example / the ref split / the module key: WERE COPIES, now ONE HOME ----
# TWO MORE EQUALITY TESTS STOOD HERE AND THEY ARE GONE (WI-448 slice 4), for the
# reason the block at the top of this file states: a test asserting a function
# equals itself is VACUOUS, not weaker.
#
#   * `test_is_example_agrees_across_all_three_copies_including_none` pinned
#     `gen_release_checklist.is_example` — the THIRD home, the one left standing
#     when slice 3 consolidated the pair — against `spine_rules`' and
#     `trace_text`'s over a battery that included `None`, because one of the
#     three used to CRASH on it. That copy is now a re-export.
#   * `test_ref_splitting_agrees_across_plan_coverage_and_check_trajectory`
#     pinned the two homes of the multi-ref split that had told each other
#     apart (B10, part-A census 2026-08-13: `plan_coverage`'s copy split on
#     `[;,]` alone, so a whitespace-separated pair in an LLM-authored plan cell
#     read as ONE garbage token). There were SIX homes of that body; all six are
#     now `kitlib.spine.refs`.
#
# `norm_module` had FOUR homes and no pin at all, which is the more interesting
# half. The census could not see the fourth: `trace_text.py` spelled its
# extension tuple `MODULE_EXTS` where `check_trajectory.py` and `gen_arch_map.py`
# spelled it `_MODULE_EXTS`, and the census hashes the body AST including the
# loaded NAME — so a copy that renamed the constant it reads scores as a
# different function. Renaming a local is not drift, but it HID a copy from the
# instrument, which is the same blindness class as the `set`-vs-`tuple` case
# slice 3 recorded.
#
# The identity assertions below are the deletions' warrant; the value batteries
# are the half of the retired tests that was never about sameness.
def test_the_cell_shape_rules_are_one_home():
    """Implements: TC-193"""
    RELEASE = load_script("gen_release_checklist")
    TEXT = load_script("trace_text")
    PC = load_script("plan_coverage")
    PA = load_script("plan_artifacts")
    OKF = load_script("gen_okf")
    SCHED = load_script("schedule")
    AM = load_script("gen_arch_map")

    assert RELEASE.is_example is KITSPINE.is_example

    for mod, name in (
        (CT, "_split_refs"),
        (OKF, "split_refs"),
        (PC, "split_refs"),
        (PA, "_split_tokens"),
        (SCHED, "_split_refs"),
    ):
        assert getattr(mod, name) is KITSPINE.refs, name

    for mod, name in (
        (CT, "_norm_module"),
        (AM, "_norm_module"),
        (TEXT, "norm_module"),
    ):
        assert getattr(mod, name) is KITSPINE.norm_module, name
    for mod in (CT, AM):
        assert mod._MODULE_EXTS is KITSPINE.MODULE_EXTS
    assert TEXT.MODULE_EXTS is KITSPINE.MODULE_EXTS
    # trace.py takes the normalizer BACK from trace_text (WI-464's direction),
    # so the chain is asserted end to end rather than at its first link.
    assert TRACE._norm_module is KITSPINE.norm_module


def test_the_row_vocabulary_is_a_declared_shared_kernel_module():
    """The row vocabulary's component header names CMP-006, and the module is
    declared on the shared-kernel list, its readers spanning every component.

    Implements: TC-193
    """
    import re

    arch_inputs = load_script("arch_inputs")
    arch_seams = load_script("arch_seams")
    rel = "project-trajectory/scripts/kitlib/spine.py"
    assert "scripts/kitlib/spine" in arch_seams.read_kernel_modules(ROOT)
    declared, _findings = arch_inputs.component_headers(ROOT)
    assert declared[rel] == "CMP-006"
    reads = re.compile(
        r"kitlib\.spine\b|from kitlib import spine\b|from \.spine import"
        r"|from \. import spine\b"
    )
    readers = {
        cid
        for path, cid in declared.items()
        if path.endswith(".py")
        and path != rel
        and reads.search((ROOT / path).read_text(encoding="utf-8"))
    }
    assert readers == {"CMP-006", "CMP-007", "CMP-008", "CMP-009"}, readers


def test_the_placeholder_test_and_the_ref_split_answer_by_value():
    # `None` is in here deliberately: one of `is_example`'s three homes crashed
    # on it, and every live call site pre-guards, so the crash was latent.
    assert KITSPINE.is_example("SR-000") is True
    assert KITSPINE.is_example("SR-123") is False
    assert KITSPINE.is_example("") is False
    assert KITSPINE.is_example(None) is False

    # The whitespace cases are the ones B10's drifted copy got wrong.
    assert KITSPINE.refs("SR-001;SR-002") == ["SR-001", "SR-002"]
    assert KITSPINE.refs("SR-001, SR-002") == ["SR-001", "SR-002"]
    assert KITSPINE.refs("SR-001 SR-002") == ["SR-001", "SR-002"]
    assert KITSPINE.refs("SR-001\tSR-002") == ["SR-001", "SR-002"]
    assert KITSPINE.refs("SR-001\nSR-002") == ["SR-001", "SR-002"]
    assert KITSPINE.refs("SR-001;  SR-002 ,SR-003") == ["SR-001", "SR-002", "SR-003"]
    assert KITSPINE.refs("  SR-001  ") == ["SR-001"]
    assert KITSPINE.refs("") == []
    assert KITSPINE.refs(";;") == []
    assert KITSPINE.refs(None) == []


def test_the_module_key_answers_by_value():
    # The three spellings that must collapse to one key: the arch-map short
    # form, an LLR `Module` cell's full repo path, and a package `__init__`.
    n = KITSPINE.norm_module
    assert n("project-trajectory/scripts/check.py") == "scripts/check"
    assert n("scripts/check") == "scripts/check"
    assert n("scripts/check.py") == "scripts/check"
    assert n("scripts\\check.py") == "scripts/check"  # a Windows-authored cell
    assert n("scripts/kitlib/__init__.py") == "scripts/kitlib"
    assert n("  scripts/run.sh  ") == "scripts/run"
    assert n("") == ""
    assert n(None) == ""
    # Every declared extension is stripped, and NOTHING ELSE is: a `.md` tail is
    # part of the name, or a docs path would collide with a module of that name.
    for ext in KITSPINE.MODULE_EXTS:
        assert n("scripts/x" + ext) == "scripts/x", ext
    assert n("docs/status.md") == "docs/status.md"


def test_is_drifted_has_exactly_ONE_home():
    """The F5 predicate-copy sanction does NOT extend to `is_drifted`, and the
    distinction is worth pinning rather than remembering.

    `is_drafted`/`is_planned`/`is_modified`/`is_accepted` are duplicated between
    `trace.py` and `spine_rules.py` on purpose: each reads ONE cell, each script
    stays independently copyable, and the tests above pin the copies equal by
    value. `is_drifted` is a different animal — it joins a live registry against
    a snapshot tree through the carrier resolver and the §A5.1 cell split, so a
    second copy would not be a five-line duplicate, it would be a second opinion
    about what "the accepted text" is. Two answers to that question is the
    failure the whole `last_accepted` mechanism exists to prevent.

    So: exactly one definition, in `baseline_snapshot.py`, and every consumer
    imports it."""
    import ast

    homes = []
    for path in sorted((KIT / "scripts").glob("*.py")):
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef) and node.name == "is_drifted":
                homes.append(path.name)
    assert homes == ["baseline_snapshot.py"], homes


def test_branch_length_ceiling_mirrors_wi_convert_slug_chars():
    """check_trajectory._SLUG_CHARS_MIRROR is a DELIBERATE copy of
    wi_convert.SLUG_CHARS (2026-08-16b adversarial round, F3): the checker is
    stdlib-pure and importing wi_convert just to read a number would mint a new
    cross-component seam. This pin is what makes the duplication drift-DETECTABLE
    rather than drift-representable — if SLUG_CHARS moves, this fails and both
    homes move together."""
    ct = load_script("check_trajectory")
    wc = load_script("wi_convert")
    assert ct._SLUG_CHARS_MIRROR == wc.SLUG_CHARS


# --- WI-821: the burn-down of the census's last groups and the named near-copies
# Each shared step below took ONE home and its former copies call it. The
# identity assertions are the deletions' warrant; the value batteries pin what
# the shared step DOES, so a later edit to the home is checked by value rather
# than by sameness (the `_sn_fields` lesson above).
import ast  # noqa: E402
import inspect  # noqa: E402

import kitlib.ladder as KITLADDER  # noqa: E402
import kitlib.registry as KITREGISTRY  # noqa: E402
import kitlib.station as KITSTATION  # noqa: E402


def test_the_toml_text_read_is_one_home():
    """Implements: TC-176"""
    for mod in (load_script("agent_policy"), AGENT_COMMON):
        assert mod.read_toml_text is KITCONFIG.read_toml_text, mod.__name__
    assert not hasattr(KITSPINE, "_toml_tables")
    assert KITCONFIG.read_toml_text('a = 1\n[t]\nb = "x"\n') == {
        "a": 1,
        "t": {"b": "x"},
    }
    for bad in ("a =", "[t\n", "a = 1\na = 2\n"):
        assert KITCONFIG.read_toml_text(bad) is None, bad
    # The station's frontmatter read rides it: a malformed block is None, and a
    # well-formed one parses.
    assert KITSTATION.read_toml_block("+++\na =\n+++\n") is None
    assert KITSTATION.read_toml_block("+++\na = 1\n+++\nbody") == {"a": 1}
    # The needs scrape's TOML arm still reads the tables, and falls back to a
    # text scrape when the text is not TOML.
    toml_needs = '[need.SN-001]\nneed = "x"\n[need.SN-002]\nneed = "y"\n'
    assert KITSPINE.sn_all_ids(toml_needs, ".toml") == {"SN-001", "SN-002"}
    assert KITSPINE.sn_all_ids("SN-004 and SN-005 =", "") == {"SN-004", "SN-005"}


def test_the_list_cell_split_is_one_home():
    frame = load_script("frame_rules")
    assert frame._entries is KITSPINE.seam_endpoints
    split = KITSPINE.seam_endpoints
    assert split(None) == [] and split("") == [] and split(" ; ") == []
    # `;` ALONE: a comma or a space is part of an entry.
    assert split("STK-001; STK-002") == ["STK-001", "STK-002"]
    assert split("external:downstream adopter;a, b") == [
        "external:downstream adopter",
        "a, b",
    ]


DOCSTRING_CASES = '''
def doc_only():
    """d"""
def doc_then_pass():
    """d"""
    pass
def bytes_first():
    b"not a docstring"
def string_second():
    pass
    "late"
'''


def test_the_leading_docstring_test_is_the_stdlibs():
    """`check_stubs` and the duplication census each carried the same
    four-line docstring predicate. Both now read `ast.get_docstring` (the
    census through the duplicate finder's Python reader, WI-1152), so the
    copies are gone and the two answer by value as before.

    Implements: TC-016, TC-190
    """
    stubs = load_script("check_stubs")
    census = load_script("python_reader", KIT / "scripts" / "duplicates")
    assert not hasattr(stubs, "_is_docstring")
    cases = {n.name: n for n in ast.parse(DOCSTRING_CASES).body}
    assert stubs.stub_kind(cases["doc_only"]) == "docstring-only"
    assert stubs.stub_kind(cases["doc_then_pass"]) == "pass"
    # A bytes literal is not a docstring, so it is the body, not a strip.
    assert stubs.stub_kind(cases["bytes_first"]) is None
    assert len(census._body(cases["doc_then_pass"])) == 1
    assert len(census._body(cases["bytes_first"])) == 1
    # Only the LEADING string is a docstring.
    assert len(census._body(cases["string_second"])) == 2


def _oi(oid, status, **cells):
    return {"OI-ID": oid, "Status": status, **cells}


def test_the_open_items_status_filter_is_one_home():
    """Implements: TC-314"""
    rows = [
        _oi("OI-001", "pending"),
        _oi("OI-000", "pending"),  # the example row
        _oi("OI-002", " Ruled "),
        _oi("XX-003", "pending"),  # not an open-item id
        _oi(" OI-004 ", "PENDING"),
        _oi("OI-005", "deferred"),
    ]
    ids = [oid for oid, _ in KITSPINE.open_items_at(rows, "pending")]
    assert ids == ["OI-001", "OI-004"]
    assert [oid for oid, _ in KITSPINE.open_items_at(rows, "ruled")] == ["OI-002"]
    assert KITSPINE.open_items_at([], "pending") == []
    assert not hasattr(KITSPINE, "_pending_items")
    # Both near-copy readers now call it: neither carries its own id filter.
    for mod, fn in (
        (CT, "acceptance_brief_findings"),
        (TRACE, "ruled_open_item_texts"),
    ):
        src = inspect.getsource(getattr(mod, fn))
        assert "open_items_at" in src and 'endswith("-000")' not in src, fn


def test_the_open_items_readers_answer_by_value(tmp_path):
    """Implements: TC-314"""
    req = tmp_path / "docs" / "requirements"
    req.mkdir(parents=True)
    brief = "Accept the [p]-[DevStg-Reqs] batch: an operator acceptance"
    (req / "open-items.toml").write_text(
        "[open_item.OI-000]\n"
        'status = "pending"\n'
        'one_line = "{0}"\n'
        "[open_item.OI-001]\n"
        'status = "pending"\n'
        'one_line = "{0}"\n'
        "[open_item.OI-002]\n"
        'status = "ruled"\n'
        'one_line = "B = 8 is ruled"\n'.format(brief),
        encoding="utf-8",
        newline="\n",
    )
    briefs = CT.acceptance_brief_findings(tmp_path)
    assert [b.split(":")[0] for b in briefs] == ["OI-001"], briefs
    ruled = TRACE.ruled_open_item_texts(tmp_path)
    assert list(ruled) == ["OI-002"] and "B = 8 is ruled" in ruled["OI-002"]


def test_the_open_items_stage_keeps_duplicate_rows_in_sequence(tmp_path):
    """Two pending rows sharing an id are two rows to the shared step: it
    returns `(id, row)` pairs in row order, never a map that drops the first.
    The brief lint read rows in sequence before WI-821 and still warns on the
    first; the readers that want a by-id map build it, so the last row wins
    there exactly as it did in their own loops.

    Implements: TC-314
    """
    rows = [
        _oi("OI-001", "pending", OneLine="first"),
        _oi("OI-001", "pending", OneLine="second"),
        _oi("OI-002", "ruled", OneLine="r1"),
        _oi("OI-002", "ruled", OneLine="r2"),
    ]
    pairs = KITSPINE.open_items_at(rows, "pending")
    assert [(oid, r["OneLine"]) for oid, r in pairs] == [
        ("OI-001", "first"),
        ("OI-001", "second"),
    ]
    queue = KITSPINE.open_item_queue(
        [{"WI-ID": "WI-001", "Status": "queued", "Predecessors": "OI-001"}], rows
    )
    assert [(c[0]["OneLine"], c[1]) for c in queue["cards"]] == [("second", ["WI-001"])]
    req = tmp_path / "docs" / "requirements"
    req.mkdir(parents=True)
    (req / "open-items.csv").write_text(
        "OI-ID,Status,OneLine\n"
        "OI-001,pending,Accept the [p]-[DevStg-Reqs] batch\n"
        "OI-001,pending,Unrelated decision\n"
        "OI-002,ruled,r1\n"
        "OI-002,ruled,r2\n",
        encoding="utf-8",
        newline="\n",
    )
    briefs = CT.acceptance_brief_findings(tmp_path)
    assert [b.split(":")[0] for b in briefs] == ["OI-001"], briefs
    ruled = TRACE.ruled_open_item_texts(tmp_path)
    assert list(ruled) == ["OI-002"] and "r2" in ruled["OI-002"]


def test_the_brief_lint_reports_a_duplicate_row_in_either_position(tmp_path):
    """Two pending rows sharing an id are both read by the brief lint: the
    link-less acceptance row warns whether it comes first or second, so no
    by-id map that keeps only one of them can hide it.

    Implements: TC-314
    """
    acceptance = "Accept the [p]-[DevStg-Reqs] batch"
    req = tmp_path / "docs" / "requirements"
    req.mkdir(parents=True)
    for first, second in (
        ("Unrelated decision", acceptance),
        (acceptance, "Unrelated decision"),
    ):
        (req / "open-items.csv").write_text(
            f"OI-ID,Status,OneLine\nOI-001,pending,{first}\nOI-001,pending,{second}\n",
            encoding="utf-8",
            newline="\n",
        )
        briefs = CT.acceptance_brief_findings(tmp_path)
        assert [b.split(":")[0] for b in briefs] == ["OI-001"], (first, briefs)


def test_the_one_line_clip_is_one_home():
    clip = KITSPINE.clip_line
    assert clip("  a \n b  ", 10) == "a b"
    assert clip("abcdef", 6) == "abcdef"
    assert clip("abcdefg", 6) == "abcde…"
    # Each caller keeps its own reading of a missing value: the copies differed
    # there, and the shared step takes text so neither had to move.
    hats, intake = load_script("hats"), load_script("intake")
    assert hats._clip(None, 10) == ""
    assert intake._clip(None, 10) == "None"
    assert CT._clip_title(None) == ""
    assert CT._clip_title("x" * 200) == "x" * (CT._TITLE_CLIP - 1) + "…"
    for mod, fn in ((hats, "_clip"), (intake, "_clip"), (CT, "_clip_title")):
        assert "clip_line" in inspect.getsource(getattr(mod, fn)), fn


PLAN = """\
Intro | not a table header

| Plan-WI | Title | Covers | Interfaces | Predecessors |
|---|---|---|---|---|
| P1 | First | SR-001 | IF-001 | |
|  | (no id) | | | |
| P2 | Second | SR-002 | | P1 |

| Plan-WI | Title |
|---|---|
| P9 | a second table is not read |
"""


def test_the_plan_table_walk_is_one_home():
    """Implements: TC-176"""
    pc, pa = load_script("plan_coverage"), load_script("plan_artifacts")
    rows = KITREGISTRY.plan_table_rows(PLAN)
    assert [r["plan-wi"] for r in rows] == ["P1", "P2"]
    assert rows[1]["predecessors"] == "P1"
    assert KITREGISTRY.plan_table_rows("no table here") == []
    full, filed = pc.parse_plan(PLAN), pa.parse_plan_wis(PLAN)
    # The filer's rows are exactly the coverage rows' id/title/predecessors.
    assert filed == [{k: r[k] for k in ("id", "title", "predecessors")} for r in full]
    assert full[0]["covers"] == "SR-001" and full[0]["tier"] == ""
    for mod, fn in ((pc, "parse_plan"), (pa, "parse_plan_wis")):
        assert "plan_table_rows" in inspect.getsource(getattr(mod, fn)), fn
    assert not hasattr(pc, "_cells") and not hasattr(pc, "_plan_header")


def test_the_git_read_answers_no_value_on_any_failure(tmp_path, monkeypatch):
    """The shared package's best-effort git read answers no value, never an
    exception, on any failure: a command git refuses, a directory that does not
    exist, and git itself missing; the caller decides what that means.

    Implements: TC-176
    """
    import kitlib.git as KITGIT

    assert KITGIT.git_out(ROOT, ["rev-parse", "--verify", "HEAD"])
    assert (
        KITGIT.git_out(ROOT, ["rev-parse", "--verify", "refs/heads/no/such/ref"])
        is None
    )
    assert KITGIT.git_out(tmp_path / "absent", ["rev-parse", "HEAD"]) is None

    def no_git(*_args, **_kwargs):
        raise FileNotFoundError("git")

    monkeypatch.setattr(KITGIT.subprocess, "run", no_git)
    assert KITGIT.git_out(ROOT, ["rev-parse", "HEAD"]) is None


def test_the_scope_cell_reader_admits_a_list_of_plain_tokens_alone():
    """The one raw scope-cell reader: an absent cell reads empty, a TOML list of
    non-empty, semicolon-free strings reads trimmed, and every other shape is
    refused, never coerced.

    Implements: TC-176
    """
    read = KITREGISTRY.adjudicates_tokens
    assert read({}, "w") == []
    assert read({"adjudicates": [" SR-001 ", "first-acceptance:SR-002"]}, "w") == [
        "SR-001",
        "first-acceptance:SR-002",
    ]
    for bad in (["SR-001", " "], ["SR-001; SR-002"], "SR-001", {"SR-001": "x"}, [1]):
        with pytest.raises(ValueError, match="adjudicates"):
            read({"adjudicates": bad}, "w")


def test_the_shared_package_is_themed_and_holds_its_readers_alone():
    """The package is themed modules, no generic common file, and is the one
    home of the readers it took over: no script outside it defines the
    declared-line reader or its adapters, the spec-folder reader, the git read
    or the scope-cell reader.

    Implements: TC-176
    """
    package = KIT / "scripts" / "kitlib"
    stems = {p.stem for p in package.glob("*.py")}
    assert not stems & {"common", "util", "utils", "helpers", "misc", "shared"}, stems
    homed = {
        "first_declared_line",
        "read_declared",
        "read_declared_lower",
        "read_spec_rows",
        "parse_spec_row",
        "parse_spec_frontmatter",
        "git_out",
        "adjudicates_tokens",
    }
    copies = []
    for path in sorted((KIT / "scripts").rglob("*.py")):
        if package in path.parents or "__pycache__" in path.parts:
            continue
        tree = ast.parse(path.read_text(encoding="utf-8"))
        copies += [
            (path.name, node.name)
            for node in tree.body
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
            and node.name in homed
        ]
    assert copies == [], copies


def test_the_if_citation_sweep_is_the_shared_engine():
    text = load_script("trace_text")
    ifs = [
        {"IF-ID": "IF-101", "Notes": "Minted 2026-08-15.", "Rationale": "plain"},
        {"IF-ID": "IF-000", "Notes": "Minted 2026-08-15."},
    ]
    assert TRACE.if_note_advisories(ifs) == text.cite_advisories(
        [(ifs, ("IF", "IF-ID", TRACE.IF_REASON_CELLS))], (), TRACE.IF_CITE_MESSAGE
    )
    assert len(TRACE.if_note_advisories(ifs)) == 1
    assert set(TRACE.IF_REASON_CELLS) <= text.REASON_CELLS


def test_the_if_citation_advisory_keeps_its_own_wording():
    """The IF sweep runs on the shared engine but its sentence is the IF
    copy's, verbatim: a seam, not the system, and a closing period. A filter
    matching the former phrase must keep matching (WI-821, D-002).

    Implements: TC-126
    """
    ifs = [{"IF-ID": "IF-101", "Notes": "Minted 2026-08-15."}]
    assert TRACE.if_note_advisories(ifs) == [
        "IF IF-101 Notes carries a citation frame (edit-history stamp 'Minted 2026-08-15') "
        "— a "
        "living cell states the seam and its standing reason, never its own "
        "history: drop the frame, KEEP the reason as prose that stands alone, "
        "and move the account to the log (process.md §3; warn-only, never the "
        "exit code)."
    ]
    # The spine and off-spine tiers keep the engine's own sentence, unchanged.
    text = load_script("trace_text")
    [spine] = text.cite_advisories([(ifs, ("SR", "IF-ID", ("Notes",)))])
    assert spine.startswith("SR IF-101 Notes carries a citation frame (")
    assert "states the system and its" in spine and spine.endswith("exit code)")


def test_the_fragment_link_rebase_is_the_spec_moves():
    """Implements: TC-130, TC-139"""
    ts, sm = load_script("trunk_step"), load_script("spec_move")
    text = (
        "[a](../plans/x.md) [b](#here) [c](https://e.org/p) [d](/abs.md) "
        "[e](sibling.md#s) [f](../log.md)"
    )
    want = (
        "[a](plans/x.md) [b](#here) [c](https://e.org/p) [d](/abs.md) "
        "[e](log.d/sibling.md#s) [f](log.md)"
    )
    assert ts.rebase_links(text) == want
    assert ts.rebase_links(text) == sm.expected_rebase(text, "docs/log.d", "docs")
    assert not hasattr(ts, "rebased_link_target")


def test_the_reference_doc_argv_differs_only_by_its_doc(tmp_path):
    """Implements: TC-060"""
    ts = load_script("trunk_step")
    steps = {step[0]: step[2] for step in ts.REGEN_STEPS}
    cli = steps["cli-reference"](tmp_path)
    contracts = steps["interface-reference"](tmp_path)
    assert cli[-2:] == ["--cli-doc", ts.CLI_REFERENCE_REL]
    assert contracts[-2:] == ["--contracts-doc", ts.INTERFACE_REFERENCE_REL]
    assert cli[:-2] == contracts[:-2]
    assert cli[1].endswith("gen_arch_map.py") and cli[4:6] == ["--src", "src"]


def test_the_two_held_status_predicates_agree_by_value(tmp_path):
    """DUPLICATED POLICY, KEPT DELIBERATELY (the duplicated-stage research,
    docs/plans/2026-09-28-duplicated-stage-detection.md §7 and its appendix's
    M0 sample): `operator_accepts` states the WRITER-side contract and
    `operator_accepts_spine` the READER-side one, two contracts that today share
    one body. This file's rule licenses a second copy of a decision only with
    a behavioural pin, so they are held equal BY VALUE over every registry
    spelling at every dial. A deliberate divergence edits this pin.

    Implements: TC-151
    """
    registries = [
        "docs/requirements/system-requirements",
        "docs/requirements/low-level-requirements.toml",
        "docs/test/test-cases.csv",
        "docs/requirements/stakeholder-needs",
        "interfaces",
        "external",
        "components",
        "assets",
        "",
        None,
    ]
    seen = set()
    for dial in KITLADDER.STAGE_ORDER:
        docs = tmp_path / dial / "docs"
        docs.mkdir(parents=True)
        (docs / "process.toml").write_text(
            '[authority]\noperator_accepts_through = "{}"\n'.format(dial),
            encoding="utf-8",
        )
        for registry in registries:
            writer = AGENT_COMMON.operator_accepts(docs, registry)
            reader = AGENT_COMMON.operator_accepts_spine(docs, registry)
            assert writer == reader, (dial, registry, writer, reader)
            seen.add((registry, writer))
    # Not vacuous: the dial moves the answer for a mapped registry, and an
    # unmapped one stays held at every dial.
    srs = "docs/requirements/system-requirements"
    assert {(srs, True), (srs, False)} <= seen
    assert ("assets", False) not in seen
