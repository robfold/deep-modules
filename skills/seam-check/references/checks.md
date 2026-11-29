# Checks

Run these on every module you judge. They use the words in [vocabulary.md](vocabulary.md). Each result goes into the verdict with its evidence.

## The four checks

1. **Deletion test.** Imagine deleting the module. If complexity disappears, it was a pass-through; merge it away. If the same complexity reappears in several callers, the module earns its place. Write down which callers would absorb it.
2. **The interface is the test surface.** Tests cross the same seam as callers. If a test must reach past the interface, the module has the wrong shape. Fix the shape, not the test.
3. **Count the adapters.** One adapter means a hypothetical seam. Two adapters, usually production and test, mean a real one. Do not add a seam or port for a single adapter. That is indirection, not design.
4. **Shrink the interface.** Ask: fewer entry points? Simpler parameters? Can more complexity move inside? Can an ordering rule become one call?

## Smells that point at shallow modules

Name what you see with these words. They come from a catalogue of refactoring smells; here each one points at a check.

| Smell | What you see | Check it points to |
|---|---|---|
| **Shotgun surgery** | One change needs small edits in many modules. | Locality is lost. Consider merging the pieces behind one interface. |
| **Divergent change** | One module changes for unrelated reasons. | Two concepts share one module. Split along the reasons for change. |
| **Middle man** | Half of a module's interface only delegates to another module. | Deletion test: the module is likely a pass-through. |
| **Lazy element** | A function or class that does what its name already says, nothing more. | Deletion test. |
| **Speculative generality** | Hooks and parameters for a case nobody needs yet; the only users are tests. | Adapter count: a seam for a future nobody can point to. |
| **Feature envy** | A function talks more to another module's data than to its own. | Move the behaviour to the data, so things that change together sit together. |
| **Long test setup** | A test needs a long setup to reach the behaviour. | The interface is too wide or the dependencies are wrong. Start the review from the test. |

## Shapes that test well

- Accept dependencies; do not construct them inside.
- Return results from functions that change nothing; keep the commands that change state small and separate.
- State what must hold before a call and what holds after it. A test sets up the first and checks the second.
- Keep the surface small. Fewer entry points need fewer tests and less setup.
- Keep a concept whole. Splitting below the concept forces callers to know how the pieces fit together.

## What not to do

- Do not measure depth as implementation lines divided by interface lines. That rewards padding. Measure leverage.
- Do not trust a single number. Use counts as leads and read the code before the verdict.
- Do not treat "interface" as only the `interface` keyword or the public methods. Hidden ordering rules and error modes are interface too.
- Do not split a deep module into many small ones only to test each piece. Locality is lost and the bugs move into the calls between them.
- Do not refactor while you are still describing. Agree on the shape first.
