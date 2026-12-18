---
name: test-strategy
description: "Use when writing tests for a change, or deciding which tests a change, ticket, or service needs and at which stage (unit, integration, contract, property-based, fuzz, end-to-end, load, canary, monitoring in production), when writing or reviewing the tests for an OpenAPI or AsyncAPI contract, when choosing between mocks, fakes, stubs, and real dependencies, when building on a stub of an API that has not landed yet, or when a ticket has a latency or capacity criterion."
---

# Test strategy

A change is tested when every behavior it adds or changes has a check that would fail without it, at the cheapest stage that can see the failure.

## Process

1. **Find the spec.** The spec is the oracle the tests check against. Search `docs/specs/` for the feature's `spec.md` (its scenarios are inside it or in `scenarios.feature`) and its contracts in `docs/specs/contracts/`, and follow the ticket's `## Spec` links. Expected behavior comes only from the spec, never from the code under test. A behavior with no spec, an API with no contract, or a case the spec leaves undecided (a boundary, a status) is a spec gap: write it with `spec-writing` or record an open question, and plan no test for it until it is decided.
2. **List the behaviors.** One line per acceptance criterion and scenario, per contract operation and status, and per risk the change adds (new input parser, new trust boundary, performance criterion, risky rollout).
3. **Pick approaches.** Per behavior, take the approach from `references/approaches.md` that can fail for the real reason, at the earliest stage that can see it. The stages: pre-production, deploy, release, post-release. A failure only real traffic, real data, or real infrastructure shows (config, capacity, leaks, user behavior) needs a deploy, release, or post-release check, not a unit test.
4. **Apply the triggers.** They are not optional:
   - An HTTP or event API is created or changed: a contract test against the contract from `spec-writing`, see `references/contract-testing.md`.
   - Building on a stub of an unlanded API: the stub rules in `references/contract-testing.md`.
   - A latency, throughput, or capacity criterion: `references/load-testing.md`.
   - A bug fix: a regression test that fails before the fix.
   - Code that reads untrusted input: a fuzz or property-based test.
   - A release users will see: canary or feature flag, with monitoring on the signals the change affects.
5. **Choose real or fake per dependency.** Use the real thing where it can run in the test (database, queue, own services in containers). Fake only what cannot run or is not yours: third-party APIs, the clock, randomness. A fake is as strict as the real thing and has its own tests.
6. **Prove each test.** Run it against the code without the change, or a mutant, and see it fail. `test-probes` owns probing for missed cases and mutants.
7. **Write the plan** in the template below.

## Excuses

| Excuse | Answer |
| --- | --- |
| "Mocking the repository is faster" | The query is the behavior. An integration test against the real database finds what the mock hides. |
| "The e2e test covers it" | Only while e2e runs in CI. Put the check at the cheapest stage that fails for the real reason. |
| "Coverage is 90%" | Covered lines can have no assertion. Coverage finds gaps; it proves nothing. |
| "We'll watch it in production" | Only with a named signal, a threshold, and a rollback. Otherwise it is hope. |
| "The test passes" | A test never seen failing is unproven. |

## Plan template

```text
| Spec item (AC, scenario, contract operation) or risk | Approach | Stage | Real or fake dependencies | Test file or command | Seen failing |
```

Then list the approaches considered and left out, each with the reason, and the spec gaps found.
