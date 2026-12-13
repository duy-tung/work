---
name: trade-offs
description: Surface consequential technical choices and wait for the user to decide. Follow clear precedent for small reversible details. Use for design alternatives, public behaviour, contracts, dependencies, security, cost and failure modes.
license: MIT
---

# Trade-offs

Make consequential choices visible before committing to them. Explain the facts, real options, costs and recommendation. Wait for the user to choose.

## What is a choice

Ask when viable options differ in user-visible behaviour, failure handling, correctness under load, security, cost, external dependencies, infrastructure, shared data, public contracts or cost of reversal. Ask also when the user wants options or the project reserves the decision.

Use the user's prior pick, spec, ticket or ADR when it settles the question. For a local, easily reversed choice with a clear precedent and none of the impacts above, follow the precedent without waiting. Mention the precedent when the choice matters to maintainers. Ask about unresolved choices when the precedent is unclear. Treat a consequential ambiguity in an earlier pick as a new choice.

## Before you ask

Look up what decides it: what already runs (a cache, a gateway, a queue, a scheduler), the scale (instances, traffic, data size), how the codebase already does the same thing, the coding standards and the ADRs. Label each fact measured, inferred or guess.

## Two sizes

A choice whose options differ in correctness under concurrency or failure, new infrastructure or dependencies, cost, security, a data or API contract, or how hard it is to undo gets a **card**:

```
**Choice <n>: <what is being decided>** (<one-way or two-way> door)
Facts: <each fact, labelled>

|   | Option | How it works | Wins | Costs, and when it breaks |
|---|---|---|---|---|
| A | | | | |
| B | | | | |

Recommended: <letter>, because <the fact it rests on>. <Another letter> instead if <condition>.
Pick: answer with a letter; "ok" does not pick a card.
```

Give two to four real options, judged on the same columns. Include the simplest that could work, and one that needs no new code (configuration, a service already running) when it is viable.

Every other choice gets **one line** in a numbered list, the recommendation first, following the codebase where it already has a way:

```
C1. <what>: <recommended> (or <alternative>, <alternative>): <why, in a few words>
```

## Asking

One message carries at most three cards and eight lines, the choices needed earliest first; the rest go in the next message. Inside a grill round, grill's limits apply instead. "ok" accepts every one-line recommendation in the message, and a number with a few words changes one. A card takes the user's own letter, such as "Choice 1: A": a card is where a wrong pick costs most, so a blanket "ok" does not answer it, and the card's Pick line says so where the user answers. When "ok" comes back on a message with a card, ask for the card's letter in one line. Wait before building on any unanswered choice. Continue independent work when possible. A recommendation the user accepted is their pick.

When the user says to stop asking, take the recommendation for each two-way choice still open and list what you took. A one-way choice still waits for their word. Only words that tell you to stop asking or to choose for them count, in any language, such as "stop asking" or "you pick". Words that approve or tell you to go on, such as "continue" or "all as recommended", are an "ok", so a card in that message still needs its letter. When a reply could mean stop asking or stop the work, such as "enough", ask which in one line.

## After the picks

- Build what was picked. If a pick must change or a new decision needs the user under the rules above, pause only the dependent work and ask.
- Record each pick where the work's decisions live: the spec's Decisions, the ticket, or the commit message. A card that is a one-way door also gets an ADR with the options considered: load the `glossary` skill.

## Nobody to ask

In an unattended run, a two-way choice takes the recommendation and a log row with the word that reverses it. A one-way choice blocks the work that depends on it until the user picks.
