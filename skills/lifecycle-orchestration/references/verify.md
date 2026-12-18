# 6 Verify: prove it works

**Entry:** units in `needs-verify`.

**Skills:**

1. `edge-case-probes` per unit, as evidence for the verdict.
2. `load-testing`: not built. When a ticket has a latency or capacity criterion, run a load test against it and record the command and numbers as evidence.
3. `ticket-verification` per unit, on a different model than the worker. Record the verdict through `program-ledger`.
4. `architecture-compliance-review` once all tickets in scope are verified, when the work follows ADRs from this lifecycle or reaches a milestone.

**Exit gate:**

- Every unit in scope is `verified` at its current head SHA.
- The compliance review has no area below its required level without a fix ticket, exception or new ADR.

**Back to:** Define for each fix ticket. Architect after two failed rounds on one design.

**Handoff:** verified SHAs, the compliance report.

**Next:** Release.
