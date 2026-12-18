---
name: session-post-mortem
description: Use when asked for a post-mortem, retrospective, or lessons learned across past agent sessions, when the same mistakes or corrections keep recurring, or when deciding which skills to create or improve based on how work actually went.
---

# Session post-mortem

Past sessions show what agents actually do: where the user had to correct them, which tools they misused, which skills they never loaded. A post-mortem turns recurring patterns into new or better skills. One bad session is an anecdote; a pattern across sessions is a finding.

## Process

1. **Scope.** Default: the last 30 days. The user may name a start date or narrow it to a project.
2. **Digest.** Create a run folder outside any repository: `mktemp -d "${TMPDIR:-/tmp}/post-mortem.XXXXXX"`. Every file this process writes goes there; it holds session content, so never write it into a repository. Run `python3 scripts/digest_sessions.py <run folder> --since <date> [--project <text>] [--source all|opencode|claude]`. It reads opencode sessions (`~/.local/share/opencode/opencode.db`) and Claude Code sessions (`~/.claude/projects/*/*.jsonl`) read-only, and writes `index.tsv` (sessions ranked by trouble score) and one digest per session in `sessions/`.
3. **Read.** Read every digest with a score above 0, highest first, plus five with score 0 as a control. Open the full session only when a digest is not enough to judge: `opencode session export <id>` for opencode, the session's `.jsonl` file for Claude Code. Compare the two sources: a mistake made in both is a skill gap, a mistake made in one may be a tool or harness difference.
4. **Record observations.** For each problem: session id, what happened, what the user said, and the root cause. Write them to `observations.md` in the run folder.
5. **Find patterns.** Group observations by root cause, using the signal table in `references/patterns.md`. A pattern needs two or more sessions, or one session with a Blocker (data loss, a leaked secret, a destructive action without consent).
6. **Decide the fix** per pattern with the decision table in `references/patterns.md`. Not every pattern is a skill: project-specific lessons go to that project's instructions, mechanical ones to a script or hook, one-offs to a watch list. Rank fixes: Blocker patterns first, then by how many sessions show the pattern. Give every pattern its fix; there is no cap on changes. "No skill changes needed" is a valid result.
7. **Change skills.** Change only skills the user owns. A skill listed in a skills lock file next to the skills directory (`.skill-lock.json`, `skills-lock.json`), loaded from a plugin or package cache, or named by the user as someone else's is not theirs: propose its fix in the report and leave its files alone. Copy the skills directory to `skills-before/` in the run folder. Then make each change as a small, exact replacement that keeps the skill's structure and voice; no rewrites, no cosmetic edits. Settings, hooks, permissions, and instructions files are proposed in the report, never edited in this step.
8. **Benchmark each change** before keeping it. First write 2 to 4 pass/fail criteria: the failure the pattern shows, plus one regression check. Run the task that failed in the sessions with the old and the new version, 3 runs each, every run in a fresh context (a subagent) on a different model, the same models for both versions. Keep the change only when the new version passes more criteria, nothing that passed with the old version on a model fails with the new one on that model, and each targeted criterion passes in at least 2 of 3 new runs. Otherwise restore the old text from `skills-before/`. A change you cannot benchmark is restored too and reported as proposed, not made.
9. **Verify the diff.** Run `diff -ru <run folder>/skills-before <skills dir>`. Every hunk must belong to a planned change; any other hunk is a failure to fix before reporting. Each changed skill still has valid frontmatter with `name` and `description`, and every path and section it names still exists.
10. **Report** in the reply, and write it to `report.md` in the run folder. Give the run folder's path, and say it is temporary.

## Skill rules

- A skill is standalone: no reference to an agent, a person, another skill, or a project. Inline what it needs.
- Never copy session content into a skill: no secrets, personal data, client or project names, paths, or quotes. Generalize the lesson.
- Description: starts with "Use when", third person, triggers only, no workflow summary, under 500 characters.
- Body under about 500 words; long reference goes to `references/`.
- Prefer improving an existing skill over adding a new one with an overlapping trigger.
- Cite the evidence for every change in the report, not in the skill.

## Report

- Scope: date range, projects, sessions read, and how many scored above 0.
- Patterns, ranked Blocker, Major, Minor, Nit, each with session ids as evidence and the root cause.
- Skills created and changed, with paths, the pattern each answers, and its benchmark result; fixes proposed but not made, with the reason.
- Proposed non-skill fixes (project instructions, scripts, config), not applied.
- Watch list: one-off problems to look for next time.
- What was not checked: sessions skipped, changes not tested.
