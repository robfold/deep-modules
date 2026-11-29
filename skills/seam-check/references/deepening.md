# Deepening a cluster

Use this when a group of shallow modules should become one deep module. It uses the words in [vocabulary.md](vocabulary.md).

## 1. Classify every dependency

The dependency category decides how the deepened module is tested across its seam. Classify from what the code does, not from what the dependency is called. Mark a category as an **unknown** when you cannot see the call.

| Category | What it is | How to deepen | How to test |
|---|---|---|---|
| **In-process** | Pure computation or in-memory state. No I/O. | Merge the modules behind one interface. No adapter. | Call the new interface directly. |
| **Local stand-in** | I/O with a local substitute that behaves like the real thing (an embedded database, an in-memory filesystem). | Keep the seam internal. Do not add a port to the external interface. | Run the stand-in inside the test suite. |
| **Remote but owned** | Your own service across a network. | Define a port at the seam. Keep the logic in the deep module. Inject the transport as an adapter. | Use an in-memory adapter in tests and the network adapter in production. |
| **Third party** | A service you do not control. | Take it as an injected port. | Provide a fake adapter in tests. Check the real adapter separately against the provider's contract. |

A recommendation for the "remote but owned" case reads like this: *Define a port at the seam. Implement a network adapter for production and an in-memory adapter for tests. The logic stays in one deep module even though it is deployed across a network.*

## 2. Seam rules

- **One adapter means a hypothetical seam. Two adapters mean a real one.** Add a port only when at least two adapters are justified now, usually production and test. Do not add one for a future you cannot point to.
- **Internal seams stay internal.** A deep module may have private seams that its own tests use. Do not publish them through the interface.
- **Place the seam where behaviour varies.** If nothing varies across it, it is not a seam yet.
- **Name the enabling point.** Say where the choice between the production and the test adapter is made. Prefer an enabling point in the code (where the object is created) over one in a build script; when it must sit in the build, make the two setups easy to tell apart.

## 3. Merge first, then extract

To pull scattered logic together, it is fine to inline the shallow pieces into one large module first and extract sensible parts afterwards. A large module is an acceptable step on the way; a pile of pass-throughs is not a good end state.

## 4. Replace tests; do not layer them

1. Write tests at the deepened module's interface first. Assert observable outcomes, not internal state. The setup puts the preconditions in place; the test then checks what must hold afterwards.
2. Prove each new test can fail: break the behaviour it covers and watch it go red. A test that never fails proves nothing.
3. Map old tests on the shallow modules to the behaviours the new tests cover.
4. Delete an old test only when a proven new test covers its behaviour. Keep any old test whose behaviour is not covered yet, and say so.
5. A test that must change whenever the implementation changes is testing past the interface. Rewrite it at the interface or delete it once covered.

## 5. Report the plan

State, for the chosen cluster:

- the modules that merge and the one interface that remains;
- each dependency with its category, or **unknown**;
- the adapters that exist after the change and why each is justified;
- which tests are added, which are deleted, and which stay;
- what you did not verify.
