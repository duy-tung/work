---
name: glossary
description: Keep the project's shared language in GLOSSARY.md and its hard-to-reverse decisions in docs/adr/. Use when a project term is coined, renamed, disputed or used loosely, or when a decision is hard to reverse, surprising without context and a real trade-off.
license: MIT
---

# Glossary

Build and sharpen the project's shared language while you design, and write it down the moment it settles. Reading GLOSSARY.md for vocabulary is a habit of every task; this skill is for changing the language.

## Where it lives

Most repos have one context: `GLOSSARY.md` and `docs/adr/` at the root. If `GLOSSARY-MAP.md` exists at the root, the repo has several contexts and the map points to each one's `GLOSSARY.md` and `docs/adr/`. Work in the context the topic belongs to, and ask when that is unclear.

Create files lazily: GLOSSARY.md when the first term settles, `docs/adr/` when the first ADR is needed. In a repo that has neither, ask the user once before creating them. When creating a mapped file or folder, update its pending entry in the map.

## While you talk

- **Challenge against the glossary.** When the user uses a term in a sense the glossary does not, say so at once: "The glossary defines cancellation as X, but you seem to mean Y. Which is it?"
- **Sharpen fuzzy words.** When a word is vague or overloaded, propose one precise term: "By account, do you mean the Customer or the User?"
- **Test with scenarios.** Invent concrete edge cases that force the boundary between two concepts into the open.
- **Check the code.** When the user says how something works, check whether the code agrees, and raise any contradiction.

## Writing it down

Update GLOSSARY.md as each term settles, not in a batch at the end, in the shape of [references/glossary-format.md](references/glossary-format.md). The glossary says what each term is, never how it is built: no file names, data structures or plans.

Offer an ADR only when all three are true: the decision is hard to reverse, a future reader would be surprised by it without context, and it came from a real trade-off between alternatives. Write it in the shape of [references/adr-format.md](references/adr-format.md).

When new work contradicts an existing ADR, say so explicitly and ask whether to reopen it.
