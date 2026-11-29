---
name: deep-modules
description: Use when designing or restructuring code and you must decide a module's interface, where a seam goes, whether a module is shallow, or how to test it through its interface, or when another skill needs the deep-module vocabulary. Korean triggers "모듈 깊게 설계해", "인터페이스 줄여", "seam 어디에 둘까", "테스트하기 쉬운 구조로", "얕은 모듈인지 봐줘".
---

# Deep Modules

## Core principle

Put a lot of behaviour behind a small interface, at a seam where something really varies, and test it through that interface. Judge a design by what callers and tests gain, not by how tidy the files look.

## Vocabulary

Use these words exactly. Do not swap in "component", "service", "API", "boundary", "layer", or "wrapper". One word per idea keeps talk and code names aligned.

- **Module**: anything with an interface and an implementation: a function, a class, a package, or a slice across tiers. Size does not matter.
- **Interface**: everything a caller must know to use the module correctly. Types, plus invariants, ordering rules, error modes, required configuration, and performance limits. A type signature is only part of it.
- **Implementation**: the code inside the module.
- **Depth**: behaviour a caller or test can reach per unit of interface it must learn. **Deep** means much behaviour behind a small interface. **Shallow** means the interface is nearly as complex as the implementation.
- **Seam** (Michael Feathers): a place where behaviour can change without editing that place. The seam is where an interface lives. Choosing the seam is a separate decision from choosing what sits behind it.
- **Adapter**: a concrete thing that fills an interface at a seam. The word names a role, not a size.
- **Leverage**: what callers get from depth. More capability per thing learned, paid back at every call site and in every test.
- **Locality**: what maintainers get from depth. Changes, bugs, and checks concentrate in one place.

## Checks to run on a design

1. **Deletion test.** Imagine deleting the module. If complexity disappears, it was a pass-through; merge it away. If the same complexity reappears in several callers, the module earns its place.
2. **The interface is the test surface.** Tests cross the same seam as callers. If a test must reach past the interface, the module has the wrong shape. Fix the shape, not the test.
3. **Count the adapters.** One adapter means a hypothetical seam. Two adapters, usually production and test, mean a real one. Do not add a seam or port for a single adapter. That is indirection, not design.
4. **Shrink the interface.** Ask: fewer entry points? Simpler parameters? Can more complexity move inside?

## Shapes that test well

- Accept dependencies; do not construct them inside.
- Return results; keep side effects at the edge.
- Keep the surface small. Fewer entry points need fewer tests and less setup.

Internal seams are allowed. A deep module can be built from small swappable parts that its own tests use. Do not expose them through the interface for a test.

## Evidence before verdicts

When you call a module shallow or deep, show the evidence: file paths, the interface you counted, the callers that repeat logic, the tests that reach past the seam. Mark each claim as a **confirmed fact** (you read it), an **inference** (you reasoned from facts), or an **unknown** (you could not check). Never call a module shallow from its name or file size alone.

## What not to do

- Do not measure depth as implementation lines divided by interface lines. That rewards padding. Measure leverage.
- Do not treat "interface" as only the `interface` keyword or the public methods. Hidden ordering rules and error modes are interface too.
- Do not split a deep module into many small ones only to test each piece. Locality is lost and the bugs move into the calls between them.
- Do not refactor while you are still describing. Agree on the shape first.

## Going deeper

- To deepen a cluster given its dependencies, read [references/deepening.md](references/deepening.md): dependency categories, seam rules, and how to replace old tests.
- To compare radically different interfaces before choosing one, read [references/design-it-twice.md](references/design-it-twice.md).
