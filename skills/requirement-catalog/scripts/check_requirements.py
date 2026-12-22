#!/usr/bin/env python3
"""Check a requirement catalog and its decision tables. Exit 1 on any error.

Usage:
  python3 check_requirements.py DOCS [--traced] [--tests DIR ...]
  python3 check_requirements.py --selftest

The catalog is the table in docs/specs/requirements.md, or under `### Requirements` in the
`## Specs` section of docs/README.md. Columns: id, requirement, why, source, priority.
  - ids are BR1, BR2, ... and unique; every cell is filled; priority is must, should, could or won't;
  - a requirement with an unbounded word ("fast", "user-friendly", "etc.") or two "shall"s is a warning;
  - every BR id a spec cites (docs/specs/*/spec.md) exists in the catalog;
  - with --traced: every must and should requirement is cited by at least one spec.
A decision table is any table whose columns start with "when " (conditions) and "then " (outcomes),
in the catalog file or docs/specs/rules/*.md. Each condition lists its values in the header
(`when customer: new, returning`); "-" matches any value. Every combination of the listed values
must match exactly one row: no gap, no overlap, and no value outside the list. With --tests,
every rule file's name appears in a test.
"""
import argparse
import itertools
import re
import sys
import tempfile
from pathlib import Path

COLUMNS = ["id", "requirement", "why", "source", "priority"]
PRIORITIES = {"must", "should", "could", "won't"}
UNBOUNDED = ["fast", "quick", "easy", "user-friendly", "intuitive", "flexible", "robust", "seamless",
             "efficient", "scalable", "secure", "appropriate", "as needed", "etc.", "and/or",
             "minimal", "adequate", "state of the art", "best"]
BR_RE = re.compile(r"\bBR\d+\b")


def tables(text):
    """Yield (first line number, header cells, rows of cells) for each markdown table."""
    lines, i = text.splitlines(), 0
    while i < len(lines):
        if lines[i].lstrip().startswith("|") and i + 1 < len(lines) and re.match(r"^\s*\|?\s*:?-{3,}", lines[i + 1]):
            cells = lambda l: [c.strip() for c in l.strip().strip("|").split("|")]
            head, rows, j = cells(lines[i]), [], i + 2
            while j < len(lines) and lines[j].lstrip().startswith("|"):
                rows.append((j + 1, cells(lines[j])))
                j += 1
            yield i + 1, [h.lower() for h in head], rows
            i = j
        else:
            i += 1


def catalog_text(docs):
    f = docs / "specs" / "requirements.md"
    if f.is_file():
        return f, f.read_text()
    readme = docs / "README.md"
    if readme.is_file():
        m = re.search(r"^## Specs\s*$(.*?)(?=^## |\Z)", readme.read_text(), re.M | re.S)
        part = re.search(r"^### Requirements\s*$(.*?)(?=^### |\Z)", m.group(1), re.M | re.S) if m else None
        if part:
            return readme, part.group(1)
    return None, ""


def check_catalog(where, text):
    errs, warns, reqs = [], [], {}
    for _, head, rows in tables(text):
        if head[:1] != ["id"]:
            continue
        if head != COLUMNS:
            errs.append(f"{where}: catalog columns are {' | '.join(head)}, expected {' | '.join(COLUMNS)}")
            continue
        for line, row in rows:
            row = (row + [""] * len(COLUMNS))[:len(COLUMNS)]
            rid, req, _, _, prio = row
            at = f"{where}:{line}"
            if not re.fullmatch(r"BR\d+", rid):
                errs.append(f"{at}: id `{rid}` is not BR<n>")
            elif rid in reqs:
                errs.append(f"{at}: {rid} is defined more than once")
            for col, val in zip(COLUMNS, row):
                if not val:
                    errs.append(f"{at}: {rid} has an empty `{col}`")
            if prio and prio.lower() not in PRIORITIES:
                errs.append(f"{at}: {rid} priority `{prio}` is not must, should, could or won't")
            words = [w for w in UNBOUNDED if re.search(rf"(?<![\w-]){re.escape(w)}(?![\w-])", req, re.I)]
            if words:
                warns.append(f"{at}: {rid} uses unbounded words ({', '.join(words)}): give a number or a test")
            if len(re.findall(r"\bshall\b", req, re.I)) > 1:
                warns.append(f"{at}: {rid} says \"shall\" twice: split it into two requirements")
            reqs[rid] = prio.lower()
    return errs, warns, reqs


def check_decisions(where, text):
    errs = []
    for start, head, rows in tables(text):
        conds = [i for i, h in enumerate(head) if h.startswith("when ")]
        if not conds or not any(h.startswith("then ") for h in head):
            continue
        at = f"{where}:{start}"
        names, values = [], []
        for i in conds:
            name, _, listed = head[i][5:].partition(":")
            names.append(name.strip())
            values.append([v.strip() for v in listed.split(",") if v.strip()])
            if not values[-1]:
                errs.append(f"{at}: condition `{head[i]}` lists no values: write `when {name.strip()}: a, b`")
        if not all(values):
            continue
        cells = []
        for line, r in rows:
            c = [(r + [""] * len(head))[i].lower() for i in conds]
            for k, x in enumerate(c):
                if x not in values[k] and x != "-":
                    errs.append(f"{where}:{line}: `{x}` is not a listed value of {names[k]}")
            cells.append((line, c))
        for combo in itertools.product(*values):
            hits = [line for line, c in cells if all(x in ("-", combo[k]) for k, x in enumerate(c))]
            label = ", ".join(f"{n} = {v}" for n, v in zip(names, combo))
            if not hits:
                errs.append(f"{at}: decision table has no row for {label}")
            elif len(hits) > 1:
                errs.append(f"{at}: decision table rows {', '.join(map(str, hits))} overlap for {label}")
    return errs


def norm(s):
    return "_" + re.sub(r"[^a-z0-9]+", "_", s.lower()).strip("_") + "_"


def check(docs, traced=False, tests=None):
    errs, warns = [], []
    f, text = catalog_text(docs)
    if f is None:
        return ["no catalog: docs/specs/requirements.md or `### Requirements` under `## Specs` in docs/README.md"], [], 0
    where = str(f.relative_to(docs))
    e, warns, reqs = check_catalog(where, text)
    errs += e + check_decisions(where, text)
    rules = sorted((docs / "specs" / "rules").glob("*.md")) if (docs / "specs" / "rules").is_dir() else []
    for r in rules:
        errs += check_decisions(str(r.relative_to(docs)), r.read_text())
    cited = set()
    for spec in sorted((docs / "specs").glob("*/spec.md")) if (docs / "specs").is_dir() else []:
        for n, line in enumerate(spec.read_text().splitlines(), 1):
            for b in BR_RE.findall(line):
                cited.add(b)
                if b not in reqs:
                    errs.append(f"{spec.relative_to(docs)}:{n}: cites {b}, which the catalog does not define")
    if traced:
        for rid, prio in reqs.items():
            if prio in ("must", "should") and rid not in cited:
                errs.append(f"{where}: {rid} ({prio}) is cited by no spec criterion")
    if tests:
        text = "".join(norm(p.read_text(errors="ignore")) for d in tests for p in Path(d).rglob("*") if p.is_file())
        for r in rules:
            if norm(r.stem) not in text:
                errs.append(f"{r.relative_to(docs)}: no test names the rule `{r.stem}`")
    return errs, warns, len(reqs)


CATALOG = """# Requirements

| id | requirement | why | source | priority |
| --- | --- | --- | --- | --- |
| BR1 | When an order is paid, the shop shall send it to the warehouse within 15 minutes. | Outcome: no retyping | Warehouse lead, interview 2026-11-02 | must |
| BR2 | Returning customers get a discount by the rules in [discount](rules/discount.md). | Retention | Sales director | should |
"""
RULE = """| when customer: new, returning | when total: < 100, >= 100 | then discount |
| --- | --- | --- |
| new | < 100 | 0% |
| new | >= 100 | 5% |
| returning | - | 10% |
"""
SPEC = "- ORDER-001 (BR1): A paid order reaches the warehouse within 15 minutes.\n- ORDER-002 (BR2): Discounts follow the rule table.\n"


def selftest():
    def run(catalog=CATALOG, rule=RULE, spec=SPEC, traced=True, tests="def test_discount(): ...", readme=None):
        with tempfile.TemporaryDirectory() as d:
            docs = Path(d) / "docs"
            (docs / "specs/rules").mkdir(parents=True)
            (docs / "specs/import").mkdir()
            if catalog is not None:
                (docs / "specs/requirements.md").write_text(catalog)
            if readme:
                (docs / "README.md").write_text(readme)
            (docs / "specs/rules/discount.md").write_text(rule)
            (docs / "specs/import/spec.md").write_text(spec)
            (Path(d) / "tests").mkdir()
            (Path(d) / "tests/test_rules.py").write_text(tests)
            return check(docs, traced, [Path(d) / "tests"])

    errs, warns, n = run()
    assert (errs, warns, n) == ([], [], 2), (errs, warns)
    cases = [
        (dict(catalog=CATALOG.replace("| BR2 |", "| BR1 |")), "BR1 is defined more than once"),
        (dict(catalog=CATALOG.replace("| should |", "| high |")), "priority `high`"),
        (dict(catalog=CATALOG.replace("| Sales director |", "|  |")), "empty `source`"),
        (dict(catalog=CATALOG.replace("| why |", "| reason |")), "catalog columns"),
        (dict(spec=SPEC + "- ORDER-003 (BR7): x\n"), "cites BR7"),
        (dict(spec="- ORDER-001 (BR1): x\n"), "BR2 (should) is cited by no spec"),
        (dict(rule=RULE.replace("| returning | - | 10% |\n", "")), "no row for customer = returning"),
        (dict(rule=RULE + "| - | >= 100 | 7% |\n"), "overlap for customer = new, total = >= 100"),
        (dict(tests="def test_other(): ..."), "no test names the rule `discount`"),
        (dict(rule=RULE.replace("| new | < 100 |", "| vip | < 100 |")), "`vip` is not a listed value"),
        (dict(rule=RULE.replace("when customer: new, returning", "when customer")), "lists no values"),
        (dict(catalog=None), "no catalog"),
    ]
    for kw, expect in cases:
        errs, _, _ = run(**kw)
        assert any(expect in e for e in errs), (expect, errs)
    _, warns, _ = run(catalog=CATALOG.replace("within 15 minutes", "fast"))
    assert any("unbounded words (fast)" in w for w in warns), warns
    errs, _, _ = run(spec="- ORDER-001 (BR1): x\n", traced=False)
    assert errs == [], errs
    readme = "# P\n\n## Specs\n\n### Requirements\n\n" + CATALOG.split("\n", 2)[2] + "\n## Open questions\n"
    errs, _, n = run(catalog=None, readme=readme)
    assert errs == [] and n == 2, (errs, n)
    print("selftest passed")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("docs", nargs="?")
    ap.add_argument("--traced", action="store_true")
    ap.add_argument("--tests", action="append")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    if not a.docs or not Path(a.docs).is_dir():
        ap.error("DOCS must be a folder")
    errs, warns, n = check(Path(a.docs).resolve(), a.traced, a.tests)
    for e in errs:
        print("ERROR", e)
    for w in warns:
        print("warn ", w)
    print(f"{n} requirements, {len(errs)} errors, {len(warns)} warnings")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
