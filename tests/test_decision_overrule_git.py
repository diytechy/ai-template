"""An overrule is acted on in the same commit, on real repositories (WI-818).

Split verbatim out of `test_decision_overrule.py` (WI-1039): every case here
builds a real git repository and drives the ruling-sync step over HEAD and
the staged tree, the merge slot over a lane commit, or `check.py
--ruling-sync` as a subprocess, or probes git's own ref-name rule, so the
module is in `tests/conftest.py` `SLOW_MODULES` and runs at slice/phase close
and in CI. Its in-process pin is `test_decision_overrule.py` (the owed
citations' order, the citation reader, and the migrator), whose builders this
module imports.
"""

import string
import subprocess

import pytest
from conftest import SCRIPTS, run_py
from test_decision_overrule import (
    CITE,
    DELIMITER,
    GIT_REFUSED,
    NON_ASCII,
    RECORD,
    SEPARATOR,
    _base,
    _commit,
    _entry,
    _git,
    _index_only,
    _record,
    _spec,
    _specs,
    ar,
    decisions,
    integrate,
)


def test_an_overrule_with_no_citing_row_is_refused_at_the_commit(tmp_path):
    """Implements: TC-319"""
    root = _base(tmp_path)
    _record(root, "overruled")
    _git(root, "add", "-A")
    (line,) = ar.staged_ruling_sync_lines(root)
    assert CITE in line and "overruled" in line
    proc = run_py([SCRIPTS / "check.py", "--ruling-sync"], root)
    assert proc.returncode == 1, proc.stdout + proc.stderr
    assert "FAIL  ruling-sync" in proc.stdout and CITE in proc.stdout


def test_a_citation_in_an_untouched_row_does_not_discharge_it(tmp_path):
    """Implements: TC-319"""
    # The citing row must be filed or amended IN the overrule's commit: a row
    # that already cited the entry, left untouched, is not the act.
    root = _base(tmp_path)
    _spec(root, "WI-052", "Revisit {}.".format(CITE))
    _commit(root, "an earlier citation")
    _record(root, "overruled")
    _git(root, "add", "-A")
    (line,) = ar.staged_ruling_sync_lines(root)
    assert CITE in line


def test_an_overrule_filed_with_a_new_citing_row_passes(tmp_path):
    """Implements: TC-319"""
    root = _base(tmp_path)
    _record(root, "overruled")
    _spec(root, "WI-060", "Restore the export flag ({}).".format(CITE))
    _git(root, "add", "-A")
    assert ar.staged_ruling_sync_lines(root) == []
    proc = run_py([SCRIPTS / "check.py", "--ruling-sync"], root)
    assert proc.returncode == 0, proc.stdout + proc.stderr


def test_an_overrule_amending_its_queued_row_passes_with_nothing_minted(tmp_path):
    """Implements: TC-319"""
    root = _base(tmp_path)
    before = _specs(root)
    _record(root, "overruled")
    _spec(root, "WI-051", "The export flag is kept, per {}.".format(CITE))
    _git(root, "add", "-A")
    assert ar.staged_ruling_sync_lines(root) == []
    assert _specs(root) == before  # amended in place: no row minted


def test_an_active_row_counts_and_a_terminal_one_does_not(tmp_path):
    """Implements: TC-319"""
    root = _base(tmp_path)
    _record(root, "overruled")
    _spec(root, "WI-061", "Undo {}.".format(CITE), where="active/wi-061")
    _git(root, "add", "-A")
    assert ar.staged_ruling_sync_lines(root) == []
    _git(root, "reset", "-q", "--hard")
    _git(root, "clean", "-qfd")
    _record(root, "overruled")
    path = root / "docs/archive/work/complete/WI-062-row.md"
    path.parent.mkdir(parents=True)
    path.write_text("Undo {}.\n".format(CITE), encoding="utf-8")
    _git(root, "add", "-A")
    assert len(ar.staged_ruling_sync_lines(root)) == 1


def test_a_citation_of_another_entry_does_not_match(tmp_path):
    """Implements: TC-319, TC-293"""
    root = _base(tmp_path)
    _record(root, "overruled")
    _spec(root, "WI-051", "See {}0 and {}.".format(CITE, RECORD + "#D-001"))
    _git(root, "add", "-A")
    (line,) = ar.staged_ruling_sync_lines(root)
    assert CITE in line


def test_an_entry_already_overruled_owes_nothing_again(tmp_path):
    """Implements: TC-319, TC-293"""
    root = _base(tmp_path)
    _record(root, "overruled")
    _spec(root, "WI-051", "Kept, per {}.".format(CITE))
    _commit(root, "overrule with its row")
    path = root / RECORD
    path.write_text(path.read_text() + "# an unrelated edit\n", encoding="utf-8")
    _git(root, "add", "-A")
    assert ar.staged_ruling_sync_lines(root) == []


def test_a_no_verify_overrule_is_refused_at_the_merge_slot(tmp_path):
    """Implements: TC-319"""
    root = _base(tmp_path)
    _git(root, "checkout", "-q", "-b", "wi-070")
    _record(root, "overruled")
    bad = _commit(root, "overrule without a row")  # --no-verify
    _git(root, "checkout", "-q", "main")
    refusal = integrate._ruling_sync_refusal(root, "wi-070")
    assert refusal is not None and bad[:10] in refusal
    assert CITE in refusal and "nothing was merged" in refusal
    # A later commit that files the row does not repair it: each commit is
    # judged against its own parent.
    _git(root, "checkout", "-q", "wi-070")
    _spec(root, "WI-051", "Kept, per {}.".format(CITE))
    _commit(root, "amend the row afterwards")
    _git(root, "checkout", "-q", "main")
    assert integrate._ruling_sync_refusal(root, "wi-070") is not None
    # A lane whose overrule commit carries the amendment lands.
    _git(root, "checkout", "-q", "-b", "wi-071")
    _record(root, "overruled")
    _spec(root, "WI-051", "Kept, per {}.".format(CITE))
    _commit(root, "overrule with the row")
    _git(root, "checkout", "-q", "main")
    assert integrate._ruling_sync_refusal(root, "wi-071") is None


def test_a_record_that_does_not_parse_is_refused_at_the_commit_and_the_merge_slot(
    tmp_path,
):
    """Implements: TC-319, TC-293"""
    # Fail closed (operator rule: no degenerate path): an overrule behind a syntax
    # error is unreadable, never "no overrule". Both admission points refuse,
    # naming the record and the parse error, and a later commit that repairs
    # the syntax while dropping the verdict does not launder the lane.
    root = _base(tmp_path)
    _git(root, "checkout", "-q", "-b", "wi-072")
    _record(root, "overruled")
    path = root / RECORD
    path.write_text(path.read_text() + "broken = [\n", encoding="utf-8")
    _git(root, "add", "-A")
    (line,) = ar.staged_ruling_sync_lines(root)
    assert RECORD in line and "does not parse" in line
    bad = _commit(root, "overrule behind a syntax error")  # --no-verify
    _record(root)
    _commit(root, "repair the syntax, drop the verdict")
    _git(root, "checkout", "-q", "main")
    refusal = integrate._ruling_sync_refusal(root, "wi-072")
    assert refusal is not None and bad[:10] in refusal and RECORD in refusal


def test_a_repair_of_an_unparseable_parent_owes_every_overrule_it_shows(tmp_path):
    """Implements: TC-319, TC-293"""
    # The parent side unreadable reads as overruling nothing, so the commit
    # that makes the record readable owes the work for each overrule in it.
    root = _base(tmp_path)
    path = root / RECORD
    path.write_text(path.read_text() + "broken = [\n", encoding="utf-8")
    _commit(root, "a record broken before this rule")
    _record(root, "overruled")
    _git(root, "add", "-A")
    (line,) = ar.staged_ruling_sync_lines(root)
    assert CITE in line and "overruled" in line


def test_an_overrule_beside_the_retired_key_still_owes_its_work(tmp_path):
    """Implements: TC-319"""
    # The surface reads such an entry as not yet seen, but the coupling reads
    # the `operator` key as written: a stale key never lets an overrule skip it.
    root = _base(tmp_path)
    _record(root, "overruled")
    path = root / RECORD
    path.write_text(path.read_text() + "reviewed = true\n", encoding="utf-8")
    _git(root, "add", "-A")
    (line,) = ar.staged_ruling_sync_lines(root)
    assert CITE in line


def test_an_unparseable_record_beside_a_cited_overrule_is_still_refused(tmp_path):
    """Implements: TC-319"""
    # A parse refusal is never dropped because the same commit's owed
    # overrules are all cited, and it comes before any missing-citer line.
    root = _base(tmp_path)
    _record(root, "overruled")
    broken = root / "docs/decisions/wi-090.toml"
    broken.write_text("high_risk = [\n", encoding="utf-8", newline="\n")
    _spec(root, "WI-051", "Kept, per {}.".format(CITE))
    _git(root, "add", "-A")
    (parse,) = ar.staged_ruling_sync_lines(root)
    assert parse.startswith("docs/decisions/wi-090.toml ") and "does not parse" in parse
    _spec(root, "WI-051", "The export flag is dropped.")
    _git(root, "add", "-A")
    assert ar.staged_ruling_sync_lines(root) == [
        parse,
        "{} is overruled by this commit, and no queued or active work item it "
        "files or amends cites it: the overrule's commit files a work item, or "
        "amends the queued one the decision was scoped to, citing {}".format(
            CITE, CITE
        ),
    ]


def test_an_example_spec_does_not_discharge_an_overrule(tmp_path):
    """Implements: TC-319"""
    # The `-000` example is never a work item, so its citation acts on nothing.
    root = _base(tmp_path)
    _record(root, "overruled")
    _spec(root, "WI-000", "Kept, per {}.".format(CITE), slug="example")
    _git(root, "add", "-A")
    assert "WI-000-example.md" in _specs(root)
    (line,) = ar.staged_ruling_sync_lines(root)
    assert line.startswith(CITE + " is overruled"), line


def test_a_record_new_in_the_commit_owes_every_overrule_it_carries(tmp_path):
    """Implements: TC-319"""
    # The parent tree lacks the record: its side reads as absent (no prior
    # overrule), never as unreadable, so each overrule it carries is owed.
    root = _base(tmp_path)
    rel = "docs/decisions/wi-080.toml"
    _record(root, "overruled", rel=rel)
    _git(root, "add", "-A")
    (line,) = ar.staged_ruling_sync_lines(root)
    assert line.startswith(rel + "#D-002 is overruled"), line


@pytest.mark.parametrize("broken", [False, True])
def test_a_record_path_git_would_quote_is_still_judged(tmp_path, broken):
    """Implements: TC-319"""
    # core.quotePath (git's default) quotes and escapes a non-ASCII path in
    # plain `--name-only` output; the sync reads paths NUL-delimited, so such
    # a record is judged like any other at the commit and at the merge slot.
    rel = decisions.record_path("owner-é")
    root = _base(tmp_path)
    _git(root, "config", "core.quotePath", "true")
    _git(root, "checkout", "-q", "-b", "wi-073")
    _record(root, "overruled", rel=rel)
    if broken:
        path = root / rel
        path.write_text(path.read_text(encoding="utf-8") + "broken = [\n", "utf-8")
    _git(root, "add", "-A")
    (line,) = ar.staged_ruling_sync_lines(root)
    assert rel in line
    assert ("does not parse" in line) if broken else (rel + "#D-002" in line)
    bad = _commit(root, "overrule of a quoted record, no citing work")
    _git(root, "checkout", "-q", "main")
    refusal = integrate._ruling_sync_refusal(root, "wi-073")
    assert refusal is not None and bad[:10] in refusal and rel in refusal


def test_a_citing_spec_path_git_would_quote_discharges_the_overrule(tmp_path):
    """Implements: TC-319"""
    root = _base(tmp_path)
    _git(root, "config", "core.quotePath", "true")
    _record(root, "overruled")
    _spec(root, "WI-052", "Keep the flag, per {}.".format(CITE), slug="ré")
    _git(root, "add", "-A")
    assert ar.staged_ruling_sync_lines(root) == []


@pytest.mark.parametrize(
    "run",
    [
        "owner+cleanup",
        "owner@cleanup",
        "operator-cleanup",
        "feat/x.y_z",
        "ré",
        "owner\u00a0cleanup",
    ],
)
def test_the_citation_reads_every_run_name_the_record_path_writes(tmp_path, run):
    """Implements: TC-319, TC-293"""
    # One alphabet: whatever `record_path` keeps of a valid branch name, the
    # citation reader matches, so the exact generated citation discharges.
    rel = decisions.record_path(run)
    cite = decisions.citation(rel, "D-002")
    assert decisions.citations("Per `{}`, kept.".format(cite)) == {cite}
    root = _base(tmp_path)
    _git(root, "checkout", "-q", "-b", "wi-074")
    _record(root, "overruled", rel=rel)
    _spec(root, "WI-051", "Keep the flag, per {}.".format(cite))
    _git(root, "add", "-A")
    assert ar.staged_ruling_sync_lines(root) == []
    _commit(root, "overrule with its citing work")
    _git(root, "checkout", "-q", "main")
    assert integrate._ruling_sync_refusal(root, "wi-074") is None


def test_the_run_name_alphabet_is_what_git_refuses_plus_two_delimiters():
    """Implements: TC-319, TC-293"""
    # Pinned against git itself for every ASCII punctuation mark, the space,
    # DEL, three controls and whitespace Unicode adds (which git permits), so
    # the set is git's, matched ASCII-only, and never a guess. Only `/` is
    # rewritten; `#` and what git refuses raise, and every other character is
    # kept, so no two names a record can carry share a file by rewriting.
    probed = list(string.punctuation) + [" ", "\x7f", "\x01", "\t", "\n"]
    for ch in probed + NON_ASCII:
        proc = subprocess.run(
            ["git", "check-ref-format", "--branch", "a" + ch + "b"],
            capture_output=True,
        )
        assert (proc.returncode != 0) == (ch in GIT_REFUSED), repr(ch)
    for ch in [chr(c) for c in range(0x80)] + NON_ASCII:
        run = "a" + ch + "b"
        if ch == SEPARATOR:
            assert decisions.record_path(run) == "docs/decisions/a-b.toml"
        elif ch in GIT_REFUSED | {DELIMITER}:
            with pytest.raises(ValueError):
                decisions.record_path(run)
        else:
            want = "docs/decisions/{}.toml".format(run)
            assert decisions.record_path(run) == want, repr(ch)


def test_a_run_name_carrying_the_citation_delimiter_has_no_record(tmp_path):
    """Implements: TC-319, TC-293"""
    # `operator#cleanup` and `owner.toml#D-002` are valid branches. No record is
    # named by either: `#` is refused, never folded into `operator-cleanup`'s file.
    for run in ("operator#cleanup", "owner.toml#D-002"):
        with pytest.raises(ValueError, match="'#'"):
            decisions.record_path(run)
    assert (
        decisions.record_path("operator-cleanup")
        == "docs/decisions/operator-cleanup.toml"
    )
    # One parse: a spec citing `owner.toml#D-002` discharges that entry and
    # no other record's D-002.
    cite = decisions.record_path("owner") + "#D-002"
    root = _base(tmp_path)
    _record(root, "overruled")
    _record(root, "overruled", rel=decisions.record_path("owner"))
    _spec(root, "WI-051", "Keep the flag, per `{}`.".format(cite))
    _git(root, "add", "-A")
    (line,) = ar.staged_ruling_sync_lines(root)
    assert line.startswith(CITE + " is overruled"), line


def test_a_record_path_that_is_not_utf8_is_refused_never_read_as_absent(tmp_path):
    """Implements: TC-319"""
    # Git keeps a path's raw bytes. Read through a replacing decoder, the path
    # `owner-\xff.toml` came back as another path that no tree lists, so the
    # overrule escaped the sync. The listing is read losslessly, and a path
    # the kit cannot hand back to git as text is refused by name.
    root = _base(tmp_path)
    _git(root, "checkout", "-q", "-b", "wi-076")
    raw = b"docs/decisions/owner-\xff.toml"
    _index_only(root, raw, "high_risk = []\n" + _entry("D-002", "overruled", "U"))
    (listed,) = ar._git_paths(root, ["diff", "--cached", "--name-only"])
    assert listed.encode("utf-8", "surrogateescape") == raw
    (line,) = ar.staged_ruling_sync_lines(root)
    assert "docs/decisions/owner-\\xff.toml" in line and "not UTF-8" in line
    line.encode("utf-8")  # printable on a UTF-8 stream: no lone surrogate
    _git(root, "commit", "-q", "--no-verify", "-m", "raw path overrule")
    (line,) = ar.commit_ruling_sync_lines(root, _git(root, "rev-parse", "HEAD"))
    assert "not UTF-8" in line
    _git(root, "checkout", "-q", "main")
    refusal = integrate._ruling_sync_refusal(root, "wi-076")
    assert refusal is not None and "not UTF-8" in refusal


def test_a_path_that_is_not_utf8_and_never_read_is_not_refused(tmp_path):
    """Implements: TC-319"""
    # The sync reads only the records and specs it judges: a non-UTF-8 path
    # elsewhere in the diff is listed losslessly and left alone.
    root = _base(tmp_path)
    _index_only(root, b"src/caf\xe9.txt", "data\n")
    assert ar.staged_ruling_sync_lines(root) == []
