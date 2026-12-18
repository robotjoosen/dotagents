---
type: Reference
title: Repository
description: What each top-level item in this repository is, and how to check the OKF bundle.
---

# Repository

Agent skills: the ones I wrote and the ones installed from other sources. The repository is an [OKF v0.2](https://github.com/GoogleCloudPlatform/knowledge-catalog/blob/main/okf/SPEC.md) bundle: each folder's `index.md` lists its documents.

| Path | What it is |
|---|---|
| `skills/` | One folder per skill. |
| `post-mortem/` | Output of the `session-post-mortem` skill. |
| `.skill-lock.json` | Lists the installed third-party skills, with their source repo and hash. |
| `.gitignore` | Ignores the folder of every installed skill, so git tracks only my own skills. After installing a skill, regenerate this list with the command at the top of the file. |

## What the bundle leaves out

Skill folders and post-mortem runs are not part of the bundle. Skill loaders own the front matter of `SKILL.md`, and the post-mortem script generates its runs. Check the bundle with:

```sh
python3 skills/okf-bundle/scripts/check_okf.py . --exclude 'skills/*/*' --exclude 'post-mortem/*/*' --keys type,title,description
```
