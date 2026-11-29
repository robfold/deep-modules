# Design it twice

Your first interface is rarely the best one. The name "design it twice" comes from John Ousterhout's *A Philosophy of Software Design* (see [sources.md](sources.md)). Use this when the user wants alternatives compared before choosing the interface for a deepened module. It uses the words in [vocabulary.md](vocabulary.md).

## 1. Frame the problem

Write a short framing for the user before any design:

- the constraints every new interface must satisfy;
- the dependencies and their categories (see [deepening.md](deepening.md));
- a rough code sketch that makes the constraints concrete. Label it **not a proposal**.

Separate confirmed facts, inferences, and unknowns in the framing.

## 2. Produce radically different designs

Produce at least three designs. Each starts from a different constraint:

1. **Minimal:** one to three entry points. Maximise leverage per entry point.
2. **Flexible:** support many use cases and extension.
3. **Common caller first:** make the most frequent call trivial.
4. **Ports and adapters** (only when dependencies cross a seam): design around injected ports.

If your harness can run sub-agents, run one per design in parallel with a fresh context, and tell the user before you start because it costs more. Give each sub-agent its own technical brief: file paths, coupling details, dependency categories, what sits behind the seam, and both this vocabulary and the project's `GLOSSARY.md` terms if the file exists. If you cannot run sub-agents, write the designs one after another and do not let the later ones copy the first.

Each design must give:

1. the interface: types and entry points, plus invariants, ordering rules, and error modes;
2. a usage example from a caller's side;
3. what the implementation hides behind the seam;
4. the dependency strategy and the adapters it needs;
5. trade-offs: where leverage is high and where it is thin.

## 3. Compare and recommend

- Present each design on its own first, then compare them.
- Compare on **depth**, **locality**, and **seam placement**. Do not compare on taste.
- Recommend one design and state the evidence for it. Propose a hybrid only when parts of two designs fit together without adding an adapter nobody needs.
- List the unknowns that could change the recommendation.
- Do not implement any design until the user chooses.
