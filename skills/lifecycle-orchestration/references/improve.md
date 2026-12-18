# Improve: make the skills better

**Input:** the agent sessions of this work, or repeated corrections.

**Skills, in order:**

1. `session-post-mortem` on those sessions.
2. `skill-audit` on the skills the post-mortem names.
3. `skill-benchmark` on every proposed change. Only owned skills.

**Output:** kept skill changes, committed; reverted ones with their verdict.

**Done when:** every change is kept or reverted on a benchmark verdict.
