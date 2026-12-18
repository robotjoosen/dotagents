---
name: capability-mapping
description: Use when mapping what an organisation does in business terms, aligning an application portfolio or IT investment with the business, deciding where to invest, consolidate, replace, or outsource, scoping a transformation, or explaining an application landscape to business stakeholders.
---

# Capability mapping

Source: TOGAF Standard, 10th Edition (The Open Group, 2022), Phase B business architecture and the TOGAF Series Guides on business capabilities and value streams. Check the current editions before you cite them.

A capability map shows what the organisation does, independent of how, by whom, or with which system. It stays stable while organisations, processes, and systems change, so it is the common ground for investment decisions.

## Process

1. **List capabilities** in up to three levels. Level 1 has roughly 8 to 15 capabilities for the whole organisation; break one down only where a decision needs the detail.
2. **Define each** in one sentence, with the business object it acts on.
3. **Map applications to capabilities** in a matrix: applications by capabilities, each cell the application's role (`primary`, `supporting`).
4. **Assess each capability** on two scales from 1 to 5: strategic importance and current performance (how well it is done and supported).
5. **Draw the heat map** from the assessment and read the findings below.
6. **Map value streams** where the scope is a customer journey: the stages that deliver value to one stakeholder, and the capabilities each stage uses.

## Rules

- A capability is a noun phrase for what is done: "Invoice management", "Customer onboarding". It is not a department, a process step, a project, or a product name.
- Names and business objects match the glossary.
- One capability appears once on the map. A capability under two parents is a modelling error.
- Score importance and performance with business stakeholders, not alone. Write down who scored and when.
- Do not model capabilities nobody will make a decision about.

## Reading the map

| Finding | Suggests |
| --- | --- |
| High importance, low performance | Invest |
| Several primary applications for one capability | Consolidate |
| Low importance, high cost | Simplify, buy, or outsource |
| A capability with no application where one is expected | A gap for the roadmap |
| An application supporting no capability | Retire, or a capability is missing from the map |

## Output

1. The capability map with definitions.
2. The application/capability matrix.
3. The heat map, with who scored it and when.
4. Findings and the suggested action for each.
