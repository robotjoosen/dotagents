# Behavioral Design Patterns (with a short "Choosing" primer)

Summaries are paraphrased; the linked page is the authority. Source: refactoring.guru

## Choosing

- A pattern is a named, general blueprint for a recurring design problem, not a library or copy-paste snippet; you adapt it to your code. ([what-is-pattern](https://refactoring.guru/design-patterns/what-is-pattern))
- It differs from an algorithm: an algorithm prescribes exact steps, a pattern only describes the shape and consequences of a solution.
- Criticism 1: patterns often compensate for missing language features (e.g. Strategy is just a lambda in most modern languages). ([criticism](https://refactoring.guru/design-patterns/criticism))
- Criticism 2: applying a pattern "to the letter" without fitting it to the project yields inefficient solutions.
- Criticism 3: novices over-apply them; if simpler code works, use it. Reach for a pattern only when a concrete force (duplication, coupling, conditional sprawl) is present.
- Patterns also serve as shared vocabulary, so name them in code only when the structure really matches.

## Behavioral

### Chain of Responsibility
- Family: behavioral
- Intent: Pass a request through a linked series of handlers, each deciding to act and/or forward it.
- Use when (the force): Several processing steps (auth, validation, caching, throttling) must run in order, the set or order varies at runtime, or the receiver of a request is unknown up front.
- Shape: Handler interface (+ optional base handler holding `next`); concrete handlers; client assembles the chain and sends to any link.
- Trade-offs: Requests may fall off the end unhandled; debugging flow is harder. Skip for a fixed two-step check. Unlike Decorator, a handler may stop the flow.
- Language idiom: Middleware pipelines: Go `func(http.Handler) http.Handler`, PHP PSR-15 middleware, TS/Express `next()`, Python decorators/WSGI middleware or a list of callables.
- Source: https://refactoring.guru/design-patterns/chain-of-responsibility

### Command
- Family: behavioral
- Intent: Wrap a request (target, operation, arguments) in an object so it can be passed around, queued, logged, or undone.
- Use when (the force): The same action is triggered from many places (button, menu, shortcut), or you need undo/redo, deferred or remote execution, or macro composition.
- Shape: Invoker holds a Command; concrete commands call a Receiver; the client wires receivers into commands and commands into invokers.
- Trade-offs: Adds a layer; undo needs state backups (Memento) or inverse operations that may be impractical. Overkill for direct one-off calls.
- Language idiom: Often just a closure or function value (Go `func()`, TS arrow function, Python callable, PHP `Closure`); use a real class only when you need undo, serialization, or metadata.
- Source: https://refactoring.guru/design-patterns/command

### Iterator
- Family: behavioral
- Intent: Move traversal logic out of a collection into a separate object so clients walk elements without knowing the structure.
- Use when (the force): A collection has a complex structure (tree, graph), needs several traversal orders, or clients must work with unknown collection types.
- Shape: Iterator interface (next/has-more); concrete iterators keep their own position; collection interface produces iterators.
- Trade-offs: Wasteful for simple lists; may be slower than direct access on specialized containers.
- Language idiom: Built in. Python `__iter__`/generators, PHP `IteratorAggregate`/generators, TS `Symbol.iterator`/generators, Go range-over-func (1.23+) or channels/`iter.Seq`.
- Source: https://refactoring.guru/design-patterns/iterator

### Mediator
- Family: behavioral
- Intent: Make components talk only to a central coordinator instead of to each other.
- Use when (the force): A group of classes is tangled with mutual references, making each hard to change or reuse (e.g. interdependent form controls).
- Shape: Components hold a reference to a Mediator interface and notify it of events; the concrete mediator knows all components and orchestrates reactions.
- Trade-offs: The mediator can swell into a god object. Differs from Observer: mediator removes mutual dependencies; observer adds one-way dynamic subscriptions.
- Language idiom: A form/controller/service object or event bus; in TS often a store or event emitter; Go a coordinator struct or channel hub; Python/PHP an application service wiring components.
- Source: https://refactoring.guru/design-patterns/mediator

### Memento
- Family: behavioral
- Intent: Capture and later restore an object's internal state without breaking its encapsulation.
- Use when (the force): You need undo, snapshots, or transaction rollback, but external code must not read or write the object's private fields.
- Shape: Originator creates an immutable Memento of itself and restores from it; Caretaker stores mementos and sees only metadata.
- Trade-offs: Frequent snapshots eat memory; caretakers must discard stale ones; dynamic languages cannot truly hide memento contents. Prototype/cloning can be simpler for plain-data objects.
- Language idiom: Immutable value copies: Go struct copy, Python `dataclass(frozen=True)`/`copy.deepcopy`, TS spread/`structuredClone`, PHP `clone`; encapsulation is by convention or closure.
- Source: https://refactoring.guru/design-patterns/memento

### Observer
- Family: behavioral
- Intent: Let objects subscribe to a publisher and be notified when it changes or emits events.
- Use when (the force): A change in one object must trigger reactions elsewhere, and the set of interested parties is unknown or changes at runtime.
- Shape: Publisher keeps a subscriber list with subscribe/unsubscribe and calls each subscriber's update method; subscribers share one interface.
- Trade-offs: Notification order is unspecified; forgotten unsubscribes leak memory; cascades are hard to trace.
- Language idiom: Callbacks and event emitters (TS `EventTarget`/emitter), Go channels or callback slices, Python signals/callable lists, PHP SplSubject/SplObserver or framework event dispatchers.
- Source: https://refactoring.guru/design-patterns/observer

### State
- Family: behavioral
- Intent: Let an object change behavior as its internal state changes by delegating to swappable state objects.
- Use when (the force): Many methods branch on the same state field, there are many states with frequent changes, and transitions are growing messy.
- Shape: Context holds a current State; concrete states implement the state interface and may switch the context to another state.
- Trade-offs: Overkill for a few stable states. States know each other, unlike Strategy's independent algorithms.
- Language idiom: Often an enum plus a transition table or `switch`; Go interface-typed state field, TS discriminated unions, Python dict of handlers/state classes, PHP enums with `match`.
- Source: https://refactoring.guru/design-patterns/state

### Strategy
- Family: behavioral
- Intent: Put interchangeable variants of an algorithm behind one interface so the caller picks which one to use.
- Use when (the force): A class contains a big conditional choosing between algorithm variants, or you need to swap behavior at runtime and isolate algorithm details.
- Shape: Context holds a Strategy reference and delegates; concrete strategies implement the interface; client chooses and injects.
- Trade-offs: Needless for two stable variants; clients must understand the differences to choose well.
- Language idiom: Usually a function value: Go func type or small interface, TS function parameter, Python callable/`key=` argument, PHP closure or interface implementation.
- Source: https://refactoring.guru/design-patterns/strategy

### Template Method
- Family: behavioral
- Intent: Fix an algorithm's skeleton in a base class while subclasses supply or override individual steps.
- Use when (the force): Several classes run near-identical algorithms differing in a few steps, and you want to limit extension to those steps.
- Shape: Abstract class with a template method calling abstract steps, optional defaults, and optional hooks; subclasses override steps but not the template.
- Trade-offs: Inheritance-based and static; rigid skeletons; more steps means harder maintenance; overriding defaults can break Liskov substitution. Prefer Strategy for runtime variation.
- Language idiom: Go has no inheritance, so pass step functions or an interface to a shared function (or embed a struct); Python/PHP/TS use abstract base classes; function parameters often replace subclassing.
- Source: https://refactoring.guru/design-patterns/template-method

### Visitor
- Family: behavioral
- Intent: Add new operations over a set of classes by moving the operation into a separate visitor object instead of editing those classes.
- Use when (the force): You have a stable class hierarchy or object tree but keep adding operations (export, validation, reporting), or an operation applies only to some subclasses.
- Shape: Visitor interface with one visit method per element type; each element's `accept` calls the matching visit method (double dispatch); client passes a visitor across elements.
- Trade-offs: Adding a new element class forces updating every visitor; visitors may lack access to private state. Poor fit when the hierarchy changes often.
- Language idiom: Often replaced by pattern matching or type switches: Go type switch, TS discriminated unions with exhaustive `switch`, Python `match`/`functools.singledispatch`, PHP `match`/instanceof; classic accept/visit is rarer.
- Source: https://refactoring.guru/design-patterns/visitor
