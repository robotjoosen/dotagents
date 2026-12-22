---
name: requirement-catalog
description: Use when writing or changing business or stakeholder requirements, business rules, or decision tables, or tracing requirements to spec criteria. Not for feature specs or tickets.
---

# Requirement catalog

Sources: ISO/IEC/IEEE 29148:2018, for the qualities of a good requirement; Alistair Mavin and others, "EARS: The Easy Approach to Requirements Syntax" (RE'09, 2009), for sentence patterns; OMG Decision Model and Notation (DMN) 1.5, for decision tables and the unique hit policy. Check the current versions before you cite them.

The catalog says what the business needs, in its own words, before anyone designs. Each requirement is one numbered sentence that a spec criterion can later cite. It does not describe the solution: behavior, APIs, and acceptance criteria belong in the feature specs.

## Input

The problem statement, outcome, stakeholders and their concerns, and constraints from discovery. Without a confirmed problem statement, find the problem first. Read the glossary in the docs: requirements use its terms.

## The catalog

At docs level 2 and 3, `docs/specs/requirements.md`; at level 1, a `### Requirements` part under `## Specs` in `docs/README.md`. One table, these columns, in this order:

| id | requirement | why | source | priority |
| --- | --- | --- | --- | --- |
| BR1 | When an order is paid, the shop shall send it to the warehouse within 15 minutes. | Outcome: staff stop retyping orders | Warehouse lead, interview 2026-11-02 | must |

- **id:** `BR1`, `BR2`, ... Stable: a dropped requirement keeps its row as `won't`, so its id is never reused.
- **requirement:** one sentence, one need. Use an EARS pattern where it fits: "The system shall ..." (always), "When <trigger>, ..." (event), "While <state>, ..." (state), "If <unwanted condition>, then ..." (unwanted behavior), "Where <feature is present>, ..." (optional). Business requirements may name the business as the actor.
- **why:** the outcome or stakeholder concern it serves. A requirement that serves none is a finding.
- **source:** who asked, and where it was heard or written: an interview, a regulation and its article, a contract clause.
- **priority:** `must`, `should`, `could`, or `won't` (MoSCoW). `won't` records what is deliberately left out.

## Business rules

A rule with more than one branch (pricing, eligibility, routing, approval) is a decision table, in `docs/specs/rules/<rule>.md`, linked from its requirement. Conditions are `when` columns that list their values in the header; outcomes are `then` columns; `-` means any value. Every combination of values matches exactly one row.

| when customer: new, returning | when total: < 100, >= 100 | then discount |
| --- | --- | --- |
| new | < 100 | 0% |
| new | >= 100 | 5% |
| returning | - | 10% |

The table becomes a table-driven test whose name contains the rule's file name.

## Tracing

The catalog does not link down to specs. A spec criterion cites the requirement it serves: `ORDER-001 (BR1): ...`. A criterion that serves no business requirement (a technical one) cites none. This keeps the catalog unchanged once it is accepted, while specs are written later.

## Check

From the project root:

```sh
python3 <this skill>/scripts/check_requirements.py docs            # while writing the catalog
python3 <this skill>/scripts/check_requirements.py docs --traced   # once specs exist
```

It checks ids, filled cells, priorities, that every `BR` a spec cites exists, every decision table for gaps, overlaps and unlisted values, and with `--traced` that every `must` and `should` is cited by a spec criterion. It warns on unbounded words ("fast", "user-friendly", "etc.") and on two "shall"s in one sentence. With `--tests <dir>`, every rule file must be named in a test. `--selftest` tests the script. Fix every error; read every warning.

What the script cannot judge is yours: is the requirement free of a solution ("store it in Postgres" is a design choice), feasible, consistent with the others, and confirmed by its source? A question you cannot answer is an open question, with the options and the default you would take; never guess a requirement into the catalog.

## Output

1. The catalog, and the decision tables.
2. The checker's last line.
3. Requirements whose source has not confirmed them, and open questions.
