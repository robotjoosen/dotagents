# Discovery

From a need to a problem worth solving. Run only the skills whose condition holds.

1. `deep-dive`, when the subject is unfamiliar to the team.
2. `product-discovery`, unless a problem statement with evidence and a measurable outcome exists.
3. `domain-glossary`, when terms are new or two words name one thing.
4. `requirement-catalog`, when stakeholders, regulations or business rules set requirements beyond the outcome.
5. `capability-mapping`, when the work changes which applications support the organisation.
6. `technology-inventory`, when the work replaces or migrates something that runs.
7. `decision-report`, when someone outside the team signs off.

**Done when:**

- The problem statement says who has the problem and what it costs them, the outcome has a measure, and out of scope is written.
- When made: `check_glossary.py` from `domain-glossary` and `check_requirements.py` from `requirement-catalog` pass on `docs/`.
- All of it is committed in `docs/` as `proposed`. When building follows, acceptance is asked with the tickets (tickets playbook); else ask now.

**Next:** design when there is a choice of shape, else `spec-writing` and then the tickets playbook.
