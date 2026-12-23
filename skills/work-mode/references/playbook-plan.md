# Plan, then a fresh window

For work that outgrows one context window but needs one writer at a time. The plan holds the order and the state, so any fresh session can carry on. It replaces cloud agents and a coordinator, not the checks.

1. Settle what a prototype can settle, then write `.agents/<slug>/plan.md` (`.agents/` is in `.gitignore`):

   ```markdown
   # <goal>

   ## Goal and done
   One sentence, and the command or observation that proves it.
   ## Read first
   Paths, in order: sources, then code. No more than the builder needs.
   ## Tasks
   - [ ] 1. <one change>. Files: <paths>. Check: <exact command>. After: none
   ## Checkpoints
   Where to stop for a human yes, and what to show there.
   ## How to run it
   Setup, start, test and drive commands, tried in this checkout.
   ## Proof
   What to record at the end, at user level.
   ## Progress
   - <date> task 1: <SHA>, check passed. Next: task 2. Learned: <what changes the plan>
   ```

2. Read the plan as someone without this conversation. Every gap they would have to ask about gets filled.
3. Start a fresh session or subagent with only: "Read `.agents/<slug>/plan.md` and do the next open task."
4. Each task follows the playbook for its kind. After it: check, commit, tick the box, add the `Progress` line. State lives in the file, never only in the conversation.
5. When a task shows the plan is wrong, change the plan first and note why in `Progress`.

**Done when:** every box is ticked with a SHA, the proof is recorded, and the whole is verified against `## Goal and done`, not only task by task.

Two writers at once, or more than about ten tasks: use the program playbook.
