# Verify: prove it works

**Input:** units in `needs-verify`, with their branches and head SHAs.

**Skills:**

1. `test-probes` per unit, as evidence for the verdict.
2. `test-strategy` per unit with a latency or capacity criterion: run its load test and record the command and numbers as evidence.
3. `ticket-verification` per unit, on a different model than the worker. The brief's criteria are the ticket's criteria plus the spec `AC` ids and ADRs it links and the testing standard, read from `docs/` at the commit the verdict names. The verifier also places the unit in a tier from its diff, against the risk tier standard, or against `references/risk-tiers.md` until the project has one, named in the brief; when it places the unit higher than the ticket does, the higher tier holds. Record the verdict through `program-ledger`.
4. `architecture-compliance-review` once all tickets in scope are verified, when accepted ADRs apply to the work or it reaches a milestone.

**Output:** a verdict per unit at its head SHA, naming the `docs/` commit it checked against; per failed verdict, a fix request when the code is wrong, or a finding for the source's owner when the source is wrong or silent; the compliance report.

**Done when:**

- Every unit in scope is `verified` at its current head SHA, or has a fix request.
- Every unit's tier from its diff is recorded with its verdict.
- The compliance review has no area below its required level without a fix request, exception or new ADR.
