---
name: lifecycle-orchestration
description: Use when the request names a lifecycle phase or several of them (discover, architect, plan, define, build, verify, release, close, improve), such as "run the architect phase" or "take this from idea to release", when asked which phase a project is in or what comes next after a phase, or when a phase must be gated before the next one starts. Not for a request that one skill covers, such as writing one ticket, one ADR, or one review: load that skill instead.
---

# Lifecycle orchestration

The orchestrator routes, gates and hands off. It never does a phase skill's work and never restates its rules: it loads the skill and lets it run. The phases, in order:

| # | Phase | Reference |
| --- | --- | --- |
| 1 | Discover | `references/discover.md` |
| 2 | Architect | `references/architect.md` |
| 3 | Plan | `references/plan.md` |
| 4 | Define | `references/define.md` |
| 5 | Build | `references/build.md` |
| 6 | Verify | `references/verify.md` |
| 7 | Release | `references/release.md` |
| 8 | Close | `references/close.md` |
| 9 | Improve | `references/improve.md` |

Load only the reference of the phase you run.

## Process

1. **Set up state.** Use the `program-ledger` state directory and its rules: the coordinator is the only writer, questions for the human go to `gates.md` with a default, never wait on a gate. Add `lifecycle.md` there, one section per phase:

   ```markdown
   ## 2 Architect
   Status: done          # not started | running | done | skipped | reopened
   Ran: architecture-principles, architecture-granularity
   Skipped: sovereign-cloud-design (no sovereign requirement)
   Gate: passed, docs/governance/decisions/0003-split-billing.md accepted
   Handoff: docs/governance/decisions/0003-split-billing.md
   ```

2. **Find the phase.** A request one skill covers (write a ticket, review an ADR) is not a phase: run that skill alone, with no lifecycle state. Asked for one phase: run that phase. Otherwise read `lifecycle.md`; with none, start at the first phase whose entry the work does not yet meet. Work with a clear problem, no design question, and a small change goes straight to Define: mark Architect and Plan `skipped` with the reason.
3. **Check the entry.** The reference names what must exist. Missing input means the earlier phase is not done: run it, or ask the human with a default if they asked for this phase only.
4. **Run the phase skills.** In the reference's order. A skill whose condition does not hold is skipped, with the reason under `Skipped`. Skills the reference marks as independent run in parallel, one subagent each, given the input paths and asked for its output path. A listed skill that does not exist yet is skipped with the reason "not built" unless the reference gives a manual step.
5. **Check the exit gate.** Every check in the reference, against the files, not against a skill's report. A failed check goes back to the skill or phase the reference names, at most twice; the third time is a gate for the human.
6. **Hand off.** Record the gate result and the handoff paths in `lifecycle.md`, then continue with the next phase or stop if only one phase was asked.

## Where outputs go

Into `docs/` where the `docs-levels` skill puts them: ADRs in the decisions folder, unanswered questions in the open questions. Tickets go where `ticket-writing` puts them. An output with no place in `docs-levels` at the project's level goes to `phases/<phase>/<skill>.md` in the state directory.

## Going back

A later phase can reopen an earlier one: a failed design in Verify, a missed outcome in Release. Set the earlier phase to `reopened` with the cause, run it from the step that changes, and re-check the gates of every phase after it that read its output.

## Report

After each phase: the phase, its gate result with evidence paths, skipped skills with reasons, open gates, the next phase.
