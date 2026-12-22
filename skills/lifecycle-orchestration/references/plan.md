# Plan: specify, review and accept

**Input:** at least one ADR draft; principles and the data catalog when they exist.

**Skills.** Steps 1 to 3 are independent and run in parallel:

1. `interoperability-map`, when the system exchanges data with another system.
2. `technology-catalog`, when the design brings in a library, runtime, database or managed service.
3. `architecture-views`, for the views the reviewers and builders need.
4. `architecture-review` on the ADR drafts. Run it as a subagent on a different model than the one that wrote the design: a self-review gives no verdict.
5. `transition-roadmap`, when the change replaces or migrates something running. Needs an `approve` or `approve with conditions` verdict from step 4.
6. `spec-writing` per feature the work touches, after the verdict from step 4: the spec with criterion ids, and the contract for every API the work creates or changes.
7. `test-strategy`, to write the testing standard when the project has none, or to change it when the work brings a kind of dependency, API, or criterion it does not cover, or when open questions about it are waiting.

**Output:** the review verdict, accepted ADRs, work packages in order, the interoperability map, specs and contracts in `docs/specs/`, the testing standard in `docs/standards/`.

**Done when:**

- The review verdict is `approve` or `approve with conditions`, and every condition is a work package or a ticket to write.
- The human has accepted the ADRs.
- Every exchange has a contract owner.
- Each roadmap state can ship and roll back on its own.
- Every feature the work touches has a spec, and every API it creates or changes has a contract. `check_spec.py` from `spec-writing` passes on `docs/` with the project's contract validator; when a requirement catalog exists, `check_requirements.py --traced` from `requirement-catalog` passes too; when a glossary exists, `check_glossary.py` from `domain-glossary` passes.
- A testing standard exists and covers every kind of dependency, API, and criterion the work brings.
- All of it is committed in `docs/` and accepted.
