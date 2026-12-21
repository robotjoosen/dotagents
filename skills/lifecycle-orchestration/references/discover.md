# Discover: understand the problem

**Input:** a request, idea or need.

**Skills, in order:**

1. `deep-dive`, only when the subject itself is unfamiliar to the team.
2. `product-discovery`. Always, unless the input already holds a problem statement with evidence and a measurable outcome.
3. `domain-glossary`, when the problem brings domain terms the glossary lacks, or the docs or stakeholders use two words for one thing.
4. `requirement-catalog`, when stakeholders, regulations, or business rules set requirements beyond the outcome itself.
5. `capability-mapping`, only when the work changes which applications support the organisation (replace, consolidate, retire, invest).
6. `technology-inventory`, when the work changes, replaces or migrates something that already runs: what runs and how it connects, from the code and configuration, and the preferred technology from the decisions in the docs. This is the baseline a migration starts from.
7. `decision-report`, when a customer or stakeholder outside the team signs off the output.

**Output:** the problem statement, the desired outcome and its measure, out of scope; the glossary and the requirement catalog with its decision tables when made; the capability map when made; the technology inventory, connections, topology map and preferences when made.

**Done when:**

- The problem statement names who has the problem and what it costs them.
- The desired outcome has a measure.
- Out of scope is written down.
- When made: `check_glossary.py` from `domain-glossary` and `check_requirements.py` from `requirement-catalog` pass on `docs/`.
- Every inventory and connections row names its evidence, and every preference names the decision behind it.
- Every open question is in the open questions or `gates.md`.
- The problem statement, outcome, out of scope and, when made, the inventory and preferences are committed in `docs/` and accepted.
