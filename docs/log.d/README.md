<!--
Component: CMP-008

Contracts: IF-156, IF-168 — the interface seams this directory declares
(process.md §8; rows of record in ../requirements/interfaces.toml).

Contract IF-156: the log fragment drop-box, a directory of Markdown fragments:
    one file per session, named by its id, a hyphen and a nonempty slug; each
    opening with a second-level heading of its own, none of the log's three
    reserved section headings (Sittings, Decisions log, Audit log); its
    relative links written relative to the drop-box; a dotfile is not a
    fragment
Contract IF-168: the log fragment drop-box's two writes: a session adds one
    fragment under the fragment grammar, and the trunk step's log compile
    removes each fragment it appended

What the trunk step's log compile does with each fragment, and when it refuses,
is LLR-137's.
-->

# `docs/log.d/` — the log fragment drop-box

Session records wait here to be folded into [`docs/log.md`](../log.md). A work
branch never edits the log itself: it drops one fragment, and the serial trunk
step appends every committed fragment in git-derived merge order and deletes it.
That is what keeps `docs/log.md` off the merge-conflict surface — two branches
that both wrote history land two files, never two edits to one file end.
