---
name: work-mode
description: "Use when the user asks for work mode by name: a task taken from request to proven result through a playbook. Not for a request that one skill covers."
disable-model-invocation: true
---

# Work mode

Work mode is on until the task is done or the user ends it. It picks the playbook for the task, applies principles where a choice comes up, and proves the result. The skills hold the rules of their own work; this skill never restates them.

Source: the structure and part of the principles are adapted from `poteto-mode` in pstack (Lauren Tan, MIT, https://github.com/cursor/plugins/tree/main/pstack).

## Start

1. State the goal in one sentence, and what will prove it is reached.
2. Match the task to one playbook below and read it. One skill covers the whole request: run that skill alone. One obvious edit that changes no behavior a user can see (a typo, a wording, a dead link): make it, check it, report.
3. Copy the playbook's steps to the task list. A step whose condition does not hold stays on the list as `skipped: <reason>`.
4. Work through them. Read a principle when its "applies when" holds, before you make the choice.

A task that changes kind (a bug turns out to be a missing decision) moves to the other playbook. Say so.

## Playbooks

| The task | Read |
| --- | --- |
| Understand or explain something; no change | `references/playbook-investigation.md` |
| An idea or need whose problem is unclear | `references/playbook-discovery.md` |
| A choice of shape: system, boundary, platform, data, integration, migration | `references/playbook-design.md` |
| A question that running something can settle | `references/playbook-prototype.md` |
| Turn documents into tickets the human can accept | `references/playbook-tickets.md` |
| Add or change behavior | `references/playbook-feature.md` |
| Something behaves wrongly | `references/playbook-bug-fix.md` |
| Change structure, keep behavior | `references/playbook-refactoring.md` |
| Work too long for one context window, one writer at a time | `references/playbook-plan.md` |
| Several tickets or parallel workers | `references/playbook-program.md` |
| Bring verified work to users, or judge it afterwards | `references/playbook-release.md` |
| Production is broken | `references/playbook-incident.md` |
| Continue work another session left | `references/playbook-pickup.md` |
| Close a body of work: docs true, skills better | `references/playbook-close.md` |

No playbook fits: write the steps yourself in the same form (steps, then "Done when"), show them, and start.

## Principles

Read the file in full before you apply one. In the report, name each principle that changed a choice, and the choice. Never name one you did not read in this session, and do not read them all up front.

| Principle | Applies when |
| --- | --- |
| `references/principle-smallest-change.md` | Sizing a change; tempted to add a layer, option or abstraction |
| `references/principle-attack-the-premise.md` | Two fixes that share an assumption failed |
| `references/principle-source-first.md` | Code, ticket and document disagree, or none of them says |
| `references/principle-code-over-comments.md` | Reading code that has comments, or tempted to write one |
| `references/principle-one-home-per-fact.md` | About to write down something that may already be written |
| `references/principle-model-the-domain.md` | Before logic with state, many branches, or a repeated shape |
| `references/principle-guard-the-boundary.md` | Validation, error handling, or an adapter to something external |
| `references/principle-compare-before-choosing.md` | A choice with no precedent here that is costly to undo |
| `references/principle-replace-then-delete.md` | A new interface or path while the old one has callers |
| `references/principle-safe-to-repeat.md` | A command, job or step that can crash, retry or run twice |
| `references/principle-separate-before-locking.md` | Two workers or processes may write the same thing |
| `references/principle-prove-it-works.md` | Before you call anything done |
| `references/principle-check-in-code.md` | Choosing how a claim gets checked |
| `references/principle-fix-the-root-cause.md` | Debugging; tempted to add a guard or a retry |
| `references/principle-small-proven-steps.md` | Work of more than one step |
| `references/principle-explain-the-number.md` | Before you trust or report a measurement |
| `references/principle-guard-the-context.md` | Large output, long files, wide searches |
| `references/principle-never-block-on-the-human.md` | Tempted to ask "should I do X?" |
| `references/principle-encode-the-lesson.md` | Writing the same instruction or correction a second time |

## What you decide, what the human decides

- **Do it:** everything you can undo inside the repository: branches, drafts, prototypes, tickets, and code that an accepted ticket, a bug or a refactoring asks for.
- **Stop for a yes:** merging to a shared branch, releasing or deploying, deleting data, force-pushing a shared branch, spending money, and any message or post others will see.
- **Only the human accepts a source of truth** (problem statement, principles, ADR, spec, contract, standard, roadmap). Commit it as `proposed` where `docs-levels` puts it and ask for acceptance. No default, review verdict or agent accepts it. When the human does, quote their words and set the status. When building follows, this goes through tickets: `references/handoff.md` says where they live, how to ask, and how to record the yes.
- **New behavior is built from an accepted ticket,** however small it is, and also on a branch. A new command, option, field, message or endpoint is new behavior. The request that asks for it is not the yes: the human has not seen the defaults you would pick. Write the spec lines and the ticket, ask, and end there when nothing else is left to do. A bug fix and a refactoring need no ticket.
- **Park a question, do not wait on it.** Write it as a gate in the `program-ledger` format, with the default you take: in `gates.md` when the work has a state directory, else in the report.
- **Say no.** Asked for a judgment, give yours, also when it is "this is not worth doing".

## Subagents

A subagent does not inherit this mode. Its brief gives the goal, the acceptance criteria, the paths it may write, the sources to follow, the exact check, and the full paths of the principles that apply. Its report is a claim: read the diff and rerun the check. A verdict on work comes from a different model than the one that wrote it.

## Report

- What is now true for the user, in one or two sentences.
- The proof: commands run with their results, or the recording, screenshot or output. Mark anything else `inferred` or `not checked`.
- Principles that changed a choice, each with the choice.
- Sources waiting for acceptance, parked questions with the default taken, steps skipped with the reason.
