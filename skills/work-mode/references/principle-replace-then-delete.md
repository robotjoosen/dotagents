# Replace, then delete

Two ways to do one thing is a state to pass through, not to live in.

- Inside one codebase: add the new path, move every caller, delete the old path, all in one change. No shim, no flag, no "deprecated" note.
- Find callers by more than the compiler: strings, config, scripts, docs, tests, other repositories.
- Across a released boundary (public API, stored data, another team) callers cannot move in one step. Use expand, migrate, contract, with a date and an owner for the last step.
- The work is done when a search for the old name finds nothing outside history.
