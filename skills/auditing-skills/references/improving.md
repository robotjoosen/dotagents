# Improving a skill

Apply after the audit, Blocker and Major findings first.

- **Fix the trigger first.** Most "the skill was ignored" reports are a description problem, not a body problem.
- **Change the form, not the volume.** When a rule is not followed, rewrite it in the form the failure needs (see the checklist) before adding words. A rule with an "unless" clause reopens the negotiation; express a real exception as its own condition.
- **Cut.** Delete what an agent already does unprompted, what repeats, and what explains instead of instructs.
- **Inline what a skill depends on.** Replace "see skill X" or "ask agent Y" with the few lines the skill actually needs.
- **Move bulk to references.** Long tables and catalogs go to a file under `references/` with a "where to look" table in SKILL.md.
- **Test the change.** Run one realistic task with and without the skill (or with the old and new version) in a fresh context, several times. If the run without the skill already behaves correctly, the guidance is not needed. If runs with it disagree with each other, the wording is not binding yet.


## Propose

For a skill you do not own, or a Blocker or Major change, propose before editing. One block per change:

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

Keep each change small and in the file's own structure and voice. Ask for approval per change; nothing unapproved is applied, and an unanswered change is neither approved nor skipped.

## Apply

1. Inside a git repository: refuse when the files have uncommitted changes, create a new branch, and commit only the approved files by name. Never push, merge, or delete a branch. After the commit, switch back to the original branch and give the user the commands to inspect, merge, or delete the new one. Outside one: copy the skills directory first.
2. Apply each approved OLD to NEW replacement exactly. If OLD occurs zero or several times, do not apply it; report it.

## Verify

Check in a fresh context: a subagent if you can start one, given only the approved changes, the diff (`git diff` against the original branch, or `diff -ru` against the copy), and the source URLs, never your reasoning. Without one, read the diff as if someone else made it:

- Every approved change is present exactly as approved.
- No other hunk exists: no extra lines, files, or whitespace edits.
- Each changed skill still has valid frontmatter with `name` and `description`, and nothing it names (paths, sections, old names) was broken.
- Each source, fetched again, supports the change's claim.
- No secret, and no command or text copied from a web page.

Verdict per change and overall: PASS, FAIL, or UNVERIFIED (a source could not be checked). Overall is PASS only when every change passes and no extra hunk exists.
