# Deep Modules

Find shallow modules, put seams only where something really varies, and test through the interface, with evidence for every verdict.

Deep Modules is a pair of agent skills for code design. `deep-modules` gives the agent one exact vocabulary and four checks for judging a module. `architecture-survey` scans a codebase, shows the few refactor candidates worth your time in an offline HTML report, and walks the decisions for the one you pick.

English | [한국어](README.ko.md)

## What it prevents

- Calling a module "shallow" from its name or file size, with no file paths or callers behind the claim.
- Adding an interface, port, or seam for a single adapter.
- Splitting a module into tiny testable pieces while the bugs move into the calls between them.
- Tests that reach past the interface and break on every refactor.
- A refactor list of twelve theoretical ideas when three are worth doing.
- An architecture report that pulls scripts from the internet or lands in the repository.

## What you get

| Feature | How it works | Benefit |
|---|---|---|
| One vocabulary | Module, interface, depth, seam, adapter, leverage, locality, used exactly | Design talk and code names stay aligned |
| Four checks | Deletion test, interface as test surface, adapter count, interface shrink | Judge a design by what callers and tests gain |
| Evidence ledger | Every verdict split into confirmed facts, inferences, and unknowns | No made-up shallowness, no hidden guesses |
| Evidence-based strength | `Strong` needs history, a passing deletion test, and a visible test path | Labels you can trust when choosing what to do first |
| Offline report | One HTML file in the temp directory, inline CSS and SVG, no CDN | Opens anywhere and leaves the repository untouched |
| One-question decision walk | Prerequisite decisions first, facts looked up in code, recommendations only with evidence | You decide the shape; the agent does the reading |
| Replace, not layer | New interface tests must fail on a broken behaviour before old tests are deleted | Test coverage does not silently shrink |

## Workflow

`architecture-survey` follows **Scope → Explore → Test → Report → Pick → Walk**:

1. Scope the scan to the area you named, or to hot spots in recent git history.
2. Explore the code and note friction, reading `GLOSSARY.md` and `docs/adr/` if they exist.
3. Run the deletion test on every suspect and classify its dependencies.
4. Write an offline HTML report with before/after diagrams and an evidence section per candidate.
5. Ask which candidate to explore.
6. Walk the design decisions one question at a time, then summarise the chosen shape and open unknowns.

## Install

With the [skills CLI](https://skills.sh):

```sh
npx skills add robfold/deep-modules
```

Or clone the repository and copy both skills into your user skills directory:

```sh
git clone https://github.com/robfold/deep-modules.git
cd deep-modules
mkdir -p ~/.agents/skills
cp -R skills/deep-modules skills/architecture-survey ~/.agents/skills/
```

Install both. `architecture-survey` uses the vocabulary and references in `deep-modules`. For Claude Code, copy them to `~/.claude/skills/`; for Codex, to `~/.codex/skills/`.

## Use

Survey a codebase (user-invoked only):

```text
$architecture-survey Focus on the billing code. Show me the candidates before you change anything.
```

Judge one design (the agent may also load this on its own):

```text
$deep-modules Is OrderService shallow? Show the callers and tests that support your answer.
```

## Boundaries

- No refactoring during the survey. Code changes start only after you choose a shape.
- No writes to the repository without consent: the report goes to the temp directory, and glossary or decision-record edits are proposals.
- No requirement for `GLOSSARY.md` or decision records. The skills use them when they exist.
- No third-party scripts, fonts, or CDNs in the report.
- No claim that every awkward module needs deepening. An empty report is a valid result.

## Credits

Redesigned from Matt Pocock's MIT project [`mattpocock/skills`](https://github.com/mattpocock/skills): its `codebase-design` and `improve-codebase-architecture` skills. The vocabulary, the deletion test, the adapter rule, and the design-it-twice pattern are his ideas. The text is new, and so are the evidence ledger, the evidence-based strength labels, the offline report, the inline decision walk, and the rule that new tests must prove they fail before old ones are deleted.

## Sources

- John Ousterhout, *A Philosophy of Software Design* (Yaknyam Press, 2nd ed., 2021): deep modules and "design it twice".
- Michael Feathers, *Working Effectively with Legacy Code* (Prentice Hall, 2004): seams.
- Alistair Cockburn, [Hexagonal Architecture](https://alistair.cockburn.us/hexagonal-architecture/): ports and adapters.
- Matt Pocock, [`mattpocock/skills`](https://github.com/mattpocock/skills) (MIT).

## License

MIT. Copyright (c) 2026 Matt Pocock. Copyright (c) 2026 Rob.
