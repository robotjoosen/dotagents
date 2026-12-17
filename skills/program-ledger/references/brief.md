# Brief format

A brief is one small unit of work: one worker, one branch or worktree, one verifiable result. It is the only thing the worker sees, so it stands on its own. A ticket that needs more than one writer, branch, or verify run becomes more than one brief.

Write it to `briefs/<unit-id>.md` and fill every field. A field you cannot fill means the unit stays `draft`.

```text
UNIT        <unit-id>, serving ticket <ticket-id>
GOAL        One sentence. The outcome, executable by a stranger with no chat access.
SCOPE       Paths it may write. Paths it may not. Its branch or worktree.
DEPENDS ON  Unit ids that must be landed first; "none" if none.
CONTEXT     Pointers to files, docs, the ticket, and upstream reports. Paste
            upstream reports in full when this unit depends on them; workers
            cannot see siblings.
ACCEPTANCE  The ticket's acceptance criteria this unit covers, copied verbatim.
            One per line. For an API unit: the contract path and the contract test.
VERIFY      Exact commands to prove it works, plus known gotchas.
TIMEBOX     Rough cap. On expiry, return partial findings and stop.
FORBIDDEN   No force-push, no rebase of shared branches, no edits outside SCOPE,
            no new dependencies unless named here.
REPORT      Status, branch, head SHA, what you actually ran and its output,
            deviations from the brief, suggested follow-ups.
STANDING    Rules the user set for every worker in this effort (branches,
            commits, reporting), pasted verbatim; "none" if there are none.
```

- Size each brief to one worker's session. A two-line edit still needs goal, scope, verify command, and report shape.
- Two briefs that would write the same file are merged or sequenced with DEPENDS ON.
- Every acceptance criterion of the ticket is covered by at least one brief. List a criterion in more than one brief only when each brief proves a different part of it.
- A dependency is a context relay: paste the upstream unit's report into the downstream brief.
