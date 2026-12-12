"""The duplicate finder's package (WI-1152): the parts `check_duplicates.py`
composes, one theme per module, the shape `rendering/` has for the dashboard.

  * `units`         — the unit record and the language-reader seam
  * `python_reader` — the Python reader (the one family WI-1152 ships)
  * `join`          — the exact weighted-Jaccard self-join
  * `modes`         — the identical, similar and behaviour modes, the filters
  * `declared`      — reading the rules and reviewed files
  * `suppress`      — applying the reviewed file
  * `rules`         — the rule mode and the code map
  * `scope`         — the tree, the test tag and `--changed-since`
  * `report`        — the renderings and the census

Stdlib only; it imports `kitlib` and nothing else of `scripts/`, and nothing
in `kitlib` imports it.

Component: CMP-007
"""
