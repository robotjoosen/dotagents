# Creational and Structural Design Patterns

Summaries are paraphrased; the linked page is the authority. Source: refactoring.guru

## Creational

### Factory Method
- Family: creational
- Intent: Move object construction into an overridable method so subclasses decide which concrete type gets built.
- Use when (the force): Code must not hardcode the concrete types it works with; a framework wants users to swap internal components; or you want to reuse pooled/cached objects instead of always constructing new ones.
- Shape: A creator declares the factory method and holds logic that uses the product; concrete creators override it; all products share one interface.
- Trade-offs: Adds a subclass per product variant. Best when slotted into an existing creator hierarchy; overkill otherwise.
- Language idiom: Go: a plain constructor function (`NewX`) or a func returning an interface. Python: classmethod or a callable/dict lookup. PHP: static named constructors or a factory class. TypeScript: function returning an interface type.
- Source: https://refactoring.guru/design-patterns/factory-method

### Abstract Factory
- Family: creational
- Intent: Create whole sets of related objects that belong together, without naming their concrete classes.
- Use when (the force): Several product kinds must come in matching variants (e.g. per OS or theme) and mixing variants would be a bug.
- Shape: An abstract factory interface with one creation method per product type; one concrete factory per variant; the client sees only abstract products. The app picks the factory once at startup.
- Trade-offs: Many extra interfaces and classes. Adding a new product type means touching every factory.
- Language idiom: Go: an interface with several constructor methods, or a struct of funcs. Python: a class or module per variant, duck-typed. PHP: interface plus DI container binding. TypeScript: interface with implementing objects.
- Source: https://refactoring.guru/design-patterns/abstract-factory

### Builder
- Family: creational
- Intent: Assemble a complex object through separate steps so the same process can yield different representations.
- Use when (the force): A constructor has a long run of mostly optional parameters, or the same build sequence must produce different products, or you are building a tree recursively.
- Shape: A builder interface lists the steps; concrete builders implement them and hand back the result; an optional director fixes the order of steps.
- Trade-offs: More classes. Skip it for simple objects; the director is optional.
- Language idiom: Go: functional options or a chained builder struct. Python: keyword arguments and defaults usually suffice; dataclasses. PHP: fluent builder or named arguments (8+). TypeScript: options object or fluent builder.
- Source: https://refactoring.guru/design-patterns/builder

### Prototype
- Family: creational
- Intent: Make new objects by copying an existing one through a clone operation, without depending on its concrete class.
- Use when (the force): You hold objects only via an interface but must duplicate them, or many subclasses differ merely in initial configuration and presets could be cloned instead.
- Shape: A prototype interface declares clone; concrete classes copy themselves (including parent state); an optional registry stores ready-made prototypes by key.
- Trade-offs: Cloning objects with circular references or external resources is tricky. Shallow vs deep copy must be decided.
- Language idiom: Go: copy struct values (deep-copy slices/maps manually). Python: `copy.copy`/`deepcopy`. PHP: `clone` with `__clone`. TypeScript: spread or `structuredClone`.
- Source: https://refactoring.guru/design-patterns/prototype

### Singleton
- Family: creational
- Intent: Guarantee a class has exactly one instance and offer a single access point to it.
- Use when (the force): Exactly one shared resource object is truly required (e.g. one connection handle) and you want it guarded more strictly than a global variable.
- Shape: Private constructor plus a static accessor that lazily creates and caches the instance.
- Trade-offs: Does two jobs at once, hides coupling, needs thread-safety care, and makes mocking in tests hard. Often better to create one instance and pass it in.
- Language idiom: Go: package-level var with `sync.Once`. Python: a module-level object. PHP: prefer a DI container's shared service. TypeScript: module-scoped export or an injected instance.
- Source: https://refactoring.guru/design-patterns/singleton

## Structural

### Adapter
- Family: structural
- Intent: Translate one interface into another so classes that could not cooperate can.
- Use when (the force): You need a legacy or third-party class whose interface does not match what your code expects, and you cannot (or should not) change it.
- Shape: The adapter implements the client-facing interface and wraps the service object, converting calls and data formats. (A class-adapter variant uses multiple inheritance.)
- Trade-offs: One more layer; sometimes simply changing the service class is easier.
- Language idiom: Go: a small struct wrapping the foreign type and satisfying your interface implicitly. Python: wrapper class or function. PHP: wrapper implementing your interface. TypeScript: wrapper object/class implementing your interface.
- Source: https://refactoring.guru/design-patterns/adapter

### Bridge
- Family: structural
- Intent: Split a class into two independent hierarchies (high-level control and low-level platform work) linked by composition.
- Use when (the force): A class varies along two independent dimensions (e.g. shape × color, UI × OS), and subclassing would multiply combinations; or the implementation must be swappable at runtime.
- Shape: An abstraction holds a reference to an implementation interface and delegates primitive work; refined abstractions and concrete implementations vary separately.
- Trade-offs: Needless complexity for a cohesive class with one axis of variation. Designed up front, unlike Adapter.
- Language idiom: Go: struct embedding an interface field. Python: pass the implementation object in the constructor. PHP: constructor injection of an interface. TypeScript: constructor-injected interface.
- Source: https://refactoring.guru/design-patterns/bridge

### Composite
- Family: structural
- Intent: Arrange objects in a tree and let callers treat single items and groups through the same interface.
- Use when (the force): The domain is naturally a tree (boxes containing boxes and products) and callers should not care about the node type, e.g. totals computed recursively.
- Shape: A component interface; leaves do the real work; containers hold child components and delegate to them, combining results.
- Trade-offs: A shared interface can become too broad for dissimilar node types; child-management methods on leaves break interface segregation.
- Language idiom: Go: interface with leaf and container structs. Python: classes with a shared method, or recursive dicts. PHP: interface plus container with array of children. TypeScript: interface/union types and recursive functions.
- Source: https://refactoring.guru/design-patterns/composite

### Decorator
- Family: structural
- Intent: Add behavior to an object at runtime by wrapping it in objects that share its interface.
- Use when (the force): You need combinable optional behaviors (encrypt, compress, notify via several channels) without a subclass for every combination, or the class is final.
- Shape: A component interface; a base decorator holding a wrapped component and delegating; concrete decorators add work before or after delegating. The client stacks them.
- Trade-offs: Removing a wrapper from the middle of a stack is awkward, order may matter, and setup code can get ugly.
- Language idiom: Go: middleware-style funcs/structs wrapping an interface. Python: `@decorator` functions or wrapper classes. PHP: wrapper classes (PSR middleware). TypeScript: higher-order functions or wrapper classes.
- Source: https://refactoring.guru/design-patterns/decorator

### Facade
- Family: structural
- Intent: Offer one simple entry point to a complex subsystem or library.
- Use when (the force): Client code needs only a small slice of a sprawling library, or you want layered subsystems to talk through narrow entry points and to isolate upgrades.
- Shape: A facade class knows the subsystem objects and their ordering and exposes a few high-level methods; subsystem classes do not know about it.
- Trade-offs: Can grow into a god object coupled to everything; split into several facades if it bloats.
- Language idiom: Go: a package exposing a few functions. Python: a module or small class. PHP: a service class. TypeScript: a module exporting a few functions or a class.
- Source: https://refactoring.guru/design-patterns/facade

### Flyweight
- Family: structural
- Intent: Cut memory use by sharing the unchanging part of many similar objects and passing the varying part in from outside.
- Use when (the force): The program really runs out of RAM because of huge numbers of near-duplicate objects whose data can be split into shared and per-instance state.
- Shape: Immutable flyweights hold intrinsic state; context objects hold extrinsic state plus a flyweight reference; a factory pools flyweights by key.
- Trade-offs: Pure optimization: trades CPU for memory and adds confusing code. Use only after measuring a memory problem.
- Language idiom: Go: a map-based cache returning pointers to shared structs. Python: `__slots__`, interned/cached instances, `functools.cache`. PHP: static registry array. TypeScript: Map-based cache of frozen objects.
- Source: https://refactoring.guru/design-patterns/flyweight

### Proxy
- Family: structural
- Intent: Stand in for another object with the same interface to control access to it.
- Use when (the force): You need lazy creation, access checks, logging, caching, remote access, or reference tracking around a service without editing it or its clients.
- Shape: A proxy implements the service interface, holds (and usually creates and manages) the real service, does its extra work, then delegates.
- Trade-offs: More classes and possible response delay. Differs from Decorator mainly by intent and by who controls the lifecycle.
- Language idiom: Go: wrapper struct implementing the same interface. Python: wrapper class, `__getattr__`, or lazy properties. PHP: wrapper or generated lazy proxies (e.g. in ORMs/DI). TypeScript: wrapper class or the built-in `Proxy` object.
- Source: https://refactoring.guru/design-patterns/proxy
