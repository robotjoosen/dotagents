---
name: architecture-compliance-review
description: Use when checking whether a built system as a whole still follows its accepted architecture (ADRs, principles, technology standards, contracts), at a milestone, before a release or handover, after many changes by different people or agents, or when architectural drift is suspected.
---

# Architecture compliance review

Source: TOGAF Standard, 10th Edition (The Open Group, 2022), architecture compliance in Phase G (Implementation Governance). Check the current edition before you cite it.

This review compares the whole system with its architecture. A pass or fail verdict on one change belongs to the `verify-by-interview` skill. Checking documents against code belongs to the `docs-audit` skill.

## Process

1. **Fix the scope.** Name the repositories, the commit SHA of each, and the date. A review belongs to those SHAs.
2. **Gather the specification:** accepted ADRs, principles, the technology standards that apply, API contracts, and the architecture views.
3. **Spec to system.** For each item in the specification, find the evidence in code, configuration, or infrastructure, with file and line. A team's account is a claim, not evidence.
4. **System to spec.** List what is built and significant: deployable units, data stores, integrations, external services, security boundaries. Find the specification item that covers each one.
5. **Rate each area** (a unit, an integration, a concern such as security) with the levels below.
6. **Decide each non-conformance:** a fix ticket, an exception with reason, owner, and expiry date, or an architecture change recorded as a new ADR that supersedes the old one. Every non-conformance gets one of the three.

## Compliance levels

| Level | Meaning |
| --- | --- |
| Irrelevant | The system has nothing in common with this part of the specification |
| Consistent | Some features in common, built as specified; the specification has features not built, and the system has features not specified |
| Compliant | Some specified features are not built; everything built is specified and built as specified |
| Conformant | Everything specified is built as specified; the system also has features the specification does not cover |
| Fully conformant | System and specification match completely |
| Non-conformant | Any of the above, with at least one feature built against the specification |

## Rules

- "Built but not specified" is a gap in the specification as often as in the system. Say which one you think it is, and why.
- Exceptions expire. An expired exception is a non-conformance.
- A non-conformance with no decision is a finding against the review, not only against the system.

## Output

1. Scope: repositories, SHAs, date, specification documents read.
2. Per area: area, level, findings with file and line, and the decision (fix ticket, exception, or new ADR).
3. Specification gaps: built features no document covers.
4. Not checked, with the reason.
