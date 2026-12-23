# Prove it works

A model guesses well, and a good guess reads the same as a fact. Proof is what lets the next piece of work run longer without someone watching.

- Use the change the way a user would, on what ships: click through the page, run the command, call the running service.
- Look at the result itself: the screen, the response, the stored row. "It compiles", green CI and a worker's report are inputs, not proof.
- See the check fail without the change. A check that has never failed proves nothing.
- It passes too easily: suspect the check first.
- Keep what you saw: command and output, screenshot or recording, with the SHA.
- `Inconclusive` is not a pass. Say what is missing.

**No scripted way to drive the app?** Make one before the feature: a script in the project that starts it, does one real user action, and captures the evidence. Every later change uses it.
