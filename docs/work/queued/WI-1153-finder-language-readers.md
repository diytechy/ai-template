+++
id = "WI-1153"
title = "The duplicate finder reads PowerShell, the brace languages and shell, and reports a function defined twice in one file"
workstream = "process"
sr_refs = ["SR-182", "SR-216"]
needs = ["WI-1152"]
specref = "docs/specs/modularity-port.md#wi-1153-the-finders-readers-for-other-languages"
buildtier = "medium"
safety_class = "ordinary"
priority = 2
planmode = "single"
+++

## Context

Filed on trunk on 2026-12-11 with WI-1152, at the operator's word. Adopters
write PowerShell, TypeScript, C#, Go, Rust, Java/Kotlin, C/C++ and shell, and
WI-1152's finder reads Python only. The effort doc's section for this row
states each reader's normalization, its extensions and comparison families,
and its recorded known limits. A downstream review found and fixed many lexer
defects over five rounds; the section lists the constructs the reader must
handle. PowerShell is read through `pwsh` when it is present and reported as
not read when it is absent.

## Scope answers

- **S1.** One deliverable: the readers and the redefinition report. PowerShell
  complexity is WI-1157.
- **S2.** No authority moves: the finder stays report-only.
- **S3.** The language set is enumerated in the effort doc's extension table,
  with each language's comparison family. Every finder mode applies to every
  language's units, and units compare only within one family.
  - `.psd1`, `.cmd` and `.bat` are scanned for rule fingerprints and hold no
    units.
  - Any other extension is not read.
  - Units in a file whose lexing fails are skipped, with a notice.
  - The known limits are named in the spec and stay outside the promise.
- **S4.** `planmode = "single"`: it touches several readers and promises
  behaviour over each language's units.
- **S5.** New reader modules behind the finder's unit interface, one `pwsh`
  helper script, and a per-repo cache under the system temp folder. The cache
  is a new state, keyed on each file's modification time and size, and
  disposable at any time.
- **S6.** Needs WI-1152 (the finder these readers feed). `pwsh` is a system tool,
  used only when present; its row in `docs/dependencies.md` (tier `system`,
  optional) lands with this critique's dispositions, before the build. Absent,
  PowerShell is reported as not read. No new package.
- **S7.** No block-level mode. That is deferred, per the effort doc.

Critiqued 2026-12-11 by Sol (low) and Hydrogen (high), both
CHANGES-REQUESTED. Every finding was adopted:
- the `pwsh` ledger row;
- the extension and family table, with the modes stated, in S3 and the
  effort doc.

The record is `docs/reviews/2026-12-11-scope-critiques/modularity-port.md`.

## Done-when

- [ ] For each language, a test proves that identical and renamed copies match,
      and that a changed operator or constant does not. For PowerShell, a test
      also proves that a `$(...)` inside a string keeps its tokens.
- [ ] Each construct the spec lists is read correctly, with a test for each:
      - regex literals;
      - nested template literals;
      - Rust raw strings and macros;
      - shell heredocs;
      - C `void` functions, C++ `Foo::Bar` and initializer lists;
      - generic methods;
      - object-literal members;
      - typed and defaulted arrow functions;
      - statements without semicolons;
      - empty PowerShell here-strings.

      Each test is proved by a one-line breakage, quoted.
- [ ] A function defined twice in one PowerShell or shell file is reported with
      both lines. Nested functions of the same name in different outers are
      not reported.
- [ ] `.psd1` comments are blanked before the rule scan.
- [ ] Every extension in the effort doc's table is read into its family, and an
      extension outside it is not read.
- [ ] The rows stating this are drafted, evidence regenerated, the RESYNC entry
      written (it says `pwsh` is optional), and `trace.py --strict` and
      `check_trajectory.py --strict` clean.
