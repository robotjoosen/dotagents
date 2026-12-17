---
name: edge-case-probes
description: "Use when hunting for bugs the author did not think of: writing tests for a change, reviewing a diff for edge cases, mutation testing, checking that tests would catch a regression, verifying a fix against the real running stack, or chasing a flaky test."
---

# Edge-case probes

The author's tests cover the bugs the author thought of. These probes cover the rest.

## Probe list

Check each that applies to the change:

- **Inputs:** empty, huge, malformed, duplicate, non-Latin, and emoji.
- **Boundaries:** off-by-one, limits, zero, negative.
- **Error paths:** every failure branch, and partial failure halfway through.
- **Concurrency and repetition:** parallel calls, repeated calls (idempotency).
- **Storage round trip:** every accepted value saves, reloads, and still validates.
- **Partial updates (PATCH):** an element the form cannot show must survive an untouched save. A row that looks empty but holds hidden fields is the standard probe.
- **Privacy and security:** default-deny with an allow-list, not a deny-list of known routes. No personal data in logs or errors.
- **Compatibility:** existing callers, stored data, and clients still work.
- **Tests themselves:** removed, skipped, or weakened tests.

## Mutants

- Mutate in a throwaway worktree or copy, never in the working tree: rename a field, flip a status, drop a required property, invert a condition. Confirm a test fails.
- A surviving mutant is a finding and a candidate for a new test.
- Before reporting one, name an input on which the mutant's output differs from the original. If there is none, the mutant is equivalent: list it as `equivalent`, not as a gap.
- A mutation list written before the code reflects the bugs the author thought of. Add your own probes. Surviving ones become the next ticket's required mutants.
- A mutant that only an e2e test kills is not protected while e2e is skipped in CI.

## Real-stack checks

A worker's report is a claim, not evidence. Re-prove runtime behavior on the real stack:

- Run what ships: the real container if the project has one, else the real process, CLI, or module. Use raw sockets, parallel requests, and fuzzed inputs where its interface allows.
- Reproduce the original failure on the fixed build.
- A fake is only as strict as the real contract. Check the difference and report it.

## Suite comparison

- Run the full suite before and after. Compare collected test IDs with the previous revision; none may go missing.
- Report skipped tests separately, and e2e results separately from the skipped count.
- Flaky is a finding, not noise. Reproduce it, then report the conditions.

## Reporting

A failure is reported with the exact command, input, and output. A hunch is labeled `guess`.
