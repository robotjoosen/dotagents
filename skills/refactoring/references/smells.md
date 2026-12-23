# Code Smells Reference

Summaries are paraphrased; the linked page is the authority. Source: refactoring.guru

## Bloaters

### Long Method
- Group: Bloaters
- Signs: A method that keeps growing; past roughly ten lines, or whenever a block needs an explanatory comment, it deserves scrutiny.
- Why it hurts: Long methods are hard to understand and maintain, and they hide duplication.
- Treat with: Extract Method; Replace Temp with Query, Introduce Parameter Object, Preserve Whole Object (when locals block extraction); Replace Method with Method Object; Decompose Conditional
- Leave it when: n/a (the extra method calls cost almost nothing in performance)
- Source: https://refactoring.guru/smells/long-method

### Large Class
- Group: Bloaters
- Signs: A class carrying many fields, methods or lines, usually from features piled on over time.
- Why it hurts: Too many responsibilities force readers to hold lots of attributes in mind and encourage duplication.
- Treat with: Extract Class; Extract Subclass; Extract Interface; Duplicate Observed Data (for GUI classes holding domain data)
- Leave it when: n/a
- Source: https://refactoring.guru/smells/large-class

### Primitive Obsession
- Group: Bloaters
- Signs: Plain strings/numbers standing in for small domain objects (money, ranges, phone numbers), constants encoding types or roles, string keys indexing data arrays.
- Why it hurts: Related data and behavior get scattered and the meaning of magic values becomes guesswork.
- Treat with: Replace Data Value with Object; Introduce Parameter Object; Preserve Whole Object; Replace Type Code with Class / Subclasses / State-Strategy; Replace Array with Object
- Leave it when: n/a
- Source: https://refactoring.guru/smells/primitive-obsession

### Long Parameter List
- Group: Bloaters
- Signs: A method taking more than three or four parameters, often to select an algorithm or from passing in pre-built collaborators.
- Why it hurts: Long lists are confusing, contradictory and awkward to call.
- Treat with: Replace Parameter with Method Call; Preserve Whole Object; Introduce Parameter Object
- Leave it when: Removing parameters would introduce unwanted coupling between classes.
- Source: https://refactoring.guru/smells/long-parameter-list

### Data Clumps
- Group: Bloaters
- Signs: The same group of variables (e.g. connection settings) recurs across fields or signatures. Test: drop one value; if the rest lose meaning, they belong together.
- Why it hurts: Related data stays unorganized and code grows through repetition.
- Treat with: Extract Class; Introduce Parameter Object; Preserve Whole Object; then move related behavior into the new class
- Leave it when: Passing a whole object instead of primitives would create an unwanted dependency.
- Source: https://refactoring.guru/smells/data-clumps

## Object-Orientation Abusers

### Switch Statements
- Group: Object-Orientation Abusers
- Signs: A complex switch or long if-chain, often duplicated in several places so each new case means hunting down every copy.
- Why it hurts: Adding a condition forces edits in many locations; polymorphism would localize it.
- Treat with: Extract Method then Move Method; Replace Type Code with Subclasses or State/Strategy; Replace Conditional with Polymorphism; Replace Parameter with Explicit Methods; Introduce Null Object
- Leave it when: The switch does simple actions, or it lives in a factory selecting which class to create.
- Source: https://refactoring.guru/smells/switch-statements

### Temporary Field
- Group: Object-Orientation Abusers
- Signs: Fields that only hold values during certain operations and are empty otherwise, typically created to avoid passing many parameters to an algorithm.
- Why it hurts: Readers expect populated fields and are confused by objects that are mostly blank.
- Treat with: Extract Class (effectively a method object); Introduce Null Object to replace existence checks
- Leave it when: n/a
- Source: https://refactoring.guru/smells/temporary-field

### Refused Bequest
- Group: Object-Orientation Abusers
- Signs: A subclass ignores or overrides-to-throw much of what it inherits, usually because inheritance was chosen purely for code reuse.
- Why it hurts: The hierarchy misrepresents the domain and confuses readers.
- Treat with: Replace Inheritance with Delegation (if unrelated); Extract Superclass (if inheritance is valid, move shared parts up)
- Leave it when: n/a
- Source: https://refactoring.guru/smells/refused-bequest

### Alternative Classes with Different Interfaces
- Group: Object-Orientation Abusers
- Signs: Two classes do the same job but expose differently named methods, likely because the author didn't know the other existed.
- Why it hurts: Duplicated functionality and puzzling redundancy.
- Treat with: Rename Method; Move Method; Add Parameter; Parameterize Method; Extract Superclass; then delete a redundant class if possible
- Leave it when: Merging is impractical, e.g. the classes live in separate libraries.
- Source: https://refactoring.guru/smells/alternative-classes-with-different-interfaces

## Change Preventers

### Divergent Change
- Group: Change Preventers
- Signs: One class gets edited for many unrelated reasons (e.g. a new product type touches finding, displaying and ordering methods).
- Why it hurts: A single class mixing concerns is messy to support and breeds duplication.
- Treat with: Extract Class; Extract Superclass / Extract Subclass when behavior is shared
- Leave it when: n/a
- Source: https://refactoring.guru/smells/divergent-change

### Shotgun Surgery
- Group: Change Preventers
- Signs: One logical change forces small edits across many classes. The mirror image of Divergent Change.
- Why it hurts: A single responsibility is smeared over many classes, making changes error-prone.
- Treat with: Move Method; Move Field; Inline Class for classes left nearly empty
- Leave it when: n/a
- Source: https://refactoring.guru/smells/shotgun-surgery

### Parallel Inheritance Hierarchies
- Group: Change Preventers
- Signs: Each time you subclass one class you must subclass another too.
- Why it hurts: Every extension doubles the work and the hierarchies become harder to change.
- Treat with: Make one hierarchy's instances reference the other's, then dissolve the referring hierarchy via Move Method and Move Field
- Leave it when: De-duplicating makes the code uglier; then revert and live with the parallel structure.
- Source: https://refactoring.guru/smells/parallel-inheritance-hierarchies

## Dispensables

### Comments
- Group: Dispensables
- Signs: Code leaning on lots of explanatory comments to be understood.
- Why it hurts: Comments often mask unclear code that could be restructured so they are unnecessary.
- Treat with: Extract Variable; Extract Method; Rename Method; Introduce Assertion (for stated preconditions)
- Leave it when: The language's standard or a tool asks for it. The source page also keeps comments that explain why; here a why goes in a name, a test, an ADR or the commit message.
- Source: https://refactoring.guru/smells/comments

### Duplicate Code
- Group: Dispensables
- Signs: Fragments that are identical or near-identical, including differently written code doing the same job.
- Why it hurts: Every fix must be repeated, and the code is longer and costlier to support.
- Treat with: Extract Method; Pull Up Field; Pull Up Constructor Body; Form Template Method; Substitute Algorithm; Extract Superclass; Extract Class; Consolidate Conditional Expression; Consolidate Duplicate Conditional Fragments
- Leave it when: Rarely, merging would make the code less intuitive.
- Source: https://refactoring.guru/smells/duplicate-code

### Lazy Class
- Group: Dispensables
- Signs: A class too small to justify its upkeep, perhaps shrunk by refactoring or built for features that never came.
- Why it hurts: It costs maintenance effort without contributing enough.
- Treat with: Inline Class; Collapse Hierarchy
- Leave it when: It deliberately marks intent for planned future work; balance clarity against simplicity.
- Source: https://refactoring.guru/smells/lazy-class

### Data Class
- Group: Dispensables
- Signs: A class with just fields plus getters/setters, with no behavior of its own; other classes do the work on its data.
- Why it hurts: Behavior lives away from its data, scattering logic and hiding client duplication.
- Treat with: Encapsulate Field; Encapsulate Collection; Move Method and Extract Method (pull client logic in); Remove Setting Method; Hide Method
- Leave it when: n/a (new classes starting as bare containers are normal, but should grow behavior)
- Source: https://refactoring.guru/smells/data-class

### Dead Code
- Group: Dispensables
- Signs: Variables, parameters, fields, methods or classes nothing uses anymore, including unreachable branches.
- Why it hurts: It bloats the codebase and complicates support.
- Treat with: Delete it (an IDE helps find it); Inline Class; Collapse Hierarchy; Remove Parameter
- Leave it when: n/a
- Source: https://refactoring.guru/smells/dead-code

### Speculative Generality
- Group: Dispensables
- Signs: Unused classes, methods, fields or parameters added "just in case" for features that never arrived.
- Why it hurts: Needless abstraction makes code harder to understand and support.
- Treat with: Collapse Hierarchy; Inline Class; Inline Method; Remove Parameter; delete unused fields
- Leave it when: You are building a framework whose users need the functionality, or tests depend on the elements (check before deleting).
- Source: https://refactoring.guru/smells/speculative-generality

## Couplers

### Feature Envy
- Group: Couplers
- Signs: A method uses another object's data more than its own, often after fields moved into a data class.
- Why it hurts: Things that change together are kept apart, spreading data-handling logic.
- Treat with: Move Method; Extract Method (to relocate just the envious part); split a method across the classes whose data it uses
- Leave it when: Behavior is intentionally separated so it can vary dynamically, as in Strategy or Visitor.
- Source: https://refactoring.guru/smells/feature-envy

### Inappropriate Intimacy
- Group: Couplers
- Signs: One class reaches into another's internal fields and methods; the pair spend too much time together.
- Why it hurts: Tightly entangled classes are harder to maintain and reuse.
- Treat with: Move Method; Move Field; Extract Class; Hide Delegate; Change Bidirectional Association to Unidirectional; Replace Delegation with Inheritance (subclass/superclass case)
- Leave it when: n/a
- Source: https://refactoring.guru/smells/inappropriate-intimacy

### Message Chains
- Group: Couplers
- Signs: Client code walks through a series of calls (a→b→c→d) to reach the object it needs.
- Why it hurts: The client depends on the navigation structure, so restructuring breaks it.
- Treat with: Hide Delegate; or Extract Method plus Move Method to put the behavior at the chain's start
- Leave it when: Hiding delegates too aggressively leaves code where the real work is hard to find (a Middle Man).
- Source: https://refactoring.guru/smells/message-chains

### Middle Man
- Group: Couplers
- Signs: A class whose methods mostly just delegate to another class.
- Why it hurts: It adds indirection without value, often from over-removing message chains or from work migrating elsewhere.
- Treat with: Remove Middle Man
- Leave it when: It exists to limit dependencies, or is a deliberate pattern such as Proxy or Decorator.
- Source: https://refactoring.guru/smells/middle-man

## Other

### Incomplete Library Class
- Group: Other
- Signs: A library lacks features you need and can't be modified because it is read-only or externally owned.
- Why it hurts: You must work around missing behavior, risking duplicated or misplaced code.
- Treat with: Introduce Foreign Method (a few additions); Introduce Local Extension (larger changes)
- Leave it when: Extending the library would cost more work than it saves, since library changes ripple into your code.
- Source: https://refactoring.guru/smells/incomplete-library-class
