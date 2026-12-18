#!/usr/bin/env python3
"""Check a project's technology inventory, connections and preferences (TSV in its docs).

Usage:
  python3 check.py DOCS                      validate; exit 1 on invalid rows
  python3 check.py DOCS --catalog CLONE      also list findings against a technology-catalog clone
  python3 check.py DOCS --mermaid            also print the topology map as Mermaid
  --today YYYY-MM-DD overrides the date (for tests). --selftest runs the built-in tests.
"""
import argparse
import datetime as dt
import re
import subprocess
import sys
import tempfile
from pathlib import Path

INVENTORY = ["system", "building_block", "product", "version", "evidence", "catalog_commit", "checked"]
CONNECTIONS = ["from", "to", "via", "evidence", "checked"]
PREFERENCES = ["building_block", "product", "standing", "reason", "decision", "date"]
CATALOG = ["building_block", "product", "status", "eol_date"]  # the catalog columns read here
STANDINGS = {"preferred", "allowed", "contain", "retire"}
ENDED = {"end-of-life", "discontinued"}
EOL_WARN_DAYS = 365
HOME = {"inventory.tsv": "context", "connections.tsv": "context", "preferences.tsv": "standards"}


def find(docs, name):
    """The file in its level 2 or 3 area folder, else next to docs/README.md (level 1); None if absent."""
    for path in (docs / HOME[name] / name, docs / name):
        if path.is_file():
            return path
    return None


def read_tsv(path, columns):
    """Return (rows as dicts, errors). Missing columns and short or long rows are errors."""
    lines = [l for l in path.read_text().split("\n") if l.strip()]
    if not lines:
        return [], [f"{path.name}: empty, no header"]
    header = lines[0].split("\t")
    missing = [c for c in columns if c not in header]
    if missing:
        return [], [f"{path.name}: missing columns {', '.join(missing)}"]
    rows, errs = [], []
    for n, line in enumerate(lines[1:], 2):
        cells = line.split("\t")
        if len(cells) != len(header):
            errs.append(f"{path.name}:{n}: {len(cells)} fields, header has {len(header)}")
            continue
        rows.append({k: v.strip() for k, v in zip(header, cells)})
    return rows, errs


def bad_date(value):
    try:
        dt.date.fromisoformat(value)
        return not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value)
    except ValueError:
        return True


def validate(inv, conns, prefs):
    errs = []
    for n, r in enumerate(inv, 2):
        errs += [f"inventory.tsv:{n}: empty {k}" for k in ("system", "building_block", "product", "evidence") if not r[k]]
        if bad_date(r["checked"]):
            errs.append(f"inventory.tsv:{n}: checked {r['checked']!r} is not YYYY-MM-DD")
    systems = {r["system"] for r in inv}
    for n, r in enumerate(conns, 2):
        errs += [f"connections.tsv:{n}: {k} {r[k]!r} is not a system in inventory.tsv"
                 for k in ("from", "to") if r[k] not in systems]
        if not r["evidence"]:
            errs.append(f"connections.tsv:{n}: empty evidence")
        if bad_date(r["checked"]):
            errs.append(f"connections.tsv:{n}: checked {r['checked']!r} is not YYYY-MM-DD")
    for n, r in enumerate(prefs, 2):
        if r["standing"] not in STANDINGS:
            errs.append(f"preferences.tsv:{n}: standing {r['standing']!r} not in {', '.join(sorted(STANDINGS))}")
        errs += [f"preferences.tsv:{n}: empty {k}" for k in ("building_block", "product", "reason", "decision") if not r[k]]
        if bad_date(r["date"]):
            errs.append(f"preferences.tsv:{n}: date {r['date']!r} is not YYYY-MM-DD")
    return errs


def findings(inv, prefs, catalog, today):
    rows = {(r["building_block"], r["product"]): r for r in catalog}
    standing = {r["product"]: r["standing"] for r in prefs}
    preferred = {r["building_block"] for r in prefs if r["standing"] == "preferred"}
    in_use = {r["product"] for r in inv}
    out = []
    for r in inv:
        where = f"{r['system']}: {r['product']}"
        row = rows.get((r["building_block"], r["product"]))
        if not row:
            out.append(f"{where}: no catalog row")
        elif row["status"] in ENDED:
            out.append(f"{where}: {row['status']}")
        elif row["eol_date"] and bad_date(row["eol_date"]):
            out.append(f"{where}: catalog eol_date {row['eol_date']!r} is not YYYY-MM-DD")
        elif row["eol_date"] and \
                dt.date.fromisoformat(row["eol_date"]) <= today + dt.timedelta(days=EOL_WARN_DAYS):
            out.append(f"{where}: end of life {row['eol_date']}")
        if standing.get(r["product"]) in ("contain", "retire"):
            out.append(f"{where}: in use, standing {standing[r['product']]}")
    for block in sorted({r["building_block"] for r in inv} - preferred):
        out.append(f"{block}: no preferred product")
    for r in prefs:
        if r["standing"] == "preferred" and r["product"] not in in_use:
            out.append(f"{r['building_block']}: {r['product']} preferred, not in use")
    return out


def node_ids(systems):
    """A valid, unique Mermaid id per system name: a slug, numbered when two names slug alike."""
    ids, used = {}, set()
    for s in systems:
        slug = re.sub(r"\W+", "_", s).strip("_")
        base = slug if slug and slug.lower() != "end" and not slug[0].isdigit() else f"s_{slug}"
        nid, k = base, 2
        while nid in used:
            nid, k = f"{base}_{k}", k + 1
        ids[s] = nid
        used.add(nid)
    return ids


def mermaid(inv, conns):
    """Nodes from the inventory; a connection to a system not in it is left out (validate reports it)."""
    products = {}
    for r in inv:
        products.setdefault(r["system"], []).append(f"{r['product']} {r['version']}".strip())
    ids = node_ids(products)
    esc = lambda s: s.replace("&", "#amp;").replace('"', "#quot;").replace("<", "#lt;").replace(">", "#gt;")
    lines = ["flowchart LR"]
    lines += [f'    {ids[s]}["{esc(s)}<br/>{"<br/>".join(map(esc, p))}"]' for s, p in products.items()]
    for r in conns:
        if r["from"] in ids and r["to"] in ids:
            label = f'|"{esc(r["via"])}"|' if r["via"] else ""
            lines.append(f"    {ids[r['from']]} -->{label} {ids[r['to']]}")
    return "\n".join(lines)


def write(path, columns, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join("\t".join(r) for r in [columns] + rows) + "\n")


def selftest():
    with tempfile.TemporaryDirectory() as d:
        docs, cat = Path(d) / "docs", Path(d) / "catalog"
        c = "abc1234"
        write(docs / "context" / "inventory.tsv", INVENTORY, [
            ["shop", "relational database", "PostgreSQL 13", "13.9", "compose.yaml", c, "2026-12-01"],
            ["shop", "web framework", "Laravel 9", "9.52", "composer.lock", c, "2026-12-01"],
            ["shop", "language", "PHP 8.3", "8.3.4", "Dockerfile", c, "2026-12-01"],
            ["billing api", "relational database", "PostgreSQL 17", "17.2", "infra/db.tf", c, "2026-12-01"],
        ])
        write(docs / "context" / "connections.tsv", CONNECTIONS, [
            ["shop", "billing api", "HTTPS", "config/billing.php", "2026-12-01"],
            ["shop", "ghost", "AMQP", "config/queue.php", "2026-12-01"],
        ])
        write(docs / "standards" / "preferences.tsv", PREFERENCES, [
            ["relational database", "PostgreSQL 17", "preferred", "team knows it", "governance/decisions/0001.md", "2026-11-01"],
            ["relational database", "PostgreSQL 13", "retire", "ended", "governance/decisions/0001.md", "2026-11-01"],
            ["cache", "Redis 8", "preferred", "fast", "governance/decisions/0002.md", "2026-11-01"],
            ["language", "PHP 8.3", "preferred", "current", "governance/decisions/0003.md", "2026-11-01"],
            ["language", "Perl 5", "banned", "old", "governance/decisions/0003.md", "2026-11-01"],
        ])
        write(cat / "catalog.tsv", ["building_block", "product", "vendor", "status", "eol_date"], [
            ["relational database", "PostgreSQL 13", "PGDG", "end-of-life", "2025-11-13"],
            ["relational database", "PostgreSQL 17", "PGDG", "supported", ""],
            ["language", "PHP 8.3", "PHP Group", "security-only", "2027-06-30"],
            ["cache", "Redis 8", "Redis", "supported", ""],
        ])
        inv, e1 = read_tsv(find(docs, "inventory.tsv"), INVENTORY)
        conns, e2 = read_tsv(find(docs, "connections.tsv"), CONNECTIONS)
        prefs, e3 = read_tsv(find(docs, "preferences.tsv"), PREFERENCES)
        catalog, e4 = read_tsv(cat / "catalog.tsv", CATALOG)
        assert not (e1 or e2 or e3 or e4), (e1, e2, e3, e4)
        errs = validate(inv, conns, prefs)
        assert any("ghost" in x for x in errs), errs
        assert any("banned" in x for x in errs), errs
        assert len(errs) == 2, errs
        noev = [{"from": "shop", "to": "billing api", "via": "x", "evidence": "", "checked": "2026-12-01"}]
        assert any("empty evidence" in x for x in validate(inv, noev, [])), "empty connection evidence not reported"
        f = findings(inv, prefs, catalog, dt.date(2026, 12, 18))
        assert any("Laravel 9" in x and "no catalog row" in x for x in f), f
        assert any("PostgreSQL 13" in x and "end-of-life" in x for x in f), f
        assert any("PostgreSQL 13" in x and "retire" in x for x in f), f
        assert any("PHP 8.3" in x and "2027-06-30" in x for x in f), f
        assert any("Redis 8" in x and "not in use" in x for x in f), f
        assert any("web framework" in x and "no preferred" in x for x in f), f
        assert not any("PostgreSQL 17" in x for x in f), f
        m = mermaid(inv, conns)
        assert "ghost" not in m, m
        assert m.startswith("flowchart LR"), m
        assert 'billing_api["billing api' in m, m
        assert 'shop -->|"HTTPS"| billing_api' in m, m
        m2 = mermaid(inv, [{"from": "shop", "to": "billing api", "via": "HTTP (REST)"}])
        assert 'shop -->|"HTTP (REST)"| billing_api' in m2, m2
        twins = [dict(inv[0], system="billing api"), dict(inv[0], system="billing-api")]
        m3 = mermaid(twins, [{"from": "billing api", "to": "billing-api", "via": ""}])
        ids = [l.split("[")[0].strip() for l in m3.splitlines() if "[" in l]
        assert len(set(ids)) == 2, m3
        assert f"{ids[0]} --> {ids[1]}" in m3, m3
        # missing column is an error, not a crash
        bad = Path(d) / "bad.tsv"
        write(bad, ["system", "product"], [["a", "b"]])
        assert read_tsv(bad, INVENTORY)[1], "missing columns not reported"
        # level 1: files next to docs/README.md
        lvl1 = Path(d) / "lvl1"
        write(lvl1 / "inventory.tsv", INVENTORY, [])
        assert find(lvl1, "inventory.tsv") == lvl1 / "inventory.tsv"
        assert find(lvl1, "preferences.tsv") is None
        # catalog rows match on block and product; a bad catalog date is reported, not ignored
        odd = [{"building_block": "cache", "product": "PHP 8.3", "status": "supported", "eol_date": ""},
               {"building_block": "relational database", "product": "PostgreSQL 17", "status": "supported", "eol_date": "Q4 2027"}]
        f2 = findings(inv, [], odd, dt.date(2026, 12, 18))
        assert any("PHP 8.3" in x and "no catalog row" in x for x in f2), f2
        assert any("PostgreSQL 17" in x and "'Q4 2027' is not YYYY-MM-DD" in x for x in f2), f2
        # HTML in a label is escaped
        m4 = mermaid([dict(inv[0], system="a<b>", product="x & y")], [])
        assert "<b>" not in m4 and "#lt;b#gt;" in m4 and "#amp;" in m4, m4
        # a missing docs folder or catalog file is an error, not exit 0 or a traceback
        run = lambda *args: subprocess.run([sys.executable, __file__, *args], capture_output=True, text=True)
        r1 = run(str(Path(d) / "nope"))
        assert r1.returncode == 1 and "error:" in r1.stdout, (r1.returncode, r1.stdout)
        r2 = run(str(docs), "--catalog", str(Path(d) / "nope"))
        assert r2.returncode == 1 and "Traceback" not in r2.stderr and "error:" in r2.stdout, (r2.returncode, r2.stdout, r2.stderr)
    print("selftest ok")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("docs", nargs="?", type=Path)
    ap.add_argument("--catalog", type=Path, help="technology-catalog clone")
    ap.add_argument("--mermaid", action="store_true")
    ap.add_argument("--today", type=dt.date.fromisoformat, default=dt.date.today())
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    if not a.docs:
        ap.error("DOCS is required")
    if not a.docs.is_dir():
        print(f"error: {a.docs} is not a folder")
        return 1
    data, errs = {}, []
    for name, cols in (("inventory.tsv", INVENTORY), ("connections.tsv", CONNECTIONS), ("preferences.tsv", PREFERENCES)):
        path = find(a.docs, name)
        if path is None:
            data[name] = []
            print(f"note: no {name} under {a.docs}")
            continue
        data[name], e = read_tsv(path, cols)
        errs += e
    inv, conns, prefs = data["inventory.tsv"], data["connections.tsv"], data["preferences.tsv"]
    errs += validate(inv, conns, prefs)
    for e in errs:
        print(f"error: {e}")
    if a.catalog:
        cat = a.catalog / "catalog.tsv"
        catalog, e = read_tsv(cat, CATALOG) if cat.is_file() else ([], [f"{cat} not found"])
        for x in e:
            print(f"error: catalog {x}")
        errs += e
        for f in findings(inv, prefs, catalog, a.today):
            print(f"finding: {f}")
    if a.mermaid:
        print(mermaid(inv, conns))
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
