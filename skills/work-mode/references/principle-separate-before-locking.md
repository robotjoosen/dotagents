# Separate before locking

Two writers on one thing is a design question before it is a locking question.

- First split what is shared: a file, branch, worktree, key or row per writer.
- Then let one owner combine the parts.
- Only what must stay one thing (a balance, a sequence) gets a lock, a queue or a transaction. Name the rule that makes it necessary.
- For agents: one worker, one branch or worktree, disjoint paths. Only the coordinator writes shared state.
