# 001 — REVIEW (WI-1157, build review, round 1)

- **Work under review:** WI-1157, the complexity census measuring PowerShell
  functions by SonarSource's cognitive-complexity rules: `maint/wi-1157` at
  `7c5e11860` (`1a8763869..7c5e11860`).
- **Reviewer:** an independent Claude Opus 5.5 sub-agent, given the spec
  (`docs/archive/work/complete/WI-1157-ps-cognitive-complexity.md`, with the
  operator's 2026-12-12 ruling in its Trust section) and the diff. It did not
  build the work.
- **Opus only.** This is one model family's pass. A cross-family review
  (agy, Codex) is still owed before the merge.
- **Handling:** each finding's disposition is in the spec's Deliverable,
  "Review, round 1".

The verdict, as the reviewer returned it:

Verdict: CHANGES-REQUESTED

Ran: test_check_complexity_ps, test_check_complexity, test_check_readability, test_flag_axis: 145 passed; finder modules, ratchets, import layers, env gates, dependency ledger: 124 passed; enforce with pwsh and hidden: OK 162 rows, exit 0 both. Hand count HooksReading = 10 matches. scripts/dev-setup.ps1 via --include: max 10.

1. MAJOR — check_complexity.py:452 `_powershell` re-reads each read file with path.read_text(encoding="utf-8-sig") to count lines; a UTF-16 LE BOM file (PowerShell 5.1 Out-File default) or cp1252/ANSI file that pwsh parses fine crashes every mode with UnicodeDecodeError, exit 1, even report mode (only when pwsh present). Probe: `function Get-A { if ($x) { "café" } }` saved cp1252, and a UTF-16 LE BOM file -> report/enforce exit=1 UnicodeDecodeError. Fix (preferred): take line counts from the helper's parse (per-file `lines` field or EndOfInput token line) so the census never decodes PowerShell in Python; minimum: catch UnicodeDecodeError and count from bytes. Add a UTF-16 BOM case through real pwsh (and a cp1252 case).
2. MINOR — tests don't pin half of LLR-646's nesting rules. One-line mutations of ps_helper.ps1 that all still pass the 50 tests: switch body not nested; catch body not nested; trap body not nested; ternary arms not nested; FunctionMemberAst dropped from Test-TopLevel (class method gets no row); multi-line token counted on first line only (SLOC). Fix: parametrized cases — `switch ($v) { 1 { if ($b) { 1 } } }` = 3; same with if inside catch body, trap body, ternary arm; top-level `class K { [void] M() { ... } }` gives no row; here-string spanning lines for SLOC.
3. MINOR — TC-770 tests use one .ps1 only; no test has one file read and another unread in the same tree. Probe /tmp/p3 (a.ps1 read and grown, b.ps1 parse error) behaves correctly (NOTICE b.ps1; FAIL a.ps1::A 3 -> 6 exit 1; restamp re-stamps 1 row, carries 1 over) but unpinned. Add that two-file case through the stub.
4. MINOR — "the same Sonar rules" (check_complexity.py:23, LLR-206 "same rules in PowerShell's terms") overstates parity: Python census charges +1 per recursive call (_h_call); Sonar charges labelled break/continue; ps helper charges neither (LLR-646 says so). Probes: `function Rec { param($n) if ($n -gt 0) { Rec ($n - 1) } }` scores 1 (Python equivalent 2); `break outer` at depth 3 scores 6, Sonar 7. Not in docs/decisions/maint-wi-1157.toml. Fix: add direct-recursion (CommandAst whose GetCommandName() equals enclosing function name) and labelled-jump (Break/ContinueStatementAst with non-null Label) increments with tests; or record D-003 and reword.
5. NIT — SLOC counts blank lines inside a here-string; Python's doesn't (PS sloc 9 vs Python 6 for same body). As LLR-646 words it; parity gap. Fix or say so.
6. NIT — check_complexity.py:101 `POWERSHELL` duplicates ps_reader.EXTENSIONS; import it.
7. NIT — check_complexity.py:547 report-mode notices are untagged stdout lines among TSV rows (other non-row lines start with `#`). Send to stderr or prefix `#`; update tests.
8. NIT (pre-existing WI-1153, now load-bearing for a gate) — ps_reader.py:129/:152 cache under shared temp dir keyed on root-path hash; another user on a multi-user host could plant powershell.json; save_cache writes in place, and check.py --jobs 0 runs duplicates census and complexity concurrently (torn write possible; costs a re-run). Fix: temp file + os.replace; per-user cache dir or ignore a cache file not owned by current uid.
9. NIT, process — builder edited the effort doc's switch line to match its own unreviewed D-001 before review, then archived it. None needed if operator accepts D-001.

Decisions: D-001 (switch takes nesting increment) — agree (Sonar white paper lists switch among nesting increments; Python _h_match charges 1+nesting). D-002 (surface = project-trajectory/scripts/** and tests/**, same as Python census, OI-68) — agree; root scripts/dev-setup.ps1 is the dogfooded copy of the measured template, max 10.

Found sound: scoring of if/elseif/else, ternaries, try/catch/finally, trap, script blocks, nested functions, dynamicparam/process, switch with script-block condition, class methods top=false, logical-operator runs; malformed files give per-file parse errors; not-read logic can't let a measured row escape or re-stamp drop/alter rows; cache key = helper sha256; other callers (check_readability, flag_axis) unchanged; records accurate apart from finding 4.

Could not check: Windows/macOS/CI execution; run_menu iterate / full suite; Sonar Java reference on parenthesized && runs.
