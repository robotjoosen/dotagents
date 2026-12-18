# Close: keep docs true

**Input:** `docs/` as committed by the truth phases; the code as released or stopped.

**Skills, in order:**

1. `docs-audit` on `docs/` against the code.
2. `okf-bundle`, when the docs folder is an OKF bundle.

**Output:** the audit report. A finding in a source of truth goes to that source's owner phase.

**Done when:** the audit has no finding without a fix or an open question.
