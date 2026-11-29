# Sources

## Practice

Some rules came from something that happened:

| Rule | What happened |
|---|---|
| One owner per behaviour (locality; shotgun surgery in [checks.md](checks.md)) | A published skill existed twice: once in its public repository and once as a hand-kept copy inside a private install tool. A change to the repository did not reach the agents until someone edited the copy too. Two places held one behaviour, so one change needed two edits and one of them was easy to miss. |

The others were set in advance, for a stated reason:

| Rule | Reason |
|---|---|
| No verdict without file paths | An agent can call any module "shallow" fluently. Only paths, callers, and tests make the claim checkable. |
| Two adapters make a seam | A port with one adapter adds indirection that every reader pays for, and the second adapter it was built for often never comes. |
| Tests cross the seam callers cross | A test that reaches past the interface breaks on every refactor and still misses the behaviour callers depend on. |
| New tests must fail before old ones go | A test that has never failed proves nothing; deleting the old test on its word can shrink coverage silently. |
| Describe before you refactor | The shape is the user's decision. Code written before the decision turns the review into an argument about sunk work. |

## Reading

These sections were read on O'Reilly Learning for this skill. The books are about people changing code. Applying them to coding agents is this skill's own reading; the authors do not make that claim.

| Source | Sections read | Where it shows up here |
|---|---|---|
| Michael Feathers, *Working Effectively with Legacy Code* (Pearson, 2004) | Ch. 4 "The Seam Model": "A Huge Sheet of Text", "Seams" (the seam definition and the enabling-point definition), "Seam Types": "Preprocessing Seams", "Link Seams" with its usage tip, "Object Seams". | The **seam** and **enabling point** definitions and the seam kinds in [vocabulary.md](vocabulary.md). "The source code should be the same in both production and test" becomes the rule that only the enabling point differs. The link-seam tip ("make sure that the difference between test and production environments is obvious") and the preference for object seams are in [deepening.md](deepening.md). |
| Martin Fowler (with Kent Beck), *Refactoring*, 2nd ed. (Addison-Wesley, 2018) | Ch. 3 "Bad Smells in Code": the opening section, "Divergent Change", "Shotgun Surgery", "Feature Envy", "Lazy Element", "Speculative Generality", "Message Chains", "Middle Man". | The smells table in [checks.md](checks.md). "In our experience, no set of metrics rivals informed human intuition" backs the rule against measuring depth as a line ratio. "Speculative generality can be spotted when the only users of a function or class are test cases" backs the adapter rule. Their remark that a large class is acceptable "as an intermediate step to reorganization" is "Merge first, then extract" in [deepening.md](deepening.md). |
| Eric Evans, *Domain-Driven Design* (Addison-Wesley, 2003) | Ch. 10 "Supple Design": the opening section, "Intention-Revealing Interfaces", "Side-Effect-Free Functions", "Assertions", "Conceptual Contours", "Standalone Classes". | "If a developer must consider the implementation of a component in order to use it, the value of encapsulation is lost" is the interface definition in [vocabulary.md](vocabulary.md). Functions that change nothing, small separate commands, and tests that set preconditions and check post-conditions are in "Shapes that test well" ([checks.md](checks.md)) and step 4 of [deepening.md](deepening.md). "Half of a uranium atom is not uranium" is the rule to keep a concept whole. "Every dependency is suspect until proven basic to the concept behind the object" is a rule in [SKILL.md](../SKILL.md). |

## Upstream

Redesigned from Matt Pocock's MIT project [`mattpocock/skills`](https://github.com/mattpocock/skills) (`bbadaa6`), skill `codebase-design`.

- Kept: the vocabulary, the deletion test, "the interface is the test surface", the one-adapter rule, the four dependency categories, and the design-it-twice pattern.
- Changed: every verdict carries confirmed, inferred, and unknown labels and ends in a read-back; the enabling point and seam kinds come from Feathers; a smells table ties each smell to a check; new tests must fail before old ones are deleted; the text is new.
- Upstream credits John Ousterhout's *A Philosophy of Software Design* for deep modules and "design it twice", and Alistair Cockburn's hexagonal architecture for ports and adapters. Neither was read for this version; Ousterhout's book is not on O'Reilly Learning.

## Related skills

- [architecture-survey](../../architecture-survey/SKILL.md), in this repository: scans a codebase for deepening candidates and uses this skill's words and checks.
- [shared-language](https://github.com/robfold/shared-language): keeps the project's domain terms in `GLOSSARY.md`, so module names follow the domain.
- [architecture-decisions](https://github.com/robfold/architecture-decisions): records a seam or boundary choice that is expensive to reverse.
