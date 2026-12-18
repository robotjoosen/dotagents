# Architect: choose the shape

**Input:** a problem statement with a measured outcome and its constraints.

**Skills.** Steps 1 and 2 are independent and run in parallel:

1. `architecture-principles`, when the project has no principles or they no longer settle decisions.
2. `data-architecture`, when the work creates, copies or moves data, or touches personal data.
3. `threat-modeling`, when the work adds or changes a trust boundary or an entry point, or handles personal data. Reads the data classification from step 2.
4. `cloud-platform-design`, when the platform or a vendor service is a choice.
5. `stack-selection`, when a language, framework, database, or SaaS, PaaS, or self-hosted service is not chosen yet. Reads the data classification from step 2 and the platform from step 4.
6. `sovereign-cloud-design`, when step 4, step 5 or a constraint requires a sovereign boundary. Reads the data classification from step 2.
7. `architecture-granularity`, when service boundaries are new or change. Writes the ADR draft.
8. `decision-report`, when a customer or stakeholder outside the team signs off the choices.

**Output:** ADR drafts, principles, the data catalog, the threat list, the stack record.

**Done when:**

- Every design choice made is an ADR draft (or a numbered decision line at docs level 1).
- Each ADR draft cites the principles it follows, or the exception it needs.
- Personal data has a classification and a system of record.
- Every rejected alternative in the stack-selection research tables names the criterion it fails, with evidence.
- Principles, the data catalog, the threat list and the stack record are committed in `docs/` and accepted; ADR drafts are committed with `status: proposed`.
