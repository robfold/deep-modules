# Vocabulary

Use these words exactly. Do not swap in "component", "service", "API", "boundary", "layer", or "wrapper". One word per idea keeps the talk, the report, and the code names aligned.

| Term | Meaning |
|---|---|
| **Module** | Anything with an interface and an implementation: a function, a class, a package, or a slice across tiers. Size does not matter. |
| **Interface** | Everything a caller must know to use the module correctly: types, plus invariants, ordering rules, error modes, required configuration, and performance limits. A type signature is only part of it. If a caller must read the implementation to use the module, the interface is incomplete. |
| **Implementation** | The code inside the module. |
| **Depth** | Behaviour a caller or test can reach per unit of interface it must learn. **Deep** means much behaviour behind a small interface. **Shallow** means the interface is nearly as complex as the implementation. |
| **Seam** | A place where behaviour can change without editing that place (Michael Feathers). The interface lives at a seam. Choosing the seam is a separate decision from choosing what sits behind it. |
| **Enabling point** | The place where you decide which behaviour a seam uses (Michael Feathers). For an object seam it is where the object is created; for a link seam it is the build script. |
| **Adapter** | A concrete thing that fills an interface at a seam. The word names a role, not a size. |
| **Leverage** | What callers get from depth: more capability per thing learned, paid back at every call site and in every test. |
| **Locality** | What maintainers get from depth: changes, bugs, and checks concentrate in one place. |

## Seam kinds

Prefer the seam whose enabling point is visible in the code.

- **Object seam**: a call that can be pointed at a different implementation by what the caller is given. In object-oriented code this is usually the best choice.
- **Link seam**: a different library or module is linked or loaded for tests. The enabling point sits outside the program text, so make the difference between the test and production setups obvious.
- **Preprocessing or configuration seam**: a flag or macro switches the behaviour. Use it only when the dependency is everywhere and nothing better exists.

The source code under test is the same in production and in tests. Only the enabling point differs.
