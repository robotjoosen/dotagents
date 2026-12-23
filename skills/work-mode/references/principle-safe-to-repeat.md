# Safe to repeat

Anything that can stop halfway will be run again. The second run must end in the same state as one clean run.

- Describe the end state and move towards it: "the row exists", not "insert the row".
- Give each operation a key, so a repeat is recognised.
- Write to a temporary place and swap at the end, so nobody reads half a result.
- Order the steps so that a crash between any two leaves something the next run can finish.

Check it: run it twice, and stop it in the middle once. Compare the end states.
