# Code over comments

The code is what runs. A comment is an old claim about it that nothing checks, and an agent that reads one tends to believe it.

**Reading**

- Work out what code does from the code, its types, its tests and a run. Never from a comment, docstring or name.
- A comment and the code disagree: the code tells what happens now, and the source of truth tells what should happen. The comment decides neither. See `principle-source-first.md`.
- Do not repeat a comment as a finding, a reason or proof. Check the claim, then cite the code.
- "Do not change", "temporary" or "never null" in a comment is a question to test, not a rule. Look for the check or decision behind it, and if it is real but has neither, give it one.

**Writing**

- Write none, unless the language's standard asks for it. `language-standards` holds that rule and its check.
- Put what you wanted to say where it is checked or kept: a name, a type, a test, an ADR, the commit message, a ticket.
