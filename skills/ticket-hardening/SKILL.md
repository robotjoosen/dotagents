---
name: ticket-hardening
description: Use when writing, splitting, reviewing, or hardening tickets before work starts, when a ticket has gaps, open questions, or untestable acceptance criteria, or when turning a ticket into a brief for a worker agent.
---

# Ticket hardening

A ticket is a product promise, not a task list. It describes the situation, the desired outcome, and the spec. It does not prescribe the solution. A ticket is not ready while it still has gaps, open questions, or conflicts.

## Ticket format

Every ticket in `tickets/<ticket-id>.md` must fill every field. A field you cannot fill means the ticket is not hardened yet.

```text
TICKET      <id> — short title
STATUS      draft | blocked | hardened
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
NOTES       Known risks, links, related decisions, and the rationale for
            the scope cut. Include links to sibling tickets.
HARDENING   Hardening log: every gap, open question, and conflict found,
            and how each was resolved, accepted, or escalated. Keep resolved
            entries; write "none found" rather than leaving it empty.
```

A ticket should be readable by a reviewer who has not seen the original briefing.

### Example acceptance criterion

```gherkin
Scenario: A duplicate name is rejected
  Given an item named "alpha" exists
  When a user creates another item named "alpha"
  Then the request is rejected with status 400
  And the error list contains "name already exists"
  And no second item is created
```

## Worker brief

A worker brief is the executable version of a hardened ticket. It lives in `briefs/<ticket-id>.md`. Fill every field; a missing field means the ticket is not ready to spawn.

```text
GOAL        One sentence. The outcome, executable by a stranger with no chat access.
SCOPE       Paths it may write. Paths it may not. Its branch or worktree.
CONTEXT     Pointers to files, docs, and upstream reports. Paste upstream
            reports in full when this ticket depends on them; workers cannot
            see siblings.
ACCEPTANCE  Checkable criteria copied from the ticket spec. One per line.
            For an API ticket: the contract path and the contract test.
VERIFY      Exact commands to prove it works, plus known gotchas.
TIMEBOX     Rough cap. On expiry, return partial findings and stop.
FORBIDDEN   No force-push, no rebase of shared branches, no edits outside SCOPE,
            no new dependencies unless named here.
REPORT      Status, branch, head SHA, what you actually ran and its output,
            deviations from the brief, suggested follow-ups.
STANDING    Rules the user set for every worker in this effort (branches,
            commits, reporting), pasted verbatim; "none" if there are none.
```

Size the brief to the ticket. A two-line edit still needs goal, scope, verify command, and report shape. A dependency is a context relay: paste the upstream report into the downstream brief.

## Hardening rules

Hardening is mandatory. Do not skip it because a briefing "seems clear."

- Read the relevant parts of the codebase before finalizing a ticket. Answer what the code can answer.
- Every acceptance criterion must be testable: a test, a command, a rendered output, or a measurable artifact.
- If two tickets contradict each other or the standing orders, stop and resolve before dispatch. Record the conflict and resolution in `HARDENING`.
- If a question has no answerable default, park it for the human with options and the default you would take, and mark the ticket `blocked`. Do not let a worker guess.
- Mark a ticket `hardened` only when the `HARDENING` block shows all issues resolved, accepted as tracked risks, or escalated.
- For new domains, harden one ticket completely as a template before hardening the rest.
- Put downstream requirements in the upstream ticket. When ticket B needs something from ticket A (a type, a parser, a header), A's SPEC states it, so A's verifier checks it.
- For a ticket that creates or changes an API, the contract comes first: the OpenAPI or AsyncAPI document is written and linked in SPEC before the brief. The acceptance criteria include a functional contract test that loads that document and validates real requests and responses, including errors. A ticket whose API has no contract is not hardened.
- For anything that stores data, the SPEC states the storage round trip: every accepted value saves, reloads and still validates.
- For privacy or security outcomes ("no personal data in logs", "no bypass"), specify default-deny and an allow-list, not a deny-list of known routes. A deny-list defends known routes while the surface is open-ended.
- For a UI that edits through partial updates (PATCH), add scenarios for elements the form cannot show: a row that looks empty but holds hidden fields must survive an untouched save.
- Building on an unlanded dependency (stubs) is a recorded decision per ticket. Create the re-verify ticket that runs the e2e unstubbed after the dependency lands, with an owner and a `DEPENDS ON`, in the same decision. Say in the brief that the stub must be as strict as the real contract, has its own tests, and that the worker lists every stub-versus-real difference.
- Check every ticket against the project's documentation during hardening: does it conflict with the vision, domain, governance, or standards? Link the relevant spec documents in SPEC instead of restating them, and record the answer in `HARDENING`. Scale to the project's documentation level, the `level:` key in the front matter of `docs/README.md` (missing means level 2): at level 1 check only tickets that touch vision, scope, or the glossary; at level 2 and up check every ticket.
