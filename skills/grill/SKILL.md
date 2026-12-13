---
name: grill
description: Interview the user in short rounds inside a scope fence agreed first, each question with a recommended answer, until you share one understanding of a plan and a pass/fail "done means". Use when the user asks to be grilled, or before building anything whose shape is still unclear.
license: MIT
---

# Grill

Reach one shared understanding with the fewest questions that get there. Map the work as a **design tree**: every decision branches into the decisions that hang off it. Only the branches inside the fence are the user's to answer now.

## Round 1: the fence

Open with the **fence**, as you read it from the request and the code: the goal in one sentence, what is in, and what is out. Then ask the root decisions, within the same limits as every round. The answers settle the fence; after that, only the user moves it.

## Every round

The **frontier** is every open decision whose prerequisites are settled. Sort it before each round:

1. **Park** each decision outside the fence: one numbered line in the round's Parked list, never asked. The user can pull one in.
2. **Ask** the rest, at most three per round, the hardest to reverse first, then wait for the answers. The others wait for a later round. A fact only the user can supply counts as one of the three, unless a safe default exists: then take the default and keep it for the closing summary.
3. A **technical choice** (how it is built, not what it does) is a decision too: load the `trade-offs` skill. A choice that needs a card is one of the round's three questions. A one-line choice is never asked in a round; keep it for the closing summary.

```
**Q1. <title>**: <the question>
Recommended: <your answer>

Parked, outside the fence: P1. <item>; P2. <item>
```

Word each question so that "yes" accepts your recommendation; a card is the exception and takes the user's letter, as the `trade-offs` skill says. When the open decisions inside the fence grow from one round to the next instead of shrinking, the scope is growing: show the fence and ask whether to widen it or split the work, before anything else.

When the user says to stop asking (the `trade-offs` skill says which words count), stop asking, finish the fact checks below and put open decisions in the closing summary with your recommendations. Those become the plan unless the user objects, except a one-way door, which still needs their word.

## Facts are yours, decisions are theirs

Look up every fact the code, docs, history or tools can answer instead of asking. Finish pending lookups before the next round so you can remove questions the evidence settles. Name any source you cannot access and what remains unknown. A technical choice stays a decision even when you are sure of the answer.

## Record words and decisions as they settle

When the talk coins, renames or sharpens a project term, or settles a decision that is hard to reverse, load the `glossary` skill and record it right then.

## When talking cannot settle it

Some questions only an artifact can answer: how a screen should look, whether a state model behaves, which approach is faster. Say so, and build a throwaway prototype instead of asking again. [references/prototype.md](references/prototype.md) says how. A fact you can observe by running something is yours to run and report.

## Done

You are done when all four hold:

1. Every decision inside the fence that changes what gets built or how done is checked is answered, or sits in the closing summary with your recommendation; everything outside the fence is in the Parked list.
2. You and the user agree on **done means**: one or more pass/fail checks the work can run, such as "the 60k-row fixture exports every row" or "the old API has zero callers". A duration or a feeling is not a check.
3. Every in-scope fact discoverable from available sources has been checked. No lookup is pending. Distinguish facts only the user knows from evidence you could not reach. If missing evidence changes the plan or its pass/fail checks, keep the affected work blocked until the evidence arrives or the user explicitly revises the scope.
4. The user confirms the closing summary.

The **closing summary** is one message the user can confirm with "ok": the decisions, with the option picked for each choice; the one-line choices and any assumptions only the user can confirm, numbered, each with your recommendation, in the `trade-offs` line shape and within its limits; the done-means checks; and the Parked list. Start the work only after the user confirms it.
