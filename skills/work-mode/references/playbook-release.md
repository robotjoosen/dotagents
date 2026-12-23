# Release

1. Check the input: work verified at its head SHA, on accepted sources only.
2. A schema or stored data changes: plan expand, migrate and contract as separate releases, each working with the old and the new code.
3. `observability-design`, when a service, endpoint, job or integration is added or changed.
4. `release-rollout`: write the plan. **Stop for a yes on the plan**; the default is "do not release". Then run it.
5. The rollout breaks: incident playbook.
6. `outcome-review`, when the measure can be read. Until then, record the date it is due.

**Done when:** the release is recorded (SHAs, when, by whom) or the human chose not to release, and the outcome is reviewed or has its date. A missed outcome goes to discovery; a design proven wrong goes to design.
