# Attack the premise

When two fixes fail the same check, a third fix of the same kind will too. What they have in common is probably wrong.

1. Write down the sentence all attempts took for granted ("the cache is stale", "the request reaches the server").
2. Find the cheapest run whose result would differ if that sentence were false.
3. Run it before you write any more code.
4. False: undo what the attempts added, and start from what is true. True: write down the next assumption and test that one.

It holds for designs and requests too. If the goal rests on something untrue, say so before you build it well.
