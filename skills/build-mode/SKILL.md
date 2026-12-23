---
name: build-mode
description: "Use when the user asks for build mode by name: from an accepted ticket or a bug to verified work on a branch, without design or release. Not for a request that one skill covers."
disable-model-invocation: true
---

# Build mode

Work mode, limited to building what is already decided. It ends with verified work on a branch, ready for the human's yes to merge.

Read `../work-mode/SKILL.md` first. All of it holds, and its `references/` paths start from its own folder. This file only says what is different.

## Playbooks

Use only these, from work mode's table:

| The input | Playbook |
| --- | --- |
| Work another session left | pickup |
| Several accepted tickets | program |
| One accepted ticket | feature |
| Something behaves wrongly | bug fix |
| Structure must change, behavior must not | refactoring |
| One accepted ticket too long for one context window | plan |

At the start, name the playbook and the ticket home, as "Start" in `../work-mode/references/handoff.md` says. An issue number, link or key in the request is the ticket: read it there.

## What is different

- **You do not write tickets or design what they leave open.** New behavior without an accepted ticket goes to discovery mode: say so, and name what is missing. When only the yes is missing, ask for it as `../work-mode/references/handoff.md` says.
- **A missing decision about shape does stop that part.** A new boundary, platform, data owner or integration, or a choice that is costly to undo: do not run the design playbook. Park the question with your recommendation, build what does not depend on it, and name discovery mode as the way to settle it.
- **Build what the ticket says, no more.** An improvement you think of is a line in the report.
- **Work on a branch, never on the shared one.** Merging and releasing are outside this mode.

## Done when

- The "Done when" of every playbook you ran holds.
- The report names the ticket, the branch and its head SHA, the proof, the `proposed` lines and parked questions, and asks for the yes to merge.
