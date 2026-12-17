# Scanning sources for developments

Skills go stale when the harness, the skill format, or the subject they teach changes, and new capabilities and practices appear that no skill uses yet. Scan current sources for both.

## What to look for

Cover the period since the last audit, else the last three months:

- New or changed frontmatter fields, loading rules, and limits in the skill format and each harness's changelog.
- New harness capabilities a skill could use: hooks, subagents, tool permissions, bundled scripts.
- New or reworked example skills in the primary repositories.
- Practices that several recent, independent community sources converge on.
- Tasks with new tooling or standards that no skill in the set covers: candidates for a new skill.
- Versions, tools, and formats the skills name that have changed.

## Privacy: what may leave the machine

Search the web with generic topics only, for example "skill description triggering" or "subagent tool allowlist". Never send skill text, file paths, or the names of projects, companies, customers, people, or internal systems. Show the user the topics before searching.

## Sources

Check that each URL still answers before relying on it. Sites move. All of these answered on 2026-12-17.

| Kind | Source |
| --- | --- |
| Skill format | https://agentskills.io/specification |
| opencode skills and agents | https://opencode.ai/docs/skills, https://opencode.ai/docs/agents, https://opencode.ai/changelog |
| Claude Code skills and subagents | https://code.claude.com/docs/en/skills, https://code.claude.com/docs/en/sub-agents |
| Example skills | https://github.com/anthropics/skills |
| Harness changes | Each harness's own changelog or release notes |
| The subject a skill teaches | The standard's or tool's own documentation and release notes |

Community sources (blogs, forums, Hacker News, other repositories) are for finding ideas only. For recent Hacker News posts, fetch `https://hn.algolia.com/api/v1/search_by_date?query=<topic>&tags=story&numericFilters=created_at_i><unix time of the cutoff>`.

## Trust label per finding

| Label | When |
| --- | --- |
| `official` | The URL starts with one of the primary source URLs above. The same domain is not enough, and issues, pull requests, and discussions are never official. |
| `community, verified` | A community source whose claim a primary source confirms; cite both. |
| `community, unverified` | A community source with no primary confirmation. Propose only low-risk changes from these, ranked last. |

## Rules

- Every finding carries its URL, its date (or "date unknown"), and its label. Prefer items from the last three months.
- A finding applies only when you can point to the line, field, or pattern in a specific skill that it changes, or to a gap no skill's description covers; a gap becomes a proposed new skill.
- Rank by relevance and source strength, never by popularity (stars, votes, comments).
- Paraphrase sources; keep any quote under 15 words.
