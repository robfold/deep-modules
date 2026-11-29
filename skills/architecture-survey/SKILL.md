---
name: architecture-survey
description: Survey a codebase for the few places where deepening a module would make the next changes cheaper, rank them by change history and evidence, show them in one offline HTML report, and walk the decisions for the one the user picks. Use when the user explicitly asks to survey a codebase for architecture improvements, find shallow modules or deepening opportunities, or see refactor candidates before choosing one. User-invoked only. Korean triggers "아키텍처 점검해", "구조 개선 후보 찾아", "얕은 모듈 찾아줘", "리팩터링 후보 보고서". To judge one module you already have in mind, use deep-modules.
disable-model-invocation: true
---

# Architecture Survey

Find the few places where deepening a module would make the next changes cheaper, show them with evidence in one offline report, and let the user pick. No interface is proposed and no code changes before the pick.

A survey without this skill fails in three ways:

- **The list ranks taste, not cost.** Twelve refactors are ordered by how ugly the code looks. Ugly code that nobody touches costs little; the work happens in a small part of the codebase.
- **Strength is claimed without evidence.** A candidate is called "strong" with no change history, no deletion test, and no test path behind it.
- **The survey changes what it was asked to look at.** The report lands in the repository, glossary edits appear, and refactoring starts before the user chose anything.

## Steps

### 1. Load the vocabulary

Load the `deep-modules` skill from this repository first and use its words in every sentence. If it is not installed, tell the user to install both skills and stop.

### 2. Scope by change

If the user named an area, use it. Otherwise read [hotspots.md](references/hotspots.md) and rank files by **change frequency** times size from `git log`. Then look for **change coupling**: files that keep changing in the same commits. Coupling with no dependency in the code is a **surprise**, and surprises are worth a card.

### 3. Explore and note friction

Read the repository instructions, plus `GLOSSARY.md` and decision records under `docs/adr/` if they exist. Both are optional. Walk the scoped code, in a fresh sub-agent context if your harness has one, and note friction:

- one concept that needs many small modules to understand;
- interfaces nearly as complex as their implementations;
- logic extracted only for tests while the bugs live in the calls between pieces;
- details leaking across a seam;
- tests with long setups, or tests that change together for no visible reason.

### 4. Test the suspects

Run the deletion test on every suspect. Keep only candidates where deletion would concentrate complexity, not just move it. Classify each candidate's dependencies with the `deep-modules` deepening reference. Label each candidate by evidence:

- **Strong**: a hotspot in history, the deletion test passes, and a testable interface is visible.
- **Worth exploring**: the deletion test passes, but change history or the test path is unconfirmed.
- **Speculative**: the friction is real but the evidence is thin. Say what would confirm it.

If no candidate passes the deletion test, say so in the report. Do not pad it.

### 5. Write the report

Write one self-contained HTML file to the OS temp directory, never into the repository. Follow [html-report.md](references/html-report.md). Open it and give the user the absolute path.

### 6. Ask for the pick

Ask one question: which candidate to explore. Do not propose interfaces before the answer.

### 7. Walk the decisions and read back

Read [decision-walk.md](references/decision-walk.md). Ask one question per round and settle prerequisite decisions first. End with a summary of the chosen shape, labelled **confirmed**, **inferred**, or **unknown** line by line, and read it back before any code changes.

## Rules that hold at every size

- **Change picks the area; the deletion test picks the candidate.** History says where work happens; the code says whether deepening helps.
- **Surprise is the signal.** A test that changes with its code is expected. Two unrelated files that change together are not.
- **Copies that change together are a candidate.** A copy that evolves on its own is not.
- **Tests are code.** A hotspot in the test suite counts.
- **Hotspots improve; they do not judge.** The report names code, not the people who wrote it.
- **Three strong candidates beat twelve weak ones.** An empty report is a valid result.
- **Nothing lands in the repository without consent.** Report, glossary, and decision records alike.
- **The report loads nothing from outside.**

## Sources

[sources.md](references/sources.md) says which rules came from something that happened, which were set in advance, and which book sections were read for them.
