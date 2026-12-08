#!/usr/bin/env python3
"""audit_session.py — the audit's judgement half: an independent critique
session from the enabled route pool, and the briefs it is handed.

The run menu's audit (`audit.py`) runs each part's mechanical half, then hands
its judgement to one or more sessions launched here. Three things live here:

    the route    `select_route(root, entry)`: an entry of the enabled route
                 pool (`docs/agents-enabled` over `docs/agents.toml`), the
                 strong tier's by the router's own selection, or the entry
                 named, if the pool holds it; a refusal when the pool is
                 absent, empty, unreadable or names a route the registry
                 lacks, or holds no eligible route. There is no fallback to
                 the loop's single-model settings.
    the session  `critique(root, route, prompt, event)`: one session through
                 the session service (`session_service.call`), its log
                 recorded like every model call's. The requirement and
                 architecture registries, the test-case registry and the
                 authored runtime flows (`SPINE_PATHS`) are read before and
                 after it; a session that changed any of them is refused, so
                 nothing it found is filed.
    the briefs   `arch_brief(root, bundle)`: the architecture critique's
                 brief over the findings bundle; `hats_briefs(root, scope,
                 size)`: one perspectives brief per batch of needs, each
                 need's applicable perspectives chosen by the roster's own
                 evaluator (`hats.applicable`).

Each brief asks the session to follow the `audit-critique` skill and to end
with a `## Dispositions` section of fenced TOML blocks, the grammar the
intake's filing arm reads (`intake.file_audit_findings`).

Component: CMP-008
Requests: IF-102

Contracts: IF-334 — the interface seam this module declares (process.md §8;
row of record in docs/requirements/interfaces.toml).

Contract IF-334: request: a repository root; for the route, an optional
    enabled entry; for a session, the route, a brief and its event label; for
    the architecture brief, the findings bundle's directory; for the
    perspective briefs, the need scope, all live needs, one need or a set,
    and a batch size; answer: the selected route, or a refusal naming the
    enabled-route file or the model registry and its cause; the session's
    final text with a refusal naming a launch refused, a failed session or
    each registry file the session changed, or none; the architecture brief;
    or one brief per batch of needs, each carrying each need's requirements
    and its applicable perspectives' questions, a note when there is no
    roster or no live need, or a refusal naming an unreadable roster, an
    unknown need or a batch size below one

`select_route`, `critique`, `arch_brief` and `hats_briefs` are the four
calls; `REFUSED` and `FAILED` are the exit codes a caller maps their
refusals to.
"""

import hashlib
import sys
from collections import namedtuple
from pathlib import Path

try:
    import spine_carrier
    from kitlib import spine as _kitspine
    from kitlib.git import git_out
except ImportError:  # pragma: no cover - in-process fallback
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import spine_carrier
    from kitlib import spine as _kitspine
    from kitlib.git import git_out

import agent_route
import hats
import session_service

ROLE = "AUDIT"
# The tier the router selects from when no entry is named (decision D7).
TIER = "strong"
IDLE_TIMEOUT = 900
BATCH_SIZE = 4
# A refusal before a session launches, and a launched session that failed or
# whose output is refused.
REFUSED, FAILED = 2, 1

AGENTS = "docs/agents.toml"
ENABLED = "docs/agents-enabled"
RUBRIC = "docs/rubrics/architecture-decomposition.md"
SR_CSV = "docs/requirements/system-requirements.toml"
SKILL_PATHS = (
    "`.claude/skills/audit-critique/SKILL.md`, or the same file under "
    "`.agents/skills/` or `.gemini/skills/` for your agent"
)
# What a critique session may not change.
SPINE_PATHS = ("docs/requirements", "docs/test", "docs/runtime-flows.md")
# The bundle excerpt a brief carries; the whole file is named beside it.
EXCERPT_CHARS = 20000

ENABLE_HOW = (
    "add a route id from {} to {}, one entry per line, to enable it; the audit "
    "does not fall back to the loop's single-model settings".format(AGENTS, ENABLED)
)

Route = namedtuple("Route", "registry entry")
Critique = namedtuple("Critique", "text refusal code")


# --- the route ------------------------------------------------------------------


def select_route(root, entry=None):
    """`(Route, None)`, or `(None, refusal)`: the route a critique runs on,
    drawn only from the enabled pool.

    Implements: SR-253, LLR-633
    """
    docs = Path(root) / "docs"
    registry, errors = agent_route.load_registry(docs / "agents.toml")
    if errors:
        return None, "{}: {}".format(AGENTS, "; ".join(errors))
    try:
        entries, problems = agent_route.load_enabled_entries(docs / "agents-enabled")
    except agent_route.EnabledUnreadable as exc:
        return None, str(exc)
    if problems:
        return None, "{}: {}".format(ENABLED, "; ".join(problems))
    if not entries:
        return None, "the enabled route pool is empty: {} names no route; {}".format(
            ENABLED, ENABLE_HOW
        )
    tokens = [token for token, _weights in entries]
    tag_rank = agent_route.load_tag_rank(docs / "agents.toml")
    enabled, problems = agent_route.resolve_enabled(tokens, registry, tag_rank)
    if problems:
        return None, "{}: {}".format(ENABLED, "; ".join(problems))
    if entry:
        return _named(registry, enabled, entry, tag_rank)
    chosen, why = agent_route.select(enabled, registry, TIER)
    if chosen is None:
        return None, "{}: {}; {}".format(ENABLED, why, ENABLE_HOW)
    return Route(registry, chosen), None


def _named(registry, enabled, entry, tag_rank):
    found, why = agent_route.resolve_entry(entry, registry, tag_rank)
    if why:
        return None, why
    if found not in enabled:
        return None, "{} is not named on {}; {}".format(entry, ENABLED, ENABLE_HOW)
    return Route(registry, found), None


# --- the session ----------------------------------------------------------------


def spine_digest(root):
    """`{path: sha256 or None}` for each file under `SPINE_PATHS` that git
    tracks or would track (a deleted tracked file reads None), or every file
    there off git."""
    root = Path(root)
    listed = git_out(
        root,
        ["ls-files", "--cached", "--others", "--exclude-standard", "--"]
        + list(SPINE_PATHS),
    )
    if listed is None:
        paths = [
            p.relative_to(root).as_posix()
            for rel in SPINE_PATHS
            for p in (
                [root / rel] if (root / rel).is_file() else (root / rel).rglob("*")
            )
            if p.is_file()
        ]
    else:
        paths = [line for line in listed.splitlines() if line.strip()]
    out = {}
    for rel in sorted(set(paths)):
        try:
            out[rel] = hashlib.sha256((root / rel).read_bytes()).hexdigest()
        except OSError:
            out[rel] = None
    return out


def critique(root, route, prompt, event, timeout=None):
    """One critique session: a `Critique(text, refusal, code)`, the code
    `REFUSED` for a launch refused before it ran, `FAILED` for a failed
    session or one that changed a registry, else 0.

    Implements: SR-253, LLR-633
    """
    root = Path(root)
    row = route.registry[agent_route.entry_route(route.entry)]
    try:
        account = agent_route.account_of(route.registry, route.entry)
        env = session_service.launch_env(root, row, account)
    except (LookupError, session_service.SigninRefused) as exc:
        return Critique("", "the launch is refused: {}".format(exc), REFUSED)
    before = spine_digest(root)
    call = session_service.Call(
        root=root,
        role=ROLE,
        template=row.cmd_template,
        model=row.model or row.id,
        prompt=prompt,
        provider=row.family,
        tier=row.tier,
        route_id=row.id,
        source_event=event,
        env=env,
        timeout=timeout,
        idle_timeout=IDLE_TIMEOUT,
    )
    try:
        outcome = session_service.call(call)
    except (session_service.BlackoutRefused, session_service.HooksOffRefused) as exc:
        return Critique("", "the launch is refused: {}".format(exc), REFUSED)
    after = spine_digest(root)
    changed = sorted(
        p for p in set(before) | set(after) if before.get(p) != after.get(p)
    )
    if changed:
        return Critique(
            outcome.text,
            "the session changed {}: a critique writes nothing to the requirement "
            "and architecture registries, so its output is refused and nothing it "
            "found is filed".format(", ".join(changed)),
            FAILED,
        )
    if not session_service.call_succeeded(outcome):
        return Critique(
            outcome.text,
            "the session failed (exit {}{})".format(
                outcome.code, ", timed out" if outcome.timed_out else ""
            ),
            FAILED,
        )
    return Critique(outcome.text, None, 0)


# --- the briefs -----------------------------------------------------------------

DISPOSITIONS = """End your answer with a `## Dispositions` section: one fenced block per
finding, opening with a line reading ```toml and closing with a line reading
```, both at the start of the line, and nothing else between them but the
block. A block is a candidate work item: `title` (required), and any of
`workstream`, `buildtier`, `planmode`, `sr_refs`, `needs` and `priority`. A
finding the operator must decide carries an `[open_item]` table in its block
with `one_line`, `blast_radius`, `options` and `recommendation`, each a
non-empty string. The prose after a block, up to the next block, is the
candidate's context: its evidence and its scope. With no finding, write no
such section. Each block is filed through intake as a queued work item, and
an open item is filed beside the work item that waits on it; a malformed
block files nothing at all."""

NO_SPINE = (
    "Write nothing to docs/requirements/, docs/test/ or docs/runtime-flows.md, "
    "and commit nothing: a session that changes any of them is refused and "
    "nothing it found is filed."
)


def _excerpt(path):
    try:
        text = Path(path).read_text(encoding="utf-8", errors="replace")
    except OSError:
        return "(the bundle could not be read)"
    if len(text) <= EXCERPT_CHARS:
        return text
    return text[:EXCERPT_CHARS] + "\n... (cut; read the whole file)"


def arch_brief(root, bundle):
    """The architecture critique's brief over the findings bundle in
    `bundle`.

    Implements: SR-253, LLR-631
    """
    bundle = Path(bundle)
    md = bundle / "findings-bundle.md"
    return "\n\n".join(
        [
            "You are an independent critic of this repository's architecture, "
            "the judgement half of its on-demand audit. You did not write the "
            "architecture, and you change nothing in the repository.",
            "Follow the `audit-critique` skill, its architecture procedure: {}.".format(
                SKILL_PATHS
            ),
            "Read the findings bundle {} (every mechanical instrument's output "
            "and exit code; a declared tool marked not installed did not run), "
            "the architecture map {}, the component registry "
            "docs/requirements/components.toml, the interface registry "
            "docs/requirements/interfaces.toml and the authored runtime flows "
            "docs/runtime-flows.md. Judge against the standard {}, citing its "
            "anchors by id.".format(md, bundle / "arch-map.md", RUBRIC),
            "Rank the components by what a refactor would gain, the highest "
            "first, and for each give the evidence and the cut you would argue, "
            "or why it stays whole.",
            NO_SPINE,
            DISPOSITIONS,
            "The findings bundle, as written:\n\n" + _excerpt(md),
        ]
    )


def _scope(needs, scope):
    """`(needs, None)` in scope order, or `(None, refusal)`."""
    if scope.strip().lower() == "all":
        return needs, None
    by_id = {str(n.get("id")): n for n in needs}
    wanted = list(dict.fromkeys(t.strip() for t in scope.replace(";", ",").split(",")))
    wanted = [t for t in wanted if t]
    unknown = [t for t in wanted if t not in by_id]
    if unknown or not wanted:
        return (
            None,
            "unknown need(s) {}: the scope is all, one live need, or live needs joined by commas ({})".format(
                ", ".join(unknown) or "(none named)", ", ".join(sorted(by_id))
            ),
        )
    return [by_id[t] for t in wanted], None


def _need_section(roster, need, srs):
    nid = str(need.get("id"))
    citing = [r for r in srs if nid in _kitspine.refs(r.get("SN-Refs"))]
    lines = ["### {} — {}".format(nid, " ".join(str(need.get("need") or "").split()))]
    lines.append("System requirements citing it:")
    lines += [
        "- {} — {}: {} (perspectives recorded: {})".format(
            r["SR-ID"],
            r.get("Title") or "",
            " ".join(str(r.get("Requirement") or "").split()),
            r.get("Hat-Refs") or "none",
        )
        for r in citing
    ] or ["- none"]
    lines.append("Applicable perspectives:")
    lines.append(
        hats.brief_block(hats.applicable(roster, hats.context_from_need(need)))
    )
    return "\n".join(lines)


def _hats_brief(roster, batch, srs, number, total):
    return "\n\n".join(
        [
            "You are an independent critic putting the declared perspectives to "
            "stakeholder needs, the perspectives judgement of this repository's "
            "on-demand audit: batch {} of {}. You change nothing in the "
            "repository.".format(number, total),
            "Follow the `audit-critique` skill, its perspectives procedure: {}.".format(
                SKILL_PATHS
            ),
            "For each need below, put each applicable perspective's question to "
            "the need's system requirements, and answer one thing per "
            "perspective: does the failure it listens for stand unaddressed? A "
            "missing obligation is a candidate work item for a system "
            "requirement under that need, naming the perspective; a question "
            "the operator must decide is an open item.",
            NO_SPINE,
            DISPOSITIONS,
        ]
        + [_need_section(roster, need, srs) for need in batch]
    )


def hats_briefs(root, scope="all", size=BATCH_SIZE):
    """`(briefs, note, refusal)`: `[(label, brief)]`, one per batch of at most
    `size` needs in scope order; a note and no brief when there is no roster
    or no live need; a refusal for an unreadable roster, an unknown need or a
    size below one.

    Implements: SR-253, LLR-632
    """
    root = Path(root)
    if size < 1:
        return (
            [],
            "",
            "the batch size is {}: a batch holds one need or more".format(size),
        )
    try:
        roster = hats.load(root)
    except hats.HatsError as exc:
        return [], "", "the perspectives roster cannot be read: {}".format(exc)
    if not roster:
        return (
            [],
            "no perspectives roster at {}: nothing to put".format(hats.ROSTER_REL),
            None,
        )
    needs = [
        n
        for n in spine_carrier.load_needs(root / hats.NEEDS_REL)
        if not _kitspine.is_example(str(n.get("id") or ""))
    ]
    if not needs:
        return [], "no live stakeholder need: nothing to put", None
    chosen, refusal = _scope(needs, scope)
    if refusal:
        return [], "", refusal
    srs = spine_carrier.load(root / SR_CSV, "SR-ID", keep_examples=False)
    batches = [chosen[i : i + size] for i in range(0, len(chosen), size)]
    return (
        [
            (
                "batch-{}".format(i + 1),
                _hats_brief(roster, batch, srs, i + 1, len(batches)),
            )
            for i, batch in enumerate(batches)
        ],
        "",
        None,
    )
