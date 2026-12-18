# Release: roll out and run it

**Input:** units `verified` at their head SHAs; the outcome measure.

None of the phase skills exist yet (`release-deploy`, `data-migrations`, `observability`, `incident-response`, `outcome-review`). Until they do:

1. Park a gate for the human: release the verified SHAs, with the default "do not release". Releasing changes shared state; never do it without the answer.
2. Record what was released, when, and by whom in `lifecycle.md`.
3. When the outcome measure can be read, read it and record the value, and whether it was met.

**Output:** released SHAs; the outcome value and whether it was met, when known; any production evidence that the design is wrong.

**Done when:** the release is recorded, or the human chose not to release.
