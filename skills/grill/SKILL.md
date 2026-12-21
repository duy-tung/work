---
name: grill
description: Clarify an unclear plan in short rounds, or resolve one consequential technical choice before changing behaviour, public contracts, permissions, costs or data. Skip settled questions and routine reversible details.
license: MIT
---

# Grill

For one decision, use **Technical choices** and return to the current task. For a plan with open requirements, use the interview below. When the user only wants advice, compare options, recommend one and stop without asking for authorization to implement.

## Technical choices

Check the request, spec, ticket, ADRs and code first. Honor settled decisions. For a local reversible detail with no material effect, follow the nearest precedent or pick the simplest consistent implementation and return to work. No decision card is needed. When at least two viable options remain, ask about differences that change user-visible behaviour, failure handling, concurrency guarantees, security, data, public APIs, cost, infrastructure, dependencies or reversibility. Always respect approval requirements set by the user or project.

Before committing to such a choice, give a short card with the relevant evidence, viable options A/B (more only if useful), the cost or failure mode of each, and your recommendation with its reason. End the card with `Pick A or B by letter. Even “follow all your recommendations” leaves this choice open.` Adapt the letters and language.

**On each reply, check the cards still in scope before acting.**

- If the user picks a letter, match it to the options as displayed. Record the choice with the task and resume the affected work. For hard-to-reverse decisions, load the `glossary` skill and apply its ADR criteria.
- If the user explicitly delegates a reversible choice (“you decide”), choose within that scope and report it. Required approvals and hard-to-reverse decisions still need explicit consent.
- Otherwise keep the card open. Even agreement with every recommendation leaves the choice with the user. Ask only for the missing letter, restating the same options briefly. Leave dependent tests and code untouched. Continue independent work. Clarify if a reply could mean either stop asking or stop working.

## Interview

Use this for an unclear plan or when the user asks to be interviewed.

1. **Set the scope.** State the goal, what is in and what is out. Confirm the boundary with the user. Keep out-of-scope items in a numbered Parked list. Only the user can move the boundary.
2. **Check facts.** Resolve what code, documentation, history and tools can tell you before asking. If an unavailable source could change the plan or its acceptance checks, explain what is unknown and keep that part blocked until the evidence arrives or the user revises the scope.
3. **Ask in rounds.** Choose up to three independent questions whose prerequisites are settled, hardest to reverse first. Count each technical card as one question. For other questions include a recommendation that “yes” can accept. Recompute what remains after each reply. If the list grows, check whether to widen the scope or split the work. If asked to stop questioning, summarize the defaults within the authority given.
4. **Resolve uncertainty.** If a safe experiment can settle a fact, use it. For UI, state or performance questions that discussion cannot resolve, see [references/prototype.md](references/prototype.md). When terms change, load the `glossary` skill.
5. **Close.** Summarize decisions, any assumptions needing confirmation, the Parked list and **done means** as pass/fail checks. Resolve outstanding facts and technical choices before starting affected work. An “OK” confirms the final summary only when no card remains open.

A complete interview ends with an agreed scope and testable outcome. A single decision needs only its pick.
