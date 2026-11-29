"""spec_move.py — the link-aware spec-move ritual (WI-393, rehoming WI-288/WI-353).

The ritual under test is ONE INDIVISIBLE OPERATION: move a spec file, redirect
every INBOUND markdown link whose target resolves to the vacated path (WI-288),
and re-relativise the moved file's OWN outbound links against its new directory
(WI-353) — no caller can perform two thirds of it. All four functions lived in
`agent_dispatch.py` and were deleted with it at concurrency-restructure Phase 5
(31ad569d) without being rehomed; WI-391 REVIEW-A (2026-08-01) reproduced both
defects live (a bare `git mv` of a probe spec took the broken-link count from 4
to 8), so these tests restore the ORIGINAL guard shape, including the mutation
twin: the same fixture moved WITHOUT the rebase must FAIL the real check_docs,
so the guard demonstrably reproduces the defect it fixes.

The discipline pinned here is the originals' own: link TEXT untouched and only
the TARGET redirected, `#fragment`s carried, external/protocol-relative/bare-
anchor targets left alone, root-relative targets excused only in the rebase
half, and line endings preserved via `newline=''` so a CRLF checkout is not
silently relaid to LF (the WI-234/WI-337 lesson).

Implements: TC-139
"""

import subprocess

import pytest

from conftest import SCRIPTS, load_script, pin_autocrlf, run_py, skip_without_env_gates

sm = load_script("spec_move")


# --- fixtures -------------------------------------------------------------------


def _spec_with_links(repo):
    """A live spec carrying one link at each depth, an anchor, an absolute path
    and an http URL — the shapes that must be rewritten and the shapes that must
    not (the WI-353 fixture, restored verbatim)."""
    (repo / "docs" / "specs").mkdir(parents=True, exist_ok=True)
    (repo / "docs" / "requirements").mkdir(parents=True, exist_ok=True)
    (repo / "docs" / "log.md").write_text(
        "# Log\n\n## Anchor\n\ntext\n", encoding="utf-8"
    )
    (repo / "docs" / "specs" / "SIBLING.md").write_text("# Sibling\n", encoding="utf-8")
    (repo / "docs" / "requirements" / "work-items.csv").write_text(
        "WI-ID\n", encoding="utf-8"
    )
    (repo / "PROCESS.md").write_text("# Process\n", encoding="utf-8")
    body = (
        "# WI-001\n\n"
        "- same dir: [sib](SIBLING.md)\n"
        "- explicit same dir: [sib2](./SIBLING.md)\n"
        "- one up: [log](../log.md)\n"
        "- one up with anchor: [anchor](../log.md#anchor)\n"
        "- two up: [process](../../PROCESS.md)\n"
        "- sideways: [wis](../requirements/work-items.csv)\n"
        "- external: [ext](https://example.invalid/docs/specs/WI-001.md)\n"
        "- fragment: [frag](#WI-001)\n"
    )
    path = repo / "docs" / "specs" / "WI-001.md"
    path.write_text(body, encoding="utf-8")
    return path


ARCHIVED = "docs/archive/specs/WI-001.2026-01-01.md"


def _archive(repo):
    """The archival move through the REAL indivisible operation."""
    touched, err = sm.move_spec(repo, "docs/specs/WI-001.md", ARCHIVED)
    assert err is None, err
    return touched


# --- the inbound half (WI-288): redirect every link to the vacated path ---------


def test_move_relinks_inbound_links_from_every_depth(tmp_path):
    """Archival must redirect inbound markdown links, or it strands a dangling
    link — the live 2026-07-24 failure, where a train's own docs/log.md entry
    linked the spec it was closing and the break only surfaced on the composed
    tree as a failure check_docs. Resolution is by resolved PATH, so all three
    depths are covered by one rule, and each replacement is re-relativised to
    its own file's directory."""
    repo = tmp_path
    _spec_with_links(repo)
    (repo / "docs" / "reviews").mkdir(parents=True)
    (repo / "docs" / "log.md").write_text(
        "# Log\n\n## Anchor\n\nWI-001 landed, spec [WI-001](specs/WI-001.md) refers.\n"
        "With a fragment too: [anchor](specs/WI-001.md#done-when).\n",
        encoding="utf-8",
    )
    (repo / "docs" / "reviews" / "001-REVIEW-A.md").write_text(
        "Judged against [the spec](../specs/WI-001.md).\n", encoding="utf-8"
    )
    (repo / "README.md").write_text(
        "Root link: [spec](docs/specs/WI-001.md)\n"
        "Untouched: [ext](https://example.com/specs/WI-001.md) [frag](#specs)\n",
        encoding="utf-8",
    )
    _archive(repo)

    log = (repo / "docs" / "log.md").read_text(encoding="utf-8")
    # link TEXT preserved, only the TARGET redirected (the repo convention)
    assert "[WI-001](archive/specs/WI-001.2026-01-01.md)" in log
    assert "[anchor](archive/specs/WI-001.2026-01-01.md#done-when)" in log
    # one level deeper: re-relativised, not copied verbatim
    review = (repo / "docs" / "reviews" / "001-REVIEW-A.md").read_text(encoding="utf-8")
    assert "[the spec](../archive/specs/WI-001.2026-01-01.md)" in review
    # from the repo root the target keeps its docs/ prefix
    readme = (repo / "README.md").read_text(encoding="utf-8")
    assert "[spec](docs/archive/specs/WI-001.2026-01-01.md)" in readme
    # an external URL that merely *contains* the path, and a bare fragment, are
    # left exactly alone
    assert "[ext](https://example.com/specs/WI-001.md)" in readme
    assert "[frag](#specs)" in readme


def test_relink_preserves_crlf_and_skips_unrelated_files(tmp_path):
    """The rewrite must not convert a CRLF checkout to LF (the WI-234 splice
    discipline), and a file with no matching link must not be rewritten at all."""
    repo = tmp_path
    _spec_with_links(repo)
    crlf = repo / "docs" / "crlf.md"
    with crlf.open("w", encoding="utf-8", newline="") as fh:
        fh.write("line one\r\nsee [s](specs/WI-001.md)\r\n")
    other = repo / "docs" / "other.md"
    with other.open("w", encoding="utf-8", newline="") as fh:
        fh.write("nothing here\r\nlinks [x](other.md)\r\n")
    before = other.read_bytes()

    touched = _archive(repo)

    raw = crlf.read_bytes()
    assert b"[s](archive/specs/WI-001.2026-01-01.md)" in raw
    # every newline is still CRLF: strip the CRLFs and no bare LF may remain
    assert b"\r\n" in raw and b"\n" not in raw.replace(b"\r\n", b"")
    assert other.read_bytes() == before  # byte-identical, not rewritten
    assert "docs/crlf.md" in touched
    assert "docs/other.md" not in touched


def test_the_operators_scratchpad_is_never_planned_or_rewritten(tmp_path):
    """The operator-only notes are outside every kit write: a scratchpad linking
    the moved spec keeps its link as typed (stale is the operator's to fix), is
    absent from the plan a bookkeeping commit refuses a dirty path against, and
    is absent from what the ritual reports it touched."""
    repo = tmp_path
    _spec_with_links(repo)
    pad = repo / sm.ac.OPERATOR_ONLY_PATHS[0]
    pad.write_bytes(b"next: [WI-001](docs/specs/WI-001.md)\r\n")
    before = pad.read_bytes()

    planned = sm.planned_writes(repo, [("docs/specs/WI-001.md", ARCHIVED)])
    assert pad.name not in planned
    touched = _archive(repo)

    assert pad.read_bytes() == before
    assert pad.name not in touched


# --- the outbound half (WI-353): rebase the moved file's own links --------------


def test_move_rebases_the_moved_specs_own_links(tmp_path):
    _spec_with_links(tmp_path)
    _archive(tmp_path)
    text = (tmp_path / ARCHIVED).read_text(encoding="utf-8")
    # Each relative link now resolves from one directory deeper.
    assert "](../../specs/SIBLING.md)" in text
    assert "](../../log.md)" in text
    assert "](../../log.md#anchor)" in text, "the #fragment must survive"
    assert "](../../../PROCESS.md)" in text
    assert "](../../requirements/work-items.csv)" in text
    # ...and the shapes that do not depend on the holding directory are untouched.
    assert "](https://example.invalid/docs/specs/WI-001.md)" in text
    assert "](#WI-001)" in text
    # The link TEXT is never touched.
    for label in ("[sib]", "[log]", "[anchor]", "[process]", "[wis]", "[ext]"):
        assert label in text
    # A root-relative target resolves independently of the holding directory, so
    # moving the file cannot break it — excused in the REBASE half only (the
    # inbound half must still consider it: moving the TARGET can break it).
    assert (
        sm._rebased_link_target("/docs/log.md", "docs/specs", "docs/archive/specs")
        is None
    )
    assert sm._resolvable_link("/docs/log.md") is not None


def test_the_rebase_is_a_no_op_when_the_directory_does_not_change(tmp_path):
    path = _spec_with_links(tmp_path)
    before = path.read_text(encoding="utf-8")
    assert (
        sm._rebase_moved_spec_links(
            tmp_path, [("docs/specs/WI-001.md", "docs/specs/WI-001.md")]
        )
        == []
    )
    assert path.read_text(encoding="utf-8") == before


def test_the_rebase_preserves_crlf(tmp_path):
    """The WI-234 splice discipline on the MOVED file itself."""
    (tmp_path / "docs" / "specs").mkdir(parents=True)
    (tmp_path / "docs" / "log.md").write_text("# Log\n", encoding="utf-8")
    crlf = "# WI-001\r\n\r\n[log](../log.md)\r\n"
    with (tmp_path / "docs" / "specs" / "WI-001.md").open(
        "w", encoding="utf-8", newline=""
    ) as fh:
        fh.write(crlf)
    touched, err = sm.move_spec(tmp_path, "docs/specs/WI-001.md", ARCHIVED)
    assert err is None, err
    with (tmp_path / ARCHIVED).open("r", encoding="utf-8", newline="") as fh:
        out = fh.read()
    assert "](../../log.md)" in out
    assert "\r\n" in out, "CRLF was rewritten to LF"
    assert "\n" not in out.replace("\r\n", ""), "a lone LF was introduced"


# --- a link written for the destination (WI-1084) -------------------------------

QUEUED = "docs/work/queued/WI-1-x.md"
COMPLETE = "docs/archive/work/complete/WI-1-x.md"
# Written for the spec's FINAL location: from complete/ these reach docs/plans/,
# from queued/ (one directory shallower) they climb out of docs/ altogether.
_FINAL = (
    "- final: [a](../../../plans/WI-1/plan.md)\n"
    "- final with fragment: [b](../../../plans/WI-1/plan.md#p)\n"
)
# Written for where the spec sits, resolving from both directories, and from
# neither.
_ASIDE = (
    "- source: [c](../../plans/WI-1/plan.md)\n"
    "- source with fragment: [d](../../plans/WI-1/plan.md#p)\n"
    "- both: [e](../../log.md)\n"
    "- neither: [f](../../plans/WI-9/gone.md)\n"
)


def _closing_tree(root, body):
    """A queued spec carrying `body`, the plan its links name, a log linking the
    spec, and an archive log so `../../log.md` resolves from both queued/
    (docs/log.md) and complete/ (docs/archive/log.md)."""
    (root / "docs" / "plans" / "WI-1").mkdir(parents=True)
    (root / "docs" / "plans" / "WI-1" / "plan.md").write_text("# P\n", encoding="utf-8")
    (root / "docs" / "archive").mkdir(parents=True)
    (root / "docs" / "archive" / "log.md").write_text(
        "# Archive log\n", encoding="utf-8"
    )
    (root / "docs" / "log.md").write_text(
        "# Log\n\nsee [the row](work/queued/WI-1-x.md)\n", encoding="utf-8"
    )
    (root / "docs" / "work" / "queued").mkdir(parents=True)
    (root / QUEUED).write_text("# WI-1\n\n" + body, encoding="utf-8")


def _raw(path):
    """A file's text with its line endings as written."""
    with path.open("r", encoding="utf-8", newline="") as fh:
        return fh.read()


def test_a_link_written_for_the_destination_is_left_as_written(tmp_path):
    """WI-1084, the WI-1077 close: a closing session writes its Deliverable
    before the move, naturally for the spec's final location, one directory
    deeper than queued/. Such a link does not resolve from queued/ but does
    from complete/, so the move leaves it as written, fragment and all; it
    used to be rebased one directory deeper still, broken from both places.
    The real link check then finds nothing broken, and the inbound half is
    unchanged: the log's link follows the spec."""
    _closing_tree(tmp_path, _FINAL)
    touched, err = sm.move_spec(tmp_path, QUEUED, COMPLETE)
    assert err is None, err
    text = (tmp_path / COMPLETE).read_text(encoding="utf-8")
    assert "[a](../../../plans/WI-1/plan.md)" in text, text
    assert "[b](../../../plans/WI-1/plan.md#p)" in text, text
    log = (tmp_path / "docs" / "log.md").read_text(encoding="utf-8")
    assert "[the row](archive/work/complete/WI-1-x.md)" in log, log
    proc = run_py([SCRIPTS / "check_docs.py", "--root", tmp_path], cwd=tmp_path)
    assert "0 broken" in proc.stdout + proc.stderr, proc.stdout + proc.stderr


def test_a_link_resolving_from_the_source_or_from_neither_is_rebased_as_today(
    tmp_path,
):
    """WI-1084: only a link that resolves from the destination ALONE is left.
    One resolving from the source is rebased as before, fragment carried; one
    resolving from both is rebased too, because the source is asked first
    (asking the destination first would leave `../../log.md` pointing at
    docs/archive/log.md); one resolving from neither is rebased as before and
    left for the link check to report."""
    _closing_tree(tmp_path, _ASIDE)
    touched, err = sm.move_spec(tmp_path, QUEUED, COMPLETE)
    assert err is None, err
    text = (tmp_path / COMPLETE).read_text(encoding="utf-8")
    assert "[c](../../../plans/WI-1/plan.md)" in text, text
    assert "[d](../../../plans/WI-1/plan.md#p)" in text, text
    assert "[e](../../../log.md)" in text, text
    assert "[f](../../../plans/WI-9/gone.md)" in text, text


def test_the_rebase_oracle_agrees_with_the_move_over_the_same_tree(tmp_path):
    """WI-1084: `expected_rebase`, handed the move's own existence answers
    (`path_resolver` over the tree the move ran on, the vacated source
    counted), returns exactly what the rebase wrote, in each case: the
    destination-only links left, the others rebased, and a self link whose
    old path, read from the new directory, names another existing file.
    Handed none, it is the rule without a tree: no link is left for
    resolving from the destination alone."""
    root = tmp_path / "close"
    _closing_tree(root, _FINAL + _ASIDE)
    source = _raw(root / QUEUED)
    touched, err = sm.move_spec(root, QUEUED, COMPLETE)
    assert err is None, err
    moved = _raw(root / COMPLETE)
    old, new = "docs/work/queued", "docs/archive/work/complete"
    resolves = sm.path_resolver(root, [QUEUED])
    assert sm.expected_rebase(source, old, new, resolves=resolves) == moved
    blind = sm.expected_rebase(source, old, new)
    differ = [(b, m) for b, m in zip(blind.splitlines(), moved.splitlines()) if b != m]
    assert differ == [
        (
            "- final: [a](../../../../plans/WI-1/plan.md)",
            "- final: [a](../../../plans/WI-1/plan.md)",
        ),
        (
            "- final with fragment: [b](../../../../plans/WI-1/plan.md#p)",
            "- final with fragment: [b](../../../plans/WI-1/plan.md#p)",
        ),
    ], differ

    # The vacated source counts: placed by hand, then the rebase alone, so the
    # oracle is compared with what the rebase wrote before any redirect.
    root = tmp_path / "archival"
    (root / "docs" / "specs").mkdir(parents=True)
    (root / "docs" / "archive" / "specs").mkdir(parents=True)
    (root / "docs" / "archive" / "specs" / "X.md").write_text(
        "# An older archive\n", encoding="utf-8"
    )
    src, dest = "docs/specs/X.md", "docs/archive/specs/X.2026-01-01.md"
    (root / src).write_text("- self: [me](X.md)\n", encoding="utf-8")
    source = _raw(root / src)
    (root / src).replace(root / dest)
    assert sm._rebase_moved_spec_links(root, [(src, dest)]) == [dest]
    want = sm.expected_rebase(
        source,
        "docs/specs",
        "docs/archive/specs",
        resolves=sm.path_resolver(root, [src]),
    )
    assert want == _raw(root / dest)
    assert "[me](../../specs/X.md)" in want, want


def test_a_link_to_a_path_the_move_vacates_counts_as_resolving_from_the_source(
    tmp_path,
):
    """WI-1084: a link to the moved file itself, or to a sibling the same call
    moves, resolves from the old directory to a path the move vacated, which
    counts as existing, so it is rebased as before and the inbound half takes
    it to the destination. Asked of the after-move tree alone, the dated
    archival's self link `X.md` would resolve from the new directory only, to
    an OLDER archive of the same stem, and be left pointing at the wrong
    file."""
    root = tmp_path / "archival"
    (root / "docs" / "specs").mkdir(parents=True)
    (root / "docs" / "archive" / "specs").mkdir(parents=True)
    (root / "docs" / "archive" / "specs" / "X.md").write_text(
        "# An older archive\n", encoding="utf-8"
    )
    (root / "docs" / "specs" / "X.md").write_text(
        "- self: [me](X.md)\n", encoding="utf-8"
    )
    dest = "docs/archive/specs/X.2026-01-01.md"
    touched, err = sm.move_spec(root, "docs/specs/X.md", dest)
    assert err is None, err
    text = (root / dest).read_text(encoding="utf-8")
    assert "[me](X.2026-01-01.md)" in text, text

    # Two siblings moved in one call: both placed, then the rebase and the
    # redirect over the pair, as the ritual runs them.
    root = tmp_path / "siblings"
    (root / "docs" / "work" / "queued").mkdir(parents=True)
    (root / "docs" / "archive" / "work" / "complete").mkdir(parents=True)
    a_src, a_dest = QUEUED, COMPLETE
    b_src = "docs/work/queued/WI-2-b.md"
    b_dest = "docs/archive/work/complete/WI-2-b.md"
    (root / a_src).write_text(
        "- sibling: [b](WI-2-b.md)\n- again: [b2](./WI-2-b.md#x)\n",
        encoding="utf-8",
    )
    (root / b_src).write_text("# B\n\n## X\n", encoding="utf-8")
    (root / a_src).replace(root / a_dest)
    (root / b_src).replace(root / b_dest)
    moves = [(a_src, a_dest), (b_src, b_dest)]
    sm._rebase_moved_spec_links(root, moves)
    sm._relink_inbound_links(root, moves)
    text = (root / a_dest).read_text(encoding="utf-8")
    assert "[b](WI-2-b.md)" in text, text
    assert "[b2](WI-2-b.md#x)" in text, text


# --- the guard and its mutation twin (the WI-393 deliverable's own checks) ---------


def test_the_archived_spec_passes_check_docs(tmp_path):
    """The end-to-end assertion the WI is actually about: run the REAL link
    checker over the result. Without the rebase this reported six broken links."""
    _spec_with_links(tmp_path)
    _archive(tmp_path)
    proc = run_py([SCRIPTS / "check_docs.py", "--root", tmp_path], cwd=tmp_path)
    assert "0 broken" in proc.stdout + proc.stderr, proc.stdout + proc.stderr


def test_without_the_rebase_the_same_fixture_is_broken(tmp_path):
    """The mutation twin, run against the shipped move rather than a hand-edit:
    move the file the way archival does but skip the ritual, and the same
    fixture must FAIL check_docs. A guard whose defect it cannot reproduce is
    not a guard."""
    src = _spec_with_links(tmp_path)
    dest = tmp_path / "docs" / "archive" / "specs" / "WI-001.2026-01-01.md"
    dest.parent.mkdir(parents=True, exist_ok=True)
    src.replace(dest)  # the move alone — no rebase, no inbound redirect
    proc = run_py([SCRIPTS / "check_docs.py", "--root", tmp_path], cwd=tmp_path)
    out = proc.stdout + proc.stderr
    assert "0 broken" not in out, out
    assert "broken link" in out, out


def test_both_halves_of_the_ritual_still_run(tmp_path):
    """The indivisible-ritual rule (WI-288, extended by WI-353): one call runs
    the INBOUND redirect and the OUTBOUND rebase — neither is reachable alone."""
    _spec_with_links(tmp_path)
    (tmp_path / "docs" / "log.md").write_text(
        "# Log\n\n## Anchor\n\nsee [spec](specs/WI-001.md)\n", encoding="utf-8"
    )
    _archive(tmp_path)
    log = (tmp_path / "docs" / "log.md").read_text(encoding="utf-8")
    assert "](archive/specs/WI-001.2026-01-01.md)" in log, log
    text = (tmp_path / ARCHIVED).read_text(encoding="utf-8")
    assert "](../../log.md)" in text


# --- the rewritten move (the handback shape) ------------------------------------


def test_a_move_with_new_text_still_runs_the_whole_ritual(tmp_path):
    """A caller whose move REWRITES the file on the way (handback.py's returned
    spec) gets the same indivisible ritual: the supplied text lands at the
    destination, then both halves run on the moved pair."""
    root = tmp_path
    (root / "docs" / "work" / "active" / "wi-9").mkdir(parents=True)
    (root / "docs" / "log.md").write_text(
        "see [spec](work/active/wi-9/WI-9-x.md)\n", encoding="utf-8"
    )
    src = root / "docs" / "work" / "active" / "wi-9" / "WI-9-x.md"
    src.write_text("+++\n+++\n[log](../../../log.md)\n", encoding="utf-8")
    new_text = (
        "+++\nblockref = 'docs/work/queued/WI-9-x.md'\n+++\n[log](../../../log.md)\n"
    )
    touched, err = sm.move_spec(
        root,
        "docs/work/active/wi-9/WI-9-x.md",
        "docs/work/queued/WI-9-x.md",
        new_text=new_text,
    )
    assert err is None, err
    assert not src.exists()
    out = (root / "docs" / "work" / "queued" / "WI-9-x.md").read_text(encoding="utf-8")
    assert "blockref" in out, "the supplied text is what moved"
    # queued/ is one directory SHALLOWER than active/<branch>/, so the rebase
    # must shorten the target rather than deepen it.
    assert "[log](../../log.md)" in out
    log = (root / "docs" / "log.md").read_text(encoding="utf-8")
    assert "[spec](work/queued/WI-9-x.md)" in log


# --- refusals and the expected-relink oracle ------------------------------------


def test_a_missing_source_is_a_refusal_not_a_traceback(tmp_path):
    touched, err = sm.move_spec(tmp_path, "docs/specs/GONE.md", ARCHIVED)
    assert touched is None
    assert "GONE.md" in err


def test_an_existing_destination_is_a_refusal(tmp_path):
    _spec_with_links(tmp_path)
    dest = tmp_path / ARCHIVED
    dest.parent.mkdir(parents=True)
    dest.write_text("already here\n", encoding="utf-8")
    touched, err = sm.move_spec(tmp_path, "docs/specs/WI-001.md", ARCHIVED)
    assert touched is None
    assert "exists" in err


def test_expected_relink_is_the_pure_oracle_of_the_inbound_half(tmp_path):
    """`expected_relink` answers "what would this file say after the redirect"
    without touching disk — the oracle `integrate._abandoned_claim` uses to
    convict or excuse a relinked doc inside a crashed claim's one commit."""
    remap = {"docs/specs/WI-001.md": "docs/archive/specs/WI-001.2026-01-01.md"}
    text = "see [spec](specs/WI-001.md#a) and [ext](https://x/specs/WI-001.md)\n"
    out = sm.expected_relink(text, "docs", remap)
    assert "[spec](archive/specs/WI-001.2026-01-01.md#a)" in out
    assert "[ext](https://x/specs/WI-001.md)" in out
    # a file the redirect would not touch comes back byte-identical
    assert sm.expected_relink("plain [x](other.md)\n", "docs", remap) == (
        "plain [x](other.md)\n"
    )


_REMAP = {"docs/work/active/wi-x/WI-801-x.md": "docs/archive/work/complete/WI-801-x.md"}
_HOLDER = "docs/work/active/wi-y/WI-802-y.md"
_LINKED = "- Y ships after [X](../wi-x/WI-801-x.md) lands.\n"
_RELINKED = "- Y ships after [X](../../../archive/work/complete/WI-801-x.md) lands.\n"


@pytest.mark.parametrize(
    ("old", "new", "expected"),
    (
        pytest.param(_LINKED.encode(), _RELINKED.encode(), True, id="relink"),
        pytest.param(
            _LINKED.replace("\n", "\r\n").encode(),
            _RELINKED.replace("\n", "\r\n").encode(),
            True,
            id="crlf-relink",
        ),
        pytest.param(
            b"\xff" + _LINKED.encode(),
            b"\xff" + _RELINKED.encode(),
            False,
            id="non-utf8",
        ),
        pytest.param(
            b"- no link here\n", b"- no link here\n", False, id="empty-rewrite"
        ),
        pytest.param(
            _LINKED.encode(), _RELINKED.encode() + b" ", False, id="one-extra-byte"
        ),
        pytest.param(None, _RELINKED.encode(), False, id="unreadable-old"),
        pytest.param(_LINKED.encode(), None, False, id="unreadable-new"),
    ),
)
def test_exact_relink_is_the_rituals_bytes_and_nothing_else(old, new, expected):
    """`exact_relink` is the one exact reading of a relink: the new bytes are
    the ritual's inbound redirect of the old bytes, byte for byte and a real
    rewrite. A CRLF file still matches (the ritual keeps line endings); a
    parent that is not UTF-8, a redirect that changes nothing, one byte more
    than the ritual writes, or a side that cannot be read is no relink."""
    assert sm.exact_relink(old, new, _HOLDER, _REMAP) is expected


# --- the CLI (the worker's by-hand close and archival moves) --------------------


def test_the_cli_archive_mode_computes_the_dated_destination(tmp_path):
    _spec_with_links(tmp_path)
    (tmp_path / "docs" / "log.md").write_text(
        "# Log\n\n## Anchor\n\nsee [spec](specs/WI-001.md)\n", encoding="utf-8"
    )
    proc = run_py(
        [
            SCRIPTS / "spec_move.py",
            "--root",
            tmp_path,
            "--archive",
            "docs/specs/WI-001.md",
            "--date",
            "2026-01-01",
        ],
        cwd=tmp_path,
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert (tmp_path / ARCHIVED).is_file()
    log = (tmp_path / "docs" / "log.md").read_text(encoding="utf-8")
    assert "](archive/specs/WI-001.2026-01-01.md)" in log


def test_the_cli_moves_src_to_an_explicit_dest(tmp_path):
    (tmp_path / "docs" / "work" / "active" / "wi-1").mkdir(parents=True)
    src = tmp_path / "docs" / "work" / "active" / "wi-1" / "WI-1-x.md"
    src.write_text("[log](../../../log.md)\n", encoding="utf-8")
    (tmp_path / "docs" / "log.md").write_text("# Log\n", encoding="utf-8")
    proc = run_py(
        [
            SCRIPTS / "spec_move.py",
            "--root",
            tmp_path,
            "docs/work/active/wi-1/WI-1-x.md",
            "docs/work/complete/WI-1-x.md",
        ],
        cwd=tmp_path,
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr
    out = (tmp_path / "docs" / "work" / "complete" / "WI-1-x.md").read_text(
        encoding="utf-8"
    )
    assert "[log](../../log.md)" in out


def test_the_cli_refuses_a_missing_source_nonzero(tmp_path):
    proc = run_py(
        [SCRIPTS / "spec_move.py", "--root", tmp_path, "--archive", "docs/specs/NO.md"],
        cwd=tmp_path,
    )
    assert proc.returncode != 0
    assert "NO.md" in proc.stdout + proc.stderr


# --- git integration: the move is staged when the tree is a repo ----------------


def _seeded_repo(repo):
    """A committed git repo rooted at `repo`, with a `_git` runner returned."""

    def _git(*args):
        proc = subprocess.run(
            ["git", "-C", str(repo), *args],
            capture_output=True,
            encoding="utf-8",
            errors="replace",
        )
        assert proc.returncode == 0, proc.stdout + proc.stderr
        return proc.stdout

    _git("init", "-q")
    pin_autocrlf(repo)  # WI-461/WI-465; see conftest.pin_autocrlf
    _git("config", "user.email", "t@example.com")
    _git("config", "user.name", "T")
    _git("config", "commit.gpgsign", "false")
    return _git


def test_inside_a_git_repo_the_move_is_a_staged_git_mv(tmp_path):
    """`git mv` inside the worktree so the caller's `git add -A` (or the CLI
    user's closing commit) stages the move as a move; a plain rename is the
    fallback for an untracked file or a non-repo tree (the WI-287 shape).

    Every file the ritual rewrote is staged with the move (WI-1084, the
    LLR-145 clause "every rewritten file is staged with the move"): the log's
    redirected link and the moved file's rebased links sit in the index, and
    nothing the ritual wrote is left unstaged beside it."""
    skip_without_env_gates("git")
    repo = tmp_path
    _git = _seeded_repo(repo)
    _spec_with_links(repo)
    (repo / "docs" / "log.md").write_text(
        "# Log\n\n## Anchor\n\nsee [spec](specs/WI-001.md)\n", encoding="utf-8"
    )
    _git("add", "-A")
    _git("commit", "-qm", "seed")
    touched, err = sm.move_spec(repo, "docs/specs/WI-001.md", ARCHIVED)
    assert err is None, err
    tracked = _git("ls-files").split()
    assert ARCHIVED in tracked
    assert "docs/specs/WI-001.md" not in tracked
    assert "docs/log.md" in touched
    staged = _git("diff", "--cached", "--name-only").split()
    assert "docs/log.md" in staged and ARCHIVED in staged, staged
    assert _git("diff", "--name-only").split() == [], "ritual residue left unstaged"


def test_the_move_stages_the_working_tree_content_not_the_stale_index_blob(tmp_path):
    """THE WI-408 FIELD DEFECT, in the exact shape it fired (WI-401's close,
    2026-08-02): the worker filled the spec's `## Deliverable` — an UNSTAGED
    working-tree edit — and then ran the ritual for the close move. `git mv`
    moves the working file but stages the rename FROM THE INDEX, so the staged
    destination blob was the stale pre-edit content and the just-written
    Deliverable silently vanished from the close commit; it was caught only
    because git's rename-similarity read 100% where the edit should have
    lowered it, and repaired by amending. The contract pinned here: after
    `move_spec`, the destination's STAGED blob carries the source's
    WORKING-TREE content, byte-for-byte.

    The fixture spec deliberately carries NO rewritable links (fragment and
    external only), so the rebase half cannot mask the defect by re-adding the
    destination as one of its own rewrites — exactly the WI-401 spec shape."""
    skip_without_env_gates("git")
    repo = tmp_path
    _git = _seeded_repo(repo)
    spec = repo / "docs" / "work" / "active" / "wi-9" / "WI-9-x.md"
    spec.parent.mkdir(parents=True)
    spec.write_text(
        "+++\nid = 'WI-9'\n+++\n\n"
        "see [frag](#done-when) and [ext](https://example.invalid/spec.md)\n",
        encoding="utf-8",
    )
    _git("add", "-A")
    _git("commit", "-qm", "seed")
    # The close shape: fill the Deliverable and do NOT stage it.
    with spec.open("a", encoding="utf-8", newline="") as fh:
        fh.write("\n## Deliverable\n\nShipped 2026-08-02; totals quoted.\n")
    touched, err = sm.move_spec(
        repo, "docs/work/active/wi-9/WI-9-x.md", "docs/work/complete/WI-9-x.md"
    )
    assert err is None, err
    staged = _git("show", ":docs/work/complete/WI-9-x.md")
    assert "Shipped 2026-08-02; totals quoted." in staged, (
        "the unstaged Deliverable vanished from the staged blob (the stale-index"
        " defect): " + staged
    )
    # No half-staged residue either: the staged blob IS the working-tree file.
    on_disk = (repo / "docs" / "work" / "complete" / "WI-9-x.md").read_text(
        encoding="utf-8"
    )
    assert staged == on_disk


def test_a_queued_row_moves_into_the_restructured_archive(tmp_path):
    """The consolidation close's own move (2026-09-02 restructure plan §1.5):
    `queued/` -> `docs/archive/work/restructured/`, performed by the ritual like
    every other state change rather than by a bare `git mv` that strands links.

    Nothing in `spec_move` names a status, and that is the point being pinned —
    the fourth terminal folder needed no code here, only a declared status word
    — so this drives the two things that WOULD have needed it: the destination
    directory is CREATED on demand (an adopter that never scaffolded the folder
    is not a refusal), and the inbound link from the log follows the row."""
    repo = tmp_path / "repo"
    (repo / "docs" / "work" / "queued").mkdir(parents=True)
    src = repo / "docs" / "work" / "queued" / "WI-558-verdict-carrier.md"
    src.write_text("# WI-558\n\n- up: [log](../../log.md)\n", encoding="utf-8")
    (repo / "docs" / "log.md").write_text(
        "# Log\n\n[the row](work/queued/WI-558-verdict-carrier.md)\n",
        encoding="utf-8",
    )
    dest = "docs/archive/work/restructured/WI-558-verdict-carrier.md"
    assert not (repo / "docs" / "archive").exists()  # nothing scaffolded it

    touched, err = sm.move_spec(
        repo,
        "docs/work/queued/WI-558-verdict-carrier.md",
        dest,
        new_text="# WI-558\n\n- up: [log](../../log.md)\n"
        "\n## Deliverable\n\nRestructured into WI-579.\n",
    )
    assert err is None, err
    assert not src.exists()
    moved = (repo / dest).read_text(encoding="utf-8")
    assert "Restructured into WI-579." in moved
    # The moved file went two directories deeper, so its OWN link was rebased...
    assert "](../../../log.md)" in moved, moved
    # ...and the log's link to it followed (the inbound half).
    assert "archive/work/restructured/WI-558-verdict-carrier.md" in (
        repo / "docs" / "log.md"
    ).read_text(encoding="utf-8")
    assert "docs/log.md" in touched


def test_a_trailing_slash_destination_names_the_lane_not_a_file(tmp_path):
    """2026-08-21 review (Sol 8): the WI-448 invocation shape, exactly.

    A caller passes a LANE — `docs/work/active/wi448-common-module/` — because
    in this registry the directory IS the state. The trailing slash used to be
    normalized away and the spec was written as a FILE named like the lane, so
    registry discovery stopped seeing the WI at all; with no predecessor
    referencing the row, nothing fired. The move must land INSIDE the lane."""
    repo = tmp_path / "repo"
    (repo / "docs" / "work" / "queued").mkdir(parents=True)
    src = repo / "docs" / "work" / "queued" / "WI-448-common-module.md"
    src.write_text("# WI-448\n", encoding="utf-8")

    touched, err = sm.move_spec(
        repo,
        "docs/work/queued/WI-448-common-module.md",
        "docs/work/active/wi448-common-module/",
    )
    assert err is None, err
    landed = repo / "docs" / "work" / "active" / "wi448-common-module"
    assert landed.is_dir(), "the lane became a file: {}".format(sorted(repo.rglob("*")))
    assert (landed / "WI-448-common-module.md").is_file()
    assert not src.exists()

    # An EXISTING directory means the same thing without the slash.
    (repo / "docs" / "work" / "complete").mkdir(parents=True)
    touched, err = sm.move_spec(
        repo,
        "docs/work/active/wi448-common-module/WI-448-common-module.md",
        "docs/work/complete",
    )
    assert err is None, err
    assert (repo / "docs" / "work" / "complete" / "WI-448-common-module.md").is_file()

    # And an ambiguous destination is refused LOUDLY rather than guessed at:
    # a rooted or empty path is not a lane, and silently appending the source
    # name to it would write OUTSIDE the repo.
    for bogus in ("/", "", "   ", "/somewhere/"):
        _touched, err = sm.move_spec(
            repo, "docs/work/complete/WI-448-common-module.md", bogus
        )
        assert err and "not a repo-relative path" in err, (bogus, err)
