---
name: lifecycle-orchestration
description: Use when the request names a lifecycle phase or several of them (discover, architect, plan, define, build, verify, release, close, improve), such as "run the architect phase" or "take this from idea to release", when asked which phase a project is in or what comes next after a phase, or when a phase must be gated before the next one starts. Not for a request that one skill covers, such as writing one ticket, one ADR, or one review: load that skill instead.
---

# Lifecycle orchestration

The phases form four layers, and work flows one way through them:

1. **Set the truth.** Discover, Architect and Plan write the sources of truth: documents in `docs/`, committed and accepted at each phase's gate.
2. **Derive the work.** Define reads accepted sources only and cuts them into tickets that link them. It decides nothing new.
3. **Build against the truth.** Build follows a ticket's links as its guide; Verify checks against the same links.
4. **Feed back.** Release, Close and Improve find what is wrong and send it to the phase that owns it.

The orchestrator owns the order of the phases and every route between them. A phase reference knows only its input, its skills and its output: it never names another phase. The orchestrator never does a phase skill's work and never restates its rules: it loads the skill and lets it run. The phases, in order:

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

Load only the reference of the phase you run. `references/risk-tiers.md` holds the quick-start defaults for the project's risk tier standard; Discover loads it when the project has none.

## Process

1. **Set up state.** Use the `program-ledger` state directory and its rules: the coordinator is the only writer, questions for the human go to `gates.md` with a default, never wait on a gate. Add `lifecycle.md` there, one section per phase:

   ```markdown
   Tier: routine (score 2/18: blast 1, visibility 1; docs/standards/risk-tiers.md)

   ## 2 Architect
   Status: done          # not started | running | awaiting acceptance | done | skipped | reopened
   Ran: architecture-principles, architecture-granularity
   Skipped: sovereign-cloud-design (no sovereign requirement)
   Deferred: interoperability-map (not in this phase's reference; two exchanges found)
   Gate: passed, docs/governance/decisions/0003-split-billing.md accepted
   Accepted: G4 "accept 0003" (the human's words; gate ids follow program-ledger, G<n>)
   Handoff: docs/governance/decisions/0003-split-billing.md
   ```

2. **Find the phase.** A request one skill covers (write a ticket, review an ADR) is not a phase: run that skill alone, with no lifecycle state. Asked for one phase: run that phase. Otherwise read `lifecycle.md`; with none, start at the first phase whose input exists and whose output does not.
3. **Place the change in a tier.** Read the project's accepted risk tier standard; until Discover has written it, the defaults in `references/risk-tiers.md` hold. Record the tier at the top of `lifecycle.md` with the hard rule it hit or the score per factor, not only the total. The tier's row in the standard's gate table says which phases run, run light or are skipped; the standard's fixed rules hold in every tier.
4. **Check the input.** The reference names the files that must exist. For Define and later phases, sources of truth count only when accepted and committed. A missing file comes from the phase whose output it is: run that phase, or ask the human with a default if they asked for this phase only.
5. **Run the phase skills.** In a phase the tier runs light, run only what the gate table's cell says. Otherwise only the skills the reference lists, in its order. A skill that seems relevant but is not listed is not run: write it under `Deferred` with the reason, for the phase that lists it. A skill whose condition does not hold is skipped, with the reason under `Skipped`. Skills the reference marks as independent run in parallel, one subagent each, given the input paths and asked for its output path. A listed skill that does not exist yet is skipped with the reason "not built" unless the reference gives a manual step. A phase skill that says to ask the user and wait, or to propose where to write: park the question in `gates.md` with the skill's default and go on, and let `docs-levels` decide where its output goes.
6. **Check the exit gate.** Place the change in a tier again first: a hard rule or score that now holds raises the tier (see Routing). Then every "Done when" check in the reference, against the files, not against a skill's report. At a truth phase's gate, first run `docs-levels` on the sources it wrote, and record it under `Ran`. A failed check reruns the skill that writes that output, at most twice; the third time is a gate for the human.
7. **Hand off.** Record the gate result and the output paths in `lifecycle.md`, then route as below, or stop if only one phase was asked.

## Sources of truth

Each source of truth has one owner phase. Only the owner writes or changes it.

| Owner | Sources of truth |
| --- | --- |
| Discover | problem statement, outcome and its measure, out of scope; risk tier standard; capability map; technology inventory, topology map and preferences |
| Architect | principles, ADR drafts, data catalog, threat list |
| Plan | accepted ADRs, integration map, technology standards, testing standard, views, roadmap states and work packages, specs and contracts |

- A truth phase's gate passes only when its sources are committed in `docs/` where `docs-levels` puts them, and accepted by the human. A source with no place at the project's level goes in the `docs-levels` area whose question it answers. Run `docs-levels` for this at each truth gate, not at Close.
- Only the human accepts a source of truth. The phase commits its sources as `proposed` (where the docs level has a status), then parks one gate in `gates.md`: accept these paths, `Kind: accept`, default "not accepted". A default never accepts, and neither does a review verdict, an agent's approval, or a source the agent marked accepted itself. When the human accepts, quote their words in the gate, set each status line to `accepted` where the level has one, and write the gate id under `Accepted:` in `lifecycle.md`. Until then the phase is `awaiting acceptance`: no phase that reads those sources starts, and other work goes on.
- The state directory holds process state only: `lifecycle.md`, `gates.md` and the `program-ledger` files. No source of truth lives there.
- Tickets link the sections they serve by their stable ids (ADR number, spec `AC` ids, work package). They do not restate them.
- A gate default never fills a source of truth: the default unblocks the work, and the question still goes to the source's owner (see Routing).
- A source changes only through its owner phase, never through a ticket or a worker. When an accepted source changes, every ticket that links it goes back to `draft` and Define reruns for those tickets; their verified units are verified again.

## Routing

After a passed gate, go to the next phase in the table that the change's tier does not skip, marking each skipped phase `skipped (tier <tier>)`, except:

| After | When | Go to |
| --- | --- | --- |
| Any gate | the change's tier went up | the first phase the new tier requires that has not run; record the old tier, the new one and the rule or factor that raised it |
| Discover | the work has no design question (no new system, boundary, platform, data ownership or integration) and its tier is not critical | Define; mark Architect and Plan `skipped` with the reason |
| Plan | the review verdict is `revise` | Architect, `reopened` |
| Define | a ticket needs a decision no accepted source makes | the owner of that source, `reopened` |
| Define | no ticket is `ready` | stop; Define resumes per ticket when its gate is answered |
| Verify | a verdict failed on the code | Define, for the fix ticket |
| Verify | units in `draft` wait on a unit it landed | Build, for those units |
| Verify | a verdict failed because a source is wrong or silent | the owner of that source, `reopened` |
| Verify | two failed rounds on one design | Architect, `reopened` |
| Verify | passed, with fix requests | Define, for the fix tickets; Release goes on |
| Define to Release | a gate default answered a question a source should answer, or a finding names a source's owner, with no failed verdict | the owner, `reopened`, before Close; the default stands until the owner decides |
| Release | the outcome measure is missed | Discover, `reopened` |
| Release | the design proves wrong in production | Architect, `reopened` |
| Improve | always | stop |

Reopening a phase: set it to `reopened` with the cause, run it from the step that changes, commit the changed sources, then mark the tickets that link them stale as in [Sources of truth](#sources-of-truth) and re-check the gates of every later phase.

## Report

After each phase: the phase, the change's tier, its gate result with evidence paths, skipped skills with reasons, open gates, the next phase.
