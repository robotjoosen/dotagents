# Refactoring Techniques: Organizing Data

Summaries are paraphrased; the linked page is the authority. Source: refactoring.guru

### Self Encapsulate Field
- Family: Organizing Data
- Fixes: A class touching its own private fields directly, which blocks lazy loading, validation, or subclass overrides.
- Use when: You want logic to run on read/write of a field, or subclasses must redefine access, or the field should be set only in the constructor.
- Mechanics: Add a protected or public getter (and optional setter) → replace every direct use of the field inside the class with those calls → run tests
- Watch for: Code is less compact than raw field access; skip it when no flexibility is needed.
- Source: https://refactoring.guru/self-encapsulate-field

### Replace Data Value with Object
- Family: Organizing Data
- Fixes: A primitive field that has grown its own data and behavior, risking duplicated logic across classes.
- Use when: A plain number or string now carries rules or companions and several classes handle it similarly.
- Mechanics: Self-encapsulate the field if accessed directly → create a class holding the value, a getter and a constructor, with no setter → change the field's type to that class → getter delegates; setter builds a new value object → run tests
- Watch for: Follow with Change Value to Reference only for real-world entities (users, orders), not dates, money, or ranges.
- Source: https://refactoring.guru/replace-data-value-with-object

### Change Value to Reference
- Family: Organizing Data
- Fixes: Many identical objects representing one real-world entity, so updates do not propagate.
- Use when: Value-like objects have gained changeable data and every holder must see the latest state.
- Mechanics: Replace the constructor with a factory method → pick a store or static dictionary that hands out the shared instances → decide whether to preload or create on demand → make the factory return the existing instance, handling missing ones → run tests
- Watch for: References are harder to implement than values.
- Source: https://refactoring.guru/change-value-to-reference

### Change Reference to Value
- Family: Organizing Data
- Fixes: A small, rarely changing reference object whose lookup and lifecycle management is more trouble than it is worth, especially in distributed or parallel code.
- Use when: The object can be immutable so duplicates are harmless.
- Mechanics: Make the object immutable by removing setters and assigning only in the constructor → add an equality comparison → drop the factory and expose a public constructor if possible → run tests
- Watch for: If the data does change, keeping all copies in sync is so burdensome that a reference is easier.
- Source: https://refactoring.guru/change-reference-to-value

### Replace Array with Object
- Family: Organizing Data
- Fixes: An array used as mixed-type "post office boxes", where each position means something different (Primitive Obsession).
- Use when: Elements at specific indexes hold distinct pieces of data.
- Mechanics: Create a class wrapping the array → store an instance in the original class → add descriptively named accessors per element and switch callers to them → make the array private, then give each element its own field → delete the array → run tests
- Watch for: Gains a home for related behavior and easier documentation; only worthwhile when elements are truly heterogeneous.
- Source: https://refactoring.guru/replace-array-with-object

### Duplicate Observed Data
- Family: Organizing Data
- Fixes: Domain data stored in GUI classes, mixing business logic with presentation (Large Class).
- Use when: You need several views of the same data or want separate teams on UI and logic.
- Mechanics: Self-encapsulate the GUI's data fields → have event handlers use setters → create a domain class with copies of those fields → link both with the Observer pattern, so domain setters notify the GUI, and GUI setters write to the domain object directly → run tests
- Watch for: Avoid infinite recursion between the two setters; classic form does not suit web apps where objects are rebuilt per request.
- Source: https://refactoring.guru/duplicate-observed-data

### Change Unidirectional Association to Bidirectional
- Family: Organizing Data
- Fixes: Two classes that both need each other's features but only one points to the other.
- Use when: Client code now needs navigation both ways and computing the reverse is complicated.
- Mechanics: Add a field for the reverse link → pick a dominant class that manages the association → write a clearly named utility method in the other class that sets its end → have the dominant class's add/change methods call it, moving old logic there if it lived in the non-dominant class → run tests
- Watch for: Harder to maintain, and the classes become interdependent, no longer usable alone.
- Source: https://refactoring.guru/change-unidirectional-association-to-bidirectional

### Change Bidirectional Association to Unidirectional
- Family: Organizing Data
- Fixes: A two-way link where one class never uses the other, adding coupling and bookkeeping (Inappropriate Intimacy).
- Use when: The reverse reference is unused, or the object can be fetched another way or passed as an argument.
- Mechanics: Confirm the link is unused or replaceable (query, parameter) → replace field usage with a parameter or lookup → delete the assignment code → remove the field → run tests
- Watch for: Mutual references can keep abandoned objects alive on older runtimes; verify no hidden consumers.
- Source: https://refactoring.guru/change-bidirectional-association-to-unidirectional

### Replace Magic Number with Symbolic Constant
- Family: Organizing Data
- Fixes: Literals with hidden meaning scattered in code, which find-and-replace cannot safely change.
- Use when: A number (or string) carries domain meaning and appears more than once or is not self-evident.
- Mechanics: Declare a named constant holding the value → locate every occurrence → check each really has that meaning before swapping it in → run tests
- Watch for: Obvious values like loop starts need no constant; sometimes a method call (e.g. collection length) or a type-code refactoring is the better fix.
- Source: https://refactoring.guru/replace-magic-number-with-symbolic-constant

### Encapsulate Field
- Family: Organizing Data
- Fixes: A public field letting any code read or alter data unchecked (Data Class).
- Use when: Other classes access an object's field directly.
- Mechanics: Add a getter and setter → replace all external reads and writes with them → make the field private → run tests
- Watch for: Accessors are only a first step; check callers for logic that belongs in the class. Rarely, raw fields are justified for performance, such as coordinate-heavy graphics.
- Source: https://refactoring.guru/encapsulate-field

### Encapsulate Collection
- Family: Organizing Data
- Fixes: A collection field exposed through plain getter and setter, so clients can mutate it silently and see its internals (Data Class).
- Use when: A class returns or accepts its internal list, set, or array wholesale.
- Mechanics: Add add/remove methods → initialize the field to an empty collection → rework setter use through those methods (maybe rename the setter to "replace") → convert client code that mutates the returned collection → make the getter return a read-only view or copy → move collection-handling client code into the class → run tests
- Watch for: Returning copies has a cost; read-only views are cheaper but must be genuinely non-modifiable.
- Source: https://refactoring.guru/encapsulate-collection

### Replace Type Code with Class
- Family: Organizing Data
- Fixes: A numeric or string code standing for a category, with no validation or type checking (Primitive Obsession).
- Use when: The code values are never used in conditions and do not change behavior.
- Mechanics: Create a type class with the code as a private field, constructor-set, plus getter → add a static factory per allowed value → switch the original field to the type class and adjust getter and setter → replace uses of the old constants with the factories → delete the constants → run tests
- Watch for: If the values drive conditionals, use subclasses or State/Strategy instead.
- Source: https://refactoring.guru/replace-type-code-with-class

### Replace Type Code with Subclasses
- Family: Organizing Data
- Fixes: A coded type whose values select behavior through if/switch chains (Primitive Obsession).
- Use when: The code is fixed for the object's lifetime and the class has no existing hierarchy.
- Mechanics: Self-encapsulate the type field → make the superclass constructor private and add a static factory choosing the subclass → create a subclass per value overriding the getter → remove the field, make the getter abstract → push fields and methods down → replace the conditionals with polymorphism → run tests
- Watch for: Not applicable if a hierarchy already exists or the code changes after creation; use State/Strategy then.
- Source: https://refactoring.guru/replace-type-code-with-subclasses

### Replace Type Code with State/Strategy
- Family: Organizing Data
- Fixes: Behavior-affecting type code where subclassing is impossible (existing hierarchy or code that changes at runtime).
- Use when: The value must be swappable during an object's life or inheritance is taken.
- Mechanics: Self-encapsulate the code field → create an abstract state class with a coded getter and one subclass per value → add a static factory that builds states → make the original field hold a state, with the setter using the factory → push fields and methods into states → replace conditionals with polymorphism → run tests
- Watch for: Simple cases end up with many needless classes. Use Strategy for choosing algorithms, State when values govern wider object condition.
- Source: https://refactoring.guru/replace-type-code-with-state-strategy

### Replace Subclass with Fields
- Family: Organizing Data
- Fixes: A subclass hierarchy that differs only in methods returning constants, which is needless architecture.
- Use when: Behavior has moved elsewhere and the remaining subclasses are dead weight.
- Mechanics: Convert subclass constructors to factory methods and point callers at superclass factories → add fields in the superclass for each constant → add a protected superclass constructor to set them, with subclasses passing values → have the parent's methods return the fields and remove the overrides → inline leftover constructor logic into the factory → delete subclasses → run tests
- Watch for: Only valid when the subclasses truly differ by data alone.
- Source: https://refactoring.guru/replace-subclass-with-fields
