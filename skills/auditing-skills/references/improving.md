# Improving a skill

Apply after the audit, Blocker and Major findings first.

- **Fix the trigger first.** Most "the skill was ignored" reports are a description problem, not a body problem.
- **Change the form, not the volume.** When a rule is not followed, rewrite it in the form the failure needs (see the checklist) before adding words. A rule with an "unless" clause reopens the negotiation; express a real exception as its own condition.
- **Cut.** Delete what an agent already does unprompted, what repeats, and what explains instead of instructs.
- **Inline what a skill depends on.** Replace "see skill X" or "ask agent Y" with the few lines the skill actually needs.
- **Move bulk to references.** Long tables and catalogs go to a file under `references/` with a "where to look" table in SKILL.md.
- **Benchmark the change.** Every change is benchmarked before it is kept; see Benchmark.


## Propose

Write one block per change before benchmarking it:

```text
C<n>: <short title>
File:     <path>
Serves:   <finding id and rank; the user's goal or problem it addresses, if any>
Problem:  <what is wrong, with the line or field>
Source:   <URL, date, trust label>, or "audit finding"
Claim:    <one sentence: what the source states that this change relies on>
Risk:     low | medium, with one phrase
OLD:      <exact current text; it must occur exactly once in the file>
NEW:      <replacement text>
```

For a proposed new skill, one block instead:

```text
S<n>: <skill name, lowercase-hyphenated, says what you do>
Description: <"Use when ..." trigger, third person, no workflow summary>
Gap:      <the task or capability no current skill triggers on>
Source:   <URL, date, trust label>, or "audit finding"
Outline:  <3-5 lines: the steps or rules the body would hold>
```

Creating the skill is a separate task the user starts; the audit only proposes it.

Keep each change small and in the file's own structure and voice. Write changes only for skills the user owns.

## Benchmark

For each change:

1. Copy the old and the new version of the skill into separate folders in a scratch directory.
2. Before any run, write 2 to 4 pass/fail criteria you can check in the output: what the change should fix, plus one regression check. For a description change, use several requests that should load the skill and several near misses that should not; the criterion is whether the skill is loaded.
3. Run one realistic task that tempts the failure with each version, 3 times each, every run in a fresh context (a subagent or a single API call). Give each of the 3 runs a different model and use the same models for both versions. Prompts are identical except for the skill path. Give each run its own copy of any fixture files and tell it not to change real files.
4. Read every output and fill a table: criterion by run, pass or fail.
5. Decide. **Improvement:** the new version passes more criteria in total, nothing the old version passed in every run now fails, nothing that passed with the old version on a model fails with the new version on that model, and each targeted criterion passes in at least 2 of 3 new runs. Apply it. **Cut holds:** the change only removes text (a duplicate rule or a shortening) and the new version passes every criterion the old version passed, on every model. Apply it. **Not needed:** the old version already passes the targeted criteria. Drop it. **Otherwise:** rewrite and benchmark again, or drop it.

Do not change the criteria after seeing results.

## Apply

1. Inside a git repository: refuse when the files have uncommitted changes, create a new branch, and commit only the files of improved changes by name. Never push, merge, or delete a branch. After the commit, switch back to the original branch and give the user the commands to inspect, merge, or delete the new one. Outside one: copy the skills directory first.
2. Apply the OLD to NEW replacement of each improved change exactly. If OLD occurs zero or several times, do not apply it; report it.

## Verify

Check in a fresh context: a subagent if you can start one, given only the applied changes, the diff (`git diff` against the original branch, or `diff -ru` against the copy), and the source URLs, never your reasoning. Without one, read the diff as if someone else made it:

- Every applied change is present exactly as written in its block.
- No other hunk exists: no extra lines, files, or whitespace edits.
- Each changed skill still has valid frontmatter with `name` and `description`, and nothing it names (paths, sections, old names) was broken.
- Each source, fetched again, supports the change's claim.
- No secret, and no command or text copied from a web page.

Verdict per change and overall: PASS, FAIL, or UNVERIFIED (a source could not be checked). Overall is PASS only when every change passes and no extra hunk exists.
