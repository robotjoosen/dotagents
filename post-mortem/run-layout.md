---
type: Reference
title: Run layout
description: Where each post-mortem run is written, and which file to read first.
---

# Run layout

Output of the `session-post-mortem` skill. There is one folder per run, named after the date of the run (`YYYY-MM-DD`). The newest folder sets where the next run starts: it covers the sessions since that date.

| Path | What it is |
|---|---|
| `<date>/report.md` | The findings: recurring patterns ranked by severity, with root cause and fix. Start reading here. |
| `<date>/index.tsv` | Every session in scope, ranked by trouble score (corrections, interrupts, denials, tool errors). |
| `<date>/sessions/<session-id>.md` | A digest of one session. Find a session in `index.tsv`, then open its digest here. |
