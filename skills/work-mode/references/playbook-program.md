# Program

Several tickets, or workers side by side. The coordinator plans, reviews and verifies; it does not write product code.

1. Every ticket is accepted and `ready` first: tickets playbook. A ticket still waiting for its yes is not dispatched; the others go on.
2. `program-ledger`: state directory, briefs, unit states, verdicts and drain. It owns those rules. Units land on an integration branch for this program, which needs no yes; merging that branch to a shared one does.
3. Name before you fan out: what must land first, which units touch disjoint files, what is shared. Split what is shared before you order it.
4. Each brief names the playbook of its kind (feature, bug fix, refactoring) and the principles that apply, by full path.
5. `ticket-verification` per unit, on a different model than its worker, against the sources at a named commit. Load criteria need the run from `test-strategy`.
6. `architecture-compliance-review`, when accepted ADRs apply and all units in scope are verified.

| A finding | Goes to |
| --- | --- |
| The code is wrong | A new fix unit |
| A source is wrong or silent | The playbook that wrote it: discovery or design. Its tickets go back to `draft` |
| Two failed rounds on one design | Design playbook |

**Done when:** `check_ledger.py` passes, every unit in scope is `landed` on the integration branch, the whole is verified there at its head SHA, and the human is asked to merge it. The request lists the `proposed` lines that filled small gaps.
