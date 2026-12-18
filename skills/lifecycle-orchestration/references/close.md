# Close: keep docs true

**Input:** the accepted ADRs and decisions of this work; the code as released or stopped.

**Skills, in order:**

1. `docs-levels`: move accepted ADRs and decisions into `docs/` at the project's level.
2. `docs-audit` on `docs/` against the code.
3. `okf-bundle`, when the docs folder is an OKF bundle.

**Output:** the audit report.

**Done when:** the audit has no finding without a fix or an open question.
