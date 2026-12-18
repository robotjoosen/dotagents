---
type: Reference
title: Skill folders
description: What a skill folder holds, and how to tell my skills from installed ones.
---

# Skill folders

One skill per folder. The folder name is the skill name.

| Path | What it is |
|---|---|
| `<name>/SKILL.md` | The skill. The `name:` in its front matter must match the folder name. |
| `<name>/references/` | Optional. Longer material that `SKILL.md` links to. |
| `<name>/scripts/` | Optional. Scripts that the skill runs. |

## Which skills are mine

A skill is mine if `../.skill-lock.json` does not list it. Git tracks only my skills:

```sh
git ls-files skills | cut -d/ -f2 | sort -u
```

Do not edit, rename, audit, or benchmark installed skills. An update from their source overwrites any change.
