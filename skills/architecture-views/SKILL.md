---
name: architecture-views
description: Use when deciding which architecture diagrams or documents a project needs, drawing or reviewing an architecture diagram, preparing the architecture for a specific audience such as a client, developers, operations, security, or an auditor, or when diagrams exist that nobody reads or that contradict each other.
---

# Architecture views

Source: TOGAF Standard, 10th Edition (The Open Group, 2022), stakeholder management and the architecture content framework (catalogs, matrices, diagrams); ISO/IEC/IEEE 42010:2022 for viewpoints; the C4 model (https://c4model.com). Check that these editions are still current before you cite them.

A view answers one stakeholder's question. A diagram drawn for no one is cost without use.

## Process

1. **List stakeholders and concerns.** One row per stakeholder: who they are, the question they need answered, and the decision they make with the answer. Write the concern as a question.
2. **Pick one view per concern** from the table below. Several concerns may share a view; a concern with no view is a gap.
3. **Check what exists.** Mark each view `exists`, `stale` (contradicts the code, the ADRs, or another view), or `missing`.
4. **Draw or fix** the missing and stale views. Views live where `docs/README.md` puts them.

## Viewpoints

| Concern (question) | View | Notation |
| --- | --- | --- |
| What does the system do, and who and what uses it? | System context | C4 level 1 |
| Which deployable units are there, and how do they talk? | Containers | C4 level 2 |
| Inside one unit, which modules own what? | Components | C4 level 3, only for units that are hard to change |
| Which application creates, reads, or owns which data? | Application/data matrix | Table: applications by data entities, cells C/R/U/D/owner |
| Who calls whom, synchronously or not, in what order? | Dynamic view | C4 dynamic or sequence diagram |
| Where does it run: zones, regions, networks? | Deployment | C4 deployment |
| Where are the trust boundaries and what crosses them? | Security view | Data flow diagram with trust boundaries |
| Which technologies are used, and where is each in its lifecycle? | Technology portfolio | Table against the stack record and the technology catalog the docs point to (default: https://github.com/robotjoosen/technology-catalog) |
| Which systems outside ours exchange data with us? | Interoperability | The interoperability map in the docs |
| What changes between today and the target? | Transition | Before and after of the same view, with the difference marked |

## Rules

- One view, one concern. A view that tries to answer three questions answers none.
- Every view states its audience, the concern it answers, its scope, the date, and the ADRs it reflects.
- Every element has the same name on every view and in the glossary. A unit named differently on two views is a finding.
- Label every arrow with what flows (data, event, protocol). An unlabeled arrow means "related somehow".
- Add a legend only when an encoding (color, line style, shape) carries meaning.
- Keep diagrams as text in the repository (Structurizr DSL, Mermaid, PlantUML) so they show in diffs and reviews. A picture with no source is replaced, not edited.
- Draw only the views some stakeholder needs. Skip C4 level 4 (code); the code is the view.

## Output

1. The stakeholder table: stakeholder, concern, decision, view.
2. The view list: view, audience, status (`exists`, `stale`, `missing`), and the fix.
3. The new or corrected diagrams.
