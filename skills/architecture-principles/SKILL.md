---
name: architecture-principles
description: Use when writing, reviewing, or pruning architecture or engineering principles, when decisions keep being argued from scratch, when an ADR or design seems to conflict with a principle, or when principles exist that nobody uses to decide anything.
---

# Architecture principles

Source: TOGAF Standard, 10th Edition (The Open Group, 2022), architecture principles: their template and the criteria for a good set. Check the current edition before you cite it.

A principle is a lasting rule that settles decisions before they are argued. A principle that never rejects an option is decoration.

## Template

Every principle has four parts:

| Part | Content |
| --- | --- |
| Name | Short and memorable; says the rule, not a topic: "One system of record per entity", not "Data" |
| Statement | The rule in one or two sentences |
| Rationale | Why it holds: the business or technical benefit, and what goes wrong without it |
| Implications | What changes because of it: for teams, costs, designs, and existing systems |

## Criteria for the set

| Criterion | Passes when |
| --- | --- |
| Understandable | A new team member applies it without asking |
| Robust | Precise enough to decide a real case, including a contested one |
| Complete | Covers the decisions that keep coming up |
| Consistent | Two principles that pull apart say which wins, or the trade-off is decided per case in an ADR |
| Stable | Survives a change of technology; it changes only through the same review as an ADR |

## Rules

- Test each principle against a real option it would reject. If you cannot name one, remove it.
- A principle whose opposite nobody would argue ("systems should be secure") is a platitude. Remove it, or make it decide something ("authenticate every call between services").
- Keep the set small. Ten used principles beat thirty ignored ones.
- Give each principle a stable identifier, and cite it in the ADRs and reviews it decides.
- A decision that breaks a principle says so in its ADR: which principle, why, and whether it is an exception with an end date or a reason to change the principle.
- Review the set once a year, and whenever several ADRs break the same principle.
- Where the principles are stored, and how much documentation a project carries, belongs to the `docs-levels` skill.

## Output

1. Each principle in the template, with its identifier.
2. For each, one example decision it settles.
3. Findings on the set: platitudes, overlaps, conflicts without a rule, principles nobody cites.
