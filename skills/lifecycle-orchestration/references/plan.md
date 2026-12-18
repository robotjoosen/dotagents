# 3 Plan: map, review and route

**Entry:** the Architect handoff with at least one ADR draft.

**Skills.** Steps 1 to 3 are independent and run in parallel:

1. `interoperability-map`, when the system exchanges data with another system.
2. `technology-standards`, when the design brings in a library, runtime, database or managed service.
3. `architecture-views`, for the views the reviewers and builders need.
4. `architecture-review` on the ADR drafts. Run it as a subagent on a different model than the one that wrote the design: a self-review gives no verdict.
5. `transition-roadmap`, when the change replaces or migrates something running. Needs an `approve` or `approve with conditions` verdict from step 4.

**Exit gate:**

- The review verdict is `approve` or `approve with conditions`, and every condition is a work package or a ticket to write.
- The ADRs are accepted, by the human when the docs level asks for it.
- Every exchange has a contract owner.
- Each roadmap state can ship and roll back on its own.

**Back to:** Architect on `revise`.

**Handoff:** accepted ADRs, work packages in order, the interoperability map.

**Next:** Define.
