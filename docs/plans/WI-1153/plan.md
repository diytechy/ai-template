# Plan: WI-1153 — the duplicate finder's readers for other languages

- **Work item:** `WI-1153` (spec `docs/work/queued/WI-1153-finder-language-readers.md`)
- **Spec of record:** `docs/specs/modularity-port.md`, "WI-1153: the finder's
  readers for other languages", with its extension and family table
- **Critique record:** `docs/reviews/2026-12-11-scope-critiques/modularity-port.md`
- **Branch:** `maint/wi-1153`, cut from `claude_online` at `79143a31e`
- **Ids:** SR 258 to 260, LLR 671 to 700, TC 791 to 820, IF 350 to 360 (the
  brief's ranges); no WI id.
- **Planner:** written by the builder (no external planner was available in
  this session).

This plan settles the choices the spec leaves to the builder. What the effort
doc states is the effort doc's and is not restated.

## 1. Where the readers live

Every reader sits behind WI-1152's seam (`units.Reader`: `family`,
`extensions`, `read`, `blank`, `is_test`) and joins `readers.READERS`. No mode
changes, except the one new report (section 4).

| Module (`project-trajectory/scripts/duplicates/`) | Owns |
|---|---|
| `token_units.py` | one unit from a classified token span: the identical key, the token stream, the behaviour features, the direct calls and the code lines. Every lexer-based reader and the PowerShell reader build units through it. |
| `brace_lex.py` | the brace languages' lexer, one table of options per family (comment forms, string forms, regex literals, raw strings, char literals or Rust lifetimes, preprocessor lines) |
| `brace_units.py` | bracket matching and unit recognition over the lexed tokens: keyword forms (`function`, `fn`, `fun`, `func`), keywordless declarations (a type before the name, or a class body), method shorthand in a class body or object literal, bound arrow functions, containers (class, struct, interface, impl, trait, object, record), C++ `Foo::Bar` and initializer lists |
| `brace_reader.py` | one reader per family, the likely-local rule and the keyword sets |
| `shell_reader.py` | the shell lexer (heredocs, quotes, substitutions) and its units |
| `ps_scan.py` | a PowerShell comment and string scanner in Python, for the rule scan's blanking of `.ps1`, `.psm1` and `.psd1` (it needs no `pwsh`) |
| `ps_reader.py` | the PowerShell reader: one `pwsh` pass per run, the cache, and units from the helper's output |
| `ps_helper.ps1` | the helper `pwsh` runs: PowerShell's own parser over every listed file |
| `scan_only.py` | the rule-scan-only readers: `.psd1` (PowerShell scanner) and `.cmd`/`.bat` (`REM` and `::` lines) |

Each module stays under the module-size threshold and each function under
cognitive complexity 15, so neither ratchet takes an entry. The package keeps
importing only the stdlib and `kitlib`.

## 2. Families

As the effort doc's table: `python`, `powershell`, `js` (JS and TS one
family), `csharp`, `java`, `kotlin`, `go`, `rust`, `c` (C and C++ one
family), `shell`. `.psd1`, `.cmd` and `.bat` readers return no units.

## 3. The brace languages and shell

- **Likely locals** (the identical mode's blind renaming): an identifier
  starting with a lowercase letter or `_`, not a keyword or primitive type of
  its family, not called (`name(`), not reached through a member (`.`, `->`,
  `::`, `?.` before it) and not a namespace head (`::` after it). Shell:
  variables (`$x`, `${x}`, an assignment's target, a `for` variable) whose
  names start lowercase.
- **The key** is the span's tokens from the function keyword (or the name,
  for a keywordless declaration; or the parameter list, for an arrow
  function) to the closing brace, comments and layout out, the own name as
  `$f`, likely locals renamed in order of first use; literals kept, so a
  changed constant or operator is another function.
- **The token stream** abstracts likely locals to `$v`, strings to `$s`,
  numbers to `$n`, the own name to `$f`.
- **Behaviour features:** `call:` each called name, `attr:` each member read,
  `const:` each literal, `param:` each likely local in the parameter list,
  `kw:` each PowerShell `-Parameter`. Shell: `call:` each command.
- **Direct calls:** a bare-name call, origin `""` (these readers resolve no
  imports, so a wrapper is judged within one file); `this.f()` / `self.f()`
  and, in a class body, a bare call also count as the own class's.
- **Code lines:** the distinct lines a token strictly inside the body's braces
  starts or ends on.
- **A lexing failure** (an unterminated string, comment, template or heredoc
  quote; unbalanced brackets) raises `ReadError`: the file's units are
  skipped with a notice. A heredoc with no terminator runs to the end of the
  file, as bash reads it.
- Tokens inside a template's `${...}` are never recognized as units (the
  recorded known limit).

## 4. Redefinition

A new finder mode, `redefinition`, in the default mode set and selectable
with `--mode`: in a `powershell` or `shell` file, two units with one
qualified name (PowerShell case-insensitively) are one finding listing both
members, the note naming both lines, "only the later definition runs". A
nested function is qualified by its outer, so same-named inners of two outers
differ. It is never suppressed by the reviewed file (a redefinition is a
defect, not a judged copy): the reviewed file's modes are unchanged, and
`--emit-suppressions` skips it, as it skips the rule mode.

## 5. PowerShell

- **One `pwsh` pass:** `ps_reader` lists every PowerShell file of the run
  whose cache entry is missing or stale into a temporary list file and runs
  `pwsh -NoLogo -NoProfile -NonInteractive -ExecutionPolicy Bypass -File
  ps_helper.ps1 -ListPath <list> -OutPath <json>` once. A reader gains an
  optional `prepare(root, rels, notices)` step, a no-op by default, which
  `check_duplicates.read_units` calls once before reading.
- **The helper's output** (documented in its header and in `ps_reader`):
  per file, its parse errors, its token list (kind, text, offsets, line, end
  line, flags; an expandable string's nested tokens follow it, flattened,
  so `$(...)` keeps its tokens) and its functions (name, extent offsets and
  lines, parameter names). Python does the rest: qualified names by extent
  nesting (`Outer.Inner`), the span from the `function` keyword, locals
  (variables that are not automatic or scope-qualified, compared
  case-insensitively), and the key, stream, features and calls through
  `token_units`.
- **The cache:** `<system temp>/kit-duplicates/<hash of the root path>/powershell.json`,
  each file's result keyed on its modification time (ns) and size, the whole
  cache keyed on the helper's digest. A corrupt or unwritable cache is
  ignored; it is disposable at any time.
- **Not read:** `pwsh` absent, a failing run (non-zero exit, timeout, no or
  bad output) or a file whose parse has errors: each file not read gets a
  notice, "PowerShell not read (...)", and its units are skipped. A cached
  result is read without `pwsh`.
- **The rule scan** blanks `.ps1` and `.psm1` with `ps_scan`, so it runs
  with or without `pwsh`; `read_units` blanks a file independently of reading
  its units (for Python both parse the same text, so nothing changes there).

## 6. Tests

- `tests/test_duplicates_brace.py`: per family, identical and renamed copies
  match and a changed operator or constant does not; each listed construct
  read correctly.
- `tests/test_duplicates_shell_ps.py`: shell units, heredocs, redefinition;
  the PowerShell scanner (`.psd1` blanking, empty here-strings); `pwsh`
  absent and failing reported as not read; the cache.
- **The `pwsh` stub:** `tests/fake_pwsh.py`, a test-only stand-in run as
  `python fake_pwsh.py <the helper's arguments>`, which tokenizes the small
  test sources by regular expressions and writes output of the helper's
  documented shape. It exercises the Python side only; it is not PowerShell's
  parser. The tests that run the real helper are parametrized over the stub
  and real `pwsh`, the real case skipping with "pwsh not installed" when it is
  absent. Those real-`pwsh` checks are owed to a machine with `pwsh`.
- The extension table: every extension read into its family, `.txt`, `.rb`,
  `.php` and `.swift` not read.
- Each test is run against a one-line breakage and the red line quoted in the
  Deliverable.

## 7. Rows

New Drafted rows from the brief's ranges: LLRs for the brace and shell
readers, the PowerShell reader and its cache, the redefinition report, and
the scan-only readers and rule-scan blanking; TCs for each Done-when bullet.
LLR-709 (Drafted) is amended text-only for the reader list and the
`prepare` step. No accepted row changes. The bootstrap manifest gains the new
modules and the helper; the RESYNC entry lists them and says `pwsh` is
optional.
