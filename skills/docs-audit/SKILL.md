---
name: docs-audit
description: Use when auditing a docs/ directory, checking documentation against the code, finding stale specs, broken references, or unfollowed decisions, or when a body of work closes.
---

# Docs audit

Look for drift. Run on request and when a body of work closes. At level 3, run it quarterly and after any change of stack, tracker, or roles.

Read the documentation level first, from `level: 1 | 2 | 3` in the front matter of `docs/README.md` (assume 2 if missing, and say so). Level 1 is `docs/README.md` with fixed sections; level 2 adds area folders with front matter and an `index.md` per folder; level 3 adds status and owner, ADRs for every decision, and full specs. Check what the level asks for, and no more. A check above the project's level is not a finding:

| Level | Checks to run |
| --- | --- |
| 1 | Dead links, glossary use, vision still true |
| 2 | Level 1, plus Structure, References, duplicated facts, and spec drift |
| 3 | Every check below, including Authority, Coverage, and the mechanical checks in CI |

The checks, in this order:

- **Structure.** Every document is in the right area, has front matter, and is in its folder's index. No orphans, no empty folders. The structure matches the level's promotable shape: at level 1, only the fixed headings; at higher levels, area folders under `docs/` (context, domain, governance, standards, specs).
- **References.** Every referenced path exists. References point only toward higher authority, with no peer references and no cycles. Facts are not stated in two places.
- **Consistency.** Terms match the glossary. No two documents disagree.
- **Authority.** Nothing lower in the hierarchy contradicts something higher.
- **Freshness.** Specs whose behavior the code no longer matches. Accepted ADRs no one follows. Open questions that are answered by now, or items listed as pending that are done.
- **Testability.** Acceptance criteria that cannot be checked, criteria without a scenario, scenarios without a tag.
- **Coverage.** Domain concepts and features in the code that no document explains.

## Drift comparisons

Compare these pairs and fix the stale side:

| Drift | Compare |
| --- | --- |
| Reading order out of date | The order in `docs/README.md` against the files that exist |
| Layout out of date | The layout in `docs/README.md` against the folders and files |
| Duplicated facts disagree | Ownership document against CODEOWNERS, if the repo has one |
| Standard not enforced | Each "enforced by" in a standard against the CI config |
| Spec and code disagree | Acceptance criteria and scenarios against the tests and behavior |
| Decision not followed | Accepted ADRs against the code |
| Names drifted | Glossary terms against names in code, tests, and tickets |
| Open questions stale | Open questions against what the docs now answer |
| Contract and code disagree | Every route the code serves against the OpenAPI document: missing endpoints, methods, statuses or fields, in both directions |
| Contract not used by tests | Each contract document against the tests that load it; a contract no test loads is unverified |
| Contract and test doubles disagree | Contracts in `docs/specs/contracts/` against the stubs and fakes the tests use |
| Standards version out of date | The recorded version of each external standard against its current release |
| Definition of done not enforced | Each item in the definition of done against the CI config (for example e2e jobs) |

From level 2, check front matter, indexes and reserved names with the `okf-bundle` skill's checker (`--keys` as `docs-levels` sets them). At level 3, the mechanical checks (every path exists, no reference cycle, front matter and indexes complete, no reserved names, every criterion tagged) should run in CI as a required check. Propose the script and the CI step to the human; do not add them yourself, because they live outside `docs/`.

## Findings

Rank findings:

- **Blocker** — wrong or missing references, contradictions, the hierarchy of authority violated.
- **Major** — stale: spec and code disagree, done work still listed, a contract no test loads.
- **Minor** — rule violations: reference direction, missing front matter or index entry.
- **Nit** — cosmetic, typos.

Each finding gets: location, what is wrong, evidence (file and line, or the command you ran), and the proposed fix. Fix Nit and mechanical findings directly. Everything involving meaning goes to the human. Never fix drift silently or bundle it into an unrelated change.
