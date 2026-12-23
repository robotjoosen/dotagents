#!/usr/bin/env python3
"""Check a folder of tickets (tickets/<id>.md) against the ticket format. Exit 1 on any error.

Usage:
  python3 check_tickets.py TICKETS [--root DIR] [--unchanged PATH ...]
      TICKETS is the folder; links resolve from --root (default: the folder's parent) or from the
      ticket. --unchanged: PATH (from the root) must match the last git commit, no file changed or
      added, for a review that may only edit tickets.
  python3 check_tickets.py --selftest

Errors: missing or unknown front matter, a ticket id that is not the file name, a bad status,
an unknown or circular depends_on, a missing or empty section, a link that does not resolve
(a bare file name in backticks, such as `notes.json`, is a link only when that file exists),
a criterion id (ORDER-001) that the linked spec does not define, a linked spec of which the ticket
names no criterion, a ready ticket with an open question, a blocked ticket
that names no gate. Warnings: a ready ticket that links no spec, a
criterion such as "it works". A document with short ids (N1) counts as the spec when `## Spec` names
one that it defines; G1 is a gate, not a criterion.
"""
import argparse
import re
import subprocess
import sys
import tempfile
from pathlib import Path

KEYS = ["ticket", "title", "status", "depends_on"]
STATUSES = {"draft", "blocked", "ready"}
SECTIONS = ["Situation", "Desired outcome", "Out of scope", "Spec", "Notes"]
LINK_RE = re.compile(r"\]\(([^)\s#]+)(?:#[^)\s]*)?\)|`([^`\s]+\.(?:md|feature|ya?ml|json))`")
REQ_DEF_RE = re.compile(r"^\s*[-*]\s+\**([A-Z][A-Z0-9]+-\d{3})\**(?:\s*\([^)\n]*\))?\**:", re.M)
REQ_REF_RE = re.compile(r"\b[A-Z][A-Z0-9]+-\d{3}\b")
SHORT_DEF_RE = re.compile(r"^\s*[-*]\s+\**([A-FH-Z]\d{1,3})\**(?:\s*\([^)\n]*\))?\**:", re.M)
GATE_RE = re.compile(r"\bG-?\d+\b")
OPEN_Q_RE = re.compile(r"^\s*[-*]?\s*\**open question\b", re.I | re.M)
VAGUE_RE = re.compile(r"\bit works\b|\bfeels? right\b|\bworks as expected\b", re.I)


def parse(text):
    """Return (front matter dict, sections dict, error). Values are raw strings; depends_on a list."""
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None, None, "no YAML front matter"
    fm, last = {}, None
    for line in m.group(1).splitlines():
        item = re.match(r"^\s*-\s*(.+)$", line)
        if item and last == "depends_on":
            fm["depends_on"].append(item.group(1).strip())
        elif ":" in line and not line.startswith(" "):
            k, v = (s.strip() for s in line.split(":", 1))
            last = k
            if k == "depends_on":
                v = v.strip("[]")
                fm[k] = [x.strip().strip("\"'") for x in v.split(",") if x.strip()]
            else:
                fm[k] = v.strip("\"'")
    sections, current = {}, None
    for line in text[m.end():].splitlines():
        h = re.match(r"^##\s+(.+?)\s*$", line)
        if h:
            current = h.group(1)
            sections.setdefault(current, []).append([])
        elif current:
            sections[current][-1].append(line)
    return fm, {k: ["\n".join(b).strip() for b in v] for k, v in sections.items()}, None


def criteria(path):
    return set(REQ_DEF_RE.findall(path.read_text())) if path.is_file() else set()


def names_short_id(spec, path):
    """True when the spec section names an id such as N1 that the document defines."""
    if path.suffix != ".md":
        return False
    return any(re.search(rf"\b{i}\b", spec) for i in SHORT_DEF_RE.findall(path.read_text()))


def cycles(deps):
    seen, stack, found = set(), [], []

    def walk(n):
        if n in stack:
            found.append(stack[stack.index(n):] + [n])
            return
        if n in seen:
            return
        seen.add(n)
        stack.append(n)
        for d in deps.get(n, []):
            walk(d)
        stack.pop()

    for n in deps:
        walk(n)
    return found


def check(folder, root):
    errs, warns, deps = [], [], {}
    files = sorted(folder.glob("*.md"))
    ids = {f.stem for f in files}
    for f in files:
        where = f.name
        fm, sec, err = parse(f.read_text())
        if err:
            errs.append(f"{where}: {err}")
            continue
        for k in KEYS:
            if k not in fm:
                errs.append(f"{where}: front matter key `{k}` missing")
        for k in fm:
            if k not in KEYS:
                errs.append(f"{where}: unknown front matter key `{k}`")
        if fm.get("ticket") and fm["ticket"] != f.stem:
            errs.append(f"{where}: ticket `{fm['ticket']}` does not match the file name")
        if not fm.get("title"):
            errs.append(f"{where}: title is empty")
        status = fm.get("status", "")
        if status not in STATUSES:
            errs.append(f"{where}: status `{status}` is not one of {', '.join(sorted(STATUSES))}")
        deps[f.stem] = fm.get("depends_on", [])
        for d in deps[f.stem]:
            if d not in ids:
                errs.append(f"{where}: depends_on `{d}` is not a ticket in {folder.name}/")
        for s in SECTIONS:
            if s not in sec:
                errs.append(f"{where}: section `## {s}` missing")
            elif len(sec[s]) > 1:
                errs.append(f"{where}: section `## {s}` appears {len(sec[s])} times")
            elif not sec[s][0]:
                errs.append(f"{where}: section `## {s}` is empty (write \"none\")")
        for s in sec:
            if s not in SECTIONS:
                errs.append(f"{where}: unknown section `## {s}`")
        spec = sec.get("Spec", [""])[0]
        notes = sec.get("Notes", [""])[0]
        specs_linked, body = [], "\n".join(b for v in sec.values() for b in v)
        for a, b in LINK_RE.findall(body):
            target = a or b
            if re.match(r"^[a-z]+:", target):
                continue  # a URL
            hit = next((p for p in (root / target, f.parent / target) if p.exists()), None)
            if hit is None and b and "/" not in b:
                continue
            if hit is None:
                errs.append(f"{where}: link `{target}` does not resolve")
            elif hit.name == "spec.md" or (hit.suffix == ".md" and criteria(hit)) or names_short_id(spec, hit):
                specs_linked.append(hit)
        defined = set().union(*(criteria(p) for p in specs_linked))
        keys = {i.split("-")[0] for i in defined}
        refs = {r for r in REQ_REF_RE.findall(spec) if r.split("-")[0] in keys}
        if defined and not refs & defined:
            errs.append(f"{where}: names no criterion of the linked spec")
        for r in sorted(refs - defined):
            errs.append(f"{where}: {r} is not defined in the linked spec")
        if status == "ready":
            if OPEN_Q_RE.search(notes):
                errs.append(f"{where}: ready, but `## Notes` holds an open question")
            if not specs_linked:
                warns.append(f"{where}: ready, but `## Spec` links no spec")
        if status == "blocked" and not GATE_RE.search(notes):
            errs.append(f"{where}: blocked, but `## Notes` names no gate or open question id (G1, G-001)")
        if VAGUE_RE.search(spec):
            warns.append(f"{where}: `## Spec` has an untestable criterion (\"it works\", \"feels right\")")
    for c in cycles(deps):
        errs.append(f"depends_on cycle: {' -> '.join(c)}")
    return errs, warns, len(files)


def unchanged(root, paths):
    errs = []
    for p in paths:
        r = subprocess.run(["git", "-C", str(root), "status", "--porcelain", "--untracked-files=all", "--", p],
                           capture_output=True, text=True)
        if r.returncode:
            errs.append(f"cannot check that {p} is unchanged: {r.stderr.strip() or 'git failed'}")
            continue
        for line in r.stdout.splitlines():
            errs.append(f"{line[3:]} changed since the last commit: a review never edits a source; "
                        f"restore it and park the finding as a gate")
    return errs


TICKET = """---
ticket: {id}
title: {title}
status: {status}
depends_on: {deps}
---

## Situation
Users retype orders.

## Desired outcome
Orders import from the shop.

## Out of scope
none

## Spec
{spec}

## Notes
{notes}
"""


def selftest():
    def run(tickets, spec="- ORDER-001: imports\n- ORDER-002: rejects\n"):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "docs/specs/import").mkdir(parents=True)
            (root / "docs/specs/import/spec.md").write_text(spec)
            (root / "tickets").mkdir()
            for t in tickets:
                v = {"title": "Import", "status": "ready", "deps": "[]", "notes": "none",
                     "spec": "Serves ORDER-001 of [import](docs/specs/import/spec.md)."} | t
                (root / "tickets" / f"{v['id']}.md").write_text(TICKET.format(**v))
            return check(root / "tickets", root)

    errs, warns, n = run([{"id": "T1"}, {"id": "T2", "deps": "[T1]"}])
    assert (errs, warns, n) == ([], [], 2), (errs, warns)
    cases = [
        ({"id": "T1", "status": "done"}, "status `done`"),
        ({"id": "T1", "deps": "[T9]"}, "depends_on `T9`"),
        ({"id": "T1", "spec": "ORDER-007 in [import](docs/specs/import/spec.md)"}, "ORDER-007 is not defined"),
        ({"id": "T1", "spec": "ORDER-001 of [x](docs/specs/missing/spec.md)"}, "does not resolve"),
        ({"id": "T1", "notes": "- Open question: who pays?"}, "holds an open question"),
        ({"id": "T1", "status": "blocked", "notes": "waiting"}, "names no gate"),
        ({"id": "T1", "notes": ""}, "`## Notes` is empty"),
        ({"id": "T1", "title": ""}, "title is empty"),
    ]
    for t, expect in cases:
        errs, _, _ = run([t])
        assert any(expect in e for e in errs), (expect, errs)
    errs, _, _ = run([{"id": "T1", "notes": "Notes are kept in `notes.json`."}])
    assert errs == [], errs
    errs, _, _ = run([{"id": "T1", "notes": "See `docs/missing.md` and [x](missing.md)."}])
    assert len(errs) == 2 and all("does not resolve" in e for e in errs), errs
    link, keyed = "[import](docs/specs/import/spec.md)", "- ORDER-001: imports\n  Check: test `make t`\n"
    errs, warns, _ = run([{"id": "T1", "spec": f"ORDER-001 of {link}, hashed with SHA-256."}], spec=keyed)
    assert (errs, warns) == ([], []), (errs, warns)
    errs, _, _ = run([{"id": "T1", "spec": f"ORDER-001 and ORDER-002 of {link}"}], spec=keyed)
    assert errs == ["T1.md: ORDER-002 is not defined in the linked spec"], errs
    errs, _, _ = run([{"id": "T1", "spec": f"Build {link}"}], spec=keyed)
    assert any("names no criterion" in e for e in errs), errs
    errs, _, _ = run([{"id": "T1", "deps": "[T2]"}, {"id": "T2", "deps": "[T1]"}])
    assert any("cycle" in e for e in errs), errs
    errs, _, _ = run([{"id": "T1", "status": "blocked", "notes": "Waits on G-003."}])
    assert errs == [], errs
    short = "- N1: adds\n- N2 (proposed): lists\n"
    assert run([{"id": "T1", "spec": f"N2 of {link}"}], spec=short)[:2] == ([], [])
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        (root / "docs").mkdir()
        (root / "docs/README.md").write_text(short + "- BR1: a rule\n- G1: a gate\n")
        (root / "tickets").mkdir()
        for named, expected in [("N2", 0), ("N7", 1), ("BR1", 1), ("G1", 1), ("nothing", 1)]:
            (root / "tickets/T1.md").write_text(TICKET.format(
                id="T1", title="x", status="ready", deps="[]", notes="none", spec=f"{named} of [x](docs/README.md)"))
            errs, warns, _ = check(root / "tickets", root)
            assert (len(errs), len(warns)) == (0, expected), (named, errs, warns)
    _, warns, _ = run([{"id": "T1", "spec": "It works."}])
    assert any("links no spec" in w for w in warns) and any("untestable" in w for w in warns), warns
    with tempfile.TemporaryDirectory() as d:
        (Path(d) / "T1.md").write_text(TICKET.format(id="T1", title="x", status="ready", deps="\n  - T1",
                                                     spec="none", notes="none"))
        errs, _, _ = check(Path(d), Path(d))
        assert any("cycle" in e for e in errs), errs
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        (root / "docs").mkdir()
        (root / "docs/spec.md").write_text("- ORDER-001: x\n")
        assert unchanged(root, ["docs"])[0].startswith("cannot check"), "no git repo"
        git = lambda *a: subprocess.run(["git", "-C", d, *a], capture_output=True, check=True)
        git("init", "-q")
        git("-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "x", "--allow-empty")
        git("add", ".")
        git("-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "docs")
        assert unchanged(root, ["docs"]) == []
        (root / "docs/spec.md").write_text("- ORDER-001: y\n")
        (root / "docs/new.yaml").write_text("openapi: 3.1.0\n")
        errs = unchanged(root, ["docs"])
        assert len(errs) == 2 and "docs/spec.md changed" in errs[0] + errs[1], errs
    print("selftest passed")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("tickets", nargs="?")
    ap.add_argument("--root")
    ap.add_argument("--unchanged", action="append", default=[])
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    if not a.tickets or not Path(a.tickets).is_dir():
        ap.error("TICKETS must be a folder")
    folder = Path(a.tickets).resolve()
    root = Path(a.root).resolve() if a.root else folder.parent
    errs, warns, n = check(folder, root)
    errs += unchanged(root, a.unchanged)
    for e in errs:
        print("ERROR", e)
    for w in warns:
        print("warn ", w)
    print(f"{n} tickets, {len(errs)} errors, {len(warns)} warnings")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
