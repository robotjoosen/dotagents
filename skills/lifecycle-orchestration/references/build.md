# Build: split, code and shape

**Input:** at least one ticket with `status: ready`.

The `program-ledger` skill runs this phase: briefs, workers, unit states and the drain. Do not duplicate it here. Workers load these skills as the brief requires:

- `test-strategy`, always.
- `language-standards`, always.
- `design-patterns` and `refactoring`, when the worker meets the problem they describe.

Each brief gives the worker the ticket and the paths of the sources it links: those are the guide. A worker that finds a source wrong or silent reports it and does not decide it in code.

**Output:** a branch and head SHA per unit.

**Done when:** every unit of the tickets in scope is `needs-verify` in `units.tsv`, and its work is committed.
