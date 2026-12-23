# Explain the number

A measurement you cannot explain is not a result yet.

- Before: say what you expect, and what limits it (processor, disk, network, waiting, a cap in the test itself).
- Measure the baseline first, the same way, on the same machine.
- Repeat it, and report the spread, not the best run.
- Rule out that it measured something else: a cache, an error path that returns fast, an empty input, a warm-up, a rate limit.
- A surprising number is a question. Find the cause before you report it.

Report the number with its command, input size, number of runs and the limiting factor.
