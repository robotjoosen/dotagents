---
name: interoperability-map
description: Use when a system exchanges data with other systems or organisations, when planning or reviewing integrations, replacing or retiring a system that others depend on, connecting a third-party or client system, or when nobody knows which systems talk to which.
---

# Interoperability map

Source: TOGAF Standard, 10th Edition (The Open Group, 2022), the interoperability requirements technique and its degrees of information interoperability. Check the current edition before you cite it.

One table shows every exchange between our system and anything outside it, how it works, who owns each end, and what happens when it fails.

## The map

One row per exchange:

| Field | Content |
| --- | --- |
| From, to | The two systems, named as on the architecture views |
| What | The business object exchanged: "order", "invoice", "user profile" |
| Mechanism | Synchronous API, event or message, file transfer, shared database, or manual (email, spreadsheet, retyping) |
| Direction and frequency | Push or pull, and how often or how much |
| Contract | Link to the OpenAPI, AsyncAPI, or file specification, or `none` |
| Owners | The owner at each end |
| Degree | 1 to 4 (below), now and target |
| Classification | The data classification of what is exchanged, including whether it holds personal data |
| On failure | What each side does when the other is down or sends bad data: retry, queue, degrade, alert |

## Degrees of information interoperability

| Degree | Name | Example |
| --- | --- | --- |
| 1 | Unstructured data exchange | Email, PDFs, free text a person must read |
| 2 | Structured data exchange | CSV or JSON with an agreed format, processed by hand or by script |
| 3 | Seamless sharing of data | Automated exchange with a shared data model and contract |
| 4 | Seamless sharing of information | Both sides share the meaning, not only the format, so processes run across the boundary |

## Rules

- List every exchange, including manual ones. A spreadsheet mailed every Monday is an integration.
- Every API, event, or file exchange has a contract. Writing it belongs to the `spec-writing` skill, testing it to `test-strategy`.
- One system reading or writing another system's database is a finding: it couples both to one schema with no contract.
- An exchange with no owner at either end is a finding.
- Raise a row's target degree only when a named business need asks for it. Degree 4 everywhere is cost without use.
- An exchange that carries personal data names the legal basis and, for a processor outside our organisation, the processing agreement.
- An exchange with no failure behaviour is a finding.
- Retiring or replacing a system starts from its rows on this map: every row is a consumer to migrate.

## Output

1. The map table.
2. One diagram of it, drawn as described in the `architecture-views` skill.
3. Findings, and the target changes per row with the business need behind each.
