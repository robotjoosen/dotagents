---
name: threat-modeling
description: Use when a design adds or changes a trust boundary, an entry point, authentication or authorization, or handles personal, financial or secret data; when asked for a threat model, abuse cases, STRIDE, or a security design review before building; or when tickets need security acceptance criteria.
---

# Threat modeling

Sources: Adam Shostack, *Threat Modeling: Designing for Security* (2014) and his Four Question Framework; Microsoft's STRIDE categories; the OWASP Threat Modeling Cheat Sheet; LINDDUN for privacy threats. Check the current versions before you cite them.

A threat model answers four questions about a design before it is built: what are we working on, what can go wrong, what are we going to do about it, and did we do a good job. Its output is decisions and testable criteria, not a report.

## Process

1. **Model the system** as a data flow diagram: processes, data stores, external entities, data flows, and trust boundaries. Reuse the security view in the docs when it exists. Number every flow that crosses a boundary.
2. **List the assets:** data and capabilities worth protecting, each with its classification. Take the classification from the data classification in the docs when one exists.
3. **Find threats** for every element and every boundary-crossing flow, one STRIDE category at a time, with the questions in `references/stride.md`. For personal data, also ask: is it needed at all, who can link it to a person, and can it be deleted on request.
4. **Write abuse cases** for the threats that matter: "As an attacker who has X, I do Y, so that Z."
5. **Decide each threat:** mitigate, eliminate (remove the feature or the data), transfer (to a party that carries it by contract), or accept.
6. **Check the model:** every boundary-crossing flow has all six categories considered, and every decision is recorded.

## The threat list

| Field | Content |
| --- | --- |
| Id | `TH1`, `TH2`, ... stable from the first version |
| Element | The flow, process, or store, by its number or name on the diagram |
| Category | One STRIDE category |
| Threat | What goes wrong, in one sentence |
| Asset | What is lost, with its classification |
| Rating | Likelihood and impact, each `low`, `medium`, or `high` |
| Decision | `mitigate`, `eliminate`, `transfer`, or `accept` |
| Criterion | For `mitigate`: an observable, testable criterion. For `accept`: the exception id |

## Rules

- Start from the design, not from a list of attacks. A threat that names no element of this design is noise.
- A mitigation is a criterion a test can check: "a request to `/admin` without a valid session returns 401 and is logged", not "add authentication". Write it as default-deny with an allow-list.
- Depth follows the rating. A low-likelihood, low-impact threat can be accepted in one line; a high one gets an abuse case and a criterion.
- An accepted threat is an exception, recorded the way the docs record decisions, with an owner and an expiry.
- A threat with no decision is a finding.
- Model again when a trust boundary, an entry point, or an asset class changes.

## Output

1. The data flow diagram with its trust boundaries.
2. The assets and their classification.
3. The threat list.
4. The abuse cases.
5. What was not modeled, and why.
