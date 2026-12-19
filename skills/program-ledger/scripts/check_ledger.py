"""Check a program state directory: units.tsv, ledger.tsv, gates.md, standing-orders.md.

Usage: python3 check_ledger.py <state-dir> [--repo <git repo>]
First output line counts units per state. Exit code 1 when any error is found.
"""
import csv
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

UNIT_COLS = ["id", "ticket", "state", "branch", "worker", "model", "brief"]
LEDGER_COLS = ["unit", "sha", "verdict", "verifier_model", "evidence"]
STATES = ["draft", "queued", "running", "needs-verify", "verified", "landed", "failed", "abandoned"]
VERDICTS = {"pass", "fail", "landed", "failed", "abandoned"}
SHA_RE = re.compile(r"^[0-9a-f]{7,64}$")
# a default never accepts a source or starts a release
BLOCKING_DEFAULTS = {"accept": "not accepted", "release": "do not release"}
BRIEF_KEYS =["unit", "ticket", "branch", "depends_on", "budget"]
BRIEF_SECTIONS = ["Goal", "Acceptance", "Not doing", "Scope", "Context", "Verify", "If blocked", "Rules", "Report"]


def read_tsv(path, cols, errs):
    if not path.exists():
        errs.append(f"{path.name}: missing")
        return []
    with path.open(newline="") as f:
        rows = list(csv.reader(f, delimiter="\t"))
    if not rows or rows[0] != cols:
        errs.append(f"{path.name}: header must be: {' '.join(cols)}")
        return []
    out = []
    for n, row in enumerate(rows[1:], start=2):
        if not any(c.strip() for c in row):
            continue
        if len(row) != len(cols):
            errs.append(f"{path.name}:{n}: {len(row)} columns, expected {len(cols)}")
            continue
        out.append((n, dict(zip(cols, (c.strip() for c in row)))))
    return out


def parse_brief(text):
    """Front matter (flat keys; depends_on as [a, b] or a '- a' list) and the body under each ## heading."""
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not m:
        return None, {}
    meta, key = {}, None
    for line in m.group(1).splitlines():
        item = re.match(r"^\s*-\s*(.+)$", line)
        if item and key:
            meta[key].append(item.group(1).strip())
            continue
        kv = re.match(r"^([a-z_]+):\s*(.*)$", line)
        if kv:
            key, val = kv.group(1), kv.group(2).strip()
            if val.startswith("["):
                val = [v.strip() for v in val.strip("[]").split(",") if v.strip()]
            elif val == "":
                val = []
            meta[key] = val
    sections = {}
    for block in re.split(r"(?m)^## ", "\n" + m.group(2))[1:]:
        title, _, body = block.partition("\n")
        sections[title.strip()] = body.strip()
    return meta, sections


def check_brief(where, u, state, path, units_by_id, errs):
    meta, sections = parse_brief(path.read_text())
    if meta is None:
        errs.append(f"{where}: brief {u['brief']} has no front matter")
        return
    for k in BRIEF_KEYS:
        if k not in meta or (k != "depends_on" and not meta[k]):
            errs.append(f"{where}: brief front matter needs '{k}'")
    if meta.get("unit") not in (None, [], u["id"]):
        errs.append(f"{where}: brief says unit '{meta['unit']}'")
    if meta.get("ticket") not in (None, [], u["ticket"]):
        errs.append(f"{where}: brief says ticket '{meta['ticket']}', units.tsv says '{u['ticket']}'")
    if u["branch"] and meta.get("branch") and meta["branch"] != u["branch"]:
        errs.append(f"{where}: brief branch '{meta['branch']}' differs from units.tsv '{u['branch']}'")
    for s in BRIEF_SECTIONS:
        if not sections.get(s):
            errs.append(f"{where}: brief section '## {s}' is missing or empty")
    deps = meta.get("depends_on") or []
    for dep in deps if isinstance(deps, list) else [deps]:
        if dep == "none":
            continue
        if dep not in units_by_id:
            errs.append(f"{where}: depends on unknown unit '{dep}'")
        elif units_by_id[dep] != "landed":
            errs.append(f"{where}: {state} but dependency {dep} is {units_by_id[dep]}, not landed")


def head(repo, branch):
    if not repo or not branch:
        return None
    r = subprocess.run(["git", "-C", repo, "rev-parse", "--verify", "--quiet", branch + "^{commit}"],
                       capture_output=True, text=True)
    return r.stdout.strip() or None


def check(state_dir, repo=None):
    errs, warns = [], []
    d = Path(state_dir)
    units = read_tsv(d / "units.tsv", UNIT_COLS, errs)
    ledger = read_tsv(d / "ledger.tsv", LEDGER_COLS, errs)

    ids = Counter(u["id"] for _, u in units)
    for i, c in ids.items():
        if c > 1:
            errs.append(f"units.tsv: id {i} appears {c} times")

    rows_by = {}
    for n, r in ledger:
        if r["unit"] not in ids:
            errs.append(f"ledger.tsv:{n}: unknown unit {r['unit']}")
        if r["verdict"] not in VERDICTS:
            errs.append(f"ledger.tsv:{n}: verdict '{r['verdict']}' not one of {', '.join(sorted(VERDICTS))}")
        if r["verdict"] in ("pass", "fail", "landed") and not SHA_RE.match(r["sha"]):
            errs.append(f"ledger.tsv:{n}: sha '{r['sha']}' is not a commit SHA")
        if not r["evidence"]:
            errs.append(f"ledger.tsv:{n}: empty evidence")
        rows_by.setdefault(r["unit"], []).append(r)

    units_by_id = {u["id"]: u["state"] for _, u in units}
    for n, u in units:
        uid, st = u["id"], u["state"]
        where = f"units.tsv:{n} ({uid})"
        if st not in STATES:
            errs.append(f"{where}: state '{st}' not one of {', '.join(STATES)}")
            continue
        at = STATES.index(st)
        if not u["ticket"] or not (d / "tickets" / f"{u['ticket']}.md").exists():
            errs.append(f"{where}: ticket file 'tickets/{u['ticket']}.md' not found")
        if st in STATES[1:6]:
            if not u["brief"] or not (d / u["brief"]).exists():
                errs.append(f"{where}: {st} needs a brief file, got '{u['brief']}'")
            else:
                check_brief(where, u, st, d / u["brief"], units_by_id, errs)
        if st in STATES[2:6]:
            for col in ("branch", "worker", "model"):
                if not u[col]:
                    errs.append(f"{where}: {st} needs '{col}' filled")
        rows = rows_by.get(uid, [])
        verdicts = [r for r in rows if r["verdict"] in ("pass", "fail")]
        last = verdicts[-1] if verdicts else None

        if st in ("verified", "landed"):
            if not last or last["verdict"] != "pass":
                errs.append(f"{where}: {st} but the newest verdict is {last['verdict'] if last else 'missing'}")
            elif last["verifier_model"] == u["model"] or not last["verifier_model"]:
                errs.append(f"{where}: verifier model '{last['verifier_model']}' must differ from worker model '{u['model']}'")
        if st == "verified" and last and last["verdict"] == "pass":
            h = head(repo, u["branch"])
            if repo and h is None:
                warns.append(f"{where}: branch '{u['branch']}' not found in {repo}; head SHA not checked")
            elif h and not h.startswith(last["sha"]) and not last["sha"].startswith(h):
                errs.append(f"{where}: verdict is for {last['sha'][:12]} but branch head is {h[:12]}; move it back to needs-verify")
        if st == "landed" and not any(r["verdict"] == "landed" for r in rows):
            errs.append(f"{where}: landed but no 'landed' ledger row with the merge SHA")
        if st in ("failed", "abandoned") and not any(r["verdict"] in (st, "fail") for r in rows):
            errs.append(f"{where}: {st} but no ledger row says why")
        if st == "needs-verify" and last and last["verdict"] == "pass" and last["verifier_model"] not in ("", u["model"]):
            h = head(repo, u["branch"])
            if h and (h.startswith(last["sha"]) or last["sha"].startswith(h)):
                warns.append(f"{where}: passing verdict at the current head; move it to verified")
        if at < STATES.index("running") and rows:
            warns.append(f"{where}: {st} but the ledger already has rows for it")

    gates = d / "gates.md"
    if gates.exists():
        for block in re.split(r"(?m)^## ", gates.read_text())[1:]:
            title = block.splitlines()[0]
            for field in ("Options:", "Default:", "Status:"):
                if field not in block:
                    errs.append(f"gates.md: '{title}' has no {field} line")
            m = re.search(r"(?m)^Default:\s*(.*)$", block)
            if m and re.match(r"(?i)(none|n/a|-|tbd|ask)\b|$", m.group(1).strip()):
                errs.append(f"gates.md: '{title}' Default must name the option you will take, got '{m.group(1).strip()}'")
            k = re.search(r"(?m)^Kind:\s*(\S*)", block)
            kind = k.group(1).lower() if k else None
            if kind is None and re.search(r"(?i)\b(accept|release)", title):
                errs.append(f"gates.md: '{title}' names accept or release but has no Kind: line (accept, release or question)")
            elif kind is not None and kind not in BLOCKING_DEFAULTS and kind != "question":
                errs.append(f"gates.md: '{title}' Kind must be accept, release or question, got '{kind}'")
            elif kind in BLOCKING_DEFAULTS and m and not re.sub(r"^[a-z]\)?,\s*", "", m.group(1).strip().lower()).startswith(BLOCKING_DEFAULTS[kind]):
                errs.append(f"gates.md: '{title}' Kind {kind} must default to '{BLOCKING_DEFAULTS[kind]}', got '{m.group(1).strip()}'")
    so = d / "standing-orders.md"
    if not so.exists():
        errs.append("standing-orders.md: missing")
    elif so.read_text().lstrip().startswith("STOP:"):
        warns.append("standing-orders.md: STOP is active; do not dispatch")

    counts = Counter(u["state"] for _, u in units)
    summary = " ".join(f"{s}={counts[s]}" for s in STATES if counts[s]) or "no units"
    open_gates = len(re.findall(r"(?m)^Status:\s*open", gates.read_text())) if gates.exists() else 0
    return summary, open_gates, errs, warns


def main(argv):
    if not argv or argv[0].startswith("-"):
        print(__doc__)
        return 2
    repo = argv[argv.index("--repo") + 1] if "--repo" in argv else None
    summary, open_gates, errs, warns = check(argv[0], repo)
    print(f"{summary} | open gates={open_gates} | errors={len(errs)} warnings={len(warns)}")
    for e in errs:
        print("ERROR", e)
    for w in warns:
        print("WARN ", w)
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
