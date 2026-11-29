# Refactoring Catalog — 15 Core Moves

Companion reference for the `refactoring` skill (see ../SKILL.md). Every
move assumes: green suite first (characterization tests if needed), one move
per commit, suite green after each step, and mechanical (IDE-assisted)
transforms preferred over hand edits. If a step cannot be done mechanically,
split it into smaller steps.

## 1. Extract Function

**Intent:** turn a block into a named function so the name explains intent.

**Mechanics:**
1. Find a coherent block (one job, one level of abstraction).
2. Create a function named for what it does (verb + object).
3. Copy the block in; pass needed values as parameters; return results.
4. Replace the block with a call. Run tests. Commit.

**When to use:** long function, duplicated logic, a comment explaining a
block (the comment becomes the name).
**When not to use:** the block shares 4+ mutable locals — extract variables
or a parameter object first.

## 2. Inline Function

**Intent:** remove indirection that no longer earns its name.

**Mechanics:**
1. Confirm the body is a single obvious expression or call.
2. Replace calls with the body; delete the function.
3. Run tests. Commit.

**When to use:** one-line pass-throughs, wrappers added for flexibility
that never arrived.
**When not to use:** the name adds meaning even with a trivial body
(`secondsUntilDeadline`).

## 3. Extract Variable

**Intent:** name an expression so readers can skip decoding it.

**Mechanics:**
1. Copy the expression into a well-named local above its use.
2. Replace occurrences. Run tests. Commit.

**When to use:** dense boolean conditions, magic arithmetic.
**When not to use:** the expression is used across functions — extract a
function instead.

## 4. Inline Variable

**Intent:** remove a variable whose name restates the expression.

**Mechanics:** replace uses with the expression; delete the variable; run
tests; commit.

**When to use:** one-use variables whose name adds nothing.
**When not to use:** the expression has side effects, or the name documents
intent worth keeping.

## 5. Rename (Variable / Function / Field)

**Intent:** make the name say precisely what the thing is or does.

**Mechanics:**
1. Use IDE rename (compiler/search-verified), never hand sed.
2. Check collisions in docs, comments, strings, logs.
3. Run tests; commit separately from logic changes.

**When to use:** names that need a comment, missing units (`timeoutMs`),
booleans without predicate form.
**When not to use:** public API rename without expand-contract (see
../SKILL.md, "Parallel change").

## 6. Move Function / Move Field

**Intent:** place code next to the data it uses (fixes feature envy).

**Mechanics:**
1. Confirm the target module — where the function's collaborators live.
2. Move via IDE; keep a delegating wrapper only if callers are many (then
   migrate callers, then delete the wrapper).
3. Adjust visibility of moved dependencies. Run tests. Commit.

**When to use:** a function mostly reads another object's data; a field
used mostly by another class.
**When not to use:** the move crosses an intentional architecture boundary
(see the `software-architecture` skill).

## 7. Extract Class

**Intent:** split a class doing two jobs into two classes (fixes divergent
change / god object).

**Mechanics:**
1. Group fields and methods by the reason they change.
2. Create the new class; move the group; wire references.
3. Keep the old public API stable; delegate internally.
4. Run tests. Commit.

**When to use:** disjoint method groups using disjoint field subsets; class
names containing "And", "Manager", "Util".
**When not to use:** the split would produce a data-bag class with a single
consumer.

## 8. Inline Class

**Intent:** fold a class with little value into its user.

**Mechanics:** move its fields/methods into the target; repoint callers;
delete it; run tests; commit.

**When to use:** one-way wrapper class, single caller, no behavior.
**When not to use:** the class marks a planned boundary or port.

## 9. Introduce Parameter Object

**Intent:** replace a traveling group of parameters with one named object.

**Mechanics:**
1. Create a small value type named after the concept (`DateRange`).
2. Add a new signature taking the object (overload or parallel function).
3. Migrate callers one by one; delete the old signature at zero callers.
4. Tests per step; commit per step.

**When to use:** 3+ parameters always passed together; parameter lists that
grow with every feature.
**When not to use:** the parameters are unrelated — grouping hides real
dependencies.

## 10. Replace Magic Literal with Named Constant

**Intent:** give behavior-shaping values a name and a single home.

**Mechanics:** create a named constant (`MAX_RETRIES = 3`); replace
occurrences; if the value varies by context, parameterize instead; run
tests; commit.

**When to use:** numbers/strings whose meaning is not self-evident, or
values repeated in several places.
**When not to use:** one-off structural values (`array[0]`) where naming is
noise.

## 11. Decompose Conditional

**Intent:** make complex conditionals read as intent.

**Mechanics:**
1. Extract the condition into a predicate (`isEligible(order)`).
2. Extract each branch body into named functions.
3. The if/else becomes a readable sentence. Run tests. Commit.

**When to use:** compound conditions, branches longer than a few lines.
**When not to use:** only two simple branches — or consider a table (map)
of cases instead.

## 12. Replace Nested Conditionals with Guard Clauses

**Intent:** handle exceptional paths first; keep the happy path flat.

**Mechanics:**
1. For each edge case, add an early return/throw at the top.
2. Un-nest the remaining happy path.
3. Run tests. Commit.

**When to use:** nesting depth > 2 caused by validation/error branches.
**When not to use:** both branches are equally mainstream (symmetry is
information).

## 13. Replace Conditional with Polymorphism

**Intent:** eliminate repeated type-switches by putting variation behind a
common interface.

**Mechanics:**
1. Confirm the same switch appears 2+ times (or will grow).
2. Create an interface with one method per switch arm.
3. Create implementations; move each arm's body into its class.
4. Replace switches with a single dispatch; wire construction via factory.
5. Tests after each sub-step; commit incrementally.

**When to use:** switch-on-type repeated across modules; adding a type
requires editing many switches.
**When not to use:** a single stable switch, or arms are data rather than
behavior (use a table).

## 14. Encapsulate Collection / Encapsulate Field

**Intent:** stop handing out mutable internals; expose safe operations.

**Mechanics:**
1. Replace direct field/collection exposure with a read-only view.
2. Add intent-revealing mutators (`addLineItem`), not raw setters.
3. Migrate callers; delete the raw accessor. Run tests. Commit.

**When to use:** callers mutate lists/maps they were "given"; bugs from
external mutation.
**When not to use:** performance-critical hot-path inner loops — measure
first.

## 15. Replace Inheritance with Delegation

**Intent:** model "has-a" instead of forcing "is-a" when the subclass only
needs part of the base.

**Mechanics:**
1. Add a field of the former base type to the subclass.
2. Delegate each inherited-but-used method to the field.
3. Remove the inheritance link; adjust types and constructors.
4. Run tests. Commit.

**When to use:** subclass overrides exist to disable behavior; LSP
violations; grab-bag "utility base class".
**When not to use:** genuine substitutability with polymorphic dispatch —
inheritance is correct there.

## Quick index: smell → first move

| Smell                                | Start with                          |
|--------------------------------------|-------------------------------------|
| Long function, mixed abstraction     | 1 Extract Function                  |
| Comment explaining a block           | 1 Extract Function                  |
| Dense condition                      | 3 Extract Variable / 11 Decompose   |
| Deep nesting                         | 12 Guard Clauses                    |
| Feature envy                         | 6 Move Function                     |
| God object / divergent change        | 7 Extract Class                     |
| Parameter clumps                     | 9 Parameter Object                  |
| Repeated type-switch                 | 13 Polymorphism                     |
| Inheritance misuse                   | 15 Delegation                       |
| Trivial indirection                  | 2 Inline Function / 8 Inline Class  |
| Meaningless value                    | 5 Rename / 10 Named Constant        |
| Mutable internals leak               | 14 Encapsulate Collection           |
