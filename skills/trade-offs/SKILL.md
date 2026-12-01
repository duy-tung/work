---
name: trade-offs
description: Put every technical choice with two or more viable ways to the user as options with trade-offs and a recommendation, then wait for their pick instead of choosing silently. Use before writing code that commits to an approach, a library or service, a data shape, an API, a configuration or a failure behaviour; when a plan or a fix meets such a choice; and when the user asks for options.
license: MIT
---

# Trade-offs

Technical choices belong to the user, and the user should never meet one first in the diff. Make each choice quick to make: the facts that decide it, the real options, what each costs, and your recommendation. Then wait.

## What is a choice

Any decision about how the work is built that has two or more viable ways: the algorithm; where state lives and how instances share it; what happens when a dependency fails; a library, service or datastore; a schema, API or wire format; status codes and errors; configuration and where it lives; where code goes; names others will see, such as keys, endpoints, events and columns.

Not a choice: how code reads inside one module (formatting, local names, private helpers), which the coding standards settle. Already made: a pick the user gave in this conversation, the spec, the ticket or an ADR. Cite it and build on it. A consequence you derive from a pick is a choice of its own when the pick could be read another way.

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

One message carries at most three cards and eight lines, the choices needed earliest first; the rest go in the next message. Inside a grill round, grill's limits apply instead. "ok" accepts every one-line recommendation in the message, and a number with a few words changes one. A card takes the user's own letter, such as "Choice 1: A": a card is where a wrong pick costs most, so a blanket "ok" does not answer it, and the card's Pick line says so where the user answers. When "ok" comes back on a message with a card, ask for the card's letter in one line. Wait for the answer before building on any of them. A recommendation the user accepted is their pick.

When the user says to stop asking, take the recommendation for each two-way choice still open and list what you took. A one-way choice still waits for their word. Only words that tell you to stop asking or to choose for them count, in any language, such as "stop asking" or "you pick". Words that approve or tell you to go on, such as "continue" or "all as recommended", are an "ok", so a card in that message still needs its letter. When a reply could mean stop asking or stop the work, such as "enough", ask which in one line.

## After the picks

- Build what was picked. When the work shows a reason to change a pick, or meets a choice nobody made, stop and ask it the same way.
- Record each pick where the work's decisions live: the spec's Decisions, the ticket, or the commit message. A card that is a one-way door also gets an ADR with the options considered: load the `glossary` skill.

## Nobody to ask

In an unattended run, a two-way choice takes the recommendation and a log row with the word that reverses it. A one-way choice blocks the work that depends on it until the user picks.
