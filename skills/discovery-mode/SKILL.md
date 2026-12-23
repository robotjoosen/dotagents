---
name: discovery-mode
description: "Use when the user asks for discovery mode by name: from an idea or need to tickets ready to accept, without product code. Not for a request that one skill covers."
disable-model-invocation: true
---

# Discovery mode

Work mode, limited to finding out what to build and why. It ends with tickets the human can accept and the documents they stand on, never with product code.

Read `../work-mode/SKILL.md` first. All of it holds, and its `references/` paths start from its own folder. This file only says what is different.

## Playbooks

Use only these, from work mode's table:

| Where the work stands | Playbook |
| --- | --- |
| How something works now is unclear | investigation |
| The problem, or who has it, is unclear | discovery |
| The problem is clear, the shape is not | design |
| A question that running something can settle | prototype |
| Problem and shape are clear, the behavior is not written down | the spec step of the design playbook (`spec-writing`) |
| All of it is written down, the work is not cut yet | tickets |

At the start, name the playbook and the ticket home, as "Start" in `../work-mode/references/handoff.md` says. Begin at the first row that holds and go on until none does. A small idea can need the last two rows only.

## What is different

- **Write in `docs/`, the ticket home and scratch folders only.** Product code and tests wait for build mode, also when the change looks small.
- **Ask for facts only the human has:** who has the problem, what it costs them, what was tried. One batch, early. Do not invent an answer: one you do not get is an open question or an assumption marked as such in the document.
- **Challenge the idea.** Say when the evidence does not support it, when something that exists already solves it, or when it is not worth doing. "Do not build this" is a valid result, and needs no ticket.
- **Stop after the tickets playbook.** The yes makes a ticket ready for build mode, not for you.

## The request for the yes

Unless the result is "do not build this", write the spec and the tickets first, also when answers are missing: an open question blocks a ticket, it does not replace the spec.

Then end your message with this form, filled in, in this order. No ticket is listed above it. Leave no line out, and write `nothing` where nothing is needed.

```markdown
## Request for your yes

**Design review:** <verdict, and the model that gave it> or `not reviewed`
**Test command:** <the project command the `Check:` lines use>: <its result here> or `not tried`
**Already there:** <each thing the plan needs to exist: a running service, an account, a device>: <who said it or what showed it> or `not known`

| Ticket | Outcome | Stands on | Out of scope | Defaults taken | Needs to start |
| --- | --- | --- | --- | --- | --- |
| <id> | <one sentence> | <documents, criterion ids> | | | <parts, access, a person; mark each `there`, `missing` or `not known`> |

Which of these tickets do you accept?
```

A thing marked `not known` is an open question or an assumption in the documents too, never a fact. A file that configures a service does not show that it runs.

## Done when

- The "Done when" of every playbook you ran holds.
- Documents (`proposed`) are committed on a branch, tickets (`draft`) are in the ticket home, and acceptance is asked once, per ticket.
- After the answer: accepted tickets are `ready` with their `Accepted:` line, and the report names them as what build mode can start with. Do not start building.
