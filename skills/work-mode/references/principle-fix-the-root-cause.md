# Fix the root cause

Follow the symptom back to the first place where something was already wrong. The fix belongs there.

- Ask of each wrong value: who wrote this? Repeat until the input was right and the output was not.
- Explain every symptom with the one cause. A symptom left over means there is another cause, or this is not it.
- A null check, retry, sleep or wider timeout hides the cause. It is the fix only when that state is legitimate, and then you can say when it occurs.
- Ask why no check caught it, and add that check.

Production is down: restore service first, then do this.
