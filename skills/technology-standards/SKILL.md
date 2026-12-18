---
name: technology-standards
description: Use when choosing a library, framework, database, runtime, message broker, or managed service for a project, when keeping or reviewing a technology catalog or tech radar shared across projects, when a dependency nears end of life, or when a design brings in a technology no other project uses.
---

# Technology standards

Source: TOGAF Standard, 10th Edition (The Open Group, 2022): the Standards Information Base, building blocks, and the standards lifecycle. Check the current edition before you cite it.

One catalog, shared by all projects, says which technologies are allowed for which job and how long they stay allowed. A project picks from it first, and anything new enters it on purpose, not by accident.

## The catalog

One file in a repository shared across projects, one row per entry:

| Field | Content |
| --- | --- |
| Building block | The capability, product-neutral: "relational database", "identity provider", "job queue" |
| Product | The product and its supported version line: "PostgreSQL 17" |
| Status | `trial`, `active`, `deprecated`, or `obsolete` (below) |
| Since | Date of the last status change |
| Review by | At most 12 months after the last review |
| Owner | The person who keeps the entry true |
| Reason | Why this product fills this building block |
| End of life | Date, with a link to the vendor's lifecycle page and the date you checked it |
| Replacement | The entry that takes over, for `deprecated` and `obsolete` |

## Statuses

| Status | Meaning | New use | Existing use |
| --- | --- | --- | --- |
| `trial` | Being proven in one project | Only in the named trial project, with an owner and review date | Allowed |
| `active` | The default for its building block | Yes, and preferred | Allowed |
| `deprecated` | Being replaced | No | Allowed, with a migration ticket |
| `obsolete` | Must be gone | No | An exception with reason, owner, and expiry, or removal |

## Rules

- Choosing: the `active` entry for the building block is the default. Choosing anything else records the reason and adds the product as `trial`. Choosing a whole stack, or comparing the `active` entry against alternatives, belongs to the `stack-selection` skill. A technology in a project that is missing from the catalog is a finding.
- Promote `trial` to `active` only on evidence from a project that shipped it to production.
- Deprecate an entry when its end of life is within 12 months, or when a better entry for the same building block becomes `active`.
- Take end-of-life dates from the vendor's own lifecycle page, never from memory.
- An entry past its review date is a finding, even if nothing else changed.
- A project keeps its own record of the entries it uses, in its docs where `docs-levels` puts standards: building block, product and version, the catalog status, and the catalog commit it was read at. The shared catalog stays the source of the status; the record is what the project accepted.
- Which formatter, linter, and type checker a language uses belongs to the `language-standards` skill. Weighing a cloud platform belongs to the `cloud-platform-design` skill. This catalog records the outcome.

## Reviewing a project

Read the building blocks from the project's lock files, manifests, container images, and infrastructure code, not from its documentation. Report:

| Building block | Product and version in use | Catalog status | Finding |
| --- | --- | --- | --- |

Findings: not in the catalog, `deprecated` with no migration ticket, `obsolete` with no live exception, a version line out of support, or an entry past its review date.
