# technology-inventory Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** A `technology-inventory` skill that writes and checks a project's inventory, connections, topology map and preferences as TSV in its docs, and two existing skills that read them.

**Architecture:** `skills/technology-inventory/SKILL.md` holds the format and process; `skills/technology-inventory/scripts/check.py` validates the TSVs, reports findings against a technology-catalog clone, and prints the Mermaid topology. transition-roadmap and stack-selection get one-line changes to read the new docs.

**Tech Stack:** Python 3 standard library only; Markdown skills.

**Spec:** `docs/superpowers/specs/2026-12-18-technology-inventory-design.md`

## Global Constraints

- TSV: one header row, no tab or line break in a field, dates `YYYY-MM-DD`.
- `inventory.tsv`: `system, building_block, product, version, evidence, catalog_commit, checked`.
- `connections.tsv`: `from, to, via, evidence, checked`.
- `preferences.tsv`: `building_block, product, standing, reason, decision, date`; standing in `preferred, allowed, contain, retire`.
- No catalog facts copied into these files; `product` matches a catalog `product` exactly.
- Skill text is docs-first: names docs to read and write, never other skills (except the catalog repo URL).
- Script follows `skills/okf-bundle/scripts/check_okf.py`: argparse, `--selftest` with asserts in a temp dir, exit 1 on errors.

## Review Focus

- A `connections.tsv` row naming a system not in `inventory.tsv`: an error, not a dangling Mermaid node.
- A system name with spaces or punctuation: Mermaid node id must still be valid (slug id, original name as label).
- An inventory `product` that the catalog lacks: a finding, not a crash.
- Catalog row with empty `eol_date`: no EOL finding, no crash.
- A level 1 project (TSVs next to `docs/README.md`): files found there.

---

### Task 1: check.py

**Files:**
- Create: `skills/technology-inventory/scripts/check.py`

**Interfaces:**
- Produces: CLI `python3 check.py DOCS [--catalog CLONE] [--mermaid] [--today YYYY-MM-DD] [--selftest]`.
  - `find(docs: Path, name: str) -> Path | None`: looks in `docs/context/` (inventory, connections), `docs/standards/` (preferences), then `docs/`.
  - `read_tsv(path, columns) -> (rows: list[dict], errors: list[str])`
  - `validate(inv, conns, prefs) -> list[str]` errors: bad columns, bad standing, bad date, empty `product`/`evidence`, connection endpoint not an inventory `system`.
  - `findings(inv, prefs, catalog: list[dict], today) -> list[str]`: no catalog row; status `end-of-life`/`discontinued`; `eol_date` within 365 days; in use with standing `contain`/`retire`; block in inventory with no `preferred`; `preferred` product not in use.
  - `mermaid(inv, conns) -> str`: `flowchart LR`, one node per system (slug id, label = system + its products), one edge per connection labelled `via`.

- [ ] **Step 1: Write `selftest()`** building a temp docs dir (level 2 paths) plus a temp catalog with:
  - inventory: `shop` uses `PostgreSQL 13` (catalog status `end-of-life`), `Laravel 9` (not in catalog), `PHP 8.3` with `eol_date` within a year of `--today 2026-12-18`; `billing api` uses `PostgreSQL 17` (empty `eol_date`).
  - connections: `shop -> billing api via HTTPS`, and one bad row `shop -> ghost`.
  - preferences: `PostgreSQL 17 preferred`, `PostgreSQL 13 retire`, `Redis 8 preferred`, one row with standing `banned`.
  - Asserts: errors name `ghost` and `banned`; findings name `Laravel 9` (no catalog row), `PostgreSQL 13` (end-of-life and retire), `PHP 8.3` (eol within a year), `Redis 8` (preferred, not in use), block `web framework` (no preferred); no finding for `PostgreSQL 17`; `mermaid()` contains `billing_api["billing api` and `shop -->|HTTPS| billing_api`; level 1 layout (files in `docs/`) is found by `find`.
- [ ] **Step 2:** `python3 skills/technology-inventory/scripts/check.py --selftest` → fails (functions missing).
- [ ] **Step 3:** Implement the functions above; catalog read from `CLONE/catalog.tsv` with `read_tsv`.
- [ ] **Step 4:** `--selftest` prints `selftest ok`, exit 0.
- [ ] **Step 5:** Commit `technology-inventory: check script`.

### Task 2: SKILL.md

**Files:**
- Create: `skills/technology-inventory/SKILL.md`

- [ ] **Step 1:** Write the skill, in the style of `skills/technology-catalog/SKILL.md`:
  - Frontmatter `name: technology-inventory`; description starts "Use when" and covers: recording the current stack, mapping where products run, setting preferred technology, preparing a migration baseline.
  - Sections: purpose (opinionated, project's own; facts stay in the catalog, default https://github.com/robotjoosen/technology-catalog); Files (the three TSVs with columns and paths, level 1 fallback; `topology.md` holding the Mermaid output and linking the TSVs); Standing table; Process (read evidence from lock files, manifests, images, IaC; match catalog rows at a recorded commit; write rows; run check; paste Mermaid into `topology.md`; findings to open questions); Rules (reason and decision on every preference; one fact one place; a changed preference is a decision); Output (files, topology, findings table, baseline-to-target gap: products in use marked `contain`/`retire`, `preferred` products not in use).
- [ ] **Step 2:** Run `python3 skills/skill-audit/scripts/check.py skills/technology-inventory` (or the audit check's actual CLI) → no errors.
- [ ] **Step 3:** Commit `technology-inventory: skill`.

### Task 3: readers

**Files:**
- Modify: `skills/transition-roadmap/SKILL.md` (Process step 1)
- Modify: `skills/stack-selection/SKILL.md` (Input paragraph, step 4, step 6)

- [ ] **Step 1:** transition-roadmap step 1: baseline is the inventory and topology in the docs; target is the preferences (`preferred` per block), plus any target design.
- [ ] **Step 2:** stack-selection: Input reads the preferences in the docs; step 4 screens out `retire`; step 6 counts `preferred` as lower switching cost, never as a must-have.
- [ ] **Step 3:** `git diff` shows only those lines; commit `transition-roadmap, stack-selection: read inventory and preferences`.

### Task 4: benchmark

- [ ] **Step 1:** Run the skill-benchmark skill: old vs new for transition-roadmap and stack-selection, and the new skill against no skill; a different model per run.
- [ ] **Step 2:** Report results; fix regressions before claiming done.
