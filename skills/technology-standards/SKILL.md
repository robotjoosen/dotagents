---
name: technology-standards
description: Use when keeping or checking the technology catalog shared across projects (the facts per product: lifecycle status, licence, hosting models, end-of-life dates), when a dependency nears end of life or changes licence, or when a project uses a technology the catalog has no row for.
---

# Technology standards

Source: TOGAF Standard, 10th Edition (The Open Group, 2022): the Standards Information Base and building blocks. Check the current edition before you cite it.

One catalog, shared by all projects, records facts about the technologies they use or consider: which building block each product fills and where its version line is in its lifecycle. It holds no opinion. No product is preferred, allowed, or banned here; which product a project uses, and why, is a decision in that project's docs.

## The catalog

`catalog.tsv` in a repository shared across projects: tab-separated, one header row, one row per product version line. No tab or line break inside a field. Dates are `YYYY-MM-DD`. An unknown value stays empty; it is never guessed.

| Column | Content |
| --- | --- |
| `building_block` | The capability, product-neutral: "relational database", "identity provider", "job queue" |
| `product` | The product and its version line: "PostgreSQL 17" |
| `vendor` | The company or project that publishes it |
| `licence` | SPDX identifier, or `proprietary` |
| `licence_changed` | Date of the last licence change; empty if it never changed |
| `hosting` | The models it is offered in, comma-separated: `saas`, `paas`, `self-hosted` |
| `regions` | Where the vendor runs it, for `saas` and `paas` |
| `status` | Lifecycle status (below) |
| `ga_date` | General availability of this version line |
| `support_until` | End of bug fixes |
| `eol_date` | End of security fixes |
| `latest_release` | Latest version and its date |
| `source` | Link to the publisher's lifecycle or release page |
| `checked` | Date the row was last checked against its source |

## Status

The status is where the version line is in the lifecycle its publisher announces: a fact with a source, not a recommendation.

| Status | Fact |
| --- | --- |
| `preview` | Alpha, beta, or release candidate; not generally available |
| `supported` | Generally available; gets features and fixes |
| `security-only` | Gets security fixes only |
| `end-of-life` | Gets no fixes |
| `discontinued` | The product itself has stopped: repository archived, service shut down, or project abandoned |

Where the dates are known, the status follows from them on the day of reading: before `ga_date` it is `preview`, until `support_until` `supported`, until `eol_date` `security-only`, after that `end-of-life`. Only `discontinued` is set by hand, with its source.

## Rules

- Take every fact from the publisher's own page (lifecycle page, release notes, licence file), never from memory or a search summary. A value that cannot be confirmed stays empty.
- Write no preference into the catalog: no default, preferred, approved, or rejected, no ranking, and no reason column. A preference shared by all projects is a principle in the docs; a project's choice is a decision in its docs.
- A row records a product; it does not endorse it. Every product researched for a project gets a row, whether it was chosen or not. A project proposes new rows and changed facts as a change to the shared catalog; it does not edit the catalog directly.
- A row whose status disagrees with its dates is a finding. A row not checked for 12 months is stale: check it again before relying on it.
- A project's stack record names, per building block, the catalog row it uses and the catalog commit it was read at, so a later change to that row shows.
- Invalid: a tab or line break in a field, a status not in the table, a date not in `YYYY-MM-DD`, or a row without `source` and `checked`.

## Reviewing a project

Read the building blocks from the project's lock files, manifests, container images, and infrastructure code, not from its documentation. Match each to its catalog row. Report:

| Building block | Product and version in use | Catalog status | `eol_date` | Finding |
| --- | --- | --- | --- | --- |

Findings are facts: no catalog row; status `end-of-life` or `discontinued`; `eol_date` within 12 months; `preview` in production; the licence changed after the catalog commit the stack record was read at; the row is stale. Whether to act on a finding is the project's decision, recorded in its docs.
