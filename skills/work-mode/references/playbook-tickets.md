# Tickets

Cuts documents into work the human can accept. It decides nothing new. The rules for the ticket home, the request and the yes are in `handoff.md`.

1. Settle the ticket home.
2. `ticket-writing`: one ticket per work package or fix, else per outcome. Link sources by their ids, do not restate them.
3. `ticket-hardening` on every ticket. A source that is wrong or silent is a parked question for the design playbook, and that ticket is `blocked`. The others go on.
4. **Ask for acceptance once,** per ticket, and record the answer. Without a yes a ticket stays `draft`, also when hardening finds nothing.

**Done when:**

- `check_tickets.py` from `ticket-writing` passes on the tickets.
- Every ticket is `ready` with its `Accepted:` line, `draft` and waiting for the yes, or `blocked` with its gate id in `## Notes`.

When a linked source changes later, its tickets go back to `draft` and through step 3 again, and work already verified against it is verified again.
