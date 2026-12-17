---
name: ticket-create
description: Use when writing a new ticket, story, or issue, turning a request or briefing into tickets, or splitting one ticket into smaller tickets (not into briefs for workers).
---

# Creating a ticket

A ticket is a product promise, not a task list. It describes the situation, the desired outcome, and the spec. It does not prescribe the solution. A reviewer who has not seen the original briefing must be able to read it.

## Ticket format

Write each ticket to `tickets/<ticket-id>.md` and fill every field. A field you cannot fill becomes an open question in `NOTES`; it is not left empty or guessed.

```text
TICKET      <id> — short title
STATUS      draft | blocked | ready
SITUATION   Who is affected, what happens today, and what hurts.
            Include actors, data, frequency, and the concrete problem.
DESIRED     What is true when this is solved. Observable; no solution.
OUTCOME
OUT OF      What this ticket explicitly does not cover.
SCOPE
SPEC        Feature spec, scenarios, and acceptance criteria. Use
            well-documented languages where they fit:
            - Behavior: Gherkin (Given / When / Then)
            - APIs: OpenAPI or AsyncAPI
            - Multi-step API workflows: Arazzo
            - Architecture: C4 or Mermaid
            - Data / state: examples, tables, or state diagrams
            Every acceptance criterion must be independently testable
            and observable. "It works" or "it feels right" is not enough.
DEPENDS ON  Ticket IDs this ticket cannot start without, if any.
NOTES       Known risks, open questions, links, related decisions, and the
            rationale for the scope cut. Include links to sibling tickets.
HARDENING   The review log, filled by the `ticket-hardening` skill.
            A new ticket says "not reviewed".
```

A new ticket is `draft`. It becomes `ready` only after a `ticket-hardening` review.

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

- Read the relevant parts of the codebase before writing the SPEC. Answer what the code can answer.
- Every acceptance criterion is testable: a test, a command, a rendered output, or a measurable artifact.
- For a ticket that creates or changes an API, the contract comes first: the OpenAPI or AsyncAPI document is written and linked in SPEC. The acceptance criteria include a functional contract test that loads that document and validates real requests and responses, including errors.
- For anything that stores data, SPEC states the storage round trip: every accepted value saves, reloads and still validates.
- For privacy or security outcomes ("no personal data in logs", "no bypass"), specify default-deny and an allow-list, not a deny-list of known routes. A deny-list defends known routes while the surface is open-ended.
- For a UI that edits through partial updates (PATCH), add scenarios for elements the form cannot show: a row that looks empty but holds hidden fields must survive an untouched save.
- Link the project's spec documents (vision, domain, standards) in SPEC instead of restating them.

## Splitting a ticket

- Each smaller ticket has its own observable DESIRED OUTCOME and passes the format on its own.
- Link every sibling in `NOTES` and record the order in `DEPENDS ON`.
- Put downstream requirements in the upstream ticket. When ticket B needs something from ticket A (a type, a parser, a header), A's SPEC states it, so A's verifier checks it.
- Building on an unlanded dependency (stubs) is a recorded decision per ticket. In the same decision, create the re-verify ticket that runs the e2e unstubbed after the dependency lands, with an owner and a `DEPENDS ON`. State in SPEC that the stub must be as strict as the real contract, has its own tests, and that the worker lists every stub-versus-real difference.
