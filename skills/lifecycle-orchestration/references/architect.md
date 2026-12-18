# Architect: choose the shape

**Input:** a problem statement with a measured outcome and its constraints.

**Skills.** Steps 1 and 2 are independent and run in parallel:

1. `architecture-principles`, when the project has no principles or they no longer settle decisions.
2. `data-architecture`, when the work creates, copies or moves data, or touches personal data.
3. `threat-modeling`: not built. When the work adds a trust boundary or handles personal data, list assets, trust boundaries and abuse cases in `docs/`, with the risks per `docs-levels`.
4. `cloud-platform-design`, when the platform or a vendor service is a choice.
5. `sovereign-cloud-design`, when step 4 or a constraint requires a sovereign boundary. Reads the data classification from step 2.
6. `architecture-granularity`, when service boundaries are new or change. Writes the ADR draft.

**Output:** ADR drafts, principles, the data catalog, the threat list.

**Done when:**

- Every design choice made is an ADR draft (or a numbered decision line at docs level 1).
- Each ADR draft cites the principles it follows, or the exception it needs.
- Personal data has a classification and a system of record.
- Principles, the data catalog and the threat list are committed in `docs/` and accepted; ADR drafts are committed with `status: proposed`.
