# Refactoring

The structure changes, the behavior does not. A bug or missing feature you meet is a separate change.

1. **Pin the behavior** with tests that pass before anything moves. Types and lint are not a pin.
2. **Name the target shape** in one sentence, and what it removes: branches, states, layers, copies.
3. **Delete first:** dead code, wrappers with one caller, duplicate checks.
4. `refactoring`: one technique at a time, the pin green after each, one commit each.
5. **Move every caller and delete the old path** in the same change. Search strings, config and docs for the old name too.
6. **Compare old and new** on the real artifact: same inputs, diffed outputs.
7. `ticket-verification`, on a different model than the author, for anything larger than one file.

**Done when:** the pin passes unchanged, the outputs match, the comment check of `language-standards` is clean, and the result is simpler to read. If it is not simpler, revert it and say so.
