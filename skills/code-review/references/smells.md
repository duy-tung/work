# Smell baseline

Applies even when a repo documents no standards. Each smell is a judgement call ("possible Feature Envy"), never a hard violation, and a documented repo standard overrides it. Each line reads: what it is, then the fix.

- **Mysterious Name**: a function, variable or type whose name does not say what it does or holds. Rename it; if no honest name comes, the design is murky.
- **Duplicated Code**: the same logic shape in more than one hunk or file of the change. Extract the shared shape and call it from both.
- **Feature Envy**: a method that reaches into another object's data more than its own. Move it onto the data it envies.
- **Data Clumps**: the same few fields or parameters travelling together. Bundle them into one type.
- **Primitive Obsession**: a primitive standing in for a domain concept. Give the concept its own small type.
- **Repeated Switches**: the same switch or if-chain on the same type in several places. Replace with one map or polymorphism.
- **Shotgun Surgery**: one logical change forces scattered edits across many files. Gather what changes together into one module.
- **Divergent Change**: one module edited for several unrelated reasons. Split it so each part changes for one reason.
- **Speculative Generality**: abstractions, parameters or hooks for needs the spec does not have. Delete them until a real need appears.
- **Message Chains**: long `a.b().c().d()` navigation the caller should not depend on. Hide the walk behind one method.
- **Middle Man**: a class or function that mostly delegates. Call the real target directly.
- **Refused Bequest**: a subclass that ignores most of what it inherits. Use composition instead.

From Martin Fowler, Refactoring, chapter 3.
