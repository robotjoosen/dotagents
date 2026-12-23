# Check in code

A check that code can do is not left to judgment. The same commit then gets the same answer every time, whoever asks.

Use the first that can see the failure:

1. The type system or schema: it cannot be written wrong.
2. Lint or a static check.
3. A test, contract test or property test, tied to a criterion id.
4. A script against the running system.
5. A review by a different model than the author, with evidence per criterion.
6. A human, for taste and for product choices.

- Judgment decides what to check. Code decides whether it passes.
- When a check is flaky, fix the check. Do not rerun it until it is green.
- Never weaken a check to get past it. If it is wrong, change it on its own, with the reason.
