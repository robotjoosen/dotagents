---
name: ticket-verification
description: "Use when deciding whether a finished ticket, change, or worker's result passes: giving a pass or fail verdict, re-verifying after a new commit, or writing the brief a verifier follows."
---

# Ticket verification

Verification is a conversation, not a checklist scan. Scale it to the ticket, but always include both parts.

## 1. Short explanation

The worker (or verifier) states in 2–4 sentences:

- What changed.
- Why that change satisfies the ticket's desired outcome.
- How a regression would be caught.

## 2. Interview-style questioning

Ask a small set of questions directly derived from the acceptance criteria, one per major criterion. The respondent answers in their own words; "yes" is not enough. Examples:

- "This criterion says the API returns 400 for a missing birth date. Walk me through the code path that enforces that."
- "This criterion says the model uses a UUID primary key. Where is that configured, and what migration supports it?"
- "If I changed the email field to allow duplicates, which test would fail?"

A reviewer who cannot answer a question from the code asks the author.

## Verdict rules

- CI green is an input, not a verdict. "It compiles" is not verified.
- Behavior changes need a test that would fail without the change, or a run against the real artifact.
- A verdict belongs to one head SHA. A new SHA voids it. Record verdict, SHA, and evidence together.
- A worker's report is a claim, not evidence. The diff, not the worker's account, shows what changed. Re-prove runtime claims on the real stack (real container, raw sockets, parallel requests, fuzzed inputs, the original failure reproduced on the fixed build) and name each claim as a check in the verifier brief. Compare collected test IDs with the previous SHA; none may go missing.
- For an API ticket, check that the contract document exists, covers every endpoint, method, and status the code serves, and that the contract test fails when the contract or a response is mutated. A contract test that reads no contract file is a failed verdict.
- A ticket's verifier runs on a different model than its worker. Same-model verification is one model agreeing with itself and does not count. Agreement across models is high signal.
- A failed verdict gets a fresh fix ticket, not a re-verify.
- After two failed rounds on one design, reopen the design before opening a third fix ticket. If a verifier keeps finding new routes outside the ticket, the design is the problem.
- When a verifier passes a worker's undeclared design decision, record the decision in the verdict evidence.
- Findings use one scale: Blocker, Major, Minor, Nit. An open Blocker or Major fails the verdict.

  | Rank | The finding is one of these |
  | --- | --- |
  | Blocker | Work or data can be lost; a secret or personal data can leak; something runs or costs money without an end; something that worked before no longer works |
  | Major | A criterion of the ticket is not met, or only in part; a behavior change has no proof (see above); a rule of the spec or of the project's standards is broken; the change does something that the ticket leaves out of scope |
  | Minor | A case that no criterion covers and that is rare; a text or name that misleads; code that can be simpler |
  | Nit | A matter of taste |

  In doubt between two ranks, take the higher one. A problem that shows only with a setting on is ranked as if that setting is on.

## Verification in a harness

When a system starts the verifier and moves the ticket by itself:

- The ranks and the verdict rules above stay. Only the steps around them change.
- Its form of the answer replaces the report below. A failed verdict is its answer for "not good enough", and every finding keeps its rank.
- Commands that it runs itself on the same SHA are not run again. Name them as "run by the system", not as evidence.
- When nobody can answer a question, the unanswered question is a finding.
- When it sends the same ticket back instead of making a fix ticket, each time counts as a failed round.

## Verifier brief

When another agent verifies, fill every slot; write "none" rather than drop one.

```text
TICKET      the desired outcome and the acceptance criteria, verbatim
SHA         the head SHA to verify
CLAIMS      each claim in the worker's report, as a check to re-prove
CHECKS      exact commands, one or more per criterion; the run against the real artifact
QUESTIONS   one interview question per acceptance criterion
MODEL       the verifier's model, different from the worker's
REPORT      verdict, SHA, per-criterion evidence, findings by rank
```
