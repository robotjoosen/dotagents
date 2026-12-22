# Brief format

A brief is one small unit of work: one worker, one branch or worktree, one verifiable result. The worker sees only the brief and cannot ask questions, so the brief stands on its own. A ticket that needs more than one writer, branch, or verify run becomes more than one brief.

Write it to `briefs/<unit-id>.md`: YAML front matter for the fields the check script reads, a `##` section for each part the worker reads. Every key and every section is filled; write "none" rather than leave one empty. While a brief is incomplete its unit stays `draft`; from `queued` on, the check script rejects a missing key, an empty section, a ticket or branch that differs from `units.tsv`, and a dependency that is not landed.

```markdown
---
unit: U5-1
ticket: T5
branch: t5-api
depends_on: []
budget: 15 commits
---

## Goal
One sentence: the outcome, executable by a stranger with no chat access.

## Acceptance
The ticket's acceptance criteria this unit covers, copied verbatim, one per line.
For an API: the contract path and the contract test.

## Not doing
The ticket's out-of-scope items that touch this unit, and the behaviour left to sibling units.

## Scope
The paths it may write; everything else is read-only. No new dependencies unless named here.

## Context
Pointers to files and docs, the facts the worker would otherwise rediscover, and the full
report of each unit in depends_on. Check each claim against the repo before writing it.
The paths of the sources the ticket links (spec with its criterion ids, contract, ADR, work
package): they are the guide, not a suggestion.

## Verify
Exact commands that prove Acceptance, plus known gotchas.

## If blocked
When a claim in Context is false, a linked source is wrong or silent, two sources disagree (even when one reading makes the tests pass), or Acceptance cannot
be met inside Scope: commit what you
have, stop, and report blocked with what you found. Do not build the missing piece or widen Scope.

## Rules
The standing orders for every worker, pasted verbatim, plus: no force-push, no rebase of
shared branches. On reaching the budget: commit, stop, and report partial.

## Report
- Status (done, blocked or partial), branch, head SHA.
- Two to four sentences: what changed, why it meets Goal, and which test fails if it regresses.
- Commands run, with their output.
- Decisions the brief did not make, and deviations from it.
- Follow-ups found but not done.
```

`budget` is a cap the worker can count: commits or tool calls. `depends_on` lists unit ids, as `[U1, U2]` or one `- U1` per line.

- Size each brief to one worker session. A two-line edit still fills every section, briefly.
- Two briefs that would write the same file are merged or sequenced with `depends_on`.
- Every acceptance criterion of the ticket is covered by at least one brief. Put a criterion in two briefs only when each proves a different part of it.
