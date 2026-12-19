# Build: split, code and shape

**Input:** at least one ticket with `status: ready`.

The `program-ledger` skill runs this phase: briefs, workers, unit states and the drain. Do not duplicate it here. Workers load these skills as the brief requires:

- `test-strategy`, always, to plan the tests within the testing standard. A worker never changes the standard.
- `language-standards`, always.
- `design-patterns` and `refactoring`, when the worker meets the problem they describe.

Each brief gives the worker the ticket and the paths of the sources it links: those are the guide. A worker that finds a source wrong or silent reports it and does not decide it in code.

**Output:** a branch per unit in `units.tsv`; its head SHA is `git rev-parse <branch>`, recorded with the verdict in `ledger.tsv`.

**Done when:** every unit of the tickets in scope whose `depends_on` units are landed is `needs-verify` in `units.tsv`, and its work is committed on its branch, not merged. A unit whose dependency is not landed stays `draft`. Merging an unverified unit to unblock a dependent is the shortcut this rule forbids.
