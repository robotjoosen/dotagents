# Refactoring techniques: conditionals and method calls

Summaries are paraphrased; the linked page is the authority. Source: refactoring.guru

## Simplifying Conditional Expressions

### Decompose Conditional
- Family: Simplifying Conditional Expressions
- Fixes: A branching statement whose condition and branches are dense, so readers lose track of what each part does (Long Method).
- Use when: The condition or its branches need mental parsing to understand intent.
- Mechanics: Extract the condition into a well-named method → extract the then-branch → extract the else-branch → run tests
- Watch for: Very short branches may not need their own methods; names must express intent, not restate code.
- Source: https://refactoring.guru/decompose-conditional

### Consolidate Conditional Expression
- Family: Simplifying Conditional Expressions
- Fixes: Several separate checks that all produce the same result or action (duplicate code).
- Use when: Consecutive or nested conditions share one outcome and can be read as a single question.
- Mechanics: Confirm the checks have no side effects → join consecutive checks with "or", nested ones with "and" → extract the combined expression into a named method → run tests
- Watch for: Side effects hidden inside the conditions make merging unsafe.
- Source: https://refactoring.guru/consolidate-conditional-expression

### Consolidate Duplicate Conditional Fragments
- Family: Simplifying Conditional Expressions
- Fixes: Identical statements repeated in every branch of a conditional, often from code growing over time.
- Use when: All branches start or end with the same code.
- Mechanics: Move shared leading code before the conditional → move shared trailing code after it → for code in the middle, first shift it to an edge if order allows → extract long duplicates → run tests
- Watch for: Moving a fragment must not change what later code in a branch sees.
- Source: https://refactoring.guru/consolidate-duplicate-conditional-fragments

### Remove Control Flag
- Family: Simplifying Conditional Expressions
- Fixes: A boolean variable steering loops or checks, a leftover of single-exit style.
- Use when: A flag only exists to stop a loop, skip an iteration, or carry a return value.
- Mechanics: Find where the flag is set to trigger the exit → replace that with break, continue or return as fits → delete the flag and its remaining checks → run tests
- Watch for: Code after the loop that relied on the flag's value must still behave the same.
- Source: https://refactoring.guru/remove-control-flag

### Replace Nested Conditional with Guard Clauses
- Family: Simplifying Conditional Expressions
- Fixes: Deeply nested ifs that bury the normal execution path.
- Use when: Special cases and edge conditions were added piecemeal and the main flow is hard to spot.
- Mechanics: Remove side effects from the checks if needed (Separate Query from Modifier) → move edge-case checks that return or throw to the top of the method → leave the normal path flat below → merge guards with identical results → run tests
- Watch for: Result is several early exits; reorder guards carefully so behavior stays the same.
- Source: https://refactoring.guru/replace-nested-conditional-with-guard-clauses

### Replace Conditional with Polymorphism
- Family: Simplifying Conditional Expressions
- Fixes: Switch/if chains choosing behavior by type, field value or method result, repeated across the class (Switch Statements).
- Use when: Adding a new variant means editing many scattered conditionals.
- Mechanics: Ensure a class hierarchy exists (type code → subclasses or state/strategy) → extract the conditional into its own method if mixed with other work → override that method in each subclass with its branch → remove the conditional, make the base method abstract or default → run tests
- Watch for: Needs a hierarchy; overkill for a single, stable conditional.
- Source: https://refactoring.guru/replace-conditional-with-polymorphism

### Introduce Null Object
- Family: Simplifying Conditional Expressions
- Fixes: Null checks scattered everywhere because methods sometimes return null.
- Use when: Callers repeatedly test for null and then fall back to the same default behavior.
- Mechanics: Subclass the real class as a null variant → add an isNull-style method to both → return the null object instead of null → replace null comparisons → override methods in the null class with the default behavior and drop the conditionals → run tests
- Watch for: Adds a class; may still need isNull for cases where defaults can't be expressed polymorphically.
- Source: https://refactoring.guru/introduce-null-object

### Introduce Assertion
- Family: Simplifying Conditional Expressions
- Fixes: Hidden assumptions about state or arguments, documented only by comments or not at all.
- Use when: Code works only if some condition holds, and a violation means a bug.
- Mechanics: Spot comments or implicit assumptions → add an assertion for each needed condition → confirm behavior is unchanged → drop any assertion the code doesn't truly need → run tests
- Watch for: Not for user- or system-caused failures that can be handled; use a real exception there. Don't assert everything.
- Source: https://refactoring.guru/introduce-assertion

## Simplifying Method Calls

### Rename Method
- Family: Simplifying Method Calls
- Fixes: A method name that doesn't say what it does, from haste or from growth in responsibility.
- Use when: Readers must open the body to learn the method's purpose.
- Mechanics: Check superclasses and subclasses for the same method → create a new method with the better name containing the logic → make the old one delegate → update all callers → delete the old one, or deprecate it if public → run tests
- Watch for: Public interfaces need a deprecation path rather than outright deletion.
- Source: https://refactoring.guru/rename-method

### Add Parameter
- Family: Simplifying Method Calls
- Fixes: A method lacking data it now needs.
- Use when: Occasional or frequently changing data is required, and storing it as a field makes no sense.
- Mechanics: Check the inheritance chain → copy the method with the extra parameter → make the old method call it with a placeholder value → switch callers → remove or deprecate the old method → run tests
- Watch for: Parameter lists balloon easily (Long Parameter List); consider moving the data into the class instead.
- Source: https://refactoring.guru/add-parameter

### Remove Parameter
- Family: Simplifying Method Calls
- Fixes: A parameter the method body never uses, often added speculatively.
- Use when: Nothing, including overriding implementations, reads the parameter.
- Mechanics: Check superclass/subclass versions for use → copy the method without the parameter → make the old one delegate → update callers → delete or deprecate the old method → run tests
- Watch for: Keep it if any override in the hierarchy needs it.
- Source: https://refactoring.guru/remove-parameter

### Separate Query from Modifier
- Family: Simplifying Method Calls
- Fixes: A method that both returns a value and changes visible state, causing surprising side effects.
- Use when: Callers can't safely ask for data without altering the object.
- Mechanics: Create a query method returning the value → have the original return only that → replace original calls with the query, preceded by a modifier call where needed → strip the return value from the original, making it a pure modifier → run tests
- Watch for: Sometimes returning a result after a command is convenient (e.g. rows deleted); private caching isn't a harmful side effect.
- Source: https://refactoring.guru/separate-query-from-modifier

### Parameterize Method
- Family: Simplifying Method Calls
- Fixes: Several near-identical methods differing only in a value or operation (duplicate code).
- Use when: A new variant would otherwise mean yet another similar method.
- Mechanics: Extract the common part into one method → turn the differing value into a parameter → redirect each old method's callers with the proper argument → delete the old methods → run tests
- Watch for: Overdoing it yields one big complicated method; flag-like parameters may need Replace Parameter with Explicit Methods.
- Source: https://refactoring.guru/parameterize-method

### Replace Parameter with Explicit Methods
- Family: Simplifying Method Calls
- Fixes: A method split into chunks selected by a parameter value.
- Use when: Each variant has substantial code and new variants are rare.
- Mechanics: Create a separate method per variant → have the original dispatch to them → update callers to use the specific method → delete the original once unused → run tests
- Watch for: Not worth it if the method rarely changes and no variants are added.
- Source: https://refactoring.guru/replace-parameter-with-explicit-methods

### Preserve Whole Object
- Family: Simplifying Method Calls
- Fixes: Callers pull several values out of an object only to pass them individually.
- Use when: A method receives many fields of one object, and callers repeat the extraction.
- Mechanics: Add a parameter for the whole object → replace old parameters one at a time with calls on the object → test after each → remove the caller-side getter code → run tests
- Watch for: Couples the method to that object's interface, reducing flexibility with other data sources.
- Source: https://refactoring.guru/preserve-whole-object

### Replace Parameter with Method Call
- Family: Simplifying Method Calls
- Fixes: Callers compute a value via a query and pass it in, though the method could query itself.
- Use when: The value can be obtained inside the method without the caller's help.
- Mechanics: Verify the value-getting code doesn't depend on the method's own parameters → extract it into a simple method if complex → replace uses of the parameter with that call → remove the parameter → run tests
- Watch for: The parameter may be needed again later for other callers.
- Source: https://refactoring.guru/replace-parameter-with-method-call

### Introduce Parameter Object
- Family: Simplifying Method Calls
- Fixes: The same group of parameters repeated across methods (Data Clumps, Long Parameter List).
- Use when: Several methods share a cluster of arguments that belong together.
- Mechanics: Create an immutable class for the group → add it as a parameter via Add Parameter → pass it at all calls → remove old parameters one by one, testing each → consider moving related behavior into the new class → run tests
- Watch for: If it only holds data and gains no behavior, it becomes a Data Class.
- Source: https://refactoring.guru/introduce-parameter-object

### Remove Setting Method
- Family: Simplifying Method Calls
- Fixes: A setter exposed for a field that must never change after creation.
- Use when: The value should be fixed at construction.
- Mechanics: Ensure the constructor accepts the value → move setter arguments into constructor calls where the setter follows creation → use direct field access inside the constructor → delete the setter → run tests
- Watch for: Callers setting the value later in the object's life need a redesign first.
- Source: https://refactoring.guru/remove-setting-method

### Hide Method
- Family: Simplifying Method Calls
- Fixes: Methods exposed publicly that no outside class uses.
- Use when: A method is only used inside its class or hierarchy, often leftover getters/setters after the class gained real behavior.
- Mechanics: Find unused-externally methods with static analysis and tests → tighten visibility to private or protected → delete accessors that become trivially replaceable by direct field access → run tests
- Watch for: Check for reflection or external consumers before narrowing visibility.
- Source: https://refactoring.guru/hide-method

### Replace Constructor with Factory Method
- Family: Simplifying Method Calls
- Fixes: A constructor doing more than assigning fields, or unable to return the right subclass.
- Use when: Creation depends on a type code, needs a descriptive name, or should reuse existing instances.
- Mechanics: Create a factory method that calls the constructor → replace all constructor calls with it → make the constructor private → move non-construction logic into the factory → run tests
- Watch for: Callers lose the plain new-expression; the factory can return subclasses or cached objects, so document that.
- Source: https://refactoring.guru/replace-constructor-with-factory-method

### Replace Error Code with Exception
- Family: Simplifying Method Calls
- Fixes: Methods that signal failure through special return values, forcing callers into conditional checks.
- Use when: Error results are mixed with normal return values, or the failure occurs in a constructor.
- Mechanics: Do one error code at a time → wrap calls in try/catch instead of checking the code → throw an exception inside the method → update the signature to declare it → run tests
- Watch for: Don't use exceptions as goto-style flow control; reserve them for real errors.
- Source: https://refactoring.guru/replace-error-code-with-exception

### Replace Exception with Test
- Family: Simplifying Method Calls
- Fixes: Exceptions thrown and caught for situations a plain check could prevent.
- Use when: The failing case is predictable and can be tested beforehand.
- Mechanics: Add a conditional for the edge case before the try/catch → move the catch body into it → make the catch throw a generic exception → run tests, and if it never fires remove try/catch → run tests
- Watch for: Keep exceptions for genuinely unexpected errors.
- Source: https://refactoring.guru/replace-exception-with-test
