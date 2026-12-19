# Risk tiers: quick-start defaults

The project's risk tier standard decides which gates a change must pass. Discover writes it once, at the start of the project, by a multiple-choice interview whose first choice is **quick start: take these defaults unchanged**; the other choice walks each rule, factor and limit below and keeps, drops or adds. The project's standard in `docs/`, once accepted, is what the orchestrator reads; this file only seeds it.

## Tiers

- **Exploration**: the work answers a written question within a time box and ships nothing. Its code never merges to a branch that releases and touches no production data or shared state. Set by intent, not by score.
- **Routine**: no hard rule holds and the score is below the threshold.
- **Critical**: any hard rule holds, or the score reaches the threshold.

## Hard rules

Any one makes the change critical; no score overrides them:

1. It raises a design question: a new system, boundary, platform, data ownership or integration.
2. It needs an accepted source to change, beyond the wording of a spec `AC`.
3. It adds or changes a trust boundary, an entry point or an auth path, or touches personal data.
4. It changes a schema or stored data, adds a dependency or runtime, or changes an API contract.
5. It touches money, compliance or a sovereign boundary, or a stakeholder outside the team signs it off.
6. Rolling it back takes more than a revert, or it affects more than one deployable.

## Score

For a change no hard rule catches, score each factor 0 to 3. Default threshold: **8 of 18 or more is critical**.

| Factor | 0 | 3 |
| --- | --- | --- |
| Blast radius | one screen or path | many users or several flows |
| Reversibility | a revert, instant | a revert, but side effects remain (emails sent, caches) |
| Test coverage of the changed path | well covered | untested |
| Familiarity | changed often, recently | rarely touched, its author gone |
| Size | a few lines | many files or modules |
| External visibility | internal only | customers or partners see it |

## Gates per tier

**Must** is the phase as its reference says. **Light** is the reduction in the cell. **Skip** is recorded as `skipped (tier <tier>)`. In every tier, Discover first writes the risk tier standard when the project has none.

| Phase | Exploration | Routine | Critical |
| --- | --- | --- | --- |
| Discover | Light: the question, the time box, and the decision the answer changes, in `lifecycle.md`; no acceptance gate | Light: link the accepted problem statement or spec `AC` the change serves; no new source, no acceptance gate | Must |
| Architect | Skip | Skip | Must |
| Plan | Skip | Skip, unless the project has no testing standard or the change rewords an `AC`: then only `test-strategy` or `spec-writing` for that, accepted by the human | Must |
| Define | Light: one spike ticket with the question, the time box and `not for merge`; no hardening | Must | Must |
| Build | Light: a `spike/*` branch, no ledger unit, no `test-strategy` | Must | Must |
| Verify | Skip the verdict: write a findings note with its evidence instead | Must; `test-probes` on the changed path only | Must |
| Release | Skip, always | Must, with the batched release gate | Must, one gate per release |
| Close | Light: the finding goes to the docs of the source it informs; archive the spike branch | Light: `docs-audit` on the docs the tickets link and the changed paths | Must |
| Improve | Skip | Batched: run on the project's cadence or when a correction repeats | Must after an incident or a failed Verify round; otherwise batched |

## Release batch

Routine units wait in a batch; one gate covers the batch. Default limits: **5 units or the end of the working day**, whichever comes first.

## Fixed in every project

The project's standard may change everything above except these:

- Only the human accepts a source of truth, and only the human approves a release.
- The verifier runs on a different model than the worker, and a verdict belongs to one head SHA.
- Exploration never releases, and its code never becomes a unit: to ship it, a new change starts at Define or Discover and treats the spike as reference only.
- A score only raises a tier; only the human lowers one. When the change's scorer and the verifier disagree, the higher tier holds.
