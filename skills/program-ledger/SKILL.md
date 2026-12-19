---
name: program-ledger
description: "Use when coordinating several tickets or worker agents whose progress must survive the context window or the session: setting up a program's state directory, splitting a ticket into briefs for workers or writing one brief, moving a unit of work to its next state, recording a verdict or a landing, checking what is in flight without resuming an agent, parking a question for a human, or resuming a stalled or handed-off program."
---

# Program ledger

Program state lives in files, not in your context. The coordinator is the only writer. Workers and verifiers report; they never edit these files.

## Directory

`.agents/<slug>/` at the repo root, added to `.gitignore`. Use `~/.agents/backlog/<slug>/` when the state must outlive the checkout.

| File | Holds |
| --- | --- |
| `standing-orders.md` | Numbered constraints: model policy, verification bar, forbidden paths, escalation rules. Quote the human's rulings word for word. About to restate an instruction? Add it here first. |
| `tickets/<ticket-id>.md` | The product promise each unit serves. |
| `briefs/<unit-id>.md` | One small unit of work for one worker, in the format of `references/brief.md`. A ticket splits into one or more briefs. |
| `units.tsv` | One row per brief, rewritten in place. |
| `ledger.tsv` | One row per verdict or landing. Append only; never edit a row. |
| `gates.md` | Questions parked for the human. |
| `handoff.md` | Only when you stop before close. |

## units.tsv

Tab-separated, header `id ticket state branch worker model brief`. A unit is one brief; `ticket` is the ticket it serves; `model` is the worker's model. A ticket is done when all its units are landed.

A unit moves only along these arrows, and only when the condition holds:

| Move | Condition |
| --- | --- |
| draft → queued | The brief fills every key and section; its ticket is ready to be picked up; every unit in its `depends_on` is landed. The check script verifies the brief. |
| queued → running | Worker spawned; `branch`, `worker`, `model` filled. |
| running → needs-verify | The worker reported and its work is committed. |
| needs-verify → verified | The newest ledger row for the id is `pass`, at the branch's current head SHA, by a `verifier_model` other than `model`. |
| needs-verify → failed | A `fail` row. The fix is a new unit id under the same ticket; the failed row stays. |
| verified → needs-verify | A new commit on the branch. The old verdict is void. |
| verified → landed | Merged, and a `landed` row records the merge SHA. |
| any open state → failed, abandoned | Two failed retries, or a replan drops it. Say why in the ledger. |

A worker reporting "done" moves nothing past `needs-verify`.

## ledger.tsv

Header `unit sha verdict verifier_model evidence`. `verdict` is `pass`, `fail`, `landed`, `failed` or `abandoned`. `evidence` is the commands run with their results, or the path to the verifier's report; never empty.

## gates.md

```markdown
## G3: Keep the v1 endpoint during the migration?
Options: a) keep for one release b) remove now
Kind: question
Default: a, taken if there is no answer
Blocks: T7, T9
Status: open
```

Every gate names a default you will take, even for a product call: "none" or "ask the human" is not a default, it turns the gate into a wait. `Kind:` is `accept` for accepting a source, with the default `not accepted`; `release` for a release, with the default `do not release`; otherwise `question`. A default never accepts or releases. A gate whose title says accept or release needs a `Kind:` line. Answered gates keep the human's words: `Status: answered "remove it"`. Route work around open gates; never wait on one.

## Drain

Drain after writing a brief, after a landing, and before any report to the human.

1. Probe read-only: `units.tsv`, `git log`, branches, the background task list. Never resume an agent to check on it.
2. Classify each finished result as landed, needs-verify, failed or noise, and update `units.tsv`. A result that needs review becomes a verifier job, not a review inside the drain.
3. Run `python3 scripts/check_ledger.py <state-dir> --repo <repo>`. Fix every error before dispatching.
4. Spawn the refill in one message.
5. End with three lines: the script's count line, what changed, open gates.

## Resume

Picking up a program mid-way, or a worker returning late:

1. Read `standing-orders.md`. A `STOP:` line at the top means no dispatch until its cause is fixed and the line removed.
2. Run the check script.
3. For each `running` unit, compare its branch with the ledger: new commits move it to `needs-verify`. A dead worker's uncommitted draft is judged by a fresh worker, never trusted.

## Handoff

Stopping before close, write `handoff.md`: what is done, where it lives (branches, SHAs, state paths), and the exact next step.
