# Verify: prove it works

**Input:** units in `needs-verify`, with their branches and head SHAs.

**Skills:**

1. `edge-case-probes` per unit, as evidence for the verdict.
2. `test-strategy` per unit with a latency or capacity criterion: run its load test and record the command and numbers as evidence.
3. `ticket-verification` per unit, on a different model than the worker. Record the verdict through `program-ledger`.
4. `architecture-compliance-review` once all tickets in scope are verified, when accepted ADRs apply to the work or it reaches a milestone.

**Output:** a verdict per unit at its head SHA; a fix request per failed verdict; the compliance report.

**Done when:**

- Every unit in scope is `verified` at its current head SHA, or has a fix request.
- The compliance review has no area below its required level without a fix request, exception or new ADR.
