# 2 Architect: choose the shape

**Entry:** the Discover handoff.

**Skills.** Steps 1 and 2 are independent and run in parallel:

1. `architecture-principles`, when the project has no principles or they no longer settle decisions.
2. `data-architecture`, when the work creates, copies or moves data, or touches personal data.
3. `threat-modeling`: not built. When the work adds a trust boundary or handles personal data, list assets, trust boundaries and abuse cases in `phases/architect/threats.md` as input for ticket criteria.
4. `cloud-platform-design`, when the platform or a vendor service is a choice.
5. `sovereign-cloud-design`, when step 4 or a constraint requires a sovereign boundary. Reads the data classification from step 2.
6. `architecture-granularity`, when service boundaries are new or change. Writes the ADR draft.

**Exit gate:**

- Every design choice made is an ADR draft (or a numbered decision line at docs level 1).
- Each ADR draft cites the principles it follows, or the exception it needs.
- Personal data has a classification and a system of record.

**Handoff:** the ADR drafts, principles, data catalog, threat list.

**Next:** Plan.
