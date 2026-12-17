# Patterns and fixes

Use in steps 5 and 6 of the post-mortem.

## Root causes

| Signal in the digest | Likely root cause |
| --- | --- |
| User repeats the same instruction across sessions | Missing guidance: a skill or project instruction that does not exist |
| A skill matched the task but was never loaded | The skill's description does not trigger on this task |
| A skill was loaded, then not followed | The rule's form is wrong for the failure, or the rule is buried |
| Tool errors with invalid arguments, the same tool each time | The agent does not know the tool's input shape |
| The same multi-step procedure done by hand in three or more sessions | A missing technique skill or script |
| Compactions, long retry loops, a reread of the same files | Work too large for one session, or missing reference material |
| User says "no", "stop", "revert", "I said" | Scope creep, a wrong assumption, or an action taken without asking |
| User interrupted the agent mid-action | The agent went down a path the user did not want: a wrong assumption or a missing check-in |
| Tool calls denied by the user or a permission rule | The agent tried an action it should have asked about first, or a rule it does not know about |

## Decide the fix

| Pattern | Fix |
| --- | --- |
| General technique or knowledge, useful across projects | New skill, or a section in the existing skill that covers the area |
| Existing skill not triggered | Rewrite its description: starts with "Use when", names the situations and words seen in the sessions |
| Existing skill not followed | Change the rule's form: a prohibition with the excuse named for a skipped rule, a positive recipe for wrong-shaped output, a required template slot for a missing element |
| Specific to one project | Not a skill: propose a line for that project's instructions file |
| Mechanical and checkable | Not a skill: propose a script, hook, or config change |
| Happened once, no Blocker | Nothing. List it under "watch" in the report |
