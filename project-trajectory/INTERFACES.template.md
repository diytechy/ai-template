# Cross-Project Interfaces (IF-###)

<!-- kit-only -->
Copied into a new repo as `docs/interfaces.md` by `scripts/bootstrap.py`.
<!-- /kit-only -->
Owned by the **System Engineer** hat. Use this when a project provides or
consumes a contract shared with another project/repo, or — intra-repo — when
module-to-module seams are worth declaring (process.md §8); a single-module
standalone deliverable skips it.

It keeps interlinked projects honest without heavy multi-repo machinery: each
shared contract gets one stable id, one home, and a link back into the same
`SN→SR→LLR→TC` spine. The registry is `requirements/interfaces.toml`; this page
is the thin, human-readable index over it.

---

## Why a separate registry

A cross-project link is a requirement with an *external* counterpart, so it
needs the things ordinary requirements have — an owner, an acceptance contract,
a test — **plus** a version and a `Status` the other side can rely on.
Putting these in one place stops the classic failure of interlinked projects:
each side assumes a slightly different contract and they rot apart silently.

## ID scheme & columns

`IF-###` — Cross-Project Interface. Zero-padded, stable, never reused (its own
namespace, parallel to SN/SR/LLR/TC).

| Column | Meaning |
|---|---|
| `IF-ID` | Stable id for this interface. |
| `Owner` | **Required.** The providing *thing*, in the one spelling `Consumers` uses: a component id (`CMP-###`, a live row of `components.toml`) or an `external:` party on the list the registry header declares (`# External party: <name>`, one line each). **Never a requirement id, and never a file**: the owner is the producing component — the writer's for a generated file, the one a hand-edited file's header declares, the one producing what lands in a directory medium. Any other owner is a `trace.py --strict` finding. |
| `Requestors` / `Consumers` | **The far side names the direction — exactly one of the two is set**, a **list** either way. `Requestors` put information *into* the surface the owner defines (they call the function, invoke the CLI, set the env var, write the file); `Consumers` take what the owner emits (they read the file, the exit code, the stdout). The owner defines the surface in both cases; the key says which way the information runs, so one row is one direction by construction — a call is one row, a CLI's arguments and its exit code are two. Both or neither is a finding. Each entry takes the owner's forms, a component id or a declared `external:` party (an open-ended class is a party too: `external:downstream adopter`); anything else is a `trace.py --strict` finding. A `call` row owned by component Y naming X among its requestors is what covers an import from a file of X into a file of Y. An entry naming a component other than the owner hands over to code: once a file of that component cites the row on a `Consumes: IF-###` or `Requests: IF-###` line below its `Component:` line, the entry is generated from those tags, a commit dropping its last tag while the row still names it is refused, and a taken `call` requestor covers only an import from a file carrying its tag; an `external:` entry and the owner's own stay authored. |
| `Channel` | **Required, closed**: what crosses, typed — `cli` (an invocation surface: argv), `exit-code` (a finite code alphabet), `stdout` (emitted text: findings, a report), `file` (a file or directory medium with a schema), `call` (an in-process API), `env` (an environment variable or launcher slot), `git` (repository state), `bytes` (opaque content). A dial read from a config file is `file`; a source tree walked by AST is `file`. |
| `Data` | Optional. The interface's **form**, what both sides must agree on to connect: the finite alphabet when there is one (`0 pass · 1 fail · 2 usage`, `off | ask | deny`), a schema, and for a crossing `call` row `request: <what is passed>; answer: <what returns>`, naming no symbol (a `trace.py --strict` finding otherwise); its behaviour belongs to the requirement rows that constrain it. No work-item id, no decision citation, no rationale connective; a named symbol or path must resolve (warn-first). **One home at a time:** you write it until one file of the owner's component (for an `external:` owner, a component on its far side) states the `Contract IF-###:` body; from then the body is the form and `trace.py --regen-forms` writes this cell from it, a stale cell failing `--strict` (process.md §8). |
| `Rationale` | **Why the seam is drawn here.** Empty is allowed; the argument, never the citation. |
| `VerifiedBy` | Optional, and **empty is a real answer**: "verified in its own right". Filled, it names the parent whose tests cover a *low-level* seam — a `TC-###` or an `LLR-###` — so building blocks are not forced into a test each. Warn-first that the pointer resolves; nothing reads whether the named test really exercises the seam. |
| `CarriedBy` | Optional. **Interface composition** — a constituent naming the bundle that carries it (`IF-###`). A constituent is still one owner and one channel; the bundle is the unit a consumer pins. The carriage graph must resolve and be acyclic; depth past 2 warns. Empty means "not a constituent", which is most rows. |
| `Version` | Contract version the other side codes against (e.g. `v1`, a semver, a schema hash). |
| `Status` | **Closed**, and the row's **one** maturity field: `Drafted` · `Accepted` — the spine's own words, shared with `external.toml`. `Founded` is **not applicable** to this tier: it means settled *and demonstrated*, while an acceptance says only that the seam is agreed. Flipping a cell to `Accepted` is an operator act in a reviewed commit. |
| `interface_from_external` / `interface_to_external` | The directional tie-back to a `B-##` crossing in `external.toml`, present **only** when this row REALIZES one — `from` for an IN crossing, `to` for an OUT one, both for in/out. A row with neither is an internal seam; that absence IS the statement. A row whose owner and far side are *all* `external:` parties has no in-tree endpoint — no component whose file can hold our reading of the surface — and `trace.py --strict` refuses it. |
| `bridged_by` / `coincident` | Optional, read only on a row with a tie-back above. `bridged_by` names the assumptions (`DA-###`, `assumptions.toml`) carrying this seam's reading to a stakeholder's outcome; `coincident` says why its reading IS the outcome. A boundary row with neither is one `trace.py` advisory; a `bridged_by` entry no assumption row declares is a `--strict` finding. Neither is checked until `assumptions.toml` holds its first real row. No requirement id goes here: an interface lists no requirement it carries. |
| `Notes` | Free-form; argument, never citation. The `source`/`sink` honesty valve lives here — `source` marks the row's `Owner`, `sink` its far side, silencing the missing-seam coverage warn for that side (see the registry's `-000` row). |

## Rules (keep links from rotting)

- **One definition, one home.** One file of the owner's component holds the
  authoritative definition (`Contracts:` marker + `Contract IF-###:` bodies);
  the far side links it by `IF-ID` and never re-states it. If both repos
  describe the shape, they will diverge — link instead. **The gate is armed,
  and it is uniqueness:** at most one file on the scan surface (your
  `[paths] src` plus the files `docs/stack.ini` `[arch-map] headers` lists)
  states each body, and that file's `Component:` header names the owner — for
  an `external:`-owned row, a component on its far side, our reading of a
  surface we do not own. Two bodies, a body in another component's file, a
  declaration with no body and a header the contract grammar refuses are
  `check_trajectory --strict` findings; a row no file states yet is valid, its
  `Data` cell the contract until code states it. The
  retired cells (`Contract`, `Provider`, `Req-Refs`, `Signal`, `SignalNote`,
  `Component`)
  are `trace.py --strict` findings wherever they still appear. A CSV registry
  may carry the same `#` header; every kit reader strips it.
- **Every interface is backed by a TC.** A seam this repo owns needs a contract
  test that asserts the published shape; a seam an `external:` owner serves
  needs a test (or recorded fixture/mock pinned to `Version`) proving we read or
  request it correctly. No interface ships untested. No requirement id is
  stated on the row.
- **`IF-` ids are repo-local — never reuse an id across repos.** Each repo owns
  its own `IF-###` space, so `IF-007` in two repos are *different* interfaces
  that merely share a string (MULTI_REPO.md §3.3 — they would collide the
  moment anything referenced both). The two ends of one cross-repo contract
  therefore carry **different local ids** (exactly as the snippet below shows),
  and a foreign seam is cited as the **qualified pair** — the counterpart repo
  (its name or `REPO-###` row) **plus** its local `IF-###` and pinned version —
  written in the far-side cell and `Data`/`Notes`, **never in the `IF-ID`
  column** (`trace.py`'s `^IF-\d+$` integrity pattern rejects any qualified
  form there). Under a coordinator repo, the one stable global handle is the
  coordinator-level `CIF-###` (MULTI_REPO.md §3.3). Honesty note: no tool
  validates the far side of a cross-repo reference — it is a text convention;
  keep the trail two-way by recording the counterpart repo + matching id on
  both rows.
- **Acceptance gates change.** Changing an `Accepted` contract requires a notice
  to the counterpart and a version bump; a `Drafted` one may change freely. Note
  breaking changes in the audit log and bump `Version`.
- **The owner's side closes the read.** The thing named in `Owner` defines the
  surface and answers for its correctness; a far side verifies against the
  pinned version. There is no direction column: the far-side KEY is the
  direction (`Requestors` into the owner, `Consumers` out of it), and ownership
  is the owner cell.

## Worked snippet

```toml
# In billing-api's registry — it OWNS the route (its module defines it) and
# reporting-etl REQUESTS it; the schema itself is stated in the handler's
# `Contract IF-001:` body, not here.
[interface.IF-001]
owner = "src/api/invoices"
requestors = ["external:reporting-etl"]
channel = "call"
data = "GET /v1/invoices -> JSON per docs/openapi.yaml#/Invoice"
rationale = "One read model for invoices; the ETL must not re-derive totals."
version = "v1"
status = "Accepted"

# In reporting-etl's registry — the same seam from the far end: the owner is
# the OTHER repo, this repo's module is the requestor, and the pin is stated.
[interface.IF-002]
owner = "external:billing-api"
requestors = ["src/etl/invoices"]
channel = "call"
data = "GET /v1/invoices, billing-api IF-001 v1; fixture tests/fixtures/invoice_v1.json"
version = "v1"
status = "Accepted"
```

Read together: `billing-api` publishes `IF-001` (with a contract test on the
schema); `reporting-etl` requests the same contract as `IF-002`, pins `v1`, and
tests against a recorded fixture. Grep `IF-001` across both repos to see the full
link. If `billing-api` needs a breaking change it bumps to `v2`, notifies
`reporting-etl`, and both rows move to the new version deliberately — never by
accident.
