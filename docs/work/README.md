<!--
Component: CMP-006

Contracts: IF-023, IF-024, IF-054, IF-079, IF-159 — the interface seams this
directory declares (process.md §8; rows of record in
../requirements/interfaces.toml).

Contract IF-023: the work-item registry: one Markdown spec file per row, named
    for its id, opening with TOML front matter between two fence lines that
    carries id, title, workstream, sr_refs, needs and the optional scheduling
    keys, then a body that is empty or one Deliverable section; a row's status
    is the directory holding it, the work folder holding the rows in flight and
    its archive the four terminal states

What the one spec parse refuses, and how the registry's readers report a
refused spec, is LLR-388's.

Contract IF-024: the work-item registry read as the roadmap graph: each row's
    id, title and needs edges, its status the directory its spec file sits in
Contract IF-054: the work registry read for readiness: each row's status; its
    needs edges, each a work-item or open-item id, a tilde marking a soft edge;
    the optional priority (an integer, absent 0), exclusive keys (absent
    empty), estimated tokens and safety class (absent unclassified); a
    placeholder row holding a title, a safety class, its open-item edge and a
    spec reference

What the readiness read does with these keys is LLR-058's and LLR-288's. Ruling
an item updates every open row citing it in the same commit (LLR-298): its
Done-when gains the decided criteria citing the item (a gate on a person's act
gets a confirmation criterion), its `specref` names a real spec (LLR-299), and
its title, build tier, `sr_refs` and safety class move where the ruling changes
them, or the row closes.

Contract IF-079: the work-item registry in two interchangeable forms: the spec
    folder, one Markdown file per row with TOML frontmatter between fence lines
    and the deliverable in its body, its filename the row's id and a slug of
    its title, its status the directory it sits in; and the legacy
    comma-separated form, one row per line
Contract IF-159: one work item's spec file under its status directory: TOML
    frontmatter between fence lines, the deliverable in the body, the filename
    the row's id and a slug of its title, UTF-8 with LF line ends on every
    platform

Moving a file between the status directories is a state change, not a write of
this format.
-->

# The work-item registry (`docs/work/`)

One work item is one Markdown spec file in this folder, and **status is the
DIRECTORY** — never a frontmatter field — so moving the file is how state
changes and there is exactly one home for the fact. The spec format itself
(frontmatter keys, the backward-only `## Deliverable` body, the filename rule)
is documented in the [WI-000 exemplar](queued/WI-000-example.md) beside this file.

| Location | Status |
|---|---|
| `draft/WI-###-<slug>.md` | `draft` — written down, not claimable |
| `queued/WI-###-<slug>.md` | `queued` — filed, unclaimed |
| `active/<branch>/WI-###-<slug>.md` | `active` — claimed by that branch |
| `deferred/WI-###-<slug>.md` | `deferred` — a decision to park; not now |
| `../archive/work/complete/WI-###-<slug>.md` | `done` — it shipped |
| `../archive/work/cancelled/WI-###-<slug>.md` | `cancelled` — it never will |
| `../archive/work/partial/WI-###-<slug>.md` | `partial` — a lane stopped early; the per-close report under `docs/handbacks/` is the event's identity, and continuing the work mints a successor |
| `../archive/work/restructured/WI-###-<slug>.md` | `restructured` — a consolidation ABSORBED it into a successor; its scope text stays byte-identical and its Deliverable is the one line `Restructured into WI-<successor>.` |

`SPEC_STATUS_DIRS` in `scripts/kitlib/registry.py` is the authority this table
restates, and the readers **raise** on a directory outside that set rather than
skip it quietly — so inventing a folder here takes rows OUT of the registry
instead of adding a state to it.

Readiness follows IF-054; operator gates follow IF-073 in `requirements/open-items.toml`
(the registry header). `needs` names work items, and the open items a row waits
on (`OI-###`): ruling one updates the rows citing it in the same commit.

## A terminal row STAYS in the registry — under the archive (WI-504)

`complete/`, `cancelled/`, `partial/` and `restructured/` are the four terminal
states, and a row
that reaches one stays in the registry permanently — but not in THIS directory.
`docs/work/` holds only rows still in flight; the terminal four live one
directory deeper, under `docs/archive/work/`, so an agent listing the active
workspace meets only the frontier instead of wading through hundreds of closed
rows to find it (OI-55, ruled 2026-08-22). Nothing is deleted and nothing stops
being **live data**: `kitlib.registry.read_spec_rows` reads `docs/work/` and
`docs/archive/work/` as ONE registry (`spec_roots`), so a closed row is still a
predecessor successors' `needs` edges resolve against, a `sr_refs` trace link,
and a row the dashboard counts — status is still the directory, only its parent
changed. `docs/work/archive/` itself must still never exist: that was the
PRE-WI-384 shape, one folder holding two terminal states behind a `disposition`
attribute; splitting it into `complete/` and `cancelled/` is precisely what
deleted that attribute and its validator, and moving the split three under
`docs/archive/work/` does not revive it — each keeps its own directory,
now beside the others one level further out.

`restructured/` is the fourth word and the newest (the 2026-09-02
backlog-restructure plan §1.6). It exists because the other three cannot carry
an ABSORBED row: `cancelled` says the scope was refuted — and says it loudly,
since `intake.context_block` briefs every later row on the same SRs with the
cancelled precedent "do not re-propose the refuted", which would tell an
absorbed row's own successor not to build it — while `partial` says a lane
stopped early and owes a per-close report and a disposition, neither of which a
consolidation produces. A restructured row was carried onward: same scope text,
one-line Deliverable naming the successor, and its inbound hard edges re-pointed
to that successor at the close (an edge still naming it is reported as a dead
one, never silently satisfied).

What *does* archive is the other artifact: the narrative **spec-of-record** under
[`../specs/`](../specs/), which lives only while its WI is open and moves to
`docs/archive/specs/` at close (rule **R-F**). Two artifacts, two lifecycles —
the registry row is permanent, the spec-of-record is not.
