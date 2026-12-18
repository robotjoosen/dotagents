---
name: technology-inventory
description: Use when recording which technologies a project or estate runs today and where, drawing its technology topology, setting its preferred, allowed, contained or retired technology per building block, or preparing the baseline and target of a migration from what actually runs.
---

# Technology inventory

Source: TOGAF Standard, 10th Edition (The Open Group, 2022): the technology portfolio and the baseline and target technology architecture. Check the current edition before you cite it.

The inventory records what runs, where, and what connects to what. The preferences record what the project wants to run. Both are opinionated and belong to the project. Facts about a product (lifecycle status, dates, licence) stay in the technology catalog the docs point to, by default https://github.com/robotjoosen/technology-catalog: a row here names the catalog `product` and the catalog commit it was read at, and never copies its facts.

## Files

Tab-separated, in the project's docs: one header row, no tab or line break in a field, dates `YYYY-MM-DD`, an unknown value empty. At level 2 and up the paths are below; at level 1 the files sit next to `docs/README.md`.

`docs/context/inventory.tsv`: one row per product per system.

| Column | Content |
| --- | --- |
| `system` | The system or deployable unit that runs it: "shop", "billing api" |
| `building_block` | The catalog's block name: "relational database" |
| `product` | The catalog `product`, exactly: "PostgreSQL 16" |
| `version` | The exact version running: "16.4" |
| `evidence` | Where it was read: lock file, manifest, container image, or infrastructure code path. Never the docs |
| `catalog_commit` | The catalog commit the row was matched at |
| `checked` | Date the row was last read from its evidence |

`docs/context/connections.tsv`: one row per connection between systems: `from`, `to` (both a `system` in the inventory), `via` (protocol or product: "HTTPS", "AMQP", "SQL"), `evidence`, `checked`.

`docs/standards/preferences.tsv`: one row per product the project has a standing on.

| Column | Content |
| --- | --- |
| `building_block` | The catalog's block name |
| `product` | The catalog `product` |
| `standing` | `preferred`, `allowed`, `contain`, or `retire` (below) |
| `reason` | Why, in one line |
| `decision` | Link to the decision or principle in the docs that sets it |
| `date` | Date the standing was set |

| Standing | Means |
| --- | --- |
| `preferred` | The default for new work in this block |
| `allowed` | May be used when the preferred one does not fit; the decision says why |
| `contain` | Stays where it runs; no new use |
| `retire` | Is to be removed; its replacement is the block's `preferred` |

`docs/context/topology.md`: the topology map, a Mermaid diagram generated from the inventory and connections, with front matter and a link to both files. Nodes are systems labelled with their products; edges are connections labelled `via`.

## Process

A question about what runs or what connects is answered from the evidence and the existing files, in the reply; files are written or changed only when the request is to record, update, or check the inventory or the preferences.

1. Read `docs/README.md` for the level and layout, then the existing inventory, connections, preferences, principles, and decisions.
2. Clone the catalog next to the project (`gh repo clone robotjoosen/technology-catalog ../technology-catalog`) and record its commit (`git -C ../technology-catalog rev-parse HEAD`).
3. Read what runs from the evidence: lock files, manifests, container images, infrastructure code, and connection settings (URLs, queues, connection strings). Write one inventory row per product per system and one connections row per connection. A product with no catalog row keeps its name as the publisher gives it and is proposed to the catalog as a pull request.
4. Write the preferences from the decisions and principles in the docs. A standing with no decision behind it is an open question, not a row. Only a human sets or changes a standing, and a change is a decision recorded the way the docs record decisions.
5. Check, list the findings, and draw the map, from the project root, with `check.py` from this skill's `scripts` folder:

   ```sh
   python3 <skill>/scripts/check.py docs --catalog ../technology-catalog --mermaid
   ```

   Paste the Mermaid output into `docs/context/topology.md`. `python3 scripts/check.py --selftest` tests the script.

## Rules

- Every inventory and connections row has evidence; a row taken from the docs or from memory is not a row.
- One fact, one place: catalog facts stay in the catalog, a standing's reason stays in its decision, the files here link to both.
- A `retire` or `contain` standing never deletes an inventory row: the inventory says what runs, not what should.
- A row not checked against its evidence for 12 months is stale: read it again before relying on it.
- Invalid: a missing column, a field count that differs from the header, a date not in `YYYY-MM-DD`, a standing not in its table, an empty `product`, `evidence`, `reason` or `decision`, or a connection to a system not in the inventory.

## Findings

The check lists these; each one the docs do not already answer becomes an open question:

- an inventory product with no catalog row;
- a product whose catalog status is `end-of-life` or `discontinued`, or whose `eol_date` is within 12 months;
- a product in use whose standing is `contain` or `retire`;
- a building block in use with no `preferred` product;
- a `preferred` product not in use.

## Output

1. `inventory.tsv`, `connections.tsv`, `preferences.tsv`, and `topology.md`, in the docs.
2. The findings, as open questions in the docs.
3. The gap between baseline and target, per building block, in `docs/context/topology.md` below the map:

   | Building block | In use (system: product version) | Preferred | Gap |
   | --- | --- | --- | --- |
   | | | | `none`, `replace`, `upgrade`, `introduce`, or `remove` |

4. Proposed catalog rows for products the catalog lacks, as a pull request to the catalog repository.
