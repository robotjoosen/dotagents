"""Digest opencode and Claude Code sessions into short summaries for a post-mortem.

Reads session data read-only. Writes one markdown digest per session and an
index.tsv ranked by trouble signals.

Usage:
  python3 digest_sessions.py OUT_DIR [--source all|opencode|claude] [--since YYYY-MM-DD]
                             [--project TEXT] [--db PATH] [--claude-dir PATH]
Defaults: --source all, --db ~/.local/share/opencode/opencode.db, --claude-dir ~/.claude/projects
"""
import json
import re
import sqlite3
import sys
from datetime import datetime, timezone
from pathlib import Path

DEFAULT_DB = Path.home() / ".local/share/opencode/opencode.db"
DEFAULT_CLAUDE = Path.home() / ".claude/projects"
# A user message opening with one of these is likely a correction of the agent.
CORRECTION = re.compile(
    r"\b(no[,.!]|wrong|stop|don'?t|didn'?t|not what|again|instead|still|why did|you forgot|i said|revert|undo)\b",
    re.I,
)
DENIAL = re.compile(r"doesn't want to proceed|permission .{0,40}denied|was denied", re.I)
# shortcut: catches common token shapes only; digests stay local and are never pasted into skills.
SECRET = re.compile(
    r"(sk-[A-Za-z0-9_-]{16,}|gh[pousr]_[A-Za-z0-9]{20,}|glpat-[A-Za-z0-9_-]{20,}|AKIA[0-9A-Z]{16}"
    r"|(?i:(?:password|passwd|secret|token|api[_-]?key)\s*[:=]\s*)\S+)"
)


def clip(s, n):
    s = SECRET.sub("[redacted]", str(s or "")).strip()
    return s if len(s) <= n else s[:n] + " …"


class Digest:
    """Collects one session's transcript lines and trouble signals."""

    def __init__(self):
        self.lines = []
        self.sig = dict(corrections=0, interrupts=0, denials=0, tool_errors=0,
                        compactions=0, user_msgs=0, tool_calls=0, skills=[])

    def user(self, text):
        self.sig["user_msgs"] += 1
        flag = ""
        # Only the opening of a message: long pasted documents contain "don't" and "instead" too.
        if self.sig["user_msgs"] > 1 and CORRECTION.search(text[:300]):
            self.sig["corrections"] += 1
            flag = " [correction?]"
        self.lines.append(f"\n### USER{flag}\n{clip(text, 1200)}")

    def tool(self, name, inp, error=None):
        self.sig["tool_calls"] += 1
        if name == "skill" or name == "Skill":
            skill = inp.get("id") or inp.get("name") or inp.get("skill") or "?"
            self.sig["skills"].append(skill)
            self.lines.append(f"- SKILL loaded: {skill}")
        elif name in ("subagent", "Agent", "Task"):
            self.lines.append(f"- SUBAGENT: {clip(json.dumps(inp), 300)}")
        if error is not None:
            self.tool_error(name, inp, error)

    def tool_error(self, name, inp, error):
        text = json.dumps(error) if not isinstance(error, str) else error
        if DENIAL.search(text):
            self.sig["denials"] += 1
            kind = "DENIED"
        else:
            self.sig["tool_errors"] += 1
            kind = "TOOL ERROR"
        self.lines.append(f"- {kind} {name}: {clip(json.dumps(inp), 200)} -> {clip(text, 300)}")

    def event(self, label):
        if label == "COMPACTION":
            self.sig["compactions"] += 1
            label = "COMPACTION (context ran out)"
        if label == "INTERRUPTED":
            self.sig["interrupts"] += 1
            label = "INTERRUPTED by user"
        self.lines.append(f"\n### {label}")

    def assistant(self, text):
        if text and text.strip():
            self.lines.append(f"\nASSISTANT: {clip(text, 400)}")

    def score(self):
        s = self.sig
        return s["corrections"] * 3 + s["interrupts"] * 2 + s["compactions"] * 2 + s["denials"] + s["tool_errors"]

    def empty(self):
        return not self.sig["user_msgs"] and not self.sig["tool_calls"]


# ---------- opencode (sqlite, session_v2 tables) ----------

def opencode_sessions(db_path, since_ms, project, mirrored):
    if not Path(db_path).exists():
        return
    db = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
    # opencode runs on the claude-agent provider also write a Claude Code transcript; remember them to skip it.
    mirrored.update(r[0] for r in db.execute(
        "select distinct json_extract(data, '$.native.sessionID') from session_part"
        " where json_extract(data, '$.native.sessionID') is not null"))
    q = "select id, parent_id, directory, title, agent, model, time_created from session_v2 where time_created >= ?"
    args = [since_ms]
    if project:
        q += " and directory like ?"
        args.append(f"%{project}%")
    for sid, parent, directory, title, agent, model, created in db.execute(q + " order by time_created", args).fetchall():
        dg = Digest()
        parts = {}
        for mid, data in db.execute(
            "select message_id, data from session_part where session_id=? order by message_id, ordinal", (sid,)
        ):
            parts.setdefault(mid, []).append(json.loads(data))
        for mid, mtype, data in db.execute(
            "select id, type, data from session_message where session_id=? order by seq", (sid,)
        ):
            d = json.loads(data)
            if mtype == "user":
                dg.user(d.get("text", ""))
            elif mtype == "compaction":
                dg.event("COMPACTION")
            elif mtype in ("agent-switched", "model-switched"):
                dg.event(f"{mtype.upper()} {clip(json.dumps(d), 200)}")
            elif mtype == "assistant":
                for p in parts.get(mid, []):
                    if p.get("type") == "tool":
                        st = p.get("state", {})
                        err = (st.get("error") or st.get("content")) if st.get("status") == "error" else None
                        dg.tool(p.get("name"), st.get("input", {}), err)
                    elif p.get("type") == "text":
                        dg.assistant(p.get("text"))
        model_id = (json.loads(model) or {}).get("id", "") if model else ""
        meta = dict(source="opencode", id=sid, created=created, title=title, agent=agent or "",
                    model=model_id, dir=directory, parent=parent)
        yield meta, dg


# ---------- Claude Code (JSONL per session under ~/.claude/projects) ----------

def claude_text(content):
    """Plain user text from a message content, or None for tool results and injected text."""
    blocks = [content] if isinstance(content, str) else [
        b.get("text", "") for b in content or [] if b.get("type") == "text"]
    # Injected blocks (<system-reminder>, <task-notification>, skill bodies) sit beside the typed text.
    typed = [t for t in blocks if not t.startswith("<") and not t.startswith("Base directory for this skill")]
    return "\n".join(typed) if typed else None


def claude_sessions(root, since_ms, project, mirrored):
    if not Path(root).is_dir():
        return
    # Top-level sessions only; subagent transcripts live in <session>/subagents/ and are summarized by their caller.
    for f in sorted(Path(root).glob("*/*.jsonl")):
        if f.stat().st_mtime * 1000 < since_ms or f.stem in mirrored:
            continue
        dg, meta, pending = Digest(), dict(source="claude", id=f.stem, title="", agent="claude-code",
                                           model="", dir="", parent=None, created=None), {}
        for line in f.open():
            try:
                d = json.loads(line)
            except json.JSONDecodeError:
                continue
            t = d.get("type")
            if meta["created"] is None and d.get("timestamp"):
                meta["created"] = int(datetime.fromisoformat(d["timestamp"].replace("Z", "+00:00")).timestamp() * 1000)
            if not meta["dir"] and d.get("cwd"):
                meta["dir"] = d["cwd"]
            if t == "ai-title":
                meta["title"] = d.get("aiTitle", "")
            elif t == "system" and d.get("subtype") == "compact_boundary":
                dg.event("COMPACTION")
            elif t == "assistant":
                msg = d.get("message", {})
                meta["model"] = meta["model"] or msg.get("model", "")
                for b in msg.get("content") or []:
                    if b.get("type") == "tool_use":
                        pending[b.get("id")] = (b.get("name"), b.get("input", {}))
                        dg.tool(b.get("name"), b.get("input", {}))
                    elif b.get("type") == "text":
                        dg.assistant(b.get("text"))
            elif t == "user" and not d.get("isMeta"):
                content = d.get("message", {}).get("content")
                for b in content if isinstance(content, list) else []:
                    if b.get("type") == "tool_result" and b.get("is_error"):
                        name, inp = pending.get(b.get("tool_use_id"), ("?", {}))
                        dg.tool_error(name, inp, b.get("content"))
                text = claude_text(content)
                if text is None:
                    continue
                if text.startswith("[Request interrupted"):
                    dg.event("INTERRUPTED")
                else:
                    dg.user(text)
        if project and project not in meta["dir"]:
            continue
        if meta["created"] is None or meta["created"] < since_ms:
            continue
        yield meta, dg


# ---------- output ----------

def main(argv):
    if not argv or argv[0].startswith("-"):
        sys.exit(__doc__)
    out = Path(argv[0]).expanduser()
    opt = lambda k, d=None: argv[argv.index(k) + 1] if k in argv else d
    source = opt("--source", "all")
    if source not in ("all", "opencode", "claude"):
        sys.exit("--source must be all, opencode, or claude")
    since = opt("--since")
    since_ms = int(datetime.fromisoformat(since).replace(tzinfo=timezone.utc).timestamp() * 1000) if since else 0
    project = opt("--project")

    streams, mirrored = [], set()
    if source in ("all", "opencode"):
        streams.append(opencode_sessions(Path(opt("--db", DEFAULT_DB)).expanduser(), since_ms, project, mirrored))
    if source in ("all", "claude"):
        streams.append(claude_sessions(Path(opt("--claude-dir", DEFAULT_CLAUDE)).expanduser(), since_ms, project, mirrored))

    (out / "sessions").mkdir(parents=True, exist_ok=True)
    rows = []
    for stream in streams:
        for meta, dg in stream:
            if dg.empty():
                continue
            s = dg.sig
            date = datetime.fromtimestamp(meta["created"] / 1000, timezone.utc).strftime("%Y-%m-%d %H:%M")
            head = [
                f"# {clip(meta['title'], 120) or '(untitled)'}",
                f"{meta['source']} session {meta['id']} | {date} | agent {meta['agent']} | model {meta['model']}",
                f"dir {meta['dir']}" + (f" | parent {meta['parent']}" if meta["parent"] else ""),
                f"signals: {s['corrections']} corrections, {s['interrupts']} interrupts, {s['denials']} denials, "
                f"{s['tool_errors']} tool errors, {s['compactions']} compactions, skills {s['skills'] or 'none'}",
            ]
            (out / "sessions" / f"{meta['id']}.md").write_text("\n".join(head + dg.lines) + "\n")
            rows.append((dg.score(), s, meta, date))

    rows.sort(key=lambda r: -r[0])
    cols = ["corrections", "interrupts", "denials", "tool_errors", "compactions", "user_msgs"]
    with open(out / "index.tsv", "w") as f:
        f.write("score\t" + "\t".join(cols) + "\tskills\tsource\tsession\tdate\tagent\tdir\ttitle\n")
        for score, s, m, date in rows:
            f.write(f"{score}\t" + "\t".join(str(s[c]) for c in cols) +
                    f"\t{','.join(s['skills'])}\t{m['source']}\t{m['id']}\t{date}\t{m['agent']}\t{m['dir']}\t{clip(m['title'], 80)}\n")
    by_source = {}
    for _, _, m, _ in rows:
        by_source[m["source"]] = by_source.get(m["source"], 0) + 1
    print(f"{len(rows)} sessions digested {by_source} to {out} (index.tsv ranked by trouble score)")


if __name__ == "__main__":
    main(sys.argv[1:])
