---
name: architecture-review
description: Use when reviewing an architecture design, solution design, or ADR before it is accepted, self-reviewing a design you wrote, or when a design looks over-engineered, fashion-driven, unaffordable, untestable, or not backed by data.
---

# Architecture review

Adapted from the architecture critique dimensions of the nWave project (https://github.com/nwave-ai/nwave, `nw-sa-critique-dimensions`, as installed on 2026-11-09).

This review judges a design before it is built. Checking a built system against its accepted architecture belongs to the `architecture-compliance-review` skill. Service boundaries and granularity belong to the `architecture-granularity` skill, and platform choice to the `cloud-platform-contexts` skill: apply those for their questions and record what they find here.

## Dimensions

| Dimension | Finding | Cleared by | Severity |
| --- | --- | --- | --- |
| Choice bias | Technology chosen by preference: no comparison against the requirements, "best practice" as the only reason | A comparison of options against the stated requirements | High |
| | Complexity the team or load does not need: microservices for a team of three, a streaming platform for a hundred requests a day, a service mesh for a handful of services | A named requirement the simpler option cannot meet | Critical |
| | Immature technology in production: a recent first release, few maintainers, no long-term support | Maturity checked and an exit plan written | High |
| Decision records | ADR without context: problem, constraints, quality attributes | Context section | High |
| | Fewer than two alternatives, or alternatives without a reason for rejection | Each alternative judged against the requirements | High |
| | No consequences, or only the positive ones | Positive and negative consequences | Medium |
| Completeness | A quality attribute the requirements need is not addressed: performance, scalability, security, maintainability, reliability, observability | A design section for it, or `not applicable` with a concrete reason | Critical |
| | A performance target with no strategy (caching, indexing, rate limits, a CDN) | The strategy, with the target it meets | Critical |
| Feasibility | The design needs skills the team lacks | A learning plan, or a simpler design | High |
| | No cost estimate, or one over budget | An estimate within budget | High |
| | Parts cannot be tested in isolation | Ports and adapters, or another seam per external dependency | Critical |
| Priorities | Answered below | | |

Check quality attributes only where the requirements call for them. A full checklist applied to every design produces noise.

## Priority questions

1. Does the design address the largest bottleneck, and do measurements show it is the largest?
2. Were simpler alternatives considered and rejected with reasons?
3. Is effort proportional to impact? Most of the design aimed at a minor constraint is inverted.
4. Are the key decisions backed by data?

Answer each: yes, no, or not shown. "No" on question 1 is Critical: the design solves the wrong problem.

## Output

1. Verdict: `approve`, `approve with conditions`, or `revise`. Any Critical finding means `revise`.
2. Findings, highest severity first: dimension, finding, location (file, section, or ADR number), severity, and the fix.
3. Answers to the four priority questions, with the evidence.
4. Strengths: decisions that are well made, with their location.
5. Not checked, with the reason.

Reviewing your own design: apply the same dimensions and report the findings, but give no verdict. Approval comes from someone else.
