# Refactoring Techniques: Composing Methods and Moving Features

Summaries are paraphrased; the linked page is the authority. Source: refactoring.guru

## Composing Methods

### Extract Method
- Family: Composing Methods
- Fixes: Long Method, duplicate code, and fragments that need a name to be understood
- Use when: a block of code forms a coherent unit that can be named by its purpose
- Mechanics: create a well-named method → move the fragment there and call it from the old spot → pass in variables declared earlier as parameters → return any local that the caller still needs afterwards → run tests
- Watch for: temps that are modified inside the fragment; Replace Temp with Query can remove such temps first
- Source: https://refactoring.guru/extract-method

### Inline Method
- Family: Composing Methods
- Fixes: needless indirection, with tiny methods that just delegate (Speculative Generality)
- Use when: the body is as clear as the method name, or too many trivial delegators form a tangle
- Mechanics: confirm no subclass overrides it → replace each call with the body → delete the method → run tests
- Watch for: overridden methods cannot be inlined safely
- Source: https://refactoring.guru/inline-method

### Extract Variable
- Family: Composing Methods
- Fixes: complex expressions that are hard to read, often replacing explanatory comments
- Use when: a condition, arithmetic chain or long line can be split into named intermediate parts
- Mechanics: declare a new variable before the expression → assign one sub-expression to it → substitute the variable into the expression → repeat for other parts → run tests
- Watch for: in short-circuit conditions, extracted parts are always evaluated, which may cost performance or change side effects
- Source: https://refactoring.guru/extract-variable

### Inline Temp
- Family: Composing Methods
- Fixes: a temporary that only holds a simple expression result and adds nothing
- Use when: the variable is a stepping stone toward Replace Temp with Query or Extract Method
- Mechanics: replace every use of the variable with its expression → delete the declaration and assignment → run tests
- Watch for: the temp may be caching an expensive computation reused several times
- Source: https://refactoring.guru/inline-temp

### Replace Temp with Query
- Family: Composing Methods
- Fixes: Long Method and duplicated expressions stored in locals
- Use when: a local holds an expression result that other code or methods could also use
- Mechanics: make sure the variable is assigned exactly once (split it if not) → extract the expression into a side-effect-free method → replace variable uses with calls to it → run tests
- Watch for: repeated evaluation has a small performance cost; stop at extraction if the expression is truly expensive
- Source: https://refactoring.guru/replace-temp-with-query

### Split Temporary Variable
- Family: Composing Methods
- Fixes: one local reused for several unrelated values, with vague names like temp
- Use when: a non-loop variable is assigned different meanings at different points
- Mechanics: find the first assignment and rename the variable for that value → update the uses of that value → repeat for each later assignment with its own name → run tests
- Watch for: loop counters and accumulators legitimately take many values and need no split
- Source: https://refactoring.guru/split-temporary-variable

### Remove Assignments to Parameters
- Family: Composing Methods
- Fixes: parameters that get overwritten inside the method body
- Use when: a method reassigns its parameter, making its meaning unclear or risking side effects on the caller's argument
- Mechanics: declare a local initialized from the parameter → use the local in all later code that previously changed the parameter → run tests
- Watch for: reference-passing languages can leak the modification to the caller
- Source: https://refactoring.guru/remove-assignments-to-parameters

### Replace Method with Method Object
- Family: Composing Methods
- Fixes: Long Method whose locals are too entangled for Extract Method
- Use when: you cannot pull pieces out because many locals depend on each other
- Mechanics: create a class named for the method's purpose → give it a reference to the original object plus a field per local → add a constructor to populate them → copy the body into a compute method using fields → make the original method delegate → run tests
- Watch for: adds a new class, increasing overall complexity
- Source: https://refactoring.guru/replace-method-with-method-object

### Substitute Algorithm
- Family: Composing Methods
- Fixes: convoluted logic, duplicate code, or an implementation that a library now covers
- Use when: a clearly simpler or better algorithm exists, or requirements changed so much the old one is unsalvageable
- Mechanics: simplify the old algorithm first via Extract Method → write the new one in a method and swap it in → if results differ, compare against the old one to find the cause → remove the old version once tests pass → run tests
- Watch for: discrepancies are usually bugs in the new code, not the old
- Source: https://refactoring.guru/substitute-algorithm

## Moving Features between Objects

### Move Method
- Family: Moving Features between Objects
- Fixes: Feature Envy, Shotgun Surgery, Inappropriate Intimacy and message chains
- Use when: a method touches another class's data more than its own, or moving it cuts dependency between classes
- Mechanics: check which features of the old class it uses and move them too → check for overrides in super/subclasses → declare it in the target class → decide how to reach the target object → make the old method delegate or remove it and update callers → run tests
- Watch for: polymorphic variants across a hierarchy complicate the move
- Source: https://refactoring.guru/move-method

### Move Field
- Family: Moving Features between Objects
- Fixes: a field used mostly by another class, a cause of Inappropriate Intimacy
- Use when: the field's users live elsewhere; rule of thumb is to keep it near the methods that use it
- Mechanics: encapsulate the field if it is public → create the field with accessors in the target → decide how to reach the target object → redirect all references (including in subclasses) → delete the original field → run tests
- Watch for: commonly done as part of Extract Class, where deciding the destination is the hard part
- Source: https://refactoring.guru/move-field

### Extract Class
- Family: Moving Features between Objects
- Fixes: Large Class, Divergent Change, Data Clumps, and classes with two responsibilities
- Use when: a class has accumulated unrelated duties and changes for different reasons
- Mechanics: decide how to split responsibilities → create the new class → link old to new, preferably one-way → move fields and methods in small steps, private methods first → rename the old class if its role changed → decide whether to expose the new class to clients → run tests
- Watch for: overdoing it forces Inline Class later
- Source: https://refactoring.guru/extract-class

### Inline Class
- Family: Moving Features between Objects
- Fixes: Lazy Class and Speculative Generality
- Use when: a class does almost nothing and no new duties are planned, often after earlier moves emptied it
- Mechanics: add the donor's public members to the recipient, delegating to the donor → redirect references to the recipient → move remaining methods and fields until the donor is empty → delete the donor → run tests
- Watch for: it is the reverse of Extract Class; do not merge classes that have a legitimate distinct role
- Source: https://refactoring.guru/inline-class

### Hide Delegate
- Family: Moving Features between Objects
- Fixes: Message Chains and Inappropriate Intimacy, where clients navigate through one object to reach another
- Use when: client code fetches object B from A and then calls B, coupling it to the structure
- Mechanics: add a delegating method on A for each B method the client uses → switch clients to call A → drop A's accessor for B if no longer needed → run tests
- Watch for: too many delegators turn A into a Middle Man
- Source: https://refactoring.guru/hide-delegate

### Remove Middle Man
- Family: Moving Features between Objects
- Fixes: Middle Man, a class made mostly of pass-through methods
- Use when: the server class adds nothing, or keeping up delegators for every new delegate feature is tedious
- Mechanics: add a getter exposing the delegate from the server → replace calls to delegating methods with direct calls on the delegate → remove the unused delegators → run tests
- Watch for: it is the opposite of Hide Delegate, so balance coupling against delegation noise
- Source: https://refactoring.guru/remove-middle-man

### Introduce Foreign Method
- Family: Moving Features between Objects
- Fixes: Incomplete Library Class when one needed method is missing from a class you cannot edit
- Use when: you need a single utility-style operation, ideally repeated in places, on a third-party object
- Mechanics: add a method in the client class → pass the utility object in as a parameter → extract the relevant code into it and call it → write no foreign-method comment, although the source page asks for one: the commit message says which class it belongs on → run tests
- Watch for: maintainers may not see why it lives here; with several such methods, prefer Introduce Local Extension
- Source: https://refactoring.guru/introduce-foreign-method

### Introduce Local Extension
- Family: Moving Features between Objects
- Fixes: Incomplete Library Class when several needed methods are missing from a class you cannot modify
- Use when: you want extra behavior grouped in one reusable place, as a subclass (easier) or a wrapper (when subclassing is blocked)
- Mechanics: create the subclass, or a wrapper holding the original object plus delegating methods → add a constructor matching the original and a converting constructor taking an original instance → add the new methods, moving foreign methods in → use the extension where needed → run tests
- Watch for: wrappers need many simple delegating methods to mimic the original interface
- Source: https://refactoring.guru/introduce-local-extension
