#!/usr/bin/env python3
"""WHERE AN INTERFACE'S CONTRACT LIVES — one home at a time (WI-1025, variant
F's fifth row; the review-churn plan's pointer rules, "Where the contract
lives").

Before code states it, an interface's contract is its row's `Data` cell. Once
exactly one file on the declared scan surface states its `Contract IF-###:`
body, the whole body is the form and the cell is GENERATED from it. This module
is the one home of that rule:

    the reader          `effective_contracts(root)`: `{IF id: Contract(form,
                        home)}` for every live interface row of the working
                        tree, the home the repository path of the one file
                        stating the body, or None for the row; the selection
                        and the one normalization are `kitlib.spine`'s
                        (`effective_forms`, `normal_form`), so the interface
                        reference chooses the same home
    the generated cell  `forms_regen(root)`, `write_forms(root)` and
                        `forms_regen_report(root)` (`trace.py --regen-forms`),
                        written through the one cell writer
                        (`arch_tags.write_cells`, shared with the evidence
                        column); `stale_contract_rows` names each cell that
                        is not its body's form
    the hand-over       `judge_handover(base, head)` over two trees,
                        `handover_lines(root, bases, head)` over git trees,
                        `staged_handover_lines(root)` for the commit hook and
                        `commit_lines(root, rev)` for the merge slot's
                        lane-commit walk; the role hand-over
                        (`role_home.judge_roles`, WI-1026) rides the same
                        judgement of each parent over the same blobs
    the call form       `call_form_findings(rows, contracts, names)`: a crossing
                        `call` row's form reads `request: ...; answer: ...` and
                        names no name the declared source defines written
                        as code (`gen_arch_map.defined_names`)

STRICT. Every finding here fails its check: a hand-over line fails the commit
step and refuses the lane at the merge slot, and a stale or call-form line is
an interface finding of the traceability check's strict run; the trajectory
check's line counting the stale cells warns on a plain run and fails a strict
one, beside the definition gate's findings. Under the interfaces-check opt-out
of the checkout a check runs in, the stale report, the hand-over and the call
form report nothing.

Component: CMP-006

Contracts: IF-337 — the interface seam this module declares (process.md §8;
row of record in docs/requirements/interfaces.toml).

Contract IF-337: request: a repository root; answer: for each live interface
    row, its form and where the form was read from: the repository path of the
    one file on the declared scan surface stating its body, or none when the
    form is its row's data cell; no form when the row has no data cell and no
    file states a body, or when two or more files state one

The reader reads the declared surface through the definition gate's own
harvest (`arch_interfaces._declaration_sites`); the hand-over reads two git
trees through one batch blob read and the same grammar
(`gen_arch_map.text_contracts`). Only `write_forms` writes, and only the
interface registry's `data` cells.
"""

import re
import sys
from collections import namedtuple
from pathlib import Path, PurePosixPath

try:
    import spine_carrier
    from kitlib import config as _kitconfig
    from kitlib import git as _kitgit
    from kitlib import spine as _kitspine
except ImportError:  # pragma: no cover - in-process fallback
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import spine_carrier
    from kitlib import config as _kitconfig
    from kitlib import git as _kitgit
    from kitlib import spine as _kitspine

import arch_interfaces
import arch_tags
import gen_arch_map
import role_home
from arch_inputs import (
    CMP_CSV,
    IF_CSV,
    _arch_scan_profile,
    read_interfaces_check_enabled,
)

Contract = _kitspine.Contract
# One tree's side of the hand-over: `rows` {IF id: row}, `bodies` {IF id:
# [(path, text)]}.
Tree = namedtuple("Tree", "rows bodies")

REGEN_COMMAND = "trace.py --regen-forms"


def _rows(root):
    """The live interface rows of the working tree, example rows left out."""
    return spine_carrier.load(Path(root) / IF_CSV, "IF-ID", keep_examples=False)


def surface_bodies(root):
    """`{IF id: [(repository path, body text)]}` over the declared scan surface
    of the working tree, or None where there is no surface (files mode, an
    absent source root). A source the contract grammar refuses states nothing
    here; the definition gate names it.

    Implements: SR-159, LLR-581
    """
    sites, _refused = arch_interfaces._declaration_sites(Path(root))
    if sites is None:
        return None
    stating = {}
    for rel, (_label, _ids, bodies, _cid) in sorted(sites.items()):
        for iid, text in bodies.items():
            stating.setdefault(iid, []).append((rel, text))
    return stating


def effective_contracts(root):
    """THE EFFECTIVE-CONTRACT READER: `{IF id: Contract(form, home)}` for every
    live interface row. With exactly one file stating the body, the form is the
    body (line breaks kept, each line stripped) and `home` that file's
    repository path; with none, `home` is None and the form is the row's `Data`
    cell, None when it has none; with two or more, both are None. With no scan
    surface every home is the row. An `external:`-owned row's far-side body is
    read as any other: whether its file is an authorized home is the
    definition gate's finding (LLR-398).

    Implements: SR-159, LLR-581
    """
    return _kitspine.effective_forms(_rows(root), surface_bodies(root))


# --- the generated cell (LLR-582) -----------------------------------------------


def forms_regen(root):
    """`{IF id: (before, after)}` for each live row whose body exists and whose
    `Data` cell is not exactly the body's form; `{}` when every cell is current.

    Implements: SR-157, LLR-582
    """
    rows = {r["IF-ID"]: r for r in _rows(root)}
    out = {}
    for iid, contract in effective_contracts(root).items():
        if contract.home is None:
            continue
        before = rows[iid].get("Data") or ""
        if before != contract.form:
            out[iid] = (before, contract.form)
    return out


def write_forms(root):
    """Write each cell `forms_regen` returns, through the one cell writer
    (`arch_tags.write_cells`), and return the ids written, sorted.

    Implements: SR-157, LLR-582
    """
    changed = forms_regen(root)
    if not changed:
        return []
    values = {iid: after for iid, (_before, after) in changed.items()}
    return arch_tags.write_cells(
        Path(root) / IF_CSV, "IF-ID", "data", "Data", values, who="contract_home"
    )


def forms_regen_report(root):
    """Regenerate the form cells and say what happened, as the one line the
    regeneration command prints.

    Implements: SR-157, LLR-582
    """
    written = write_forms(root)
    if not written:
        return "every form cell is current"
    return "forms regenerated for {}".format(", ".join(written))


def stale_contract_rows(root):
    """One finding per live interface whose body exists and whose `Data` cell
    is not the same form as that body, naming the file and the remedy; none
    under the process settings' interfaces-check opt-out.

    Implements: SR-157, LLR-582
    """
    if not read_interfaces_check_enabled(Path(root)):
        return []
    return _stale_lines(_rows(root), effective_contracts(root))


def _stale_lines(rows, contracts):
    """`stale_contract_rows` over rows and the reader's output in hand."""
    rows = {r["IF-ID"]: r for r in rows}
    return [
        "IF {}'s data cell is not the form its body in {!r} states; the cell is "
        "generated from the body: run `{}`".format(iid, c.home, REGEN_COMMAND)
        for iid, c in sorted(contracts.items())
        if iid in rows
        and c.home is not None
        and not _kitspine.same_form(rows[iid].get("Data"), c.form)
    ]


def stale_summary(root):
    """The trajectory check's one line for the stale form cells, or none: how
    many there are, and that the traceability check's report lists each.

    Implements: SR-157, LLR-582
    """
    stale = stale_contract_rows(root)
    if not stale:
        return []
    return [
        "{} interface data cell(s) are not the form the body one file states for "
        "each; `trace.py --strict` lists every one in docs/test/report.md, and "
        "`{}` writes them".format(len(stale), REGEN_COMMAND)
    ]


# --- the hand-over (LLR-583) ----------------------------------------------------

_REMEDY = {
    "stale": (
        "data cell is not the form its body in {rel!r} states; the cell is "
        "generated from the body: run `" + REGEN_COMMAND + "` and stage the registry"
    ),
    "introduced-unlike-cell": (
        "body introduced in {rel!r} is not the form the row's data cell states at "
        "the parent; introduce the body as the cell states it, or change the cell "
        "in an earlier commit"
    ),
    "introduced-with-cell-change": (
        "body is introduced in {rel!r} while its data cell's form changes; change "
        "the form at the row in one commit, then introduce the body in the next"
    ),
    "removed-unmoved": (
        "body was removed from {rel!r} and no file states it while the row stays; "
        "move the body to another file of the owner in this commit, or retire the row"
    ),
}


def handover_line(label, iid, state, rel):
    """One hand-over refusal: its tree, the interface, the state, the remedy.

    Implements: SR-157, LLR-583
    """
    return "{}: {} ({}): {}".format(label, iid, state, _REMEDY[state].format(rel=rel))


def _stated(side, iid):
    """The files stating `iid`'s body on one side, each with its normal form."""
    return sorted(
        (rel, _kitspine.normal_form(text)) for rel, text in side.bodies.get(iid, [])
    )


def _affected(base, head):
    """The interfaces a commit changes: a body whose presence, file or form
    differs between the two trees, or a row added, removed, or differing in
    any cell."""
    out = {
        iid
        for iid in set(base.bodies) | set(head.bodies)
        if _stated(base, iid) != _stated(head, iid)
    }
    out.update(
        iid
        for iid in set(base.rows) | set(head.rows)
        if base.rows.get(iid) != head.rows.get(iid)
    )
    return out


def _state(r0, r1, b0, b1):
    """`(state, path)` for one interface whose rows are `r0`, `r1` and whose one
    body is `b0`, `b1` ((path, text) or None), or None when it passes. A body
    naming no row in the commit is the connectivity check's, not this one's."""
    if b1 and r1 is None:
        return None
    if b0 and b1:
        stale = not _kitspine.same_form(r1.get("Data"), b1[1])
        return ("stale", b1[0]) if stale else None
    if b1:
        return _introduced(r0, r1, b1)
    if b0 and r1 is not None:
        return ("removed-unmoved", b0[0])
    return None


def _introduced(r0, r1, b1):
    """`_state` for a body the commit introduces: the parent's cell's form, the
    cell's form unchanged, or, for a row the commit adds, the new cell's form."""
    cell1 = r1.get("Data")
    if r0 is None:
        unlike = not _kitspine.same_form(cell1, b1[1])
        return ("introduced-unlike-cell", b1[0]) if unlike else None
    if not _kitspine.same_form(r0.get("Data"), cell1):
        return ("introduced-with-cell-change", b1[0])
    if not _kitspine.same_form(r0.get("Data"), b1[1]):
        return ("introduced-unlike-cell", b1[0])
    return None


def judge_handover(base, head):
    """`[(IF id, state, path)]` for each interface the commit changes (its body,
    body presence, cell or row differs between the two `Tree`s) whose
    hand-over breaks a transition rule. An interface two or more files state
    on either side is the one-body rule's, not this one's.

    Implements: SR-157, LLR-583
    """
    out = []
    for iid in sorted(_affected(base, head)):
        b0, b1 = base.bodies.get(iid, []), head.bodies.get(iid, [])
        if len(b0) > 1 or len(b1) > 1:
            continue
        found = _state(
            base.rows.get(iid),
            head.rows.get(iid),
            b0[0] if b0 else None,
            b1[0] if b1 else None,
        )
        if found:
            out.append((iid,) + found)
    return out


def _spec(ref, path):
    """A `cat-file` spec: `<rev>:<path>`, or `:<path>` for the index."""
    return "{}:{}".format(ref or "", path)


def _blobs(root, ref, paths):
    """`{path: text}` for each of `paths` the tree `ref` (None: the index)
    holds, read in ONE `git cat-file --batch`; a path the tree lacks is left
    out. None when git cannot answer."""
    paths = list(paths)
    if not paths:
        return {}
    feed = "".join(_spec(ref, p) + "\n" for p in paths).encode(
        "utf-8", "surrogateescape"
    )
    out = _kitgit.git_bytes(root, ["cat-file", "--batch"], stdin=feed)
    if out is None:
        return None
    texts, i = {}, 0
    for path in paths:
        nl = out.index(b"\n", i)
        header, i = out[i:nl].decode("utf-8", "replace"), nl + 1
        if header.endswith(" missing") or header.endswith(" ambiguous"):
            continue
        size = int(header.rsplit(" ", 1)[1])
        texts[path] = out[i : i + size].decode("utf-8", "replace")
        i += size + 1
    return texts


def _profile(root, ref):
    """`(src, files_mode, headers)`: the tree's own scan profile, read from its
    `docs/stack.ini` (absent or broken: the defaults, `src` and no headers)."""
    text = (_blobs(root, ref, ["docs/stack.ini"]) or {}).get("docs/stack.ini")
    src, mode, headers = "src", "symbols", ()
    if text is not None:
        try:
            cp = _kitconfig.parse_stack_ini(text)
        except Exception:  # noqa: BLE001 - a broken profile reads as the defaults
            cp = None
        if cp is not None:
            src = (
                cp.get("paths", "src", fallback=src)
                .strip()
                .replace("\\", "/")
                .rstrip("/")
            )
            mode = cp.get("arch-map", "mode", fallback=mode).strip()
            headers = tuple(
                sorted(set(cp.get("arch-map", "headers", fallback="").split()))
            )
    return src, mode == "files", headers


def _on_surface(path, src):
    """Whether `path` under the source root `src` is a file the scan reads."""
    pure = PurePosixPath(path)
    rel = pure.relative_to(src) if src and path.startswith(src + "/") else None
    if rel is None or any(p.startswith(".") or p == "__pycache__" for p in rel.parts):
        return False
    suffix = pure.suffix.lower()
    if suffix == ".py":
        return True
    return pure.name != "README.md" and suffix in gen_arch_map.COMPONENT_TYPES


def _surface_files(root, ref, profile):
    """The files on a tree's scan surface, or [] with none (files mode)."""
    src, files_mode, headers = profile
    if files_mode:
        return []
    args = ["ls-files"] if ref is None else ["ls-tree", "-r", "--name-only", ref]
    listed = _kitgit.git_paths(root, args + ["--", src]) or []
    out = {p for p in listed if _on_surface(p, src)}
    if headers:
        args = ["ls-files"] if ref is None else ["ls-tree", "-r", "--name-only", ref]
        out |= set(_kitgit.git_paths(root, args + ["--"] + list(headers)) or [])
    return sorted(out)


def _bodies_of(texts):
    """`{IF id: [(path, text)]}` the grammar reads from `{path: text}`; a text
    the grammar refuses or that will not parse states nothing."""
    stating = {}
    for path, text in sorted(texts.items()):
        try:
            _ids, bodies = gen_arch_map.text_contracts(text, PurePosixPath(path).suffix)
        except (gen_arch_map.ContractsGrammarError, SyntaxError, ValueError):
            continue
        for iid, body in bodies.items():
            stating.setdefault(iid, []).append((path, body))
    return stating


def _registry_rows(root, ref, registry=IF_CSV, id_col="IF-ID", unreadable=False):
    """`({id: row}, unread)`: the tree's rows of `registry` (the interface
    registry by default) under either carrier, example rows left out; `unread`
    names a registry that will not parse, as `<path> does not parse`. With
    `unreadable`, a read git cannot answer is `<path> cannot be read` rather
    than an absent registry (the component registry's read, WI-1026)."""
    stem = registry[: -len(".toml")]
    for suffix in spine_carrier.CARRIERS:
        found = _blobs(root, ref, [stem + suffix])
        if found is None and unreadable:
            return {}, "{} cannot be read".format(stem + suffix)
        text = (found or {}).get(stem + suffix)
        if text is None:
            continue
        rows = spine_carrier.rows_from_text(text, id_col, suffix)
        if rows is None:
            return {}, "{} does not parse".format(stem + suffix)
        return {k: v for k, v in rows.items() if not _kitspine.is_example(k)}, None
    return {}, None


def _changed_paths(root, base, head):
    """The paths `head` (None: the index) changes against `base`, or None."""
    if head is None:
        return _kitgit.git_paths(root, ["diff", "--cached", "--name-only", base])
    return _kitgit.git_paths(root, ["diff", "--name-only", base, head])


def _touches(changed, profiles):
    """Whether the change list reaches a scan surface, its profile, the
    interface registry or the component registry."""
    stems = tuple(r[: -len("toml")] for r in (IF_CSV, CMP_CSV))
    for path in changed:
        if path == "docs/stack.ini" or path.startswith(stems):
            return True
        if any(_on_surface(path, p[0]) or path in p[2] for p in profiles):
            return True
    return False


def handover_lines(root, bases, head=None):
    """The hand-over refusal lines for the tree `head` (None: the index)
    against each of `bases`, `[]` when it passes. A change list git cannot
    produce, or a commit-side registry that will not parse, is a line naming
    it; a parent-side registry that will not parse reads as holding no row.
    Under the interfaces-check opt-out of the checkout at `root` it judges
    nothing.

    Implements: SR-157, LLR-583
    """
    root = Path(root)
    if not read_interfaces_check_enabled(root):
        return []
    label = "the index" if head is None else "commit {}".format(head[:10])
    out = []
    for base in bases:
        changed = _changed_paths(root, base, head)
        if changed is None:
            out.append(
                "{}: the paths it changes against {} cannot be listed; its "
                "contract hand-over was not judged".format(label, base[:10])
            )
            continue
        out.extend(_judged(root, base, head, label, set(changed)))
    return out


def _judged(root, base, head, label, changed):
    """`handover_lines` for one parent, its change list in hand."""
    profiles = (_profile(root, base), _profile(root, head))
    if not _touches(changed, profiles):
        return []
    files0 = _surface_files(root, base, profiles[0])
    files1 = _surface_files(root, head, profiles[1])
    texts1 = _blobs(root, head, files1) or {}
    texts0 = (
        _blobs(root, base, [p for p in files0 if p in changed or p not in texts1]) or {}
    )
    texts0.update({p: texts1[p] for p in files0 if p not in changed and p in texts1})
    rows0, _unread0 = _registry_rows(root, base)
    rows1, unread1 = _registry_rows(root, head)
    if unread1:
        return ["{}: {}; its contract hand-over was not judged".format(label, unread1)]
    found = judge_handover(
        Tree(rows0, _bodies_of(texts0)), Tree(rows1, _bodies_of(texts1))
    )
    lines = [handover_line(label, iid, state, rel) for iid, state, rel in found]
    if _has_source(files0, profiles[0]) and _has_source(files1, profiles[1]):
        lines += _role_lines(
            root, (base, head), label, (rows0, rows1), (texts0, texts1)
        )
    return lines


def _has_source(files, profile):
    """Whether a tree has a scan surface the role hand-over reads: a file under
    its source root, in symbols mode (`_surface_files` lists none in files
    mode)."""
    return any(_on_surface(p, profile[0]) for p in files)


def _role_lines(root, refs, label, rows, texts):
    """The role hand-over's refusal lines (WI-1026, `role_home.judge_roles`)
    over the two trees already read. A commit-side component registry that
    will not parse, or that git cannot read, is a line naming it. A
    parent-side one counts every exact declaration on that side as live
    (`role_home.role_tree`): the parent's citations are over-counted, never
    lost, so the judgement can only refuse more, never pass a refused change.

    Implements: SR-157, LLR-587
    """
    trees = []
    for side, (ref, tree_rows, tree_texts) in enumerate(zip(refs, rows, texts)):
        cmps, unread = _registry_rows(root, ref, CMP_CSV, "CMP-ID", unreadable=True)
        if unread and side == 1:
            return ["{}: {}; its role hand-over was not judged".format(label, unread)]
        live = None if unread else role_home.live_component_ids(cmps)
        trees.append(role_home.role_tree(tree_rows, live, tree_texts))
    return [
        role_home.role_line(label, *found) for found in role_home.judge_roles(*trees)
    ]


def staged_handover_lines(root):
    """`handover_lines` for the commit being made: the index against HEAD, and
    against MERGE_HEAD during a merge. No HEAD yet, or the checkout's
    interfaces-check opt-out, judges nothing.

    Implements: SR-157, LLR-583
    """
    if not read_interfaces_check_enabled(Path(root)):
        return []
    shas = [
        _kitgit.git_out(root, ["rev-parse", "--verify", "--quiet", ref + "^{commit}"])
        for ref in ("HEAD", "MERGE_HEAD")
    ]
    bases = [sha.strip() for sha in shas if sha and sha.strip()]
    if not (shas[0] and shas[0].strip()):
        return []
    return handover_lines(root, bases)


def commit_lines(root, rev):
    """`handover_lines` for one commit against every parent of its commit
    object; a root commit is not judged, and nothing is under the
    interfaces-check opt-out of the checkout at `root` (the merge slot's,
    not the lane commit's own).

    Implements: SR-157, LLR-583
    """
    if not read_interfaces_check_enabled(Path(root)):
        return []
    parents = _kitgit.git_out(root, ["rev-list", "--parents", "-n", "1", rev])
    if parents is None:
        return [
            "commit {}: its parents cannot be read; its contract hand-over was "
            "not judged".format(rev[:10])
        ]
    shas = parents.split()
    return handover_lines(root, shas[1:], shas[0]) if len(shas) > 1 else []


# --- the call form (LLR-584) ----------------------------------------------------

_CALL_FORM_RE = re.compile(r"^request: (?P<req>.*?); answer: (?P<ans>.*)$", re.S)
_TOKEN_RE = re.compile(r"`([^`]*)`|([A-Za-z_][A-Za-z0-9_]*)(\()?")
_NAME_RE = re.compile(r"[A-Za-z_][A-Za-z0-9_]*")


def _crossing_call(row):
    """Whether `row` is a `call` row whose far side names a component other
    than its owner, or an external party."""
    if (row.get("Channel") or "").strip() != "call":
        return False
    owner = _kitspine.seam_owner(row)
    return any(e != owner for e in _kitspine.seam_far_side(row)[1])


def _code_tokens(form):
    """`[(name, shape)]`: each token of `form` written as code."""
    out = []
    for m in _TOKEN_RE.finditer(form):
        if m.group(1) is not None:
            out.extend((n, "backticked") for n in _NAME_RE.findall(m.group(1)))
            continue
        name = m.group(2)
        if m.group(3):
            out.append((name, "followed by a parenthesis"))
        elif "_" in name:
            out.append((name, "containing an underscore"))
        elif re.search(r"[A-Z]", name[1:]):
            out.append((name, "with a capital after its first letter"))
    return out


def call_form_findings(rows, contracts, names):
    """One line per crossing `call` row whose form (`contracts`, the reader's
    output) breaks the grammar `request: <what is passed>; answer: <what
    returns>`, and one per name of `names` (the name reader's frozenset; None
    with no scan surface, judging the grammar alone) its form writes as code.

    Implements: SR-157, LLR-584
    """
    out = []
    for row in rows:
        iid = (row.get("IF-ID") or "").strip()
        if not _crossing_call(row):
            continue
        form = _kitspine.normal_form((contracts.get(iid) or Contract(None, None)).form)
        m = _CALL_FORM_RE.match(form)
        if not m or not m.group("req").strip() or not m.group("ans").strip():
            out.append(
                "IF {} call form is not a typed request and answer: a crossing "
                "call row's form reads `request: <what is passed>; answer: <what "
                "returns>`, in that order".format(iid)
            )
        for name, shape in _code_tokens(form) if names is not None else ():
            if name in names:
                out.append(
                    "IF {} call form names {!r}, a name the declared source defines, "
                    "written as code ({}); a crossing call row's form names no "
                    "symbol".format(iid, name, shape)
                )
    return out


def interface_form_findings(rows, root):
    """The traceability check's form findings over the working tree, the
    reader run once: each stale form cell, then `call_form_findings` with the
    name reader over the declared source root, or none with no surface. They
    join the interface tier's strict failure set. With no tree (`root` None)
    there is nothing to read, and under the interfaces-check opt-out of the
    checkout at `root` nothing is judged.

    Implements: SR-157, LLR-582, LLR-584
    """
    if root is None or not read_interfaces_check_enabled(Path(root)):
        return []
    contracts = effective_contracts(root)
    out = _stale_lines(rows, contracts)
    if not any(_crossing_call(r) for r in rows):
        return out
    src, mode = _arch_scan_profile(Path(root))
    src_dir = Path(root) / src.strip().replace("\\", "/").rstrip("/")
    names = None
    if mode != "files" and src_dir.is_dir():
        names = gen_arch_map.defined_names([src_dir])
    return out + call_form_findings(rows, contracts, names)
