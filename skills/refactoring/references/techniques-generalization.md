# Refactoring Techniques: Process and Dealing with Generalization

Summaries are paraphrased; the linked page is the authority. Source: refactoring.guru

## Process
- Work in many tiny steps; after each one the program must still run. ([how-to](https://refactoring.guru/refactoring/how-to))
- Success test: the code is visibly cleaner. If not, you probably bundled several refactorings into one big change.
- Never add new features while refactoring; keep the two apart, at least in separate commits.
- All existing tests must pass afterwards. A failure means either a mistake or tests too tied to internals (fix them, prefer higher-level/behavioral tests).
- For truly sloppy areas, write tests and reserve ample time before rewriting parts.
- Rule of Three: do it once, tolerate the repeat the second time, refactor on the third. ([when](https://refactoring.guru/refactoring/when))
- Good moments: before adding a feature (to understand and ease the change), while fixing a bug (clean code exposes defects), and during code review (ideally paired with the author).

## Dealing with Generalization

### Pull Up Field
- Family: Dealing with Generalization
- Fixes: Duplicate Code — sibling subclasses each declare the same field.
- Use when: Subclasses evolved separately and now hold identical or near-identical fields.
- Mechanics: confirm the fields serve the same purpose → rename to a common name → declare it in the superclass (protected if it was private) → delete from subclasses → optionally encapsulate with accessors → run tests
- Watch for: Fields that merely look alike but mean different things; it also sets up pulling up shared methods.
- Source: https://refactoring.guru/pull-up-field

### Pull Up Method
- Family: Dealing with Generalization
- Fixes: Duplicate Code — subclasses carry methods doing the same work.
- Use when: Similar methods exist in several subclasses, or a subclass overrides a parent method with essentially the same behavior.
- Mechanics: compare the methods and make them identical → copy to the superclass → resolve subclass-only dependencies (pull up fields/methods, or declare abstract getters/methods) → remove from subclasses → switch callers to superclass type where possible → run tests
- Watch for: The superclass may become abstract; precursor to Form Template Method.
- Source: https://refactoring.guru/pull-up-method

### Pull Up Constructor Body
- Family: Dealing with Generalization
- Fixes: Duplicate Code — subclass constructors repeat the same initialization.
- Use when: Constructors in sibling subclasses share most of their setup code.
- Mechanics: write a superclass constructor holding the shared initialization → have each subclass constructor call it first → keep only subclass-specific setup there → run tests
- Watch for: Constructors aren't inherited, so subclass constructors must remain as thin delegators; in languages with implicit parent-constructor calls, only code at the start can be moved.
- Source: https://refactoring.guru/pull-up-constructor-body

### Push Down Method
- Family: Dealing with Generalization
- Fixes: Refused Bequest — superclass behavior used by only one or few subclasses.
- Use when: A planned-universal method turned out specific, or a hierarchy was partly stripped down.
- Mechanics: declare and copy the method into the subclass → remove it from the superclass → check every call site targets the proper subclass → run tests
- Watch for: If several (not all) subclasses need it, introduce an intermediate subclass instead of duplicating.
- Source: https://refactoring.guru/push-down-method

### Push Down Field
- Family: Dealing with Generalization
- Fixes: Refused Bequest — field in the superclass relevant to only some subclasses.
- Use when: A field intended for all classes ended up used by a few.
- Mechanics: declare the field in each subclass that needs it → remove it from the superclass → run tests
- Watch for: Pushing to many subclasses duplicates it; do so only if they'll use it differently.
- Source: https://refactoring.guru/push-down-field

### Extract Subclass
- Family: Dealing with Generalization
- Fixes: A class with features used only in particular cases (bloat/conditionals on type flags).
- Use when: A rare use case justifies its own specialized variant but not an unrelated class.
- Mechanics: create the subclass (with constructor if extra data needed) → switch relevant constructor calls to it → push down methods, then fields → remove the old flag fields, replacing conditionals with polymorphism → run tests
- Watch for: Inheritance dead-ends when two independent variations combine (e.g. size and fur); prefer composition/Strategy then.
- Source: https://refactoring.guru/extract-subclass

### Extract Superclass
- Family: Dealing with Generalization
- Fixes: Duplicate Code — two classes share fields and methods, similar tasks done alike.
- Use when: The similarity only became apparent after the classes existed.
- Mechanics: create an abstract superclass → pull up fields first, then methods and constructor bodies → replace subclass types with the new class in client code where possible → run tests
- Watch for: Not possible if the classes already have a superclass.
- Source: https://refactoring.guru/extract-superclass

### Extract Interface
- Family: Dealing with Generalization
- Fixes: Several clients rely on the same slice of a class, or two classes share part of their public API.
- Use when: A class plays distinct roles, or multiple interchangeable server types are planned.
- Mechanics: create an empty interface → declare the shared operations → make classes implement it → retype client declarations to the interface → run tests
- Watch for: Shares only the contract, not code; duplicated logic needs Extract Class or Extract Superclass.
- Source: https://refactoring.guru/extract-interface

### Collapse Hierarchy
- Family: Dealing with Generalization
- Fixes: Lazy Class / Speculative Generality — subclass and superclass are practically identical.
- Use when: Code evolution left two look-alike classes.
- Mechanics: pick which class to remove → pull up (removing subclass) or push down (removing superclass) all members → replace uses of the removed class → delete it → run tests
- Watch for: With multiple subclasses, merging may break Liskov substitution (e.g. a plane inheriting from a car).
- Source: https://refactoring.guru/collapse-hierarchy

### Form Template Method
- Family: Dealing with Generalization
- Fixes: Duplicate Code — subclasses implement algorithms with the same step sequence.
- Use when: Parallel subclasses differ only in some steps of a shared algorithm.
- Mechanics: split each algorithm into step methods (Extract Method) → pull identical steps up → rename differing steps consistently and declare them abstract in the superclass → pull up the main method → run tests
- Watch for: Supports Open/Closed (new variant = new subclass), but ties variants to inheritance.
- Source: https://refactoring.guru/form-template-method

### Replace Inheritance with Delegation
- Family: Dealing with Generalization
- Fixes: A subclass using only part of the superclass, or violating Liskov substitution.
- Use when: Inheritance was chosen merely to reuse code, not because "is-a" holds.
- Mechanics: add a field in the subclass referencing a superclass instance (initially this) → route methods through it → add simple delegating methods for those clients use → drop the extends clause → create a real separate instance → run tests
- Watch for: Lots of boilerplate delegators; benefit is swappable delegates (Strategy).
- Source: https://refactoring.guru/replace-inheritance-with-delegation

### Replace Delegation with Inheritance
- Family: Dealing with Generalization
- Fixes: A class full of trivial methods forwarding to another class (Inappropriate Intimacy).
- Use when: One class delegates to all public methods of a single delegate.
- Mechanics: make the class extend the delegate → set the delegate field to this → delete simple forwarding methods (rename to unify if needed) → replace field references with this → remove the field → run tests
- Watch for: Don't use if only some delegate methods are exposed (breaks Liskov) or the class already has a parent.
- Source: https://refactoring.guru/replace-delegation-with-inheritance
