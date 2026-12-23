# Tickets

Cuts documents into work. It decides nothing new.

1. `ticket-writing`: one ticket per work package or fix, else per outcome. Link sources by their ids, do not restate them.
2. `ticket-hardening` on every ticket. A source that is wrong or silent is a parked question for the design playbook, and that ticket is `blocked`. The others go on.

**Done when:**

- `check_tickets.py` from `ticket-writing` passes on the ticket folder.
- Every ticket is `ready`, or `blocked` with its gate id in `## Notes`.
- Every ticket names the sources it links that are still `proposed`: its work can be built, not merged.

When a linked source changes later, its tickets go back to `draft` and through step 2 again, and work already verified against it is verified again.
