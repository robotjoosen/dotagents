---
type: Reference
title: Repository
description: What each top-level item in this repository is, and how to check the OKF bundle.
---

# Repository

Agent skills: the ones I wrote and the ones installed from other sources. The repository is an [OKF v0.2](https://github.com/GoogleCloudPlatform/knowledge-catalog/blob/main/okf/SPEC.md) bundle: each folder's `index.md` lists its documents.

| Path | What it is |
|---|---|
| `README.md` | Short GitHub landing page: install and uninstall commands. Outside the bundle, so it has no front matter. |
| `skills/` | One folder per skill. |
| `.claude-plugin/` | Makes this repository a Claude Code plugin and the marketplace that offers it. `name` in `plugin.json` is the prefix of every skill: `rjstack:<skill>`. |
| `install.sh` | Run from GitHub, not from a checkout: `curl -fsSL https://raw.githubusercontent.com/robotjoosen/dotagents/main/install.sh \| sh`. Clones this repo to `~/.local/share/dotagents` (or pulls it), lists the agents installed here (from Claude Code, Codex, OpenCode, Gemini CLI, Copilot CLI and Cursor), asks which ones to install for, and installs them: the `rjstack` plugin for Claude Code, which replaces the links older versions made there, and a link per skill for the others. Safe to rerun. It skips a name that already exists there as a real folder. |
| `uninstall.sh` | Run from GitHub the same way. Removes the `rjstack` plugin and the links into `~/.local/share/dotagents`, from the agents you pick. When no agent has my skills any more, it deletes that clone, unless the clone has local changes. |
| `agents.sh` | The list of supported agents and their skills folders, the plugin name, and the agent prompt. Both scripts source it from the clone. Add an agent here. |
| `.skill-lock.json` | Local only, not in git. Lists the installed third-party skills, with their source repo and hash. |
| `.gitignore` | An include list: ignores everything, then un-ignores my own files and skills, so installed skills stay out of git with no upkeep. When you add a skill of your own, add a `!/skills/<name>/` line. |

## What the bundle leaves out

Skill folders are not part of the bundle: skill loaders own the front matter of `SKILL.md`. Neither is `README.md`, which GitHub would render front matter in. Check the bundle with:

```sh
python3 skills/okf-bundle/scripts/check_okf.py . --exclude 'skills/*/*' --exclude README.md --keys type,title,description
```
