---
name: product-discovery
description: Use when a request starts from an idea, a feature wish, or a vague need and the problem behind it is not yet clear, before any ticket or design; when asked to find out what users or a client actually need, who has a stake in it, or how success would be measured; or when preparing interviews with users or stakeholders.
---

# Product discovery

Sources: Rob Fitzpatrick, *The Mom Test* (2013), for asking about past behavior instead of opinions; Teresa Torres, *Continuous Discovery Habits* (2021), for outcomes before solutions; TOGAF Standard, 10th Edition (The Open Group, 2022), Phase A, for stakeholders and their concerns.

Discovery finds the problem worth solving before anyone writes a ticket. It is an interview: write down nothing the user has not confirmed.

## Interview rules

- One question per message. Wait for the answer before asking the next.
- Ask about the past, not the future: "Tell me about the last time this happened", not "Would you use X?". Opinions about the future are not evidence.
- Ask for specifics: who, when, how often, how long it took, what it cost, what they did instead.
- No leading questions and no solutions during discovery. When the user proposes a solution, ask what problem it solves and how they deal with that problem today.
- After each topic, restate what you heard in two or three sentences and ask whether it is right.
- Record "I don't know" as an open question and move on.

## Topics, in order

| Topic | Find out |
| --- | --- |
| Context | Who asked for this, and what triggered the request now |
| Stakeholders | Everyone affected or deciding: users, buyers, operators, compliance. For each, their concern as a question and what they decide |
| Problem | The last concrete time it happened, how often, what it costs, and the current workaround |
| Outcome | What changes for whom when it is solved, and the number that would show it, with today's value if known |
| Constraints | Deadlines, budget, regulations, systems that must stay, what is out of scope |
| Assumptions | What must be true for this to be worth doing: people want it (value), they can use it (usability), it can be built (feasibility), it pays off (viability) |

## Stop when

- The user confirms the problem statement.
- There is at least one concrete past instance of the problem.
- The outcome has a measure.
- Every stakeholder has a concern written down.

Finding no real problem is a valid result: say so.

## Interviewing others

When the answers must come from users or stakeholders who are not in the conversation, write an interview guide instead: the goal, who to talk to, and five to eight open questions about past behavior, following the rules above.

## Output

1. Problem statement: who has the problem, in what situation, and what it costs them.
2. Evidence: the concrete instances heard.
3. Stakeholders and concerns.
4. Desired outcome and its measure.
5. Constraints and scope, including what is out of scope.
6. Assumptions ranked by risk, each with a way to test it.
7. Open questions.

The problem statement and the desired outcome are the input for the design when the work raises a design question (a new system, boundary, platform, data ownership or integration), and for the `ticket-writing` skill when it does not.
