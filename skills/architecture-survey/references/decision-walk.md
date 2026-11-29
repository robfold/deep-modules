# Decision walk

Use this after the user picks a candidate. It uses the words of the `deep-modules` skill.

## Asking

- Ask one question per round and wait for the answer.
- Ask prerequisite decisions first: what varies across the seam before what sits behind it, the dependency category before the adapters, the interface before the tests.
- Look up every fact in the code yourself. Ask the user only about intent and trade-offs.
- Write each question so it makes sense on its own: name the candidate, the files, and what the answer changes.
- Recommend an option only when you have evidence, and name the evidence. Without evidence, say "no recommendation" and give the options.
- When the user wants alternatives compared, use the `deep-modules` design-it-twice reference.

## Closing

End with a summary the user can check:

- the chosen shape: the modules that merge and the one interface that remains;
- what moves behind the seam, and where the enabling point is;
- which tests are added, which are deleted, and which stay;
- open unknowns.

Label each line **confirmed**, **inferred**, or **unknown**. Read the summary back. Code changes start only after the user agrees.

## Glossary and decision records

- When a deepened module needs a name that `GLOSSARY.md` lacks, or a term gets sharper, propose the glossary edit. Write it only when the user agrees.
- When the user rejects a candidate for a reason a future survey would need, offer a decision record so the next survey does not suggest it again. Skip temporary reasons.
- When a candidate conflicts with an existing decision record, list it only if the friction is strong enough to reopen that decision, and flag the conflict on its card.

## What not to do

- Do not write the report, the glossary, or decision records into the repository without consent.
- Do not refactor code during the survey or the walk.
- Do not call a module shallow without file paths and the deletion-test result.
