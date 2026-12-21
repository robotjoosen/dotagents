#!/usr/bin/env python3
"""Check a domain glossary, and lint the docs for the words it says to avoid. Exit 1 on any error.

Usage:
  python3 check_glossary.py DOCS [--also PATH ...] [--glossary FILE]
  python3 check_glossary.py --selftest

The glossary is the table in docs/domain/GLOSSARY.md, or in the `## Domain` section of
docs/README.md at level 1. Columns: term, definition, avoid (comma-separated, or "none").
Errors: a term defined twice, an empty definition or avoid cell, a word that is both a term and
avoided, and every use of an avoided word (or its plural) in a markdown file under DOCS or in
--also paths (files or folders, such as tickets), outside code. Each error names the term to use.
Warning: a definition that uses its own term.
"""
import argparse
import re
import sys
import tempfile
from pathlib import Path

COLUMNS = ["term", "definition", "avoid"]


def glossary(docs, path=None):
    f = Path(path) if path else docs / "domain" / "GLOSSARY.md"
    if f.is_file():
        return f, f.read_text(), None
    readme = docs / "README.md"
    if readme.is_file():
        m = re.search(r"^## Domain\s*$(.*?)(?=^## |\Z)", readme.read_text(), re.M | re.S)
        if m:
            return readme, m.group(1), m.span(1)
    return None, "", None


def rows(text):
    lines = text.splitlines()
    for i, line in enumerate(lines):
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if [c.lower() for c in cells] == COLUMNS and i + 1 < len(lines) and "---" in lines[i + 1]:
            for j in range(i + 2, len(lines)):
                if not lines[j].lstrip().startswith("|"):
                    return
                yield j + 1, ([c.strip() for c in lines[j].strip().strip("|").split("|")] + ["", "", ""])[:3]
            return


def strip_code(text):
    """Blank out fenced blocks and inline code, keeping line numbers."""
    text = re.sub(r"^(```|~~~).*?^\1", lambda m: "\n" * m.group(0).count("\n"), text, flags=re.M | re.S)
    return re.sub(r"`[^`\n]*`", "", text)


def word_re(w):
    return re.compile(rf"(?<![\w-]){re.escape(w)}(?:e?s)?(?![\w-])", re.I)


def check(docs, also=(), path=None):
    errs, warns, terms, avoid = [], [], {}, {}
    f, text, span = glossary(docs, path)
    if f is None:
        return ["no glossary: docs/domain/GLOSSARY.md or a `## Domain` section in docs/README.md"], [], 0
    where = f.relative_to(docs) if f.is_relative_to(docs) else f
    found = False
    for line, (term, definition, avoided) in rows(text):
        found = True
        at = f"{where}:{line}"
        key = term.lower()
        if not term:
            errs.append(f"{at}: empty term")
            continue
        if key in terms:
            errs.append(f"{at}: `{term}` is defined more than once")
        terms[key] = term
        if not definition:
            errs.append(f"{at}: `{term}` has no definition")
        elif word_re(term).search(definition):
            warns.append(f"{at}: the definition of `{term}` uses the term itself")
        if not avoided:
            errs.append(f"{at}: `{term}` has an empty avoid cell (write \"none\")")
        elif avoided.lower() != "none":
            for w in (w.strip() for w in avoided.split(",") if w.strip()):
                avoid[w.lower()] = term
    if not found:
        return [f"{where}: no table with columns {' | '.join(COLUMNS)}"], [], 0
    for w, term in avoid.items():
        if w in terms:
            errs.append(f"{where}: `{w}` is a term and also avoided for `{term}`")
    files = [p for p in docs.rglob("*.md")]
    for a in also:
        p = Path(a)
        files += sorted(p.rglob("*.md")) if p.is_dir() else [p]
    for p in sorted(set(files)):
        body = p.read_text()
        if p == f:
            if span is None:
                continue
            body = body[:span[0]] + re.sub(r"[^\n]", " ", body[span[0]:span[1]]) + body[span[1]:]
        lines = strip_code(body).splitlines()
        for w, term in avoid.items():
            rx = word_re(w)
            for n, line in enumerate(lines, 1):
                if rx.search(line):
                    errs.append(f"{p}:{n}: says \"{rx.search(line).group(0)}\"; the glossary term is `{term}`")
    return errs, warns, len(terms)


GLOSSARY = """# Glossary

| term | definition | avoid |
| --- | --- | --- |
| Customer | A person or company that has placed at least one order. | client, buyer |
| Order | A confirmed request to deliver products to a customer. | none |
"""


def selftest():
    def run(glossary_text=GLOSSARY, doc="A customer places an order.\n", ticket=None, readme=None):
        with tempfile.TemporaryDirectory() as d:
            docs = Path(d) / "docs"
            (docs / "domain").mkdir(parents=True)
            if glossary_text is not None:
                (docs / "domain/GLOSSARY.md").write_text(glossary_text)
            if readme:
                (docs / "README.md").write_text(readme)
            (docs / "spec.md").write_text(doc)
            also = []
            if ticket:
                (Path(d) / "tickets").mkdir()
                (Path(d) / "tickets/T1.md").write_text(ticket)
                also = [str(Path(d) / "tickets")]
            errs, warns, n = check(docs, also)
            return [e.replace(d, "") for e in errs], warns, n

    assert run() == ([], [], 2), run()
    cases = [
        (dict(doc="Each Client gets an invoice.\n"), "says \"Client\"; the glossary term is `Customer`"),
        (dict(doc="Two buyers.\n"), "says \"buyers\""),
        (dict(ticket="The client waits.\n"), "/tickets/T1.md:1"),
        (dict(glossary_text=GLOSSARY + "| customer | x | none |\n"), "defined more than once"),
        (dict(glossary_text=GLOSSARY.replace("| none |", "|  |")), "empty avoid cell"),
        (dict(glossary_text=GLOSSARY.replace("client, buyer", "client, order")), "`order` is a term and also avoided"),
        (dict(glossary_text="# Glossary\n"), "no table"),
        (dict(glossary_text=None), "no glossary"),
    ]
    for kw, expect in cases:
        errs, _, _ = run(**kw)
        assert any(expect in e for e in errs), (expect, errs)
    errs, _, _ = run(doc="Use `client_id` here.\n```\nclient = x\n```\nNo clientele issue.\n")
    assert errs == [], errs
    _, warns, _ = run(glossary_text=GLOSSARY.replace("A confirmed request", "An order is a request"))
    assert any("uses the term itself" in w for w in warns), warns
    readme = "# P\n\n## Domain\n\n" + GLOSSARY.split("\n", 2)[2] + "\n## Specs\n\nThe client pays.\n"
    errs, _, n = run(glossary_text=None, readme=readme)
    assert n == 2 and len(errs) == 1 and "README.md:12" in errs[0], errs
    print("selftest passed")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("docs", nargs="?")
    ap.add_argument("--also", action="append", default=[])
    ap.add_argument("--glossary", help="the glossary file, when the project keeps it elsewhere")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    if not a.docs or not Path(a.docs).is_dir():
        ap.error("DOCS must be a folder")
    errs, warns, n = check(Path(a.docs).resolve(), a.also, a.glossary and Path(a.glossary).resolve())
    for e in errs:
        print("ERROR", e)
    for w in warns:
        print("warn ", w)
    print(f"{n} terms, {len(errs)} errors, {len(warns)} warnings")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
