---
name: ticket-hardening
description: "Use when reviewing an existing ticket, issue, or brief, or deciding whether a person or agent harness can pick it up: gaps, open questions, conflicts with specs or docs, untestable criteria."
---

# Ticket hardening

A ticket is ready to be picked up when it has no gaps, open questions, or conflicts. Hardening is the review that finds them and resolves, accepts, or escalates each one. A clear ticket is picked up as written; a ticket with any of them is hardened first.

The spec rules belong to the `ticket-writing` skill, and so does the ticket format, unless the project has its own. Load it and check the ticket against both.

## Tickets in a tracker or harness

When tickets live in a system with its own format, such as issues with required sections and state labels:

- Its sections and states replace the ones below, and step 2 falls away.
- Learn what its automation reads (body, comments, ids) and when an edit still counts. Finish every edit before the state that starts work.
- Its own check of a ticket is a second reader. Do not leave a known gap for it.

## Process

1. **Review every ticket** before it is picked up. Do not skip the review because a ticket "seems clear"; skip only the hardening it shows is not needed.
2. **Run the format check**, for ticket files: `python3 <ticket-writing skill>/scripts/check_tickets.py tickets --unchanged docs`. Every error is a gap.
3. **Check the spec rules** of `ticket-writing` the script cannot judge, one by one: testable criteria, API contract and contract test, storage round trip, default-deny, hidden fields under PATCH, downstream requirements in the upstream ticket, recorded stub decisions with a re-verify ticket.
4. **Answer from the code.** Read the relevant parts of the codebase. A question the code answers is not open.
5. **Check for conflicts** with other tickets, the project's standing orders, and its documentation. Compare every sentence with the source it links; where they differ, the source wins. If two sources contradict each other, stop and resolve before dispatch.
6. **Ask what happens when it goes wrong.** For each part the ticket adds: what happens when it fails, is slow, is stopped halfway, or runs twice, and to everything that waits for it? No answer in ticket, source or code is a gap.
7. **Act on every finding** in the ticket itself. Hardening edits tickets only, never a source they link (specs, contracts, decisions, anything in `docs/`): a source that is wrong or silent is a question for its owner, parked as a gate in `## Notes`, and the ticket is `blocked`. A resolved finding is an edit to the section it concerns (Spec, Out of scope, `depends_on`). An accepted risk goes into `## Notes` as a risk; a question for the human goes into `## Notes` as an open question. The ticket has no review section.
8. **Set `status`** in the front matter, then run the check again: it must pass. `--unchanged docs` fails when anything under `docs/` differs from the last commit; when it was already changed before you started, say so instead of restoring someone else's work.

| Finding | `status` |
| --- | --- |
| Every finding is resolved in the ticket or accepted as a risk in `## Notes`, and no open question is left | `ready` |
| A question that neither the code nor the docs answer and that changes the product (who gets it, what it costs, what it promises) | `blocked`: park it for the human with the options and the default you would take. A default you took yourself does not make it `ready`. Do not let a worker guess. |
| Keys or sections still unfilled and no question to park | `draft` |

## New domains

Harden one ticket completely as a template before hardening the rest.
