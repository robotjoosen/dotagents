# Bug fix

Every changed line traces to evidence. A line that "might help" does not ship.

1. **Reproduce it** where the user meets it. If it does not fire, tighten the conditions or add logging until it does. Ask the user only for what you cannot reach, and say why.
2. **Halve the search.** List the possible causes, run the check that rules out most of them, repeat until one is left. Git history shows when it started. See `principle-fix-the-root-cause.md`.
3. **Confirm the mechanism** with runtime evidence before you write the fix.
4. **Decide what is wrong:** the code, or the spec. A wrong or silent spec changes first, with `spec-writing`. A fix that needs new behavior beyond a small gap needs an accepted ticket: `handoff.md`.
5. **Commit the failing regression test, then the fix.** The smallest change the evidence supports, clean on the comment check of `language-standards`. Undo what a refuted theory made you add.
6. **Run the original reproduction again** on the fixed build.
7. `test-probes` around the cause: the same mistake in sibling code is part of the finding.
8. `ticket-verification`, on a different model than the author.

**Done when:** the original reproduction failed before and passes now, with both outputs in the report, and the root cause is one sentence that explains every symptom.
