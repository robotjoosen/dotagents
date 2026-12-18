---
name: outcome-review
description: Use when a released change should be judged against the outcome it was built for, when a success metric or KPI set before building is now due, when deciding whether a launched feature worked and should be kept, iterated or rolled back, or when someone claims a launch was a success.
---

# Outcome review

Sources: Teresa Torres, *Continuous Discovery Habits* (2021), for outcomes over outputs; Ron Kohavi, Diane Tang and Ya Xu, *Trustworthy Online Controlled Experiments* (2020), for guardrail metrics and the pitfalls of before-and-after comparisons.

Shipping is an output. The outcome is the change in behavior or cost the work was for, measured the way it was defined before anyone built it.

## Process

1. **Take the measure as it was set before building:** the metric, where it is read, the baseline, the target, and the date to read it. If the measure was changed after release, record the change and judge against the original.
2. **Read the value** from the source the measure names, over the window it names. Record the query or command, when it ran, and the value.
3. **Read the guardrails:** the numbers that must not get worse, such as error rate, latency, support volume, or cost. When the measure names none, use the ones `observability-design` defined for the service.
4. **Check what else could explain the change:** other releases in the window, outages, seasonality, a change in traffic mix, and a change in how the metric is computed. Where a control exists (a group with the feature off), compare against it, not against the past.
5. **Give the verdict** below.
6. **Name the decision and its owner:** keep, iterate, or roll back. For `not met`, name the assumption that failed, from the assumptions listed in discovery: value, usability, feasibility, or viability.

## Verdict

| Verdict | When |
| --- | --- |
| `met` | The target is reached, no guardrail is worse, and no other cause explains the change |
| `not met` | The target is missed, or a guardrail got worse |
| `inconclusive` | Too little data, the window is not over, or another cause could explain the change. Set a new read date |

## Rules

- Never move the target after the release. A new target is a new measure, read from its own baseline.
- Never pick the window or the segment after seeing the data.
- A met target with a broken guardrail is `not met`.
- `inconclusive` is an honest result. Do not round it up.
- Every number names its source and the time it was read.

## Output

1. The measure as set, and any later change to it.
2. The value, with the query and the time it was read.
3. The guardrails and their values.
4. Other causes checked, and the control, if any.
5. The verdict.
6. The decision, its owner, and the next read date where one is needed.
