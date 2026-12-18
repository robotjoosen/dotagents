# Define: turn the work into tickets

**Input:** a problem statement with a measured outcome. When they exist: accepted ADRs, work packages, a threat list, fix requests from failed verdicts.

**Skills, in order:**

1. `ticket-writing`: one ticket per work package or fix request, otherwise per outcome. Each threat in the input becomes a criterion.
2. `ticket-hardening` on every ticket. A `blocked` ticket goes to `gates.md` with the default; the other tickets go on.

**Output:** tickets with `status: ready`.

**Done when:**

- Every ticket has `status: ready`.
- Every ticket links the ADR or work package it serves, when one exists.
- `depends_on` follows the work package order.
