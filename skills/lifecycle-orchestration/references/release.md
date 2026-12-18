# 7 Release: roll out and run it

**Entry:** every unit in scope `verified`.

None of the phase skills exist yet (`release-deploy`, `data-migrations`, `observability`, `incident-response`, `outcome-review`). Until they do, this phase is a gate only:

1. Park a gate for the human: release the verified SHAs, with the default "do not release". Releasing changes shared state; never do it without the answer.
2. Record what was released, when, and by whom in `lifecycle.md`.
3. Outcome check: when the measure from Discover can be read, read it and record the value. A missed outcome reopens Discover. A design that proves wrong reopens Architect.

**Exit gate:** the release is recorded, or the human chose not to release.

**Handoff:** released SHAs, the outcome value when known.

**Next:** Close.
