---
type: Standard
title: Naming convention
description: How my skills are named, and what a rename must update.
---

# Naming convention for my skills

Format: **`<subject>-<activity-or-artifact>`**. Use lowercase words joined by hyphens, two or three words in all.

1. **Subject first.** Related skills then sort together (`ticket-*`, `docs-*`, `skill-*`).
2. **Singular subject:** `skill`, `ticket`. The exception is `docs`, which is the common word.
3. **The last word is a noun:** either the activity (`audit`, `review`, `hardening`, `design`) or the thing the skill produces (`roadmap`, `map`, `ledger`, `standards`). A bare verb (`create`, `dig`) or a topic (`sovereignty`) is not allowed.
4. **Name the activity, not a role:** `-design`, not `-architect`.

Examples that follow these rules: `docs-audit`, `architecture-review`, `ticket-hardening`, `transition-roadmap`, `program-ledger`.

## The `rjstack:` prefix

Claude Code shows my skills as `rjstack:<name>`. The prefix comes from `.claude-plugin/plugin.json`. Do not put it in the folder name, in `name:`, or in a reference from one skill to another: the other agents load the same files without it.

## Renaming a skill

A rename changes three things: the folder name, the `name:` and title in `SKILL.md`, and every place another skill or agent refers to the old name.
