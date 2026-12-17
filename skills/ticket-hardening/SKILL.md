---
name: ticket-hardening
description: "Use when reviewing an existing ticket or deciding whether it is ready to be picked up: a ticket with gaps, open questions, conflicts with other tickets or the project docs, or untestable acceptance criteria."
---

# Ticket hardening

A ticket is ready to be picked up when it has no gaps, open questions, or conflicts. Hardening is the review that finds them and resolves, accepts, or escalates each one. A clear ticket is picked up as written; a ticket with any of them is hardened first.

The ticket format and the spec rules belong to the `ticket-create` skill. Load it and check the ticket against both.

## Process

1. **Review every ticket** before it is picked up. Do not skip the review because a ticket "seems clear"; skip only the hardening it shows is not needed.
2. **Check the format.** Every front matter key and every section is filled. One you cannot fill is a gap.
3. **Check the spec rules** of `ticket-create`, one by one: testable criteria, API contract and contract test, storage round trip, default-deny, hidden fields under PATCH, downstream requirements in the upstream ticket, recorded stub decisions with a re-verify ticket.
4. **Answer from the code.** Read the relevant parts of the codebase. A question the code answers is not open.
5. **Check for conflicts** with other tickets, the project's standing orders, and its documentation (see Documentation check). If two contradict each other, stop and resolve before dispatch.
6. **Act on every finding** in the ticket itself. A resolved finding is an edit to the section it concerns (Spec, Out of scope, `depends_on`). An accepted risk goes into `## Notes` as a risk; a question for the human goes into `## Notes` as an open question. The ticket has no review section.
7. **Set `status`** in the front matter.

| Finding | `status` |
| --- | --- |
| Every finding is resolved in the ticket or accepted as a risk in `## Notes`, and no open question is left | `ready` |
| A question that neither the code nor the docs answer and that changes the product (who gets it, what it costs, what it promises) | `blocked`: park it for the human with the options and the default you would take. A default you took yourself does not make it `ready`. Do not let a worker guess. |
| Keys or sections still unfilled and no question to park | `draft` |

## Documentation check

Check every ticket against the project's documentation: does it conflict with the vision, domain, governance, or standards? Link the relevant spec documents in `## Spec` instead of restating them; a conflict is a finding like any other. Scale to the project's documentation level, the `level:` key in the front matter of `docs/README.md` (missing means level 2): at level 1 check only tickets that touch vision, scope, or the glossary; at level 2 and up check every ticket.

## New domains

Harden one ticket completely as a template before hardening the rest.
