# Define: turn the work into tickets

**Input:** accepted, committed sources of truth: the problem statement and outcome; when they exist, accepted ADRs, work packages, specs and contracts, the threat list. Fix requests from failed verdicts.

Define cuts the sources into tickets. It makes no decision of its own: a ticket that needs a decision no source makes is a gap for the source's owner, not a criterion to invent.

**Skills, in order:**

1. `ticket-writing`: one ticket per work package or fix request, otherwise per outcome. `## Spec` links the spec `AC` ids, the contract, and the ADR or work package the ticket serves, instead of restating them. Each threat in the input becomes a criterion. `## Notes` gives the ticket's tier under the risk tier standard, with the hard rule it hits or its score per factor.
2. `ticket-hardening` on every ticket. A finding that a source is wrong or silent is not fixed in the ticket: it goes to `gates.md` with the source's path, and the ticket stays `blocked`. The other tickets go on.

**Output:** tickets with `status: ready`; tickets with `status: blocked`, each with its gate in `gates.md`.

**Done when:**

- Every ticket is `ready`, or `blocked` with the id of its open gate in `## Notes`. Build takes only the `ready` ones; a `blocked` ticket is hardened again when its gate is answered.
- Every `ready` ticket links its spec `AC` ids, and its contract when it creates or changes an API.
- Every link resolves to an accepted, committed document in `docs/`.
- Every ticket links the ADR or work package it serves, when one exists.
- `depends_on` follows the work package order.
- Every ticket names its tier; none is in a lower tier than the change.
