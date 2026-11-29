---
name: deep-modules
description: Judge and design modules with one exact vocabulary — interface, depth, seam, adapter, leverage, locality — and back every verdict with file paths, callers, and tests. Use when deciding a module's interface, where a seam goes, whether a module is shallow, or how to test it through its interface, or when another skill needs the deep-module vocabulary. Korean triggers "모듈 깊게 설계해", "인터페이스 줄여", "seam 어디에 둘까", "테스트하기 쉬운 구조로", "얕은 모듈인지 봐줘". To scan a whole codebase for candidates, use architecture-survey.
---

# Deep Modules

Put a lot of behaviour behind a small interface, place a seam only where something really varies, and test through that interface. Every verdict about a module carries the evidence behind it.

Design work without this skill fails in three ways:

- **Shallowness is judged by looks.** A module is called shallow from its name or its file size. No caller, test, or file path stands behind the claim.
- **Seams are built for a future nobody can point to.** A port, an adapter, and one more layer appear for a variation that does not exist. The only users of the machinery are tests.
- **Code is split until the bugs move between the pieces.** Each small module passes its own tests. The behaviour that matters now lives in the calls between them, where no test looks.

## Steps

### 1. Fix the words

Read [vocabulary.md](references/vocabulary.md). Use **module**, **interface**, **implementation**, **depth**, **seam**, **enabling point**, **adapter**, **leverage**, and **locality** exactly as defined there. One word per idea keeps the talk and the code names aligned.

### 2. Read the module from the caller's side

List everything a caller must know to use the module correctly: types, ordering rules, error modes, required configuration, performance limits. Then list the callers and what each one repeats. Read the module's tests last; a long test setup often points at the design problem.

### 3. Run the checks

Read [checks.md](references/checks.md). Run the **deletion test**, treat the interface as the test surface, count the adapters, and try to shrink the interface. Name any smell you find with the words in checks.md, not with taste.

### 4. Classify dependencies and place the seam

Read [deepening.md](references/deepening.md). Put every dependency in one category: in-process, local stand-in, remote but owned, or third party. The category decides where the seam goes and what the tests use. Mark a category as **unknown** when you cannot see the call.

### 5. Compare interfaces when the choice is open

If the user wants alternatives before choosing, read [design-it-twice.md](references/design-it-twice.md). Produce designs that start from different constraints, then compare them on depth, locality, and seam placement.

### 6. Plan the test swap

New tests go at the deepened interface. Each one must fail on broken behaviour before an old test it replaces is deleted. The plan is in [deepening.md](references/deepening.md).

### 7. Write the verdict and read it back

Write a short verdict: the module, the interface you counted, the callers, the tests, each check's result, and the proposed shape. Label every line **confirmed** (you read it), **inferred** (you reasoned from what you read), or **unknown** (you could not check). Read it back to the user. Change no code until the user agrees on the shape.

## Rules that hold at every size

- **One word per idea.** Do not swap in "component", "service", "API", "boundary", "layer", or "wrapper".
- **The interface is everything a caller must know.** A type signature is only part of it.
- **Two adapters make a seam.** One adapter means a hypothetical seam; do not build a port for it.
- **Tests cross the seam that callers cross.** A test that reaches past the interface tests the wrong shape.
- **Internal seams stay internal.** A deep module may have private seams its own tests use; it does not publish them.
- **Every dependency is suspect until it is basic to the concept.** Remove the ones that are not.
- **No verdict without file paths.** Never call a module shallow from its name or file size alone.
- **Describe before you refactor.** Agree on the shape first.

## Sources

[sources.md](references/sources.md) says which rules came from something that happened, which were set in advance, and which book sections were read for them.
