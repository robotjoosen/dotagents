---
name: docs-levels
description: Use when creating, restructuring, or adding to a docs/ directory, deciding how much documentation a project needs, or writing an ADR, spec, glossary entry, or open question in docs/.
---

# Docs levels and structure

Every fact lives in exactly one document; everything else names or links it. The level sets how much structure exists; the rules below hold at every level.

## Documentation levels

The amount of documentation scales with the project. The level is set in the front matter of `docs/README.md` as `level: 1 | 2 | 3`. Read it before doing anything else. The rules in this skill hold at every level; only the amount of structure changes.

| | **1 — Light** | **2 — Standard** | **3 — Full** |
| --- | --- | --- | --- |
| Fits | Prototypes, scripts, solo or tiny projects | Typical product with a small team | Large, long-lived, regulated, or multi-team systems |
| Layout | `docs/README.md` only, with the fixed sections Context, Domain, Decisions, Standards, Specs, Open questions (see [Promotion](#promotion)) | `docs/` with the area directories, one file per topic where it fits | Full structure with sub-directories and an ADR folder |
| Context | Vision and constraints, a few lines each | `context/vision.md` | `context/` with vision, users, stakeholders, constraints, external systems |
| Domain | Glossary section | `domain/GLOSSARY.md`, plus a model doc once there are 3+ concepts | Glossary, model, bounded contexts, key flows, invariants |
| Governance | Decisions log: one numbered line per decision, with date | ADRs for significant decisions only; `open-questions.md` | ADR for every decision, ownership, risks, definition of done, escalation rules, change process |
| Standards | Only what the team keeps getting wrong | `standards/` for engineering, API, and testing conventions | Full set, including security and documentation conventions |
| Specs | Acceptance criteria and named scenarios per feature in the section | `specs/<feature>/spec.md` for features and APIs that others depend on | Plus `scenarios.feature` per feature and `specs/contracts/`; every feature has a spec |
| Front matter | None | `type`, `title`, `description` | Plus `status` and `owner` |
| Folder index | None | `index.md` in every folder | Same |
| Audit | Dead links, glossary use, vision still true | Level 1, plus structure, references, duplication, and spec drift | Level 2, plus authority, testability, and coverage, with the mechanical checks (paths exist, no reference cycle, front matter and indexes complete, every criterion tagged) required in CI |
| Escalation | Vision and scope changes only | Plus standards and conflicting decisions | Plus changes to ownership, risks, definition of done, or the change process, and any conflict in the hierarchy of authority |

Rules for levels:

- Do the work the level asks for, and no more. At level 1, a new ADR file or a spec directory is padding.
- Write every document so it can be promoted: use the fixed level 1 headings, numbered decisions, numbered acceptance criteria, and named scenarios from day one.
- Never create structure above the current level. Never leave content below it: when a level 2 project has an unwritten ADR-worthy decision, that is a finding.
- If `level:` is missing, assume 2, say so in your reply, and ask the human to set it.
- The level can be changed only by a human ruling. Recommend a change when you see the signals: more contributors, external consumers of an API, compliance or audit needs, or repeated drift findings (raise); documents nobody reads or updates (lower).
- Record the current level and the ruling that set it in `docs/README.md` (level 1) or in an ADR (level 2 and up).
- An existing `GLOSSARY.md` at the repo root or ADRs in `docs/adr/` are the project's paths: keep them instead of `docs/domain/` and `docs/governance/decisions/`, and record the deviation in `docs/README.md`.

### Promotion

A level is a compressed or expanded view of the same structure. Promotion moves content to where it will live at the next level; it never renames, reinterprets, or rewrites it. To make that possible, the structure is fixed at every level:

- **Level 1 sections map to level 2 paths.** `docs/README.md` at level 1 uses exactly these headings, in this order. Do not invent others.

  | Level 1 section in `README.md` | Moves to at level 2 |
  | --- | --- |
  | `## Context` (vision, constraints) | `docs/context/vision.md` |
  | `## Domain` (glossary) | `docs/domain/GLOSSARY.md` |
  | `## Decisions` (numbered log) | `docs/governance/decisions/NNNN-slug.md` for significant ones; the rest stay in `docs/governance/decisions/index.md` as a log |
  | `## Standards` | `docs/standards/` (one file per topic once there are two or more) |
  | `## Specs` (one `### <feature>` each) | `docs/specs/<feature>/spec.md`, one per feature |
  | `## Open questions` | `docs/governance/open-questions.md` |

- **Level 2 paths are the level 3 paths.** A level 2 document stays at its path at level 3. Level 3 adds documents and splits large ones (for example `vision.md` gains `users.md` and `stakeholders.md`, and a `spec.md` moves its Gherkin to `scenarios.feature`); it does not move existing ones. A split leaves the original file as the overview and links to the new parts.
- **Identifiers are stable.** Decisions are numbered (`0001`, ...), acceptance criteria are `ORDER-001`, ... (`AC1`, ... in older specs), open questions are `G-001`, ..., and scenarios have unique names within a feature, all from the start. Those become the ADR number, the spec criteria, and the question ids at the next level, so existing references keep working.
- **Terms are stable.** A glossary term keeps its exact wording across levels.
- **Front matter is additive.** Promotion adds the fields the new level requires, filling `owner` from what you know and raising an open question for the rest. It never removes a field.

Promotion procedure:

1. Get the human's ruling on the new level.
2. List every document to create, split, or move, and every reference affected. Show the plan.
3. Move content verbatim into the new files. Leave a one-line pointer in the old place if anything outside `docs/` links to it, otherwise replace it with a reference.
4. Add the front matter and the folder `index.md` files, update `docs/README.md` (set `level:`), and record the level change as an ADR.
5. Run an audit at the new level and fix mechanical findings. Content the new level expects but you cannot write from what exists becomes an open question, not a placeholder.

Demotion is the same in reverse: merge verbatim into the level 1 headings, keep identifiers, leave pointers, and do not delete without a ruling.

## Areas of expertise

Each area has a directory under `docs/` at level 2 and up; at level 1 the areas are sections of `docs/README.md`. Create a directory when its first document is needed, not before. The table shows the shape at level 3. Scale it down per the levels above.

| Area | Directory | Holds | Answers |
| --- | --- | --- | --- |
| Context | `docs/context/` | Vision, goals, users, stakeholders, constraints, external systems | Why does this exist, and for whom? |
| Domain | `docs/domain/` | Domain model, ubiquitous language (`GLOSSARY.md`), bounded contexts, key flows, invariants | What are the things, and what rules do they obey? |
| Governance | `docs/governance/` | Decision records (ADRs), ownership, definition of done, escalation rules, risks, open questions, change process | Who decides, how, and what has been decided? |
| Standards | `docs/standards/` | Engineering, API, naming, testing, security, and documentation conventions, each naming the check that enforces it | How do we build things here? |
| Specs | `docs/specs/` | One folder per feature (`spec.md`, `scenarios.feature`), plus API contracts in `contracts/`, the requirement catalog `requirements.md`, and decision tables in `rules/` | What exactly should be true? |

At level 2 and up, `docs/README.md` is the map: the level, the layout, and the reading order for agents. Each folder's `index.md` lists its documents (see Front matter and folder index).

## Documents

### Front matter and folder index

From level 2 up, `docs/` is an OKF bundle: apply the `okf-bundle` skill for the front matter, reserved names, index format, and its checker. `docs/index.md` is the bundle root. This project adds two rules on top:

- Front matter holds these keys and no others (checker: `--keys type,title,description,level` at level 2, `--keys type,title,description,level,status,owner` at level 3):

  ```text
  ---
  type:        what kind of document it is (see below)
  title:       Short, specific title
  description: One sentence saying what the document is for
  status:      (level 3) draft | proposed | accepted | superseded | deprecated
  owner:       (level 3) who answers for it
  level:       (docs/README.md only) 1 | 2 | 3
  ---
  ```

- Every folder has an `index.md`. A new document is added to its folder's index in the same change.

Use a short `type` per kind of document, and reuse it: `Vision`, `Glossary`, `Domain Model`, `Decision`, `Standard`, `Feature Spec`, `Contract`, `Policy`, `Ownership`, `Open Questions`, `Reference`. A new type gets a short name, recorded in `docs/README.md`. Dates are not kept in front matter: they go stale, and git history has them.

### References

- A reference to another document is its full path from the repository root in backticks, for example `docs/domain/GLOSSARY.md`. Indexes use ordinary links.
- References run in one direction: toward higher authority (see below). A document references only documents of higher authority, never a peer, and the reference graph has no cycle.
- If two peer documents need the same fact, it lives in one place and the other states it by name.
- Reference only what the reader must open next. Name anything else without a path.
- Never cite or link something you did not read in this session.

### Hierarchy of authority

When documents conflict, the higher one wins, and the lower one is the one to fix:

1. Governance decisions (accepted ADRs and recorded human rulings)
2. Context (vision, constraints)
3. Domain
4. Standards
5. Specs
6. Code and tickets

A spec that contradicts the domain model is a spec bug. A domain model that contradicts the vision is an escalation to the human.

### Writing rules

- Write in short declarative sentences. Lead with the conclusion. Context rules are short and rule-shaped; rationale lives in ADRs, not in the rules.
- The vision is product only, never workflow.
- Use well-documented notations where they fit: Gherkin for behavior, OpenAPI or AsyncAPI for APIs, C4 or Mermaid for architecture, tables or state diagrams for data and state.
- Every acceptance criterion has an id and a check in the format of the `spec-writing` skill (`ORDER-001`), is independently testable, and observable. "It works" is not a criterion. Every criterion of type `test` is covered by at least one scenario tagged `@ORDER-001`, and every scenario has at least one tag. Scenario names are unique within a feature, so tests can carry the same name.
- Payloads live in `docs/specs/contracts/`. Specs reference them; they do not restate them.
- Every standard names the check that enforces it, or says it has none yet.
- Use the vocabulary in `docs/domain/GLOSSARY.md` and nothing else. A new term is added to the glossary in the same change that introduces it. The glossary's table format and its lint for avoided words belong to the `domain-glossary` skill.
- Decisions are ADRs in `docs/governance/decisions/NNNN-slug.md` with: status, date, context, decision, consequences. An accepted ADR is immutable except its status line. A change of mind is a new ADR that supersedes the old one, and the old one's status becomes `superseded by NNNN`. Exception: when the project records that decisions may be edited in place (common during a proof of concept or prototype), edit the ADR itself, including accepted ones, and add a dated line to it saying what changed. Make the edit; do not only report that it should be made. Before recording an ADR rule, ask which applies if `docs/README.md` does not say. At level 1 a decision is one numbered line in the log; at level 2 only significant decisions get an ADR.
- Document templates live in this skill and in the documents' own conventions, never as example content in `docs/`. Do not leave a document holding placeholder text.

### Open questions

Anything you cannot determine becomes an open question in `docs/governance/open-questions.md` (the `## Open questions` section at level 1). Keep the history: a resolved question stays, with its resolution.

```text
## G-001 <short title>
- Area:       context | domain | governance | standards | specs
- Target:     the document or section it will fill
- Question:   what a human must answer
- Evidence:   what was found, with paths; or "none"
- Default:    what you will do if there is no answer
- Priority:   high | medium | low
- Status:     open | resolved | deferred | wontfix
```

Priority is high when agents would likely break an invariant or a convention without the answer (domain rules, architecture boundaries, security); low for nice-to-have documentation. A resolved, deferred, or wontfix entry gets a `Resolution:` line with a one-line reason and the date.

### Exceptions

A decision that knowingly breaks a principle, an accepted ADR, a technology standard, or a threat mitigation is recorded as an exception, in `docs/governance/exceptions.md` (at level 1, a numbered line in `## Decisions`). Exceptions expire: an open exception past its expiry is a finding.

```text
## EX-001 <short title>
- Breaks:     the principle id, ADR number, standard entry, or threat id
- Reason:     why the rule cannot hold here
- Owner:      who answers for it
- Expires:    a date; "never" is not an expiry
- Exit:       what ends it (a ticket, a migration, a changed rule)
- Status:     open | closed
```
