---
name: test-strategy
description: "Use when deciding which tests a change, ticket, or service needs and at which stage (unit, integration, contract, property-based, fuzz, end-to-end, load, canary, monitoring in production), when a ticket or change creates or changes an HTTP or event API, when writing or reviewing an OpenAPI or AsyncAPI document or its tests, when choosing between mocks, fakes, stubs, and real dependencies, when building on a stub of an API that has not landed yet, or when a ticket has a latency or capacity criterion."
---

# Test strategy

A change is tested when every behavior it adds or changes has a check that would fail without it, at the cheapest stage that can see the failure.

## Process

1. **List the behaviors.** One line per acceptance criterion, per changed behavior, and per risk the change adds (new API, new input parser, new trust boundary, performance criterion, risky rollout).
2. **Pick approaches.** Per behavior, take the approach from `references/approaches.md` that can fail for the real reason, at the earliest stage that can see it. The stages: pre-production, deploy, release, post-release. A failure only real traffic, real data, or real infrastructure shows (config, capacity, leaks, user behavior) needs a deploy, release, or post-release check, not a unit test.
3. **Apply the triggers.** They are not optional:
   - An HTTP or event API is created or changed: contract first, see `references/contract-testing.md`.
   - Building on a stub of an unlanded API: the stub rules in `references/contract-testing.md`.
   - A latency, throughput, or capacity criterion: `references/load-testing.md`.
   - A bug fix: a regression test that fails before the fix.
   - Code that reads untrusted input: a fuzz or property-based test.
   - A release users will see: canary or feature flag, with monitoring on the signals the change affects.
4. **Choose real or fake per dependency.** Use the real thing where it can run in the test (database, queue, own services in containers). Fake only what cannot run or is not yours: third-party APIs, the clock, randomness. A fake is as strict as the real thing and has its own tests.
5. **Prove each test.** Run it against the code without the change, or a mutant, and see it fail. `edge-case-probes` owns probing for missed cases and mutants.
6. **Write the plan** in the template below.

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
| Behavior or risk | Approach | Stage | Real or fake dependencies | Test file or command | Seen failing |
```

Then list the approaches considered and left out, each with the reason.
