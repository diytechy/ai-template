"""An overrule is acted on in the same commit, and the retired key migrates
(WI-818; operator direction 2026-10-04).

The commit that sets a delegated-decisions entry `operator = "overruled"` must,
in the same diff, file or amend a queued or active work item whose spec cites
the entry as `docs/decisions/<run>.toml#D-NNN`. It is the ruling sync's
commit-against-its-parent shape (OI-102 Q3) and runs in the same two places:
the pre-commit hook's `ruling-sync` step over HEAD and the staged tree, and
the merge slot over each lane commit against its first parent, so a
`--no-verify` commit is still refused before it lands. Amending the queued row
the decision is scoped to satisfies it: nothing is minted.

The migrator rewrites `reviewed = true` to `operator = "confirmed"` and drops
`reviewed = false`, keeping each note and every other line.

The cases that drive the rule on a real repository (the step, the merge slot,
`check.py --ruling-sync`, git's ref-name rule) live in
`test_decision_overrule_git.py` (WI-1039), in `tests/conftest.py`
`SLOW_MODULES`, which imports the builders below; the in-process cases here
are the family's pin in the smoke tier.
"""

import subprocess
import tomllib

import pytest

from conftest import SCRIPTS, load_script, pin_autocrlf, run_py

pytestmark = pytest.mark.smoke

ar = load_script("landing_rules")
integrate = load_script("integrate")
migrate = load_script("migrate_decisions")
decisions = ar._kitdecisions

RECORD = "docs/decisions/wi-050.toml"
CITE = RECORD + "#D-002"


def _git(root, *args):
    proc = subprocess.run(
        ["git", "-C", str(root), *args], capture_output=True, encoding="utf-8"
    )
    assert proc.returncode == 0, proc.stderr
    return proc.stdout.strip()


def _entry(eid, owner=None, review=""):
    line = "" if owner is None else 'operator = "{}"\n'.format(owner)
    return (
        '[decision.{}]\ndecided = "d"\nalternative = "a"\nreversal_cost = "c"\n'
        'why_not_escalated = "w"\nreview = "{}"\n{}\n'.format(eid, review, line)
    )


def _record(root, d002_operator=None, rel=None):
    path = root / (rel or RECORD)
    path.parent.mkdir(parents=True, exist_ok=True)
    note = "Overruled: keep the flag." if d002_operator == "overruled" else ""
    path.write_text(
        "high_risk = []\n\n{}{}".format(
            _entry("D-001", "confirmed"), _entry("D-002", d002_operator, note)
        ),
        encoding="utf-8",
        newline="\n",
    )


def _spec(root, wid, prose, where="queued", slug="row"):
    path = root / "docs/work" / where / "{}-{}.md".format(wid, slug)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        '+++\nid = "{}"\ntitle = "row"\nsafety_class = "ordinary"\n+++\n\n'
        "## Done-when\n\n- {}\n".format(wid, prose),
        encoding="utf-8",
        newline="\n",
    )
    return path


def _commit(root, msg):
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "--no-verify", "-m", msg)
    return _git(root, "rev-parse", "HEAD")


def _base(tmp_path):
    """A record with D-002 not yet seen, and the queued row it is scoped to."""
    root = tmp_path / "repo"
    root.mkdir()
    _git(root, "init", "-q", "-b", "main")
    pin_autocrlf(root)
    _git(root, "config", "user.email", "t@example.com")
    _git(root, "config", "user.name", "t")
    _git(root, "config", "commit.gpgsign", "false")
    _record(root)
    _spec(root, "WI-051", "The export flag is dropped.")
    _commit(root, "base")
    return root


def _specs(root):
    return sorted(p.name for p in (root / "docs/work").rglob("WI-*.md"))


def test_the_owed_citations_come_in_entry_id_order():
    """Implements: TC-319"""
    # Two entries newly overruled in one record, D-10 written before D-9: the
    # missing-citer lines come in id order, never in text order.
    after = "high_risk = []\n\n{}{}".format(
        _entry("D-10", "overruled", "undo"), _entry("D-9", "overruled", "undo")
    )
    texts = {RECORD: after}
    lines = decisions.overrule_sync_lines(
        [RECORD], lambda rel: None, lambda rel: texts.get(rel)
    )
    assert [ln.split(" ", 1)[0] for ln in lines] == [
        RECORD + "#D-9",
        RECORD + "#D-10",
    ]


def test_the_citation_reader_takes_no_surrounding_prose():
    """Implements: TC-319, TC-293"""
    text = "(see docs/decisions/a+b.toml#D-002), [docs/decisions/c@d.toml#D-3]."
    assert decisions.citations(text) == {
        "docs/decisions/a+b.toml#D-002",
        "docs/decisions/c@d.toml#D-3",
    }
    assert decisions.citations("docs/decisions/a b.toml#D-1") == set()
    assert decisions.citations("docs/decisions/x/y.toml#D-1") == set()


# --- Sol round 3: the run-name alphabet is git's, and paths read losslessly ----

# What git refuses in ANY branch name, one character at a time (git-check-ref-
# format(1): the ASCII control characters and space, DEL, and ~ ^ : ? * [ \).
GIT_REFUSED = {chr(c) for c in range(0x21)} | set("\x7f~^:?*[\\")
# The characters a branch may carry that a record's filename may not keep
# (WI-818 dispute 1): the path's separator, which becomes `-` (a run is one
# file), and the citation's delimiter, which no record name carries.
SEPARATOR, DELIMITER = "/", "#"
NON_ASCII = ["\u0085", " ", " ", "　", "é"]


def _index_only(root, raw, text):
    """Stage `text` at the raw byte path `raw` through git's plumbing, so no
    file of that name is needed on disk."""
    sha = subprocess.run(
        ["git", "-C", str(root), "hash-object", "-w", "--stdin"],
        input=text.encode(),
        capture_output=True,
        check=True,
    ).stdout.strip()
    subprocess.run(
        ["git", "-C", str(root), "update-index", "--add", "-z", "--index-info"],
        input=b"100644 " + sha + b"\t" + raw + b"\0",
        capture_output=True,
        check=True,
    )


FIXTURE = """\
# a record from before WI-818
high_risk = ["D-002"]

[decision.D-001]
decided = "d1"
alternative = "a"
reversal_cost = "c"
why_not_escalated = "w"
review = "Confirmed by the operator, 2026-10-04."
reviewed = true

[decision.D-002]
decided = "d2"
alternative = "a"
reversal_cost = "c"
why_not_escalated = "w"
review = ""
reviewed = false

[decision.D-003]
decided = "d3"
alternative = "a"
reversal_cost = "c"
why_not_escalated = "w"
review = "Looked."
reviewed = "maybe"
"""


def test_the_migrator_rewrites_the_retired_key_keeping_each_note():
    """Implements: TC-320"""
    text, left = decisions.migrate_text(FIXTURE)
    assert left == ["D-003"]  # outside the retired vocabulary: left, still a finding
    assert "reviewed = true" not in text and "reviewed = false" not in text
    assert (
        'review = "Confirmed by the operator, 2026-10-04."\noperator = "confirmed"\n'
        in (text)
    )
    assert text.startswith("# a record from before WI-818\n")
    unseen, overruled, confirmed = decisions.review_queue(text)
    assert [e["id"] for e in unseen] == ["D-002", "D-003"] and confirmed == 1
    assert overruled == []
    (finding,) = decisions.record_findings(text)
    assert finding.startswith("D-003: `reviewed` is retired")
    assert decisions.migrate_text(text) == (text, ["D-003"])  # idempotent


ENTRY = '[decision.D-001]\ndecided = "d"\nalternative = "a"\nreversal_cost = "c"\n'
ENTRY += 'why_not_escalated = "w"\n'


def test_the_migrator_drops_a_retired_line_beside_an_existing_owner():
    """Implements: TC-320"""
    text = 'high_risk = []\n\n{}review = "Undo."\noperator = "overruled"\n'.format(
        ENTRY
    )
    new, left = decisions.migrate_text(text + "reviewed = true\n")
    assert (new, left) == (text, [])


def test_the_migrator_never_rewrites_inside_a_multiline_note():
    """Implements: TC-320"""
    note = '"""\nThe old example was:\nreviewed = true\nKeep this note.\n"""'
    head = "high_risk = []\n\n{}review = {}\n".format(ENTRY, note)
    text = head + "reviewed = true\n"
    new, left = decisions.migrate_text(text)
    assert (new, left) == (head + 'operator = "confirmed"\n', [])
    entry = tomllib.loads(new)["decision"]["D-001"]
    assert entry["review"] == tomllib.loads(text)["decision"]["D-001"]["review"]
    assert entry["operator"] == "confirmed" and "reviewed" not in entry


def test_the_migrator_rewrites_a_multiline_string_verdict_whole():
    """Implements: TC-320"""
    for literal in ('"""\ntrue\n"""', "'''\nyes\n'''"):
        text = 'high_risk = []\n\n{}review = "r"\nreviewed = {}\n# after\n'.format(
            ENTRY, literal
        )
        new, left = decisions.migrate_text(text)
        assert left == []
        assert new.endswith('review = "r"\noperator = "confirmed"\n# after\n'), new
        assert tomllib.loads(new)["decision"]["D-001"]["operator"] == "confirmed"


def test_the_migrator_refuses_what_it_cannot_rewrite_in_place():
    """Implements: TC-320"""
    # An inline-table record carries the retired key where no top-level
    # assignment can be rewritten: the re-parse would differ, so it refuses.
    text = 'high_risk = []\ndecision = { D-001 = { decided = "d", reviewed = true } }\n'
    with pytest.raises(ValueError, match="re-parse"):
        decisions.migrate_text(text)


def test_the_migrator_keeps_a_trailing_comment_on_the_line_it_rewrites():
    """Implements: TC-320"""
    head = 'high_risk = []\n\n{}review = "r"\n'.format(ENTRY)
    note = "# Owner confirmed after discussing the rollback"
    new, left = decisions.migrate_text(head + "  reviewed = true  {}\r\n".format(note))
    assert (new, left) == (head + '  operator = "confirmed"  {}\r\n'.format(note), [])
    new, left = decisions.migrate_text(head + "reviewed = false # Waiting\n")
    assert (new, left) == (head + "# Waiting\n", [])
    new, _ = decisions.migrate_text(head + "reviewed = 'yes' # kept\n")
    assert new == head + 'operator = "confirmed" # kept\n'
    statement = 'reviewed = "a # b" # c\n'  # a `#` inside a string is no comment
    assert decisions._comment_start(statement) == statement.rindex("#")
    new, _ = decisions.migrate_text(head + 'reviewed = """\n# no\ntrue\n""" # kept\n')
    assert (new, _) == (head + 'reviewed = """\n# no\ntrue\n""" # kept\n', ["D-001"])


@pytest.mark.parametrize("nan", ["nan", "+nan", "-nan"])
def test_the_migrator_accepts_a_record_carrying_nan(tmp_path, nan):
    """Implements: TC-320"""
    clean = 'high_risk = []\n\n{}review = "r"\nextra = {}\n'.format(ENTRY, nan)
    assert decisions.record_findings(clean) == []
    assert decisions.migrate_text(clean) == (clean, [])
    old = clean + "reviewed = true\n"
    assert decisions.migrate_text(old) == (clean + 'operator = "confirmed"\n', [])
    folder = tmp_path / "docs/decisions"
    folder.mkdir(parents=True)
    (folder / "clean.toml").write_text(clean, encoding="utf-8")
    assert migrate.main(["--root", str(tmp_path), "--check"]) == 0


def test_the_migrator_cli_rewrites_the_records_and_check_reports_them(tmp_path):
    """Implements: TC-320"""
    folder = tmp_path / "docs/decisions"
    folder.mkdir(parents=True)
    path = folder / "old.toml"
    path.write_text(FIXTURE.replace('"maybe"', "true"), encoding="utf-8")
    proc = run_py([SCRIPTS / "migrate_decisions.py", "--check"], tmp_path)
    assert proc.returncode == 1 and "old.toml" in proc.stdout
    assert "reviewed = true" in path.read_text()  # --check writes nothing
    proc = run_py([SCRIPTS / "migrate_decisions.py"], tmp_path)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "reviewed" not in path.read_text().replace("review =", "")
    assert decisions.record_findings(path.read_text()) == []
    proc = run_py([SCRIPTS / "migrate_decisions.py", "--check"], tmp_path)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert migrate.main(["--root", str(tmp_path), "--check"]) == 0


# --- Dispute 1 ruling: the migrator clauses LLR-304 states and no test held ---

OLD_HEAD = 'high_risk = []\n\n{}review = "r"\n'.format(ENTRY)


def test_the_migrator_reads_a_numeric_retired_value():
    """Implements: TC-320"""
    assert decisions.migrate_text(OLD_HEAD + "reviewed = 1\n") == (
        OLD_HEAD + 'operator = "confirmed"\n',
        [],
    )
    assert decisions.migrate_text(OLD_HEAD + "reviewed = 0\n") == (OLD_HEAD, [])


def test_the_migrator_reads_a_multiline_note_holding_a_lone_quote():
    """Implements: TC-320"""
    # The note's lone `"` must not end the multiline string, or the note's own
    # `reviewed = true` line would read as a statement and be rewritten.
    note = '"""a "quoted\nreviewed = true\n"""'
    head = "high_risk = []\n\n{}review = {}\n".format(ENTRY, note)
    new, left = decisions.migrate_text(head + "reviewed = true\n")
    assert (new, left) == (head + 'operator = "confirmed"\n', [])
    assert tomllib.loads(new)["decision"]["D-001"]["review"] == (
        'a "quoted\nreviewed = true\n'
    )


def test_the_migrator_reads_past_a_comment_holding_a_quote_or_bracket():
    """Implements: TC-320"""
    text = OLD_HEAD + "# the operator's \"call [see\nreviewed = true\n"
    new, left = decisions.migrate_text(text)
    assert (new, left) == (
        OLD_HEAD + '# the operator\'s "call [see\noperator = "confirmed"\n',
        [],
    )


@pytest.mark.parametrize("line", ['"reviewed" = true', "'reviewed' = \"yes\""])
def test_the_migrator_rewrites_a_quoted_retired_key(line):
    """Implements: TC-320"""
    new, left = decisions.migrate_text(OLD_HEAD + line + "\n")
    assert (new, left) == (OLD_HEAD + 'operator = "confirmed"\n', [])


def _records(tmp_path, **texts):
    folder = tmp_path / "docs/decisions"
    folder.mkdir(parents=True)
    for name, text in texts.items():
        (folder / (name + ".toml")).write_bytes(text.encode("utf-8"))
    return folder


def test_the_migrator_cli_keeps_a_records_line_endings(tmp_path):
    """Implements: TC-320"""
    old = (OLD_HEAD + "reviewed = true\n").replace("\n", "\r\n")
    clean = (OLD_HEAD + 'operator = "confirmed"\n').replace("\n", "\r\n")
    folder = _records(tmp_path, old=old, clean=clean)
    assert migrate.main(["--root", str(tmp_path)]) == 0
    assert (folder / "old.toml").read_bytes() == clean.encode("utf-8")
    assert (folder / "clean.toml").read_bytes() == clean.encode("utf-8")


def test_the_migrator_cli_names_what_it_leaves_and_fails_on_an_unparseable_record(
    tmp_path, capsys
):
    """Implements: TC-320"""
    folder = _records(tmp_path, odd=OLD_HEAD + 'reviewed = "maybe"\n')
    assert migrate.main(["--root", str(tmp_path)]) == 0
    out = capsys.readouterr().out
    assert "odd.toml: D-001 keeps a `reviewed` value" in out, out
    broken = "high_risk = [\nreviewed = true\n"
    (folder / "broken.toml").write_bytes(broken.encode("utf-8"))
    assert migrate.main(["--root", str(tmp_path)]) == 1
    out = capsys.readouterr().out
    assert "broken.toml: " in out and "left untouched" in out, out
    assert (folder / "broken.toml").read_bytes() == broken.encode("utf-8")


def test_only_the_migrator_reads_the_retired_vocabulary():
    """Implements: TC-320"""
    # A record still carrying `reviewed = true` reads as not yet seen; only
    # the migration turns that value into the operator's confirmation.
    old = OLD_HEAD + "reviewed = true\n"
    unseen, overruled, confirmed = decisions.review_queue(old)
    assert [e["id"] for e in unseen] == ["D-001"] and confirmed == 0
    assert overruled == []
    new, _left = decisions.migrate_text(old)
    assert decisions.review_queue(new)[2] == 1


def test_the_re_parse_comparison_holds_types_tables_arrays_and_nan():
    """Implements: TC-320"""
    same = decisions._same
    assert same({"a": 1, "b": [1, "x"]}, {"b": [1, "x"], "a": 1})  # key order aside
    assert not same(1, 1.0) and not same(True, 1)  # one type
    assert not same([1, 2], [1]) and not same({"a": 1}, {"a": 1, "b": 2})
    assert same(float("nan"), float("nan")) and not same(float("nan"), 1.0)


def test_the_migrator_rewrites_only_inside_a_decision_table():
    """Implements: TC-320"""
    other = "\n[meta]\nreviewed = true\n"
    text = OLD_HEAD + "reviewed = true\n" + other
    assert decisions.migrate_text(text) == (
        OLD_HEAD + 'operator = "confirmed"\n' + other,
        [],
    )


def test_the_migrator_keeps_a_dropped_lines_comment_at_its_indent():
    """Implements: TC-320"""
    new, left = decisions.migrate_text(OLD_HEAD + "    reviewed = false  # waiting\n")
    assert (new, left) == (OLD_HEAD + "    # waiting\n", [])


def test_the_migrator_cli_visits_the_records_in_path_order(tmp_path, capsys):
    """Implements: TC-320"""
    old = OLD_HEAD + "reviewed = true\n"
    _records(tmp_path, b=old, a=old, c=old)
    assert migrate.main(["--root", str(tmp_path), "--check"]) == 1
    named = [ln.split()[1] for ln in capsys.readouterr().out.splitlines()]
    assert named == ["a.toml", "b.toml", "c.toml"]
