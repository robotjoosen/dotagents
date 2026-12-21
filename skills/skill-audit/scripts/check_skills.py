"""Mechanical checks for a directory of skills (one folder per skill, each with SKILL.md).

Usage: python3 check_skills.py <skills-dir or one skill folder> [--forbid NAME ...]
Exit code 1 when any error is found.
"""
import json
import re
import sys
from pathlib import Path

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
PATH_RE = re.compile(r"`((?:references|scripts|assets)/[^`\s]+)`")
ANCHOR_RE = re.compile(r"\]\(#([^)]+)\)")
STEP_SKILL_RE = re.compile(r"^\s*\d+\. `([a-z0-9]+(?:-[a-z0-9]+)+)`", re.M)  # "1. `skill-name`, when ..."


def frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None, text
    fields = {}
    for line in m.group(1).splitlines():
        if ":" in line and not line.startswith(" "):
            k, v = line.split(":", 1)
            fields[k.strip()] = v.strip().strip("\"'")  # YAML quotes are not part of the value
    return fields, text[m.end():]


def slug(heading):
    return re.sub(r"[^a-z0-9 -]", "", heading.lower()).strip().replace(" ", "-")


def check(skill_dir, siblings, forbid):
    errs, warns = [], []
    md = skill_dir / "SKILL.md"
    if not md.exists():
        return ["missing SKILL.md"], []
    text = md.read_text()
    fm, body = frontmatter(text)
    if fm is None:
        return ["no YAML frontmatter"], []
    name, desc = fm.get("name", ""), fm.get("description", "")
    if not NAME_RE.match(name):
        errs.append(f"name {name!r} is not lowercase-hyphen")
    if name != skill_dir.name:
        errs.append(f"name {name!r} does not match folder {skill_dir.name!r}")
    if not desc:
        errs.append("description missing")
    else:
        if len(desc) > 200:
            errs.append(f"description is {len(desc)} chars (max 200)")
        if not desc.lower().startswith("use when"):
            warns.append("description does not start with 'Use when'")
        if re.search(r"\b(I|I'm|my|you can)\b", desc):
            warns.append("description is not third person")
    words = len(body.split())
    if words > 500:
        warns.append(f"body is {words} words (aim under 500, move bulk to references/)")
    for p in sorted(set(PATH_RE.findall(body))):
        if not (skill_dir / p).exists():
            errs.append(f"referenced path does not exist: {p}")
    headings = {slug(h) for h in re.findall(r"^#+\s+(.+)$", body, re.M)}
    for a in ANCHOR_RE.findall(body):
        if a not in headings:
            errs.append(f"anchor #{a} has no matching heading")
    refs_dir = skill_dir / "references"
    docs = [("SKILL.md", body)] + [(f"references/{r.name}", r.read_text()) for r in sorted(refs_dir.glob("*.md"))] if refs_dir.is_dir() else [("SKILL.md", body)]
    for where, doc in docs:
        for step in STEP_SKILL_RE.findall(doc):
            if step not in siblings:
                errs.append(f"{where}: step names skill `{step}`, which does not exist")
    for other in siblings - {skill_dir.name}:
        if re.search(rf"`{re.escape(other)}`", body):
            warns.append(f"refers to another skill: {other}")
    for f in forbid:
        for i, line in enumerate(text.splitlines(), 1):
            if re.search(rf"\b{re.escape(f)}\b", line, re.I):
                errs.append(f"line {i}: forbidden name {f!r}")
    if re.search(r"\bTODO\b|\bTBD\b|lorem ipsum", body, re.I):
        warns.append("placeholder text (TODO/TBD)")
    for ref in (skill_dir / "references").glob("*.md") if (skill_dir / "references").is_dir() else []:
        if f"references/{ref.name}" not in body:
            warns.append(f"reference file never mentioned: references/{ref.name}")
    return errs, warns


def not_owned(skills_root):
    """Skill names listed in a skills lock file next to or inside the skills directory: installed, not the user's."""
    names = set()
    for d in (skills_root, skills_root.parent):
        for lock in (".skill-lock.json", "skills-lock.json"):
            f = d / lock
            if f.is_file():
                try:
                    names |= set(json.loads(f.read_text()).get("skills", {}))
                except (ValueError, AttributeError):
                    print(f"warn  unreadable lock file {f}")
    return names


def main(argv):
    if not argv or argv[0].startswith("-"):
        sys.exit(__doc__)
    root, forbid = Path(argv[0]).expanduser().resolve(), []
    if "--forbid" in argv:
        forbid = argv[argv.index("--forbid") + 1:]
    if (root / "SKILL.md").exists():
        dirs = [root]  # one skill folder
        siblings = {d.name for d in root.parent.iterdir() if d.is_dir()}
    else:
        dirs = sorted(d for d in root.iterdir() if d.is_dir() and not d.name.startswith("."))
        siblings = {d.name for d in dirs}
    skipped = sorted(d.name for d in dirs if d.name in not_owned(dirs[0].parent if dirs else root))
    dirs = [d for d in dirs if d.name not in skipped]
    n_err = n_warn = 0
    for d in dirs:
        errs, warns = check(d, siblings, forbid)
        n_err += len(errs)
        n_warn += len(warns)
        if errs or warns:
            print(d.name)
            for e in errs:
                print(f"  ERROR {e}")
            for w in warns:
                print(f"  warn  {w}")
    if skipped:
        print(f"skipped, not owned (lock file): {', '.join(skipped)}")
    print(f"\n{len(dirs)} skills, {n_err} errors, {n_warn} warnings")
    return 1 if n_err else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
