#!/usr/bin/env python3
"""audit.py — the run menu's on-demand audit: its ruled-cover, arch and hats
parts.

`run.cmd audit [part]` runs this (`docs/stack.ini` `[run] audit`). With no
part it runs the three parts in order (`PARTS`); with one part name it runs
that part alone; any other positional argument, or a second one, is refused,
naming the set, and nothing runs.

Each part's mechanical half runs no model and writes each step's name,
command, status (`ran`, or `not-installed` for a declared tool that is not
there), exit code and output to one findings bundle, `out/audit/<stamp>/` (or
`--bundle`): `bundle.json` and its Markdown reading, `findings-bundle.md`.

    ruled-cover  the open-items report's ruled-cover run
    arch         the architecture rules, check A (value domains), check C
                 (the per-component dependency matrix), the complexity
                 census, the readability report, the duplicates census, the
                 architecture map, then each tool `[audit] tools` declares
    hats         the perspectives worksheet

The arch and hats parts each have a judgement half (`audit_session.py`): an
independent session drawn from the enabled route pool, refusing when the pool
holds no eligible route, whose findings are filed through intake
(`intake.file_audit_findings`); a session that changed a requirement or
architecture registry is refused and nothing it found is filed. The arch half
is one session ranking components by what a refactor would gain; the hats
half is one session per batch of the scoped needs. `--mechanical-only` runs
the mechanical halves alone.

Component: CMP-009
Requests: IF-333, IF-334, IF-335

Contracts: IF-336 — the interface seam this module declares (process.md §8;
row of record in docs/requirements/interfaces.toml).

Contract IF-336: the audit command: no positional argument runs the parts
    ruled-cover, arch and hats in that order; one positional argument from
    that closed set runs that part alone; any other positional argument, or a
    second one, exits 2 naming the set and runs nothing; the options are the
    repository root, the findings bundle's directory, the mechanical-only
    switch, an enabled route entry, the perspective need scope, all, one need
    or needs joined by commas, and the batch size, a positive integer; exit 0
    when every selected part ran, 1 when a judgement half's session failed or
    its output or its findings were refused, and 2 for a refusal before a
    part's next step, an argument, the stack profile, the route pool, a
    refused launch, the need scope, the batch size or the roster

Usage: `python scripts/audit.py [ruled-cover|arch|hats] [--root DIR]
[--bundle DIR] [--mechanical-only] [--route ENTRY] [--needs all|SN-NNN[,...]]
[--batch-size N]`.
"""

import argparse
import datetime
import importlib.util
import json
import shutil
import subprocess
import sys
from pathlib import Path

try:
    from kitlib import config as _kitconfig
    from kitlib import spine as _kitspine
except ImportError:  # pragma: no cover - in-process fallback
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from kitlib import config as _kitconfig
    from kitlib import spine as _kitspine

import arch_checks
import audit_session
import intake

SCRIPTS = Path(__file__).resolve().parent
PARTS = ("ruled-cover", "arch", "hats")
RAN, NOT_INSTALLED = "ran", "not-installed"
BUNDLE_ROOT = "out/audit"
MAP_SEED = (
    "# The architecture map, generated for the audit's findings bundle\n\n"
    "<!-- BEGIN GENERATED MODULE MAP -->\n<!-- END GENERATED MODULE MAP -->\n\n"
    "<!-- BEGIN GENERATED DEPENDENCY DIAGRAM -->\n"
    "<!-- END GENERATED DEPENDENCY DIAGRAM -->\n"
)


class Refused(Exception):
    """A refusal before a part's next step: exit 2."""


# --- the bundle -----------------------------------------------------------------


class Bundle:
    """The findings bundle: the steps run so far, written whole after each."""

    def __init__(self, path, root):
        self.path = Path(path)
        self.root = Path(root)
        self.steps = []

    def add(self, part, name, command, status, code, output):
        self.steps.append(
            {
                "part": part,
                "name": name,
                "command": command,
                "status": status,
                "exit_code": code,
                "output": output,
            }
        )
        self.write()

    def write(self):
        self.path.mkdir(parents=True, exist_ok=True)
        data = {"root": str(self.root), "steps": self.steps}
        with (self.path / "bundle.json").open(
            "w", encoding="utf-8", newline="\n"
        ) as fh:
            json.dump(data, fh, indent=2)
            fh.write("\n")
        with (self.path / "findings-bundle.md").open(
            "w", encoding="utf-8", newline="\n"
        ) as fh:
            fh.write(self.markdown())

    def markdown(self):
        out = ["# The audit's findings bundle", ""]
        for s in self.steps:
            out += [
                "## {} / {}".format(s["part"], s["name"]),
                "",
                "- command: `{}`".format(s["command"]),
                "- status: {}".format(s["status"]),
                "- exit code: {}".format(
                    "none" if s["exit_code"] is None else s["exit_code"]
                ),
                "",
                "```text",
                (s["output"] or "").rstrip("\n").replace("```", "'''"),
                "```",
                "",
            ]
        return "\n".join(out)


def _run(bundle, part, name, argv, cwd):
    """Run one instrument, recording it; a missing executable is recorded
    not installed."""
    command = " ".join(argv)
    try:
        proc = subprocess.run(
            argv,
            cwd=str(cwd),
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
    except FileNotFoundError:
        bundle.add(
            part,
            name,
            command,
            NOT_INSTALLED,
            None,
            "declared audit tool not installed: {}".format(command),
        )
        return None
    bundle.add(part, name, command, RAN, proc.returncode, proc.stdout + proc.stderr)
    return proc.returncode


def _record(bundle, part, name, lines, code=0):
    """Record one in-process instrument's report lines and exit code."""
    bundle.add(part, name, "(in process)", RAN, code, "\n".join(lines) + "\n")


def _script(name):
    return str(SCRIPTS / name)


# --- the stack profile -----------------------------------------------------------


def _profile(root):
    try:
        return _kitconfig.read_stack_ini(Path(root) / _kitconfig.STACK_INI)
    except _kitconfig.StackIniError as exc:
        raise Refused("{} cannot be read: {}".format(_kitconfig.STACK_INI, exc))


def declared_tools(profile):
    """The `[audit] tools` lines: one shell line per optional tool, blank and
    `#` lines left out; `[]` with no profile, section or key.

    Implements: SR-253, LLR-630
    """
    if profile is None or not profile.has_option("audit", "tools"):
        return []
    lines = (line.strip() for line in profile.get("audit", "tools").splitlines())
    return [line for line in lines if line and not line.startswith("#")]


def _expand(line, subs):
    """A declared line as argv, split first, then each placeholder filled."""
    out = []
    for token in _kitconfig.split_cmd(line):
        for key, value in subs.items():
            token = token.replace(key, value)
        out.append(token)
    return out


def _missing(argv, root):
    """Why a declared tool's program is not there, or "": for `{py} -m
    <module>`, the module this interpreter cannot find, a probe that raises
    (a dotted module whose package is absent, an empty name) naming its
    error; else an executable neither on the search path nor a file under
    the root.

    Implements: SR-253, LLR-630
    """
    if not argv:
        return "an empty command"
    if len(argv) >= 3 and argv[0] == sys.executable and argv[1] == "-m":
        try:
            found = importlib.util.find_spec(argv[2]) is not None
        except Exception as exc:  # the probe's own failure is the reason
            return "{}: {}".format(type(exc).__name__, exc)
        return "" if found else "no module {!r} on this interpreter".format(argv[2])
    if shutil.which(argv[0]) or (Path(root) / argv[0]).is_file():
        return ""
    return "{!r} is not on the search path".format(argv[0])


def _declared(bundle, root, profile, src, tests):
    subs = {"{py}": sys.executable, "{src}": src, "{tests}": tests}
    for i, line in enumerate(declared_tools(profile), 1):
        argv = _expand(line, subs)
        name = "declared tool {}".format(i)
        why = _missing(argv, root)
        if why:
            bundle.add(
                "arch",
                name,
                line,
                NOT_INSTALLED,
                None,
                "declared audit tool not installed: {} ({})".format(line, why),
            )
            continue
        argv[0] = shutil.which(argv[0]) or argv[0]
        _run(bundle, "arch", name, argv, root)


# --- the parts --------------------------------------------------------------------


def ruled_cover_argv(root):
    """The ruled-cover part's one step: the open-items report's ruled-cover
    run, alone, over `root`.

    Implements: SR-253, LLR-629
    """
    return [
        sys.executable,
        _script("gen_open_items.py"),
        "--root",
        str(root),
        "--ruled-cover",
    ]


def _ruled_cover(ctx):
    _run(
        ctx.bundle,
        "ruled-cover",
        "ruled-cover report",
        ruled_cover_argv(ctx.root),
        ctx.root,
    )
    return 0


def _arch_mechanical(ctx):
    root, bundle = ctx.root, ctx.bundle
    src, tests = (
        _kitspine.declared_roots(ctx.profile) if ctx.profile else ("src", "tests")
    )
    rules = arch_checks.architecture_findings(root)
    _record(bundle, "arch", "architecture rules", rules, 1 if rules else 0)
    check = arch_checks.domain_check(root)
    _record(bundle, "arch", "check A", arch_checks.console_lines(check))
    _record(
        bundle,
        "arch",
        "check C",
        arch_checks.matrix_lines(arch_checks.dependency_matrices(root)),
    )
    py, r = sys.executable, str(root)
    for name, argv in (
        (
            "complexity census",
            [py, _script("check_complexity.py"), "--root", r, "--mode", "report"],
        ),
        ("readability report", [py, _script("check_readability.py"), "--root", r]),
        (
            "duplicates census",
            [py, _script("check_duplicates.py"), "--root", r, "--census"],
        ),
    ):
        _run(bundle, "arch", name, argv, root)
    arch_map = bundle.path / "arch-map.md"
    bundle.path.mkdir(parents=True, exist_ok=True)
    arch_map.write_text(MAP_SEED, encoding="utf-8", newline="\n")
    argv = [
        py,
        _script("gen_arch_map.py"),
        "--src",
        src,
        "--doc",
        str(arch_map),
        "--interfaces",
        "docs/requirements/interfaces.toml",
    ]
    _run(bundle, "arch", "architecture map", argv, root)
    _declared(bundle, root, ctx.profile, src, tests)


def _judge(ctx, part, briefs):
    """Launch one session per `(label, brief)`, filing each one's findings
    through intake; 0, `audit_session.FAILED` or `REFUSED`."""
    route, why = audit_session.select_route(ctx.root, ctx.route)
    if why:
        raise Refused("{} judgement: {}".format(part, why))
    for label, brief in briefs:
        stem = "{}-{}".format(part, label) if label else part
        (ctx.bundle.path / (stem + "-brief.md")).write_text(
            brief, encoding="utf-8", newline="\n"
        )
        result = audit_session.critique(ctx.root, route, brief, "audit:" + stem)
        where = ctx.bundle.path / (stem + "-critique.md")
        where.write_text(result.text or "", encoding="utf-8", newline="\n")
        if result.code == audit_session.REFUSED:
            raise Refused("{} judgement: {}".format(part, result.refusal))
        if result.refusal:
            print(
                "audit: {} judgement refused: {}".format(part, result.refusal),
                file=sys.stderr,
            )
            return audit_session.FAILED
        minted, why = intake.file_audit_findings(ctx.root, result.text, str(where))
        if why:
            print("audit: {} findings refused: {}".format(part, why), file=sys.stderr)
            return audit_session.FAILED
        for wi_id, rel in minted:
            print("audit: {} filed {} at {}".format(part, wi_id, rel))
        if not minted:
            print("audit: {} {} filed nothing".format(part, stem))
    return 0


def _arch(ctx):
    _arch_mechanical(ctx)
    if ctx.mechanical_only:
        return 0
    brief, why = audit_session.arch_brief(ctx.root, ctx.bundle.path)
    if why:
        raise Refused("arch judgement: {}".format(why))
    return _judge(ctx, "arch", [("", brief)])


def _hats(ctx):
    root = str(ctx.root)
    argv = [sys.executable, _script("hats.py"), "--root", root, "audit"]
    _run(ctx.bundle, "hats", "perspectives worksheet", argv, ctx.root)
    if ctx.mechanical_only:
        return 0
    briefs, note, why = audit_session.hats_briefs(ctx.root, ctx.needs, ctx.batch_size)
    if why:
        raise Refused("hats judgement: {}".format(why))
    if note:
        print("audit: hats judgement: {}".format(note))
        return 0
    return _judge(ctx, "hats", briefs)


RUNNERS = {"ruled-cover": _ruled_cover, "arch": _arch, "hats": _hats}


# --- the command ----------------------------------------------------------------


class Context:
    def __init__(self, args, profile, bundle):
        self.root = Path(args.root).resolve()
        self.profile = profile
        self.bundle = bundle
        self.mechanical_only = args.mechanical_only
        self.route = args.route
        self.needs = args.needs
        self.batch_size = args.batch_size


def _parser():
    ap = argparse.ArgumentParser(
        prog="audit.py",
        description="The on-demand audit: no part runs ruled-cover, arch and hats "
        "in that order; one part name runs that part alone.",
    )
    ap.add_argument(
        "parts", nargs="*", metavar="part", help="one of " + ", ".join(PARTS)
    )
    ap.add_argument("--root", default=".", help="the repository root (default: .)")
    ap.add_argument("--bundle", default=None, help="the findings bundle's directory")
    ap.add_argument(
        "--mechanical-only", action="store_true", help="run no judgement session"
    )
    ap.add_argument("--route", default=None, help="an entry of docs/agents-enabled")
    ap.add_argument(
        "--needs", default="all", help="all, SN-NNN, or SN-NNN joined by commas"
    )
    ap.add_argument("--batch-size", type=int, default=audit_session.BATCH_SIZE)
    return ap


def selected_parts(parts):
    """The parts to run, in order, or a refusal naming the closed set.

    Implements: SR-253, LLR-629
    """
    if not parts:
        return list(PARTS), None
    if len(parts) == 1 and parts[0] in PARTS:
        return list(parts), None
    return (
        None,
        "unknown audit part {}: the parts are {}; name one, or none for all".format(
            " ".join(repr(p) for p in parts), ", ".join(PARTS)
        ),
    )


def main(argv=None):
    _kitconfig.utf8_console()
    args = _parser().parse_args(argv)
    parts, why = selected_parts(args.parts)
    if why:
        print("audit: {}".format(why), file=sys.stderr)
        return 2
    root = Path(args.root).resolve()
    stamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    bundle = Bundle(args.bundle or root / BUNDLE_ROOT / stamp, root)
    try:
        ctx = Context(args, _profile(root), bundle)
        print("audit: the findings bundle is {}".format(bundle.path))
        worst = 0
        for part in parts:
            print("audit: {}".format(part))
            worst = max(worst, RUNNERS[part](ctx))
    except Refused as exc:
        print("audit: refused: {}".format(exc), file=sys.stderr)
        return 2
    return worst


if __name__ == "__main__":
    sys.exit(main())
