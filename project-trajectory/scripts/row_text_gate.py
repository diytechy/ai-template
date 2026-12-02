#!/usr/bin/env python3
"""THE NO-CODE ROW-TEXT CHECK'S SHELL (WI-1028): the commit hook's step, the
merge slot's rider and the traceability check's standing advisory, each asking
`trace_text`'s pure rule of real trees.

    the commit check   `staged_lines(root)` judges the index against HEAD, and
                       against MERGE_HEAD during a merge; `commit_lines(root,
                       rev)` judges one commit against every parent of its
                       commit object (the merge slot's rider). Each refuses a
                       token the judged tree adds to a requirement or
                       architecture text cell that no parent carries as often
                       there (`trace_text.added_no_code_findings`), and each
                       entry the tree's shipped-file inventory refuses when the
                       commit changes it. `--staged` is the hook's step.
    the standing view  `standing_findings(root)`: every such token the working
                       tree's rows carry (`trace_text.no_code_findings`), the
                       traceability check's warn-only advisory, printed through
                       `console_lines` and listed through `report_lines`.

THE UNIVERSE is the judged tree's: the files under the declared source root,
the names its Python sources define (`gen_arch_map.defined_names_from_texts`,
the one name reader) and the inventory's boundary class, read through the
inventory's one reader (`kitlib.bootstrap_manifest`) from the tree's own
inventory module where its source root holds one, else from the running kit's.
Every side of a commit is judged by the head's universe, so a token is added
only by the text, never by a change to what is code.

EVERY GIT READ FAILS CLOSED: a change list, a blob, a commit's parents or a
commit-side registry git cannot produce, or that does not parse, is a refusal
line naming it, never an empty side. A parent-side registry that does not
parse reads as holding no row, so every offending token of the commit's is
judged added. Off git, before the first commit and on a root commit nothing is
judged.

OPT-OUTS, read from the checkout the check runs in: the process settings'
interfaces-check opt-out stands down the interface tier, the components-check
opt-out the component tier; the files mode of the architecture scan reads no
defined name; an absent source root reads no source file and no name. The
boundary class is judged under every setting.

Component: CMP-006
"""

import argparse
import ast
import os
import sys
from pathlib import Path, PurePosixPath

try:
    import acceptance_record
    import gen_arch_map
    import spine_carrier
    import trace_text
    from arch_inputs import (
        _arch_scan_profile,
        read_components_check_enabled,
        read_interfaces_check_enabled,
    )
    from kitlib import bootstrap_manifest as _kitmanifest
    from kitlib import git as _kitgit
    from kitlib import spine as _kitspine
except ImportError:  # pragma: no cover - in-process fallback
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import acceptance_record
    import gen_arch_map
    import spine_carrier
    import trace_text
    from arch_inputs import (
        _arch_scan_profile,
        read_components_check_enabled,
        read_interfaces_check_enabled,
    )
    from kitlib import bootstrap_manifest as _kitmanifest
    from kitlib import git as _kitgit
    from kitlib import spine as _kitspine

STEP = "row-text-no-code"
# The registry each judged tier lives in, with its id column.
REGISTRIES = (
    ("SN", "docs/requirements/stakeholder-needs.toml", "SN-ID"),
    ("SR", "docs/requirements/system-requirements.toml", "SR-ID"),
    ("LLR", "docs/requirements/low-level-requirements.toml", "LLR-ID"),
    ("IF", "docs/requirements/interfaces.toml", "IF-ID"),
    ("CMP", "docs/requirements/components.toml", "CMP-ID"),
)
# Where a kit's inventory module sits under its scripts directory.
MANIFEST_TAIL = "kitlib/bootstrap_manifest.py"
SHOWN = 10


def judged_tiers(root):
    """`REGISTRIES` less the interface tier under the checkout's
    interfaces-check opt-out and the component tier under its components-check
    opt-out.

    Implements: SR-157, LLR-601, LLR-602
    """
    root = Path(root)
    off = set()
    if not read_interfaces_check_enabled(root):
        off.add("IF")
    if not read_components_check_enabled(root):
        off.add("CMP")
    return [t for t in REGISTRIES if t[0] not in off]


def source_root(raw):
    """The declared source root as a repository-relative path, the ONE reading
    every reader here takes: a backslash read as a slash, a leading `./` and a
    trailing slash dropped, and the repository root itself `""`.

    Implements: SR-157, LLR-601, LLR-602
    """
    src = raw.strip().replace("\\", "/")
    while src.startswith("./"):
        src = src[2:]
    src = src.rstrip("/")
    return "" if src == "." else src


def _scan_profile(root):
    """`(source root, files mode)` from the checkout's stack profile."""
    src, mode = _arch_scan_profile(Path(root))
    return source_root(src), mode.strip() == "files"


def _under(path, src):
    """Whether `path` is a file the source root `src` (`""`: the repository
    root) holds: below it, and hidden by no dot-led or cache part
    (`kitlib.spine.hidden_rel`, the name reader's own rule)."""
    if src and not path.startswith(src + "/"):
        return False
    rel = path[len(src) + 1 :] if src else path
    return not _kitspine.hidden_rel(PurePosixPath(rel))


def universe(files, rows, names):
    """The judged universe from `files` (repository paths under the source
    root), the inventory's raw `rows` (None: the running kit's) and `names`:
    a file is a source unless it is a boundary entry's source (its path ends at
    that source path), and the boundary set is the boundary entries'
    destinations. An entry with no class or an invalid one is not a boundary
    file (the inventory reader's ruling).

    Implements: SR-157, LLR-601, LLR-602
    """
    entries = _kitmanifest.mapping_entries(rows)
    boundary = [e for e in entries if e.file_class == _kitmanifest.BOUNDARY]
    kit_sources = {e.src for e in boundary}
    return trace_text.NoCodeUniverse(
        frozenset(f for f in files if not kit_sources & set(trace_text.path_tails(f))),
        frozenset(e.dst for e in boundary),
        names,
    )


# --- the standing view over the working tree ------------------------------------


def _disk_files(root, src):
    """The repository paths of the files under the source root on disk, a
    hidden or cache directory never entered."""
    root = Path(root)
    base = root / src if src else root
    if not base.is_dir():
        return []
    found = []
    for here, dirs, names in os.walk(base):
        dirs[:] = sorted(
            d for d in dirs if not d.startswith(".") and d != "__pycache__"
        )
        rel = Path(here).relative_to(root).as_posix()
        found += ["{}/{}".format(rel, n) if rel != "." else n for n in names]
    return sorted(r for r in found if _under(r, src))


def _disk_names(root, files):
    """The names the Python files among `files` define, read from disk through
    the one name reader."""
    texts = []
    for rel in files:
        if rel.endswith(".py"):
            try:
                texts.append((Path(root) / rel).read_text(encoding="utf-8"))
            except (OSError, UnicodeDecodeError):
                continue
    return gen_arch_map.defined_names_from_texts(texts)


def standing_findings(root):
    """`trace_text.no_code_findings` over the working tree's rows, under the
    checkout's opt-outs, its source root and the running kit's inventory.

    Implements: SR-157, LLR-602
    """
    root = Path(root)
    src, files_mode = _scan_profile(root)
    files = _disk_files(root, src)
    names = _disk_names(root, files) if files and not files_mode else None
    tiers = [
        (label, spine_carrier.load(root / rel, col))
        for label, rel, col in judged_tiers(root)
    ]
    return trace_text.no_code_findings(tiers, universe(files, None, names))


def standing_lines(root):
    """The standing view's warn-only lines.

    Implements: SR-157, LLR-602
    """
    return [trace_text.no_code_advisory(f) for f in standing_findings(root)]


def console_lines(lines, shown=SHOWN):
    """The first `shown` advisory lines and one line counting the rest.

    Implements: SR-157, LLR-602
    """
    if len(lines) <= shown:
        return list(lines)
    return list(lines[:shown]) + [
        "... +{} more no-code advisory(ies) in the report ({} in all)".format(
            len(lines) - shown, len(lines)
        )
    ]


def report_lines(lines):
    """The report's section: its heading, then every advisory line.

    Implements: SR-157, LLR-602
    """
    body = ["- " + ln for ln in lines] or [
        "None. No requirement or architecture row names code."
    ]
    return ["", "## No-code row-text advisories (warn-only)", ""] + body


# --- the commit check -------------------------------------------------------------


def _prefix(ref):
    """A `cat-file` spec prefix: `<rev>:`, or `:` for the index."""
    return ":" if ref is None else ref + ":"


def _changed(root, base, head):
    """The paths `head` (None: the index) changes against `base`, or None."""
    if head is None:
        return _kitgit.git_paths(root, ["diff", "--cached", "--name-only", base])
    return _kitgit.git_paths(root, ["diff", "--name-only", base, head])


def _tree_files(root, ref, src):
    """The files under the source root (`""`: the repository root) in the tree
    `ref` (None: the index), or None when git cannot list them."""
    args = ["ls-files"] if ref is None else ["ls-tree", "-r", "--name-only", ref]
    listed = _kitgit.git_paths(root, args + ["--", src or "."])
    return None if listed is None else [p for p in listed if _under(p, src)]


def _texts(root, ref, paths):
    """`({path: text}, None)` for each of `paths` in the tree `ref`, read in ONE
    `git cat-file --batch`; `(None, path)` naming the first of them git could
    not read (the first of all when the batch itself failed)."""
    if not paths:
        return {}, None
    feed = "".join(_prefix(ref) + p + "\n" for p in paths)
    out = _kitgit.git_bytes(
        root, ["cat-file", "--batch"], stdin=feed.encode("utf-8", "surrogateescape")
    )
    texts, at = {}, 0
    for path in paths:
        end = out.find(b"\n", at) if out is not None else -1
        header = out[at:end].split() if end >= 0 else []
        if len(header) != 3 or header[1] != b"blob":
            return None, path
        size = int(header[2])
        texts[path] = out[end + 1 : end + 1 + size].decode("utf-8", "replace")
        at = end + 2 + size
    return texts, None


def _literal_mapping(text):
    """The `MAPPING` list an inventory module's text assigns, or None when it
    has none or it does not read as a literal."""
    try:
        tree = ast.parse(text)
    except (SyntaxError, ValueError):
        return None
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(
            isinstance(t, ast.Name) and t.id == "MAPPING" for t in node.targets
        ):
            try:
                return ast.literal_eval(node.value)
            except ValueError:
                return None
    return None


def _manifest_path(files):
    """The tree's own inventory module among the source root's files, or None."""
    tail = "/" + MANIFEST_TAIL
    return next((f for f in files if f == MANIFEST_TAIL or f.endswith(tail)), None)


def _rows_at(root, ref, tiers, strict):
    """`(tiers' rows, problem)` in the tree `ref`: `[(label, {id: row})]`. A
    carrier git cannot read is a problem; one that does not parse is a problem
    when `strict` (the commit side) and holds no row otherwise."""
    out = []
    for label, rel, col in tiers:
        rows = {}
        for path, found, failure in acceptance_record._tier_reads(
            root, _prefix(ref), rel, col
        ):
            if failure == "cannot be read" or (failure and strict):
                return None, "{} {}".format(path, failure)
            rows = found or {}
            break
        out.append((label, rows))
    return out, None


def _touched(changed, paths):
    """Whether every change list in `changed` names one of `paths`."""
    return bool(paths) and all(c & paths for c in changed)


def _change_lists(root, bases, head, label):
    """`(change lists, refusal)`: one set of paths per base, or the line
    naming the base git cannot list them against."""
    changed = []
    for base in bases:
        paths = _changed(root, base, head)
        if paths is None:
            return None, (
                "{}: the paths it changes against {} cannot be listed; its row "
                "text was not judged".format(label, base[:10])
            )
        changed.append(set(paths))
    return changed, None


def _head_universe(root, head, files, label, files_mode):
    """`(universe, inventory rows, inventory path, refusal)` of the judged
    tree: its source files' names unless in files mode, and its own inventory
    where its source root holds one."""
    manifest = _manifest_path(files)
    wanted = [f for f in files if f.endswith(".py")] if not files_mode else []
    wanted += [manifest] if manifest and manifest not in wanted else []
    texts, unread = _texts(root, head, wanted)
    if unread:
        refusal = "{}: {} cannot be read; its row text was not judged"
        return None, None, None, refusal.format(label, unread)
    rows = None
    if manifest:
        rows = _literal_mapping(texts[manifest])
        if rows is None:
            return (
                None,
                None,
                None,
                (
                    "{}: {} does not read as the shipped-file inventory's literal "
                    "list".format(label, manifest)
                ),
            )
    names = None
    if files and not files_mode:
        names = gen_arch_map.defined_names_from_texts(
            texts[f] for f in files if f.endswith(".py")
        )
    return universe(files, rows, names), rows, manifest, None


def _manifest_lines(label, manifest, rows):
    """A refusal per entry the tree's inventory refuses."""
    return [
        "{}: {} {}: {}".format(label, manifest, where, detail)
        for _cls, where, detail in _kitmanifest.manifest_findings(rows)
    ]


def _row_lines(root, bases, head, label, judged):
    """The refusals for the tokens `head` adds to the rows of `judged` tiers
    over `bases`, judged by `judged`'s universe (`judged` is `(tiers,
    universe)`)."""
    tiers, scope = judged
    head_rows, problem = _rows_at(root, head, tiers, True)
    if problem:
        return ["{}: {}; its row text was not judged".format(label, problem)]
    base_rows = []
    for base in bases:
        rows, problem = _rows_at(root, base, tiers, False)
        if problem:
            return [
                "{}: {} at {}; its row text was not judged".format(
                    label, problem, base[:10]
                )
            ]
        base_rows.append(rows)
    found = trace_text.added_no_code_findings(base_rows, head_rows, scope)
    return ["{}: {}".format(label, trace_text.no_code_refusal(f)) for f in found]


def judge(root, bases, head):
    """The refusal lines for the tree `head` (None: the index) against each of
    `bases`, `[]` when it passes. Nothing is judged unless the tree changes a
    judged registry, or its own inventory, against every base: a tree equal to
    one parent there adds nothing.

    Implements: SR-157, LLR-601
    """
    root = Path(root)
    label = "the index" if head is None else "commit {}".format(head[:10])
    changed, refusal = _change_lists(root, bases, head, label)
    if refusal:
        return [refusal]
    tiers = judged_tiers(root)
    src, files_mode = _scan_profile(root)
    files = _tree_files(root, head, src)
    if files is None:
        return ["{}: the files under {} cannot be listed".format(label, src)]
    carriers = {
        c for _l, rel, col in tiers for c in spine_carrier.tier_carriers(rel, col)
    }
    manifest = _manifest_path(files)
    rows_touched = _touched(changed, carriers)
    manifest_touched = _touched(changed, {manifest} if manifest else set())
    if not (rows_touched or manifest_touched):
        return []
    scope, rows, manifest, refusal = _head_universe(
        root, head, files, label, files_mode
    )
    if refusal:
        return [refusal]
    lines = _manifest_lines(label, manifest, rows) if manifest_touched else []
    if rows_touched:
        lines += _row_lines(root, bases, head, label, (tiers, scope))
    return lines


def staged_lines(root):
    """`judge` for the commit being made: the index against HEAD, and against
    MERGE_HEAD during a merge. Off git, or before the first commit, nothing is
    judged.

    Implements: SR-157, LLR-601
    """
    if _kitgit.git_out(root, ["rev-parse", "--is-inside-work-tree"]) is None:
        return []
    head, merging = _kitgit.staged_heads(root)
    if not head:
        return []
    return judge(root, [head] + ([merging] if merging else []), None)


def commit_lines(root, rev):
    """`judge` for one commit against every parent its commit object names; a
    root commit is not judged, and a commit or parent git cannot read is a
    refusal naming it.

    Implements: SR-157, LLR-601
    """
    parents, unread = acceptance_record._commit_parents(
        root, rev, "it adds code to a requirement or architecture row"
    )
    if unread or not parents:
        return unread
    return judge(root, parents, rev)


def main(argv=None):
    """`--staged`: the commit hook's step. Each refusal prints as a FAIL and the
    step exits 1; with none it prints ok and exits 0.

    Implements: SR-157, LLR-601
    """
    ap = argparse.ArgumentParser(
        description="The no-code row-text check (WI-1028): refuse a token the "
        "staged tree adds to a requirement or architecture row that names code, "
        "or names a boundary file outside a design row."
    )
    ap.add_argument(
        "--staged",
        action="store_true",
        required=True,
        help="judge the index against HEAD (and MERGE_HEAD during a merge)",
    )
    ap.add_argument("--root", default=".", help="repository root (default: .)")
    args = ap.parse_args(argv)
    lines = staged_lines(args.root)
    for line in lines:
        print("  {:5} {}  {}".format("FAIL", STEP, line))
    if not lines:
        print(
            "  {:5} {}  no requirement or architecture row adds a code token or a "
            "file name its tier may not name".format("ok", STEP)
        )
    return 1 if lines else 0


if __name__ == "__main__":
    sys.exit(main())
