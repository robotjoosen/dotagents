---
name: transition-roadmap
description: Use when planning how to get from the current architecture to a target architecture, migrating or replacing a system in steps, doing a gap analysis between baseline and target, ordering a large change into releases, or when a migration plan has a big-bang cutover or half-migrated states.
---

# Transition roadmap

Source: TOGAF Standard, 10th Edition (The Open Group, 2022), Phase E (Opportunities and Solutions), Phase F (Migration Planning), and the gap analysis and migration planning techniques. Check the current edition before you cite it.

A roadmap is a sequence of transition states. Each state ships, runs, and delivers value on its own, so the work can stop after any state and leave a working system.

## Process

1. **Describe baseline and target** per building block: deployable units, data stores, integrations, platforms. Read the baseline from the technology inventory, connections, and topology map in the docs, and the target from the technology preferences (the `preferred` product per block, with `contain` and `retire` as what leaves) and the target design and architecture diagrams in the docs. What the docs do not have is described from the running system and recorded as an open question.
2. **Gap analysis.** A matrix with baseline building blocks as rows and target building blocks as columns, plus a row `new` and a column `eliminated`. Each baseline block is kept, changed into a target block, or eliminated. An eliminated block is either intended or an accidental omission: find out which. Each block in the `new` row is a gap to fill.
3. **Implementation factors.** List what limits the plan: risks, dependencies, team capacity, contracts, freeze periods, data volumes. For each, write the deduction: what it means for the plan.
4. **Work packages.** Group the gaps into work packages. Table: gap, solution, dependencies.
5. **Transition states.** Cut the work packages into states. Table: building blocks as rows, states as columns, each cell the block's state in that step (`baseline`, `both`, `target`, `gone`).
6. **Order** by value and risk: dependencies first, then high value with low risk, then high value with high risk. Low value with high risk is challenged or dropped.
7. **Hand off.** Each work package becomes one or more tickets.

## Rules

- Every state is shippable and operable. A state that only works once the next one lands is not a state; merge the two.
- Where old and new run together, both paths work and one is authoritative. Data moves in expand-then-contract steps.
- Every state has a rollback, or a written reason why it cannot be rolled back and what is done instead.
- No big-bang cutover unless the gap analysis shows no smaller step is possible, and the reason is written down.
- A changed target is a design change: it goes through review again before the roadmap changes.
- The roadmap is dated, and it is reviewed when an implementation factor changes.

## Output

1. Baseline and target, per building block.
2. The gap matrix and the gaps.
3. Implementation factors and deductions.
4. Work packages, with gaps, solutions, and dependencies.
5. The state table, in order, with the value, risk, and rollback of each state.
