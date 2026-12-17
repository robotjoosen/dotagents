---
name: design-patterns
description: Catalog of the 22 classic design patterns (creational, structural, behavioral, after refactoring.guru) with the force each answers, trade-offs, and how each appears in Go, Python, PHP, and TypeScript. Use when a design problem may call for a pattern, when implementing or reviewing a named pattern, or when deciding whether a pattern is over-engineering.
---

# Design patterns

A pattern is a named, reusable answer to a recurring design force. This skill is a lookup: from a force to the pattern that answers it, and from a pattern to its intent, shape, trade-offs, and idiomatic form in the project's language.

The entries are short paraphrases of refactoring.guru (https://refactoring.guru/design-patterns). The linked page is the authority. Open it before implementing a pattern you are unsure about.

## Process

1. Name the force: what keeps changing, what is duplicated, what is hard to test or extend. If you cannot name one, use no pattern.
2. Find candidates in the table below, then read their entries in `references/`.
3. Check the language idiom line. Many patterns are a function, a closure, an interface, or a module in Go, Python, PHP, and TypeScript, not a class hierarchy.
4. Prefer refactoring toward the pattern when the force actually appears, over building it in up front. Building a pattern for a force that has not appeared yet is the Speculative Generality smell.
5. Follow a design that already names a pattern. If another fits better, say so in the report instead of swapping.

## Where to look

| Need | File |
| --- | --- |
| Creational and structural patterns | `references/patterns-creational-structural.md` |
| Behavioral patterns, plus notes on choosing and on criticism of patterns | `references/patterns-behavioral.md` |

Use grep on a pattern name to jump to its entry.

## Force to pattern

| Force | Consider |
| --- | --- |
| Creation logic varies by type or context | Factory Method, Abstract Factory |
| Many optional parts when constructing an object | Builder |
| Copy an object without depending on its class | Prototype |
| Exactly one shared instance (rarely right; prefer passing it in) | Singleton |
| Incompatible interface from a library or legacy code | Adapter |
| Two dimensions of variation that multiply classes | Bridge |
| Tree of parts treated like single objects | Composite |
| Add behavior without subclassing, stackable | Decorator |
| Simple entry point to a complex subsystem | Facade |
| Huge numbers of similar objects, memory pressure | Flyweight |
| Control access, lazy load, cache, or log around an object | Proxy |
| Pass a request along handlers until one takes it | Chain of Responsibility |
| Turn an operation into an object: queue, undo, log | Command |
| Traverse a collection without exposing its structure | Iterator |
| Many objects talk to many; centralize the coordination | Mediator |
| Snapshot and restore state | Memento |
| Notify dependents when state changes | Observer |
| Behavior depends on state, with growing conditionals | State |
| Swap algorithms at runtime | Strategy |
| Same algorithm skeleton, varying steps | Template Method |
| New operations over a stable object structure | Visitor |

## Language note

Go: small interfaces defined at the consumer, functions as values, struct embedding, no inheritance. Python: first-class functions, duck typing, decorators, modules as singletons. PHP: interfaces and traits, closures, dependency injection via the container. TypeScript: union types, functions, and structural typing. Each entry has a language idiom line; use it.
