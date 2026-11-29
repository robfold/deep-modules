# deep-modules

English · [한국어](README.ko.md)

Two skills for code design. `deep-modules` gives the agent one exact vocabulary and four checks for judging a module, with evidence for every verdict. `architecture-survey` finds the few places where deepening a module would make the next changes cheaper, shows them in an offline report, and walks the decisions for the one you pick.

- **Verdicts carry evidence.** "Shallow" comes with file paths, callers, and tests, and every line is labelled confirmed, inferred, or unknown.
- **Seams only where something varies.** Two adapters make a seam. One adapter is a hypothetical seam, and no port gets built for it.
- **Tests cross the seam callers cross.** New interface tests must fail on broken behaviour before an old test they replace is deleted.
- **History picks the area.** The survey ranks hotspots and change coupling from `git log`, not how ugly the code looks.
- **Nothing lands in your repository without consent.** The report goes to the temp folder and loads nothing from outside; glossary and decision-record edits are proposals.
- **An empty report is a valid result.** Three strong candidates beat twelve weak ones.

## Shape

```
architecture-survey   (you call it)
  scope by hotspots and change coupling
  → explore → deletion test → offline HTML report
  → you pick one → decision walk → summary read back
        │
        └─ uses deep-modules: vocabulary, checks, dependency categories, design it twice
```

| Reference | Settles |
|---|---|
| [vocabulary.md](skills/deep-modules/references/vocabulary.md) | The exact words, the enabling point, and the kinds of seam |
| [checks.md](skills/deep-modules/references/checks.md) | The four checks, the smells that point at shallow modules, shapes that test well |
| [deepening.md](skills/deep-modules/references/deepening.md) | Dependency categories, seam rules, merging, and replacing tests |
| [design-it-twice.md](skills/deep-modules/references/design-it-twice.md) | Comparing radically different interfaces before choosing one |
| [hotspots.md](skills/architecture-survey/references/hotspots.md) | Change frequency, hotspots, change coupling, and surprise from `git log` |
| [html-report.md](skills/architecture-survey/references/html-report.md) | The offline report: where it goes, the candidate card, the checks before opening |
| [decision-walk.md](skills/architecture-survey/references/decision-walk.md) | One question per round, the closing summary, glossary and decision records |

Each skill folder also holds `SKILL.ko.md`, the same skill in Korean for people to read. The agent loads `SKILL.md`.

## Install

Claude Code:

```
/plugin marketplace add robfold/deep-modules
/plugin install deep-modules@deep-modules
```

Other agents, with the [skills CLI](https://skills.sh):

```
npx skills add robfold/deep-modules
```

Or copy [`skills/deep-modules/`](skills/deep-modules/) and [`skills/architecture-survey/`](skills/architecture-survey/) into your agent's skills folder (for Claude Code, `~/.claude/skills/`). Install both: the survey uses the vocabulary and references in `deep-modules`.

## Use

Survey a codebase. It runs only when you call it: `/architecture-survey` in Claude Code, `$architecture-survey` in Codex.

```text
/architecture-survey Focus on the billing code. Show me the candidates before you change anything.
```

The survey:

1. Scopes the scan to the area you named, or to hotspots and change coupling in the history.
2. Reads the code, runs the deletion test on every suspect, and labels each candidate by its evidence.
3. Writes an offline HTML report to the temp folder and asks which candidate to explore.
4. Walks the design decisions one question at a time and reads the summary back before any code changes.

Judge one module. The agent may also load this on its own (`$deep-modules` in Codex):

```text
Is OrderService shallow? Show the callers and tests that support your answer.
```

## Sources

The rules were checked against four books:

- Michael Feathers, *Working Effectively with Legacy Code*
- Martin Fowler, *Refactoring*, 2nd ed.
- Eric Evans, *Domain-Driven Design*
- Adam Tornhill, *Software Design X-Rays*

Redesigned from Matt Pocock's MIT project [`mattpocock/skills`](https://github.com/mattpocock/skills) (`codebase-design`, `improve-codebase-architecture`). The wording is new. [deep-modules sources](skills/deep-modules/references/sources.md) and [architecture-survey sources](skills/architecture-survey/references/sources.md) list the sections read, which rules came from something that happened, and which were set in advance.

## License

[MIT](LICENSE). Copyright (c) 2026 Matt Pocock. Copyright (c) 2026 Rob.
