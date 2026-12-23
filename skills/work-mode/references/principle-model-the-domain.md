# Model the domain

Settle the shape of the data before the logic. With the right shape, most branches are not needed.

- Name the things, their states, and what moves them from one state to the next. Use the glossary's words.
- Put the rules in a structure: a state machine instead of loose booleans, a table instead of a chain of conditions, a type instead of a repeated check.
- Make a wrong state impossible to write down, so nobody has to test for it.
- Decide who owns each piece of data and who may change it.

Code that is short, local and clear needs no model. Add one when it removes branches or invalid states.
