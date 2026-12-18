# technology-inventory skill: design

## Intent

The neutral technology catalog (https://github.com/robotjoosen/technology-catalog) is the fact base for research, quick selection and defaults. Projects also need an opinionated record of what they run and what they prefer, as the baseline for a migration and the input to a realistic migration proposal.

## Goals

- A new skill, `technology-inventory`, that creates and checks, in the project's docs:
  - an inventory of the current stack, with evidence;
  - a topology map of where each product runs and what connects to what;
  - the project's preferred technology per building block, with a reason and the decision behind it.
- Findings from inventory against preferences and catalog: the baseline-to-target gap.

## Non-goals

- No facts copied from the catalog (dates, licence, status): rows name the catalog `product` and the catalog commit.
- No preferences in the shared catalog; it stays neutral.
- The migration plan itself stays with the transition roadmap.

## Approaches

1. Own skill, files in the project's docs using the tech-cat structure. **Picked**: keeps preferences out of the neutral catalog and keeps a standing baseline.
2. Extend transition-roadmap: rebuilds the inventory per migration, no standing preference record.
3. Two skills (inventory, preferences): same structure and checks, always used together.

Separate repo rejected by the user: the inventory and preferences are part of the docs.

## Decided

- Format: TSV, like the catalog (user: OKF markdown is too limiting here). One header row, no tab or line break in a field, dates `YYYY-MM-DD`.
- `inventory.tsv`: `system`, `building_block`, `product` (catalog product exactly), `version` (exact version in use), `evidence` (lock file, manifest, image or IaC path; never the docs), `catalog_commit`, `checked`.
- `connections.tsv`: `from`, `to` (systems), `via` (protocol or product), `evidence`, `checked`.
- Topology map: Mermaid, generated from `inventory.tsv` and `connections.tsv`; every node and edge traces to a row.
- `preferences.tsv`: `building_block`, `product`, `standing` (`preferred`, `allowed`, `contain`, `retire`), `reason`, `decision` (link to the ADR or principle), `date`.
- Findings: inventory row without catalog row; status `end-of-life`/`discontinued` or `eol_date` within 12 months; product in use that is `contain` or `retire`; block without `preferred`; `preferred` product not in use. Each becomes an open question in the docs.
- transition-roadmap step 1 reads baseline from the inventory and target from the preferences.
- stack-selection reads the preferences: `retire` screened out, `preferred` scored as lower switching cost, never an automatic winner.

## Calls made (builder)

- Paths: `docs/context/inventory.tsv`, `docs/context/connections.tsv`, `docs/context/topology.md` (OKF doc holding the Mermaid map and linking the TSVs), `docs/standards/preferences.tsv`. At level 1: next to `docs/README.md`.
- A `scripts/check.py` in the skill validates the three files, writes the findings against a catalog clone, and prints the Mermaid map, with a self-test.
- Skill text follows the docs-first rule: names docs, not other skills.
- After building: old-vs-new benchmark of transition-roadmap and stack-selection, and a benchmark of the new skill.
