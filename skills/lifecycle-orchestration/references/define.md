# Define: turn the work into tickets

**Input:** a problem statement with a measured outcome. When they exist: accepted ADRs, work packages, a threat list, fix requests from failed verdicts.

**Skills, in order:**

1. `spec-writing` per feature the work touches: the spec and its contracts, before any ticket.
2. `ticket-writing`: one ticket per work package or fix request, otherwise per outcome. Each threat in the input becomes a criterion.
3. `ticket-hardening` on every ticket. A `blocked` ticket goes to `gates.md` with the default; the other tickets go on.

**Output:** specs and contracts in `docs/specs/`; tickets with `status: ready`.

**Done when:**

- Every ticket has `status: ready` and links its spec, and its contract when it creates or changes an API.
- Every ticket links the ADR or work package it serves, when one exists.
- `depends_on` follows the work package order.
