# Define: turn the work into tickets

**Input:** accepted, committed sources of truth: the problem statement and outcome; when they exist, accepted ADRs, work packages, specs and contracts, the threat list. Fix requests from failed verdicts.

Define cuts the sources into tickets. It makes no decision of its own: a ticket that needs a decision no source makes is a gap for the source's owner, not a criterion to invent.

**Skills, in order:**

1. `ticket-writing`: one ticket per work package or fix request, otherwise per outcome. `## Spec` links the spec criterion ids, the contract, and the ADR or work package the ticket serves, instead of restating them. Each threat in the input becomes a criterion.
2. `ticket-hardening` on every ticket. A finding that a source is wrong or silent is not fixed in the ticket: it goes to `gates.md` with the source's path, and the ticket stays `blocked`. The other tickets go on.

**Output:** tickets with `status: ready`; tickets with `status: blocked`, each with its gate in `gates.md`.

**Done when:**

- Every ticket is `ready`, or `blocked` with the id of its open gate in `## Notes`. Build takes only the `ready` ones; a `blocked` ticket is hardened again when its gate is answered.
- `check_tickets.py` from `ticket-writing` passes on the ticket folder: formats, `depends_on`, links, and criterion ids.
- Every `ready` ticket links its spec criterion ids, and its contract when it creates or changes an API.
- Every linked document is accepted and committed in `docs/`.
- Every ticket links the ADR or work package it serves, when one exists.
- `depends_on` follows the work package order.
