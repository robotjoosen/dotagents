---
name: stack-selection
description: Use when a project needs its language, framework, database, SaaS, PaaS, or self-hosted services chosen, usually after discovery and before building; when asked which technology, vendor, or hosting model fits a set of requirements; or when a stack was picked by habit or popularity and needs to be justified against alternatives.
---

# Stack selection

Sources: TOGAF Standard, 10th Edition (The Open Group, 2022), for building blocks; ISO/IEC 25010:2023, for quality characteristics as criteria; Daniel Kahneman, *Thinking, Fast and Slow* (2011), for anchoring and the availability bias that research must work against.

The stack is the foundation the project builds on: one product per building block, each chosen by research against the project's own requirements, with every alternative that was weighed and the reason it does not fit. A pick from memory or habit is not a selection.

## Input

The project's existing docs. Read `docs/README.md` first for the documentation level and the reading order, then read what the docs already hold: the problem statement, outcome and its measure, constraints, and out of scope; the principles; the data classification; decisions already made; the technology preferences and inventory; and the stack record with the technology catalog it points to; when the docs name none, the catalog is https://github.com/robotjoosen/technology-catalog. A document the docs do not have is not a reason to stop: note it as an open question and work from what exists. Without a problem statement and constraints, criteria cannot be set: interview the human for them first.

- One question per message. Wait for the answer before asking the next.
- Each question offers 2 to 4 suggested answers, each with what it would mean for the stack, and marks the one you expect. The human picks one or answers in their own words.
- Topics, in order, skipping what is already known: who uses it and how many; where it runs and who hosts it; the data, its volume and sensitivity; what it connects to; offline or real-time needs; the languages the team knows and how much it will operate; budget; what it must not do or become. A follow-up raised by an answer comes before the next topic.
- No product is named in a question or a suggestion.
- When the criteria can be set, restate the requirements as a short list and ask the human to confirm it before step 1.

## Process

1. **List the building blocks.** Product-neutral capabilities the project needs, such as "language", "web framework", "relational database", "identity provider", "job queue", "hosting". Each one traces to a line of the discovery output. A block nothing asks for is not on the list. Order them by the block dependencies in the technology catalog (`blocks.tsv`): a block is decided after the blocks it depends on, and a block the catalog does not list is proposed there.
2. **Set the criteria before naming any product.** Per block, from the constraints, the outcome, the data classification, and the principles: which are must-haves (pass or fail) and which are weighted (high, medium, low). Always weigh team capacity to operate it, cost at the expected scale, and how you would leave. Write the criteria down and do not change them after seeing candidates; a criterion found wrong later is fixed and every candidate rescored.
3. **Choose the hosting model per block:** SaaS, PaaS, or self-hosted, scored against the same criteria. The principles decide when they speak to it; otherwise data classification and sovereignty, the team's capacity to operate it, cost at scale, and exit cost. A sovereignty requirement or a cloud platform already decided in the docs is a must-have for every block it touches.
4. **Build the long list from research, not memory.** 5 to 8 candidates per block, from at least three kinds of source: the technology catalog the docs point to (every row for the block is on the list; a row that is `end-of-life` or `discontinued`, or a product the preferences mark `retire`, is screened out on that fact), vendor-neutral landscapes or radars for the block (CNCF landscape, ThoughtWorks Technology Radar, a maintained comparison), production experience reports (migrations, postmortems), and the constraints themselves (for example only EU providers). Include at least one candidate of another hosting model or licence model than the expected winner. Record the search queries and sources.
5. **Gather evidence per candidate from primary sources:** vendor documentation for limits, regions, pricing, and end of life; the repository for release cadence, maintainers, and open issues; the licence and its history (relicensing, single-vendor control); known incidents. Each fact carries its source and the date checked. A search result's summary is not the source: open the page itself for every fact that screens or scores a candidate. A fact read only in a summary is marked `(unverified)`; it may still score, but a pick that rests on it is `provisional` until the page is checked, and it names the facts to check. A fact without any source scores nothing.
6. **Screen, then score.** Drop each candidate that fails a must-have, naming the criterion and the evidence. Compatibility with the products already chosen for the blocks it depends on is a must-have: a `requires` or `supports` relation in the catalog (`relations.tsv`) passes it, a `requires` the chosen version does not meet fails it, and no relation at all is unknown: check the publisher's pages and propose the relation found. Score the rest against the weighted criteria: rate each criterion 1 to 3, multiply by its weight (high 3, medium 2, low 1), and show the ratings and the total per candidate, in chat as well as in documents. Switching cost from what the project or the organization already runs is one criterion, weighed on evidence like the others: the inventory says what runs, and a product with a `preferred` standing in the preferences rates 3 on switching cost; a standing is never a must-have.
7. **Check for bias before recommending.** When the top pick is also the most familiar or most popular option, name the evidence that puts it above the runner-up; if there is none, say the result is a tie. When every candidate on the shortlist comes from one source or one vendor, the long list was too narrow: widen it.
8. **Hand the shortlist to the human:** two or three candidates per block, the recommendation, and the default if no answer comes. Only the human accepts a selection; a default never does.

Research only the blocks that need it. A block the docs already decided keeps its decision unless the human reopens it, or its catalog row shows the product is `end-of-life`, `discontinued`, or reaches `eol_date` within 12 months: then say so and ask.

## Output

1. The building blocks, each with the discovery line it traces to.
2. The criteria per block: must-haves and weights.
3. The hosting model per block, with the reason.
4. Per block, the research table, with every candidate on the long list:

   | Candidate | Hosting | Status | Score | Reason | Evidence (source, date checked) |
   | --- | --- | --- | --- | --- | --- |
   | | | `recommended`, `runner-up`, `rejected`, or `screened out` | Rating per criterion and the weighted total, or `-` when screened out | The criterion that decides it, or the must-have it fails | |

5. The search queries and sources used, per block.
6. The stack record: per block, the product and version, its catalog row, and the catalog commit it was read at, marked `proposed` until the human accepts it.
7. One ADR draft per block that was researched, its alternatives copied from the research table with their reasons.
8. A catalog row for every researched candidate the catalog does not have, chosen or not, filled with the facts from step 5 and their sources, with its documented `requires` and `supports` relations, proposed as a pull request to the catalog repository. A row holds facts only: the choice and its reasons stay in the ADR.
9. Open questions for what the selection leaves undecided, such as the formatter, linter, and type checker per language, or the platform and landing zone.

Write these into the docs, following the layout `docs/README.md` describes: the ADR drafts with the decisions, the stack record with the standards, the open questions with the open questions.

## Rules

- No product is named before the criteria are written.
- Every rejected candidate names the criterion it fails or scores low on, with evidence. "Less popular" or "not what we use" is not a reason.
- Take versions, end-of-life dates, pricing, regions, and licences from the vendor's own pages, never from memory, and date each one.
- A selection that breaks a principle, or uses a product that is `end-of-life` or `discontinued`, is an exception, recorded the way the docs record decisions.
- Scaffolding the repository is not part of this skill.
