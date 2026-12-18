---
name: technology-catalog
description: Use when keeping or checking the technology catalog shared across projects (the facts per product: lifecycle status, licence, hosting models, end-of-life dates), when a dependency nears end of life or changes licence, or when a project uses a technology the catalog has no row for.
---

# Technology catalog

Source: TOGAF Standard, 10th Edition (The Open Group, 2022): the Standards Information Base and building blocks. Check the current edition before you cite it.

One catalog, shared by all projects, records facts about the technologies they use or consider: which building block each product fills, where its version line is in its lifecycle, which blocks depend on which, and which products are documented to work together. It holds no opinion. No product is preferred, allowed, or banned here; which product a project uses, and why, is a decision in that project's docs.

## The catalog

The shared catalog is https://github.com/robotjoosen/technology-catalog, unless the project's docs point to another. Read it from a clone at a known commit (`gh repo clone robotjoosen/technology-catalog`, then `git rev-parse HEAD`); its `docs/querying.md` has grep and awk recipes.

`catalog.tsv`: tab-separated, one header row, one row per product version line. No tab or line break inside a field. Dates are `YYYY-MM-DD`; an end date given only as a month or quarter is that period's last day, and a start date given that way stays empty. An unknown value stays empty; it is never guessed, nor worked out from a policy.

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

## Blocks and relations

`blocks.tsv` lists every building block and the blocks it depends on, product-neutral: columns `building_block` and `depends_on` (comma-separated, empty if none). A dependency is structural: an ORM depends on a language and a relational database because it cannot be chosen without them. Every block in `catalog.tsv` is listed here, and the graph has no cycle. It sets the order in which a stack is decided.

`relations.tsv` records compatibility between products, one row per relation: `from` (a catalog `product`, exactly), `relation`, `to` (a product name without version, matching all its version lines), `constraint` (versions of `to`: comma is and, `|` is or, such as `>=8.2, <9` or `>=20.19, <21 | >=22.12`; empty for any), `source`, `checked`.

| Relation | Fact |
| --- | --- |
| `requires` | `from` cannot run without `to` |
| `supports` | The publisher documents `from` working with `to` |
| `replaces` | The publisher names `from` as the successor of `to` |

Only relations the publisher documents are recorded. A combination with no row is unknown, not incompatible.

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
- A row records a product; it does not endorse it. Every product researched for a project gets a row, whether it was chosen or not. A project proposes new rows and changed facts as a pull request to the catalog repository, never a direct push; run `python3 scripts/check.py catalog.tsv` there first, which also checks `blocks.tsv` and `relations.tsv`.
- Adding a product adds its documented `requires` and `supports` relations, and its block to `blocks.tsv` if it is new.
- A row whose status disagrees with its dates is a finding. A row or relation not checked for 12 months is stale: check it again before relying on it. A `requires` that no catalog row meets, or only rows that are `end-of-life` or `discontinued`, is a finding.
- A project's stack record names, per building block, the catalog row it uses and the catalog commit it was read at, so a later change to that row shows.
- Invalid: a tab or line break in a field, a status or relation not in its table, a date not in `YYYY-MM-DD`, a row without `source` and `checked`, a block or product that does not exist, or a cycle between blocks.

## Reviewing a project

Run `python3 scripts/check.py catalog.tsv --report report.md` in the catalog clone for the catalog's own findings, or read its open issue labelled `maintenance`. Read the building blocks from the project's lock files, manifests, container images, and infrastructure code, not from its documentation. Match each to its catalog row. Report:

| Building block | Product and version in use | Catalog status | `eol_date` | Finding |
| --- | --- | --- | --- | --- |

Findings are facts: no catalog row; a product whose `requires` is not met by the version in use; status `end-of-life` or `discontinued`; `eol_date` within 12 months; `preview` in production; the licence changed after the catalog commit the stack record was read at; the row is stale. Whether to act on a finding is the project's decision, recorded in its docs.
