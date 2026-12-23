# Feature

1. **Start from an accepted ticket,** checked with "Take it in" in `handoff.md`, and read the spec, contract and ADRs it links. None yet: `spec-writing`, then the tickets playbook, and build after the yes. A missing decision about shape: design playbook.
2. **Name the data shape** and where it lives, before any logic. A fork that running something can settle: prototype playbook.
3. `test-strategy`: plan the checks from the spec's criteria.
4. **Build in small steps** on a branch, each with its check seen failing and then passing, each committed. Follow `language-standards` and run its comment check; use `design-patterns` and `refactoring` when the problem they describe shows up.
5. **Use it the way a user would,** on what ships. See `principle-prove-it-works.md`.
6. `test-probes` on the diff.
7. `ticket-verification`, on a different model than the author. A failed verdict goes back to step 4 with a fresh brief; a second one on the same design goes to the design playbook.
8. **Correct the docs** the change made untrue, per `docs-levels`.

**Done when:** every criterion has its passing check at the current head SHA, the user-level run is recorded, and the verdict is `pass` at that SHA.
