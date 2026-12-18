---
name: data-architecture
description: Use when deciding which system owns which data, classifying data or personal data, setting retention or deletion rules, tracing where data is copied or derived, designing data security or residency, or when several systems write the same data and nobody knows which one is right.
---

# Data architecture

Source: TOGAF Standard, 10th Edition (The Open Group, 2022), Phase C data architecture and its catalogs, matrices, and diagrams; the EU General Data Protection Regulation (GDPR) for personal data. Check the current edition and the applicable law before you cite them.

Every data entity has one owner, one classification, one retention rule, and a known path through the systems. Schema and migration design are out of scope here.

## Process

1. **Catalog the entities.** One row per business entity: "customer", "order", "invoice", not tables.
2. **Build the application/data matrix.** Applications by entities, each cell C (create), R (read), U (update), D (delete). Mark the system of record for each entity.
3. **Trace the lifecycle** of each entity: created where, changed where, copied where, archived when, deleted how.
4. **Trace lineage** for derived data (reports, analytics, search indexes, machine-learning features): source entities and the job that derives them.
5. **Set controls** per classification: encryption at rest and in transit, access, masking outside production, logging of access.
6. **List findings** against the rules below.

## The catalog

| Field | Content |
| --- | --- |
| Entity | Name as in the glossary |
| Definition | One sentence |
| System of record | The one system whose copy is right |
| Steward | The person who decides about this data |
| Classification | `public`, `internal`, `confidential`, `personal`, or `special-category personal` (GDPR Article 9) |
| Retention | How long, and the legal or business reason |
| Location | Where it is stored, including region and provider |
| Deletion | How a record is deleted, including from copies and backups |

## Rules

- One system of record per entity. Two systems that create or update the same entity without a defined sync is a finding.
- Names match the glossary. An entity called differently in two systems is a finding.
- Retention without a reason is a finding. Keeping data "just in case" is not a reason.
- Personal data has a deletion path that reaches every copy, so a request for erasure (GDPR Article 17) can be carried out.
- Personal data in a test or development environment, unmasked, is a finding.
- Classification drives where data may live. Read residency and sovereignty requirements from the docs; a missing one is an open question.
- Exchanges of data with other systems are listed in the interoperability map in the docs, with the classification from this catalog.

## Output

1. The entity catalog.
2. The application/data matrix.
3. Lineage for derived data.
4. Findings, each with the entity, the rule, and the fix.
