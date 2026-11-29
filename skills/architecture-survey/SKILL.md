---
name: architecture-survey
description: Use when the user explicitly asks to survey a codebase for architecture improvements, find shallow modules or deepening opportunities, or see refactor candidates in a visual report before choosing one. User-invoked only. Korean triggers "아키텍처 점검해", "구조 개선 후보 찾아", "얕은 모듈 찾아줘", "리팩터링 후보 보고서".
disable-model-invocation: true
---

# Architecture Survey

## Core principle

Find the few places where deepening a module would make the next changes easier. Show them with evidence in one report and let the user pick. Do not propose interfaces or edit code before the pick.

Load the `deep-modules` skill from this repository first and use its vocabulary in every sentence. If it is not installed, tell the user to install both skills and stop.

## Workflow

Follow **Scope → Explore → Test → Report → Pick → Walk**:

1. **Scope.** If the user named an area, use it. Otherwise read recent history (`git log --oneline`, then `git log --stat` over a recent stretch) and rank areas by how often they change. Weight hot spots: deepening pays off where change keeps happening. If change is scattered, widen the scan and say so.
2. **Explore.** Read repository instructions, plus `GLOSSARY.md` and decision records under `docs/adr/` if they exist. Both are optional. Then walk the code, in a fresh sub-agent context if your harness has one, and note friction:
   - one concept that needs many small modules to understand;
   - interfaces nearly as complex as their implementations;
   - logic extracted only for tests while the bugs live in the calls between pieces;
   - details leaking across a seam;
   - behaviour that is untested or hard to test through its current interface.
3. **Test.** Run the deletion test on every suspect. Keep only candidates where deletion would concentrate complexity, not just move it. Classify each candidate's dependencies with the `deep-modules` deepening reference. Record confirmed facts, inferences, and unknowns for each candidate.
4. **Report.** Write one self-contained HTML file to the OS temp directory, never into the repository. Follow [references/html-report.md](references/html-report.md). Open it and give the user the absolute path.
5. **Pick.** Ask one question: which candidate to explore. Do not propose interfaces before the answer.
6. **Walk.** Walk the decisions below.

## Strength labels

Label candidates by evidence, not enthusiasm:

- **Strong**: a hot spot in history, the deletion test passes, and a testable interface is visible.
- **Worth exploring**: the deletion test passes, but change history or the test path is unconfirmed.
- **Speculative**: the friction is real but the evidence is thin. Say what would confirm it.

If no candidate passes the deletion test, say so in the report. Do not pad it.

## Decision walk

Ask one question per round and wait for the answer. Ask prerequisite decisions first: what varies across the seam before what sits behind it, the dependency category before the adapters, the interface before the tests. Look up every fact in the code yourself. Ask the user only about intent and trade-offs. Recommend an option only when you have evidence, and name the evidence. When the user wants alternatives compared, use the `deep-modules` design-it-twice reference.

End with a summary: the chosen shape, what moves behind the seam, which tests replace which, and the open unknowns.

## Glossary and decision records

- When a deepened module needs a name that `GLOSSARY.md` lacks, or a term gets sharper, propose the glossary edit. Write it only when the user agrees.
- When the user rejects a candidate for a reason a future survey would need, offer a decision record so the next survey does not suggest it again. Skip temporary reasons.
- When a candidate conflicts with an existing decision record, list it only if the friction is strong enough to reopen that decision, and flag the conflict on its card.

## What not to do

- Do not write the report, the glossary, or decision records into the repository without consent.
- Do not refactor code during the survey.
- Do not list every theoretical refactor. Three strong candidates beat twelve weak ones.
- Do not call a module shallow without file paths and the deletion-test result.
- Do not load third-party scripts in the report.
