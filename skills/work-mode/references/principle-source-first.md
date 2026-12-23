# Source first

What the system should do is written in a source of truth: spec, contract, ADR, standard. Code shows what it does, which is not the same.

- Expected behavior comes from the source, never from the code under test.
- Code and source disagree: decide which one is wrong. If it is the source, change the source first, then the code.
- The source is silent: when the gap is small and cheap to change later, write the missing line as `proposed`, with your default, and go on. A bigger gap needs an accepted ticket: `handoff.md`. Do not settle it silently in code or in a ticket.
- Two sources disagree: the one with higher authority in `docs-levels` wins, and the other is a finding.

A small project has small sources: one criterion in `docs/README.md` can be enough.
