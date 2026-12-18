#!/usr/bin/env python3
"""Check a folder against OKF v0.2. Exit 1 on any error.

Errors are spec violations (and --keys violations). Warnings are recommendations:
missing title/description, unlisted documents, broken index links, folders without an index.
"""
import argparse
import fnmatch
import re
import sys
from pathlib import Path

RESERVED = {"index.md", "log.md"}
SKIP_DIRS = {".git", "node_modules"}
ENTRY = re.compile(r"^\* \[([^\]]+)\]\(([^)\s]+)\)(?: - (.*))?$")


def front_matter(text):
    """Return (dict, error). dict is None when the file has no front matter."""
    lines = text.split("\n")
    if not lines or lines[0].strip() != "---":
        return None, None
    try:
        end = next(i for i, l in enumerate(lines[1:], 1) if l.strip() == "---")
    except StopIteration:
        return None, "front matter is not closed with ---"
    # shortcut: reads top-level `key: value` lines only; nested YAML values count as non-empty. Use PyYAML if bundles need full YAML.
    keys, current = {}, None
    for l in lines[1:end]:
        m = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", l)
        if m:
            current = m.group(1)
            keys[current] = m.group(2).strip().strip("\"'")
        elif current and l.startswith((" ", "-")) and l.strip():
            keys[current] = keys[current] or "(nested)"
        elif l.strip() and not l.lstrip().startswith("#"):
            return None, f"front matter line is not YAML: {l!r}"
    return keys, None


def norm(s):
    return s.strip().rstrip(".").lower()


def check(root, excludes, allowed):
    errs, warns = [], []
    root = root.resolve()

    def excluded(rel):
        return any(fnmatch.fnmatch(rel, g) or fnmatch.fnmatch(rel, g.rstrip("/") + "/*") for g in excludes)

    files = []
    for p in sorted(root.rglob("*.md")):
        rel = p.relative_to(root).as_posix()
        if SKIP_DIRS & set(p.relative_to(root).parts) or excluded(rel):
            continue
        files.append((p, rel))

    descs = {}
    for p, rel in files:
        fm, bad = front_matter(p.read_text(encoding="utf-8"))
        if bad:
            errs.append(f"{rel}: {bad}")
            continue
        if p.name == "index.md":
            if fm is not None and (p.parent != root or set(fm) != {"okf_version"}):
                errs.append(f"{rel}: index.md has no front matter (only the root index may hold okf_version, and nothing else)")
            continue
        if p.name == "log.md":
            dates = re.findall(r"^#+\s+(\S+)", p.read_text(encoding="utf-8"), re.M)
            if not dates or any(not re.fullmatch(r"\d{4}-\d{2}-\d{2}", d) for d in dates):
                errs.append(f"{rel}: log.md is reserved: headings must be YYYY-MM-DD dates (a concept doc named log.md must be renamed)")
            elif dates != sorted(dates, reverse=True):
                errs.append(f"{rel}: log.md dates must be newest first")
            continue
        if fm is None:
            errs.append(f"{rel}: no front matter (needs at least a non-empty type)")
            continue
        if not fm.get("type"):
            errs.append(f"{rel}: front matter has no non-empty type")
        for k in ("title", "description"):
            if not fm.get(k):
                warns.append(f"{rel}: no {k} (recommended)")
        if allowed and set(fm) - allowed:
            errs.append(f"{rel}: keys {sorted(set(fm) - allowed)} not allowed by --keys")
        descs[rel] = fm.get("description", "")

    # Index entries: links resolve, every document listed, descriptions match.
    dirs = {p.parent for p, _ in files}
    for d in sorted(dirs):
        idx = d / "index.md"
        rel_d = d.relative_to(root).as_posix()
        docs = [rel for p, rel in files if p.parent == d and p.name not in RESERVED]
        if not idx.exists():
            if docs:
                warns.append(f"{rel_d}/: no index.md (recommended)")
            continue
        listed = {}
        for line in idx.read_text(encoding="utf-8").splitlines():
            m = ENTRY.match(line.strip())
            if not m:
                continue
            target = (d / m.group(2)).resolve()
            if not target.exists():
                warns.append(f"{idx.relative_to(root)}: broken link {m.group(2)}")
            listed[target] = m.group(3) or ""
        for rel in docs:
            t = (root / rel).resolve()
            if t not in listed:
                warns.append(f"{rel}: not listed in {rel_d}/index.md")
            elif descs.get(rel) and norm(listed[t]) != norm(descs[rel]):
                warns.append(f"{rel}: index description differs from front matter description")
    return errs, warns


def selftest():
    import tempfile
    with tempfile.TemporaryDirectory() as t:
        r = Path(t)
        (r / "sub").mkdir()
        (r / "index.md").write_text('---\nokf_version: "0.2"\n---\n\n# Root\n\n* [A](a.md) - Doc a.\n* [Sub](sub/) - sub\n* [Gone](gone.md) - x\n')
        (r / "a.md").write_text("---\ntype: Reference\ntitle: A\ndescription: Doc a.\ntags: [x]\n---\n# A\n")
        (r / "log.md").write_text("# Logging conventions\n")
        (r / "sub" / "index.md").write_text("---\ntitle: Sub\n---\n# Sub\n")
        (r / "sub" / "b.md").write_text("---\ntitle: B\n---\n# B\n")
        (r / "gen.md").write_text("# generated\n")
        e, w = check(r, ["gen.md"], None)
        text = "\n".join(e + w)
        assert any("log.md is reserved" in x for x in e), e
        assert any("sub/index.md: index.md has no front matter" in x for x in e), e
        assert any("sub/b.md: front matter has no non-empty type" in x for x in e), e
        assert any("broken link gone.md" in x for x in w), w
        assert "gen.md" not in text and "a.md:" not in "\n".join(e), text
        e2, _ = check(r, ["gen.md"], {"type", "title", "description"})
        assert any("a.md: keys ['tags']" in x for x in e2), e2
    print("selftest ok")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("root", nargs="?", type=Path)
    ap.add_argument("--exclude", action="append", default=[], help="glob relative to root; repeatable")
    ap.add_argument("--keys", help="comma-separated front matter keys a project allows, e.g. type,title,description")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    if not a.root or not a.root.is_dir():
        ap.error("root must be a directory")
    errs, warns = check(a.root, a.exclude, set(a.keys.split(",")) if a.keys else None)
    for e in errs:
        print(f"error {e}")
    for w in warns:
        print(f"warn  {w}")
    print(f"{len(errs)} errors, {len(warns)} warnings")
    sys.exit(1 if errs else 0)


if __name__ == "__main__":
    main()
