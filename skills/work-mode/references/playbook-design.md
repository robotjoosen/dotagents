# Design

From a problem to an accepted shape and a spec. Run only the skills whose condition holds; steps that do not read each other's output can run in parallel.

**Shape**

1. `architecture-principles`, when the project has none or they no longer settle decisions.
2. `data-architecture`, when data is created, copied or moved, or is personal.
3. `threat-modeling`, when a trust boundary or entry point changes, or personal data is handled. Reads step 2.
4. `cloud-platform-design`, when the platform or a vendor service is a choice.
5. `stack-selection`, when a language, framework, database or service is not chosen yet. Reads steps 2 and 4.
6. `sovereign-cloud-design`, when a sovereign boundary is required.
7. `architecture-granularity`, when service boundaries are new or change.
8. A fork that running something can settle goes to the prototype playbook, not to the human.

**Detail and review**

9. `interoperability-map`, when data is exchanged with another system.
10. `technology-catalog`, when a product comes in that has no row.
11. `architecture-views`, for the views reviewers and builders need.
12. `architecture-review` on the ADR drafts, on a different model than the author. `revise` goes back to the step that is wrong; after two rounds, attack the premise.
13. `transition-roadmap`, when something that runs is replaced or migrated.
14. `spec-writing` per feature, with the contract for every API that changes. Each threat becomes a criterion.
15. `test-strategy`, to write the testing standard when there is none or it does not cover the work.
16. `decision-report`, when someone outside the team signs off.

**Done when:**

- Every choice made is an ADR draft (a numbered decision line at docs level 1) that cites the principle it follows or the exception it needs.
- The review verdict is `approve`, or `approve with conditions` with each condition a ticket to write.
- Every exchange has a contract owner, and every roadmap state can ship and roll back on its own.
- `check_spec.py` from `spec-writing` passes on `docs/` with the project's contract validator. When a requirement catalog exists, `check_requirements.py --traced` passes too.
- All of it is committed in `docs/` as `proposed`. When building follows, acceptance is asked with the tickets (tickets playbook); else ask now, once, for the whole set of paths.
