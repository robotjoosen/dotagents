# Release: roll out and run it

**Input:** units `verified` at their head SHAs; the outcome measure.

**Skills, in order:**

1. When the release changes a schema or stored data: plan it in expand, migrate and contract steps, each its own release, compatible with the old and new code that run during the rollout.
2. `observability-design`, when the release adds or changes a service, endpoint, job or integration.
3. `release-rollout`: the rollout plan, then the rollout. Releasing changes shared state: park a gate for the human to approve the plan, default "do not release", and never start without the answer.
4. `incident-response`, when the rollout or production breaks.
5. `outcome-review`, once the outcome measure can be read. Until then, record the date it is due.

**Output:** the rollout plan and observability design as documents in `docs/standards/`, not in the state folder; the release record (released SHAs, when, by whom) in the state folder; the outcome review, or its due date; a post-incident review per incident; any production evidence that the design is wrong.

**Done when:**

- The release is recorded, or the human chose not to release.
- Every incident has a review whose actions are tickets or findings for a source's owner.
- The outcome is reviewed, or its review date is recorded.
