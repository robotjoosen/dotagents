# 5 Build: split, code and shape

**Entry:** at least one ticket with `status: ready`.

The `program-ledger` skill runs this phase: briefs, workers, unit states and the drain. Do not duplicate it here. Workers load these skills as the brief requires:

- `api-contract-testing`, when the ticket creates or changes an HTTP or event API. The contract comes before the code.
- `language-standards`, always.
- `design-patterns` and `refactoring`, when the worker meets the problem they describe.

**Exit gate:** every unit of the tickets in scope is `needs-verify` in `units.tsv`, and its work is committed.

**Handoff:** branches and head SHAs per unit.

**Next:** Verify.
