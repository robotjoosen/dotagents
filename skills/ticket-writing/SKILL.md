---
name: ticket-writing
description: Use when writing a new ticket, story, or issue, turning a request or briefing into tickets, or splitting one ticket into smaller tickets (not into briefs for workers).
---

# Ticket writing

A ticket is a product promise, not a task list. It describes the situation, the desired outcome, and the spec. It does not prescribe the solution. A reviewer who has not seen the original briefing must be able to read it.

## Ticket format

Write each ticket to `tickets/<ticket-id>.md`: YAML front matter for the fields a script reads, a `##` section for each part a reader reads. Every key and every section is filled; write "none" rather than leave one empty. A section you cannot fill becomes an open question in `## Notes`; it is not left empty or guessed.

```markdown
---
ticket: T5
title: Short title
status: draft
depends_on: []
---

## Situation
Who is affected, what happens today, and what hurts.
Include actors, data, frequency, and the concrete problem.

## Desired outcome
What is true when this is solved. Observable; no solution.

## Out of scope
What this ticket explicitly does not cover.

## Spec
Feature spec, scenarios, and acceptance criteria. Use well-documented
languages where they fit:
- Behavior: Gherkin (Given / When / Then)
- APIs: OpenAPI or AsyncAPI
- Multi-step API workflows: Arazzo
- Architecture: C4 or Mermaid
- Data / state: examples, tables, or state diagrams
Every acceptance criterion must be independently testable and observable.
"It works" or "it feels right" is not enough.

## Notes
Known risks, open questions, links, related decisions, and the rationale
for the scope cut. Include links to sibling tickets.
```

`status` is `draft`, `blocked` or `ready`. `depends_on` lists ticket ids this ticket cannot start without, as `[T1, T2]` or one `- T1` per line.

A new ticket is `draft`. It becomes `ready` only after a hardening review. A `ready` ticket has no open question in `## Notes`; a `blocked` one names its gate id there (`G3`, `G-001`).

## Check

Run the checker on the ticket folder and fix every error before you hand the tickets on:

```sh
python3 <this skill>/scripts/check_tickets.py tickets
```

It checks the front matter, `status`, `depends_on` (ids exist, no cycle), that every section is there and filled, that every link resolves, and that every criterion id in `## Spec` (`ORDER-001`, or `AC1` in an older spec) is defined in the spec it links, and that a ticket names at least one id of a spec that has `ORDER-001` ids. It warns about `AC1` ids: they have no command that proves them, and fettle refuses such a ticket. Links resolve from the repository root. `--selftest` tests the script. It does not judge whether a criterion is testable or the outcome observable: that stays your review.

### Example acceptance criterion

```gherkin
Scenario: A duplicate name is rejected
  Given an item named "alpha" exists
  When a user creates another item named "alpha"
  Then the request is rejected with status 400
  And the error list contains "name already exists"
  And no second item is created
```

## Spec rules

- Read the relevant parts of the codebase before writing `## Spec`. Answer what the code can answer.
- Every acceptance criterion is testable: a test, a command, a rendered output, or a measurable artifact.
- Link the feature spec and, for a ticket that creates or changes an API, its contract in `## Spec`. Both are written first, in the docs; a missing one is a gap. The acceptance criteria include a functional contract test that loads that document and validates real requests and responses, including errors.
- For anything that stores data, `## Spec` states the storage round trip: every accepted value saves, reloads and still validates.
- For privacy or security outcomes ("no personal data in logs", "no bypass"), specify default-deny and an allow-list, not a deny-list of known routes. A deny-list defends known routes while the surface is open-ended.
- For a UI that edits through partial updates (PATCH), add scenarios for elements the form cannot show: a row that looks empty but holds hidden fields must survive an untouched save.
- Link the project's spec documents (vision, domain, standards) in `## Spec` instead of restating them.
- Link, by its stable id, every source the ticket serves: the spec's criterion ids, the ADR number, and the work package, when one exists. A decision no source makes is an open question, not a criterion.

## Splitting a ticket

- Each smaller ticket has its own observable `## Desired outcome` and passes the format on its own.
- Link every sibling in `## Notes` and record the order in `depends_on`.
- Put downstream requirements in the upstream ticket. When ticket B needs something from ticket A (a type, a parser, a header), A's `## Spec` states it, so A's verifier checks it.
- Building on an unlanded dependency (stubs) is a recorded decision per ticket. In the same decision, create the re-verify ticket that runs the e2e unstubbed after the dependency lands, with an owner and a `depends_on`. State in `## Spec` that the stub must be as strict as the real contract, has its own tests, and that the worker lists every stub-versus-real difference.
