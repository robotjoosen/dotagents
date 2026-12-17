---
name: refactoring
description: Catalog of code smells and refactoring techniques (after refactoring.guru), with a safe-refactoring process. Use when writing, changing, or reviewing code and you see a smell (long method, large class, duplicate code, switch statements, feature envy, shotgun surgery), when asked to refactor or clean up code, or when deciding which refactoring technique fits a problem.
---

# Refactoring

Refactoring changes the structure of code without changing its behavior. This skill is a lookup: from a smell to the technique that treats it, and from a technique to its mechanics, trade-offs, and source page.

The entries are short paraphrases of refactoring.guru (https://refactoring.guru/refactoring). The linked page is the authority. Open it before applying a technique you are unsure about.

## Process

1. Confirm the tests pass and cover the code you will change. If they do not, write a characterization test first.
2. Name the smell. Find it in `references/smells.md`. No smell, no refactoring.
3. Pick the technique from the smell's "Treat with" line, then read its entry for when to use it and what to watch for.
4. Apply one technique in small steps. Run the tests after each step.
5. Commit each refactoring on its own, with the technique's catalog name in the message. Never mix it with a behavior change.
6. Stay inside the task's scope. A wider cleanup becomes a follow-up note.

Do not refactor when the code is about to be deleted, when there are no tests and you cannot add any, or when the change would widen the diff beyond the task.

## Where to look

| Need | File |
| --- | --- |
| Smells: signs, why they hurt, treatments (23, five groups plus one other) | `references/smells.md` |
| Composing Methods and Moving Features between Objects | `references/techniques-composing-and-moving.md` |
| Organizing Data | `references/techniques-organizing-data.md` |
| Simplifying Conditional Expressions and Simplifying Method Calls | `references/techniques-conditionals-and-calls.md` |
| Dealing with Generalization, plus the safe-refactoring process notes | `references/techniques-generalization.md` |

Read only the file you need. Use grep on a smell or technique name to jump to its entry.

## Smell to first technique to try

| Smell | Start with |
| --- | --- |
| Long Method | Extract Method |
| Large Class | Extract Class |
| Primitive Obsession | Replace Data Value with Object |
| Long Parameter List | Introduce Parameter Object, Preserve Whole Object |
| Data Clumps | Extract Class, Introduce Parameter Object |
| Switch Statements | Replace Conditional with Polymorphism (or a table or map where the language prefers it) |
| Temporary Field | Extract Class, Introduce Null Object |
| Refused Bequest | Replace Inheritance with Delegation |
| Divergent Change | Extract Class |
| Shotgun Surgery | Move Method, Move Field, Inline Class |
| Duplicate Code | Extract Method, Pull Up Method, Form Template Method |
| Dead Code | Delete it |
| Lazy Class, Speculative Generality | Inline Class, Collapse Hierarchy |
| Feature Envy | Move Method |
| Message Chains | Hide Delegate |
| Middle Man | Remove Middle Man |
| Inappropriate Intimacy | Move Method, Move Field, Extract Class |
| Comments that explain bad code | Extract Method, Rename Method |

## Language note

The catalog is written for object-oriented code. In Go, Python, PHP, and TypeScript, apply the intent in the language's idiom. Small functions, composition over inheritance, and plain data types often replace the class-heavy technique. Go has no inheritance, so the Generalization family mostly maps to embedding, interfaces, and composition.
