# Sources

## Practice

Some rules came from something that happened:

| Rule | What happened |
|---|---|
| Copies that change together are a candidate | A published skill existed twice: once in its public repository and once as a hand-kept copy inside a private install tool. A change to the repository did not reach the agents until someone edited the copy too. The two files changed together for one reason, yet nothing in either file pointed at the other. History showed the pair; the code did not. |

The others were set in advance, for a stated reason:

| Rule | Reason |
|---|---|
| Change picks the area | Code that nobody touches costs little however it looks. Ranking by looks spends the user's time on the long tail. |
| Strength labels follow evidence | "Strong" decides what the user does first. A label without history, a deletion test, and a test path is a guess with a badge on it. |
| Nothing lands in the repository without consent | A survey is a question to the user. A report, glossary edit, or decision record in the repository is an answer nobody asked for. |
| The report loads nothing from outside | The report must open offline and must not run third-party code on the user's machine. |
| Three strong candidates beat twelve weak ones | The user picks one candidate. Weak ones dilute the choice and cost reading time. |

## Reading

These sections were read on O'Reilly Learning for this skill. The book is about people analysing codebases with version-control data. Applying it to a coding agent's survey is this skill's own reading; the author does not make that claim.

| Source | Sections read | Where it shows up here |
|---|---|---|
| Adam Tornhill, *Software Design X-Rays* (Pragmatic Bookshelf, 2018) | Ch. 2 "Identify Code with High Interest Rates": "Measure Interest Rates", "Prioritize Technical Debt with Hotspots" (with "Use Hotspots to Improve, Not Judge"), "Evaluate Hotspots with Complexity Trends", "Use X-Rays to Get Deep Insights into Code" (with "Use the Setup Heuristic"), "Escape the Technical-Debt Trap" (with "Work with Untouchable Code"). | Step 2 and [hotspots.md](hotspots.md): change frequency from `git log`, lines of code as the complexity proxy, the hotspot as complicated code that changes often, the X-ray to function level, trends over absolute values, reading the tests first, and the limit for code the team no longer touches. "Low-quality code matters only when we need to work with it" is the first failure in [SKILL.md](../SKILL.md). "Hotspots improve; they do not judge" is a rule. |
| Adam Tornhill, *Software Design X-Rays* (Pragmatic Bookshelf, 2018) | Ch. 3 "Coupling in Time: A Heuristic for the Concept of Surprise": "Uncover Expensive Change Patterns", "Detect Cochanging Files" (with "There Is No Such Thing as Just Test Code"), "The Dirty Secret of Copy-Paste", "The Power of Language-Neutral Analyses". | Change coupling and the published starting thresholds (20 shared commits, half of either file's commits) in [hotspots.md](hotspots.md). "Surprise is one of the most expensive things you can put into a software architecture" is the rule "Surprise is the signal". "Copy-paste isn't a problem in itself" unless the copies keep changing together is the copies rule. Test code counting as code is the rule "Tests are code". |

## Upstream

Redesigned from Matt Pocock's MIT project [`mattpocock/skills`](https://github.com/mattpocock/skills) (`bbadaa6`), skill `improve-codebase-architecture`.

- Kept: survey, then a visual HTML report, then the user picks a candidate, then a decision walk; the deletion test as the filter; glossary and decision-record proposals.
- Changed: the scope comes from hotspots and change coupling in history; strength labels require evidence; the report is fully offline (upstream loaded Tailwind and Mermaid from CDNs); the decision walk is inline and needs no other interview skill; the summary is labelled and read back; the text is new.

## Related skills

- [seam-check](../../seam-check/SKILL.md), in this repository: the vocabulary, checks, dependency categories, and design-it-twice pattern this survey uses.
- [one-word-one-thing](https://github.com/robfold/one-word-one-thing): keeps `GLOSSARY.md`, which the survey reads and proposes edits to.
- [architecture-decisions](https://github.com/robfold/architecture-decisions): records why a candidate was rejected or a seam was chosen.
