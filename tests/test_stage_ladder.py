"""The stage ladder's two non-negotiable conditions, and the enforcer that holds
the conversion in place (OI-21, ruled 2026-08-13).

The label carrier was ruled with conditions attached, and both are the kind that
a reviewer cannot hold by reading:

  1. **Ordering operators on a stage/bar value are BANNED.** Every comparison
     routes through a lookup that RAISES on an unknown label. Under the retired
     tags a lexical comparison was *accidentally* correct (`G1 < G2 < G3`
     alphabetizes), which is how `check.py` came to compare gate names as raw
     strings for months; the new labels do not alphabetize, so the same code is
     now wrong — silently, in whichever direction the strings happen to fall.
     `test_no_module_compares_a_ladder_value_lexically` greps for it.
  2. **The sweep lands WITH its enforcer or not at all** — the ruling's own
     words, and the evidence behind them is on the record: the retired `at G1`
     construct regenerated in this repo's own registry within days of an earlier
     sweep. `check_vocab.py` is that enforcer and the rest of this module is its
     acceptance suite.

Also pinned here: the vocabulary duplicated across `spine_rules.py` and
`check.py` under the F5 no-shared-module rule, which nothing else compares.

The acceptance cases that run `check_vocab.py` as a process live in
`test_stage_ladder_driven.py` (WI-1039), in `tests/conftest.py`
`SLOW_MODULES`; the in-process cases here are the family's pin in the smoke
tier.

check_vocab: allow-file — this module's subject is the retired vocabulary, so
it names the tags it bans. (Until WI-1039 the marker rode in the fixture text
of the allow-marker case, which moved to the driven module.)

Implements: TC-163
"""

import re
import subprocess
import sys

import pytest
from conftest import SCRIPTS, load_script

pytestmark = pytest.mark.smoke

dg = load_script("spine_rules")
check = load_script("check")
vocab = load_script("check_vocab")


# --- condition 1: no lexical comparison of a ladder value ----------------------

# A comparison operator with a `DevStg-`/`DevStg-` literal or a known
# ladder-valued expression on either side. Deliberately a GREP and not an AST
# walk: the rule is about what a reader can see in the source, the false-positive
# cost is one noqa-style exemption comment, and an AST rule would silently stop
# covering the shell scripts and templates a later change might add.
_LEXICAL = re.compile(
    r"""
    (?:                                   # a ladder literal, then an operator
      ["'](?:DevStg|DevBar)-\w+["']\s*(?:<=|>=|<|>)
    )
    |
    (?:                                   # an operator, then a ladder literal
      (?:<=|>=|<|>)\s*["'](?:DevStg|DevBar)-\w+["']
    )
    |
    (?:\b(?:max|min|sorted)\(\s*(?:bars|stages|levels|gates)\b(?![^)]*key=))
    """,
    re.VERBOSE,
)

# Lines allowed to trip the grep, each because it is the RULE rather than a
# violation of it. Keyed by the marker the line must carry, not by line number,
# so the exemption survives an edit above it.
_GREP_ALLOW = "ladder-compare: allow"


def _kit_sources():
    # `kitlib/*.py` is in scope too, and that is not housekeeping: WI-498 slice 0
    # moved the ladder ITSELF into that package, so a top-level-only glob would
    # have stopped scanning the very module that defines the values this rule
    # protects — the enforcer must follow the data.
    return sorted(SCRIPTS.glob("*.py")) + sorted((SCRIPTS / "kitlib").glob("*.py"))


def test_no_module_compares_a_ladder_value_lexically():
    offenders = []
    for path in _kit_sources():
        for n, line in enumerate(
            path.read_text(encoding="utf-8", errors="replace").split("\n"), 1
        ):
            if _GREP_ALLOW in line:
                continue
            if _LEXICAL.search(line):
                offenders.append("{}:{}: {}".format(path.name, n, line.strip()))
    assert not offenders, (
        "a ladder value is being ordered lexically — route it through "
        "kitlib.ladder.stage_ord (OI-21 banned ordering operators "
        "on the raw value; the labels do NOT alphabetize, so this is wrong "
        "even where the retired G-tags made it accidentally right):\n  "
        + "\n  ".join(offenders)
    )


def test_the_grep_would_actually_catch_the_thing_it_bans():
    """A guard that cannot fail is not a guard. Prove the pattern fires on the
    exact shapes the ruling names, including the one that USED to be correct."""
    must_catch = [
        'if stage > "DevStg-Reqs":',
        'return bar >= "DevStg-Tests"',
        "top = max(bars)",
        "for g in sorted(gates, reverse=True):",
    ]
    for line in must_catch:
        assert _LEXICAL.search(line), line
    must_not_catch = [
        "assert stage_ord(a) > stage_ord(b)",
        '_LEGACY_BAR_THRESHOLD[STAGE_REQS] = "DevStg-Reqs"',
        "max(bars, key=_CHECKS_STAGES.index)",
        "min(rungs, key=_kitladder.stage_ord)",
    ]
    for line in must_not_catch:
        assert not _LEXICAL.search(line), line


# --- the F5-duplicated vocabulary, pinned equal --------------------------------


def test_check_selects_on_the_SHARED_ladder_and_restates_no_vocabulary():
    """The F5 duplication this test used to police is GONE (WI-498 slice 2).

    `check.py` restated the three bar names because it must stay a wholesale
    drop-in that never imports a SIBLING SCRIPT — and nothing but an equality
    pin stopped its selection vocabulary from drifting away from the value
    `spine_rules.py` writes, a drift that would have presented as "no checks
    defined": a pass that ran nothing. It restates nothing now. Selection keys
    on `kitlib.ladder`, the sanctioned shared package, so the drift became
    UNREPRESENTABLE rather than detected — the WI-448 precedent slice 0 followed.
    What is pinned instead is that the retirement actually happened, because a
    re-introduced private copy would silently restore the hazard."""
    assert check.STAGES == list(dg.STAGE_ORDER) + ["all"]
    for gone in ("BAR_ORDER", "GATES", "bar_ord", "GATE_FILE"):
        assert not hasattr(check, gone), "the bar axis is retired from check.py"
    # AND IT IS RETIRED FROM THE PRODUCER TOO (WI-498 slice 5). `derive_gate.py`
    # became `spine_rules.py` — a pure library of row predicates and the rung
    # fall-through — when `docs/gate` was deleted, so the bar constants this
    # pin used to compare against are gone at BOTH ends rather than one.
    for gone in ("BAR_ORDER", "BAR_NAMES", "RETIRED_BAR_ALIASES", "GATE_FILE"):
        assert not hasattr(dg, gone), "the bar axis is retired from spine_rules"
    for gone in ("main", "compute", "basis_line", "bar_label"):
        assert not hasattr(dg, gone), "spine_rules writes nothing and has no CLI"
    # AND THE RETIRED SPELLINGS ARE NOT READ (D11): no alias table for a stage
    # value, no prior flag that warns, no translated `gates =` list.
    for gone in (
        "RETIRED_STAGE_ALIASES",
        "_resolve_stage_alias",
        "_RETIRED_FLAG",
        "_warn_retired_flag_spelling",
        "_LEGACY_GATES_WARNED",
    ):
        assert not hasattr(check, gone), "check.py reads the current spellings"


def test_selection_is_at_or_above_and_routes_through_the_shared_ordinal():
    """The operator's rule (OI-51) pinned as BEHAVIOR rather than as prose: a step
    runs because the repo is at or above its threshold, `all` is above
    everything without being a rung, and an unknown rung RAISES instead of
    degrading to a default that would silently change which checks run."""
    assert check.at_or_above(dg.STAGE_RELEASE, dg.STAGE_NEEDS)
    assert check.at_or_above(dg.STAGE_IMPL, dg.STAGE_IMPL)
    assert not check.at_or_above(dg.STAGE_ARCH, dg.STAGE_IMPL)
    assert check.at_or_above(check.ALL, dg.STAGE_RELEASE)
    assert check.ALL not in dg.STAGE_ORDER
    with pytest.raises(ValueError):
        check.at_or_above("DevStg-SomethingNew", dg.STAGE_NEEDS)


def test_the_integrate_and_intake_WI_stage_vocabularies_agree_too():
    """The WI `checks_stage` key is read by two modules, each with its own copy of the
    vocabulary (F5 again). A row accepted by one and refused by the other would
    strand a claimed lane.

    RE-ANCHORED AT WI-498 slice 5. The three copies used to be pinned against
    `derive_gate.BAR_ORDER`; the bar axis is deleted, so the anchor is now the
    LADDER itself — the key's three values were always ladder rungs, which is
    exactly why slice 2 could re-key selection without touching them. Pinning
    them as a SUBSET of `STAGE_ORDER` rather than as a list keeps the real
    guarantee (the copies agree, and every value they accept is a real rung)
    without freezing WHICH rungs a WI may name.

    The KEY was spelled `bar:` until the vocabulary migration of 2026-11, the
    last adopter-authored surface carrying the retired word; it is
    `checks_stage` now, and `migrate_vocabulary.py` rewrites the earlier key."""
    intake = load_script("intake")
    integrate = load_script("integrate")
    assert set(intake.WI_CHECKS_STAGES) == set(integrate._CHECKS_STAGES)
    assert set(intake.WI_CHECKS_STAGES) <= set(dg.STAGE_ORDER)
    # A retired tag is not translated (D11): both readers hand it back
    # unchanged, for the mint and the landing to refuse by name.
    for retired in ("g1", "G3", "DevBar-Reqs", "devbar-release"):  # check_vocab: allow
        assert intake.normalize_checks_stage(retired) == retired
        assert integrate._normalize_checks_stage(retired) == retired
    # ...and a correctly-authored value survives BOTH readers unchanged. The
    # retired readers case-folded with `.upper()`, which would have mangled every
    # canonical value into `DEVBAR-REQS` and refused it.
    for name in intake.WI_CHECKS_STAGES:
        assert intake.normalize_checks_stage(name) == name
        assert integrate._normalize_checks_stage(name) == name


# --- condition 2: the enforcer ------------------------------------------------


def _run_vocab(root, *args):
    return subprocess.run(
        [sys.executable, str(SCRIPTS / "check_vocab.py"), "--root", str(root), *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
    )


def test_a_directory_vanishing_mid_walk_does_not_crash_the_scan(tmp_path, monkeypatch):
    """The scan walks the whole tree, and in a lane refresh other check steps
    run beside it: one removed its `pytest-cache-*` directory while the walk was
    inside it, `rglob` raised FileNotFoundError, and the vocabulary step failed
    a refresh that had nothing wrong with it (the unfiltered suite,
    2026-11-20, `test_dispatch`'s end-to-end drive). A directory that is gone
    when the walk reaches it holds nothing to judge, so the scan skips it and
    still judges every file it can read."""
    import os

    (tmp_path / "docs").mkdir()
    (tmp_path / "docs" / "live.md").write_text("The rung is G3.\n", encoding="utf-8")
    gone = tmp_path / "pytest-cache-files-x"
    gone.mkdir()
    (gone / "note.md").write_text("ok\n", encoding="utf-8")
    real_scandir = os.scandir
    reached = []

    def vanishing_scandir(path="."):
        if os.path.basename(os.fspath(path)) == gone.name:
            reached.append(path)
            raise FileNotFoundError(2, "gone mid-walk", os.fspath(path))
        return real_scandir(path)

    monkeypatch.setattr(os, "scandir", vanishing_scandir)
    findings, scanned = vocab.scan(tmp_path)
    # The walk did reach the directory and was refused its listing: a fix that
    # merely skipped cache directories by name would not get here.
    assert reached, "the walk never listed the vanishing directory"
    assert scanned >= 1
    assert any("docs/live.md" in f and "G3" in f for f in findings), findings


@pytest.fixture
def planted(tmp_path):
    """A tiny repo shape with one live authored surface and one of each carve-out
    class, so scope is tested as behaviour rather than asserted from the glob
    list."""
    (tmp_path / "docs" / "archive").mkdir(parents=True)
    (tmp_path / "docs" / "ratify").mkdir(parents=True)
    (tmp_path / "docs" / "work" / "complete").mkdir(parents=True)
    (tmp_path / "docs" / "okf").mkdir(parents=True)
    for rel in (
        "docs/archive/old.md",
        "docs/ratify/2026-01-01-reattest.md",
        "docs/work/complete/WI-001-x.md",
        "docs/okf/k.md",
        "docs/log.md",
        "OPERATOR_SCRATCHPAD.md",
    ):
        (tmp_path / rel).write_text(
            "the repo passed G1 and G2 on 2026-01-01\n", encoding="utf-8"
        )
    return tmp_path


# A retired tag, spelled by parts so this file states none of its own.
_RETIRED = ["G" + n for n in "123"]


def test_a_file_off_the_text_suffixes_is_not_read(tmp_path):
    (tmp_path / "docs").mkdir()
    line = "at {}\n".format(_RETIRED[1])
    (tmp_path / "docs" / "live.md").write_text(line, encoding="utf-8")
    (tmp_path / "docs" / "blob.bin").write_text(line, encoding="utf-8")
    findings, scanned = vocab.scan(tmp_path)
    assert [f.split(":")[0] for f in findings] == ["docs/live.md"], findings
    assert scanned == 1


def test_a_line_naming_several_tags_is_one_finding():
    text = "the repo passed {}, {} and {}\n".format(*_RETIRED)
    (line,) = vocab.findings_for(text, "docs/s.md")
    assert line.startswith("docs/s.md:1: retired vocabulary "), line


def test_the_harness_runs_the_step_at_every_rung_strict_from_impl():
    """The gate harness selects the retired-vocabulary step at every rung and
    adds the strict flag from DevStg-Impl on, at the rung the trajectory
    check's step is promoted at."""
    check = load_script("check")
    ladder = check._kitladder
    for rung in ladder.STAGE_ORDER + [check.ALL]:
        steps = {s[0]: s for s in check.steps(80, "full", rung)}
        _name, _requires, cmd, threshold, _layer = steps["vocabulary"]
        assert threshold == ladder.STAGE_NEEDS, rung
        strict = rung != check.ALL and check.at_or_above(rung, ladder.STAGE_IMPL)
        assert ("--strict" in cmd) is strict, rung
        assert ("--strict" in steps["trajectory"][2]) is strict, rung


def test_every_token_the_regex_MATCHES_has_a_translation_to_offer():
    """`findings_for` indexes `SUGGEST` by the first matched token, so a token the
    regex can match but the table cannot translate is a KeyError — the enforcer
    CRASHING instead of reporting, on the one input it exists to catch.

    This is not hypothetical: WI-498 slice 5 shipped `\\[g[123]\\]` against a
    SUGGEST table holding only `[g1]`/`[g2]`, so any line naming `[g3]` took the
    checker down. There was never a `g3` anchor — `check_trajectory`'s
    `PHASE_ANCHOR_RE` accepts `g[12]` — so the fix narrowed the regex to the real
    vocabulary rather than inventing a translation for a token that never existed.
    Pinned structurally, because the next author to widen the alternation has no
    other way to be told that the table must widen with it."""
    for tag in ("G0", "G1", "G2", "G3", "G-Release", "G-Final"):
        assert tag in vocab.SUGGEST, tag
    for token in ("[g1]", "[g2]", "[reqs]", "[tests]"):
        assert token in vocab.SUGGEST, token
        assert vocab.RETIRED_TAG_RE.search("[4]-" + token), token
    # The token the crash rode in on: matched, untranslatable. Neither now.
    assert not vocab.RETIRED_TAG_RE.search("[4]-[g3]")
    # And the general form — nothing the regex matches may be missing a mapping.
    probe = "G0 G1 G2 G3 G-Release G-Final DevBar-Reqs DevBar-Tests "
    probe += "DevBar-Below DevBar-Release [4]-[g1] [4]-[g2] [4]-[reqs] [4]-[tests]"
    for tag in vocab.RETIRED_TAG_RE.findall(probe):
        assert tag in vocab.SUGGEST, "regex matches {!r} with no SUGGEST".format(tag)
