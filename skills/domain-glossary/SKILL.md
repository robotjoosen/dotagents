---
name: domain-glossary
description: Use when defining, adding, or renaming a domain term, writing or checking a glossary, or when one thing goes by different names across docs, specs, requirements, or tickets.
---

# Domain glossary

Source: Eric Evans, *Domain-Driven Design* (2003), for the ubiquitous language: one word per concept, used by the business, the docs, and the code alike.

The glossary is the one list of words the project uses for its domain. A word it says to avoid is a lint error everywhere else, so the vocabulary holds without anyone remembering it.

## The glossary

At docs level 2 and 3, `docs/domain/GLOSSARY.md`; at level 1, the `## Domain` section of `docs/README.md`. One table, these columns, in this order:

| term | definition | avoid |
| --- | --- | --- |
| Customer | A person or company that has placed at least one order. | client, buyer |
| Order | A confirmed request to deliver products to a customer. | none |

- **term:** the word the business uses, singular. One concept, one term.
- **definition:** one sentence that says what it is and where it stops ("at least one order"), without using the term itself.
- **avoid:** the synonyms in use for the same concept, comma-separated, or `none`. Every synonym you find in the docs, the tickets, or the stakeholders' words goes here.

A word that means different things to two parts of the business is two terms with qualified names ("sales order", "purchase order"), or the boundary between two contexts: record which as an open question if you cannot tell.

## Process

1. **Collect** the nouns and verbs from the problem statement, the requirements, the specs, and the code's types and tables. The words people use when they describe the problem outweigh the words in the code.
2. **Ask** the human about every pair that might mean the same thing, and every word whose boundary is unclear. Do not decide a business meaning yourself; park it with the default you would take.
3. **Write** the rows. A rename adds the old word to `avoid`.
4. **Check** from the project root, and fix every error, in the glossary or in the text that uses the avoided word:

   ```sh
   python3 <this skill>/scripts/check_glossary.py docs --also tickets
   ```

   It checks for duplicate terms, empty cells, a word that is both a term and avoided, and every use of an avoided word, or its plural, in the docs and `--also` paths, outside code. Each error names the term to use. `--selftest` tests the script.

Whether the code uses the same words is a finding for the code's owner, not a change the glossary makes.

## Output

1. The glossary rows added or changed.
2. The checker's last line.
3. Open questions about meanings, each with the default you would take.
