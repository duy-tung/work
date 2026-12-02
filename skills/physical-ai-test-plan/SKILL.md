---
name: physical-ai-test-plan
description: Turn a model card, pull request, ticket or feature in a physical AI project into a test plan across six layers, from data to the robot, with measurable pass bars.
license: MIT
disable-model-invocation: true
argument-hint: "<model card, PR, ticket or feature>"
---

# Physical AI test plan

Run this skill only when the user asked for it by name, as a command or in words. If you loaded it on your own, stop and tell the user what it does and how to start it.

A plan for a system whose outputs are video, text and robot actions, where most checks are statistical. The plan is a file the team can review, not a chat message.

## 1. Understand the target

Read the target the user names: the PR diff, the ticket, the model card or the feature description. Then read how the project tests today: the test folders, CI config, eval scripts, golden sets and any test plan already written. For each model or tool the target touches, note its generation and version. When a fact about a model, library or benchmark is not in the repo, load the `research` skill.

## 2. Settle unknowns

List what the plan cannot decide alone: which checkpoint and precision ship, the acceptance metric and threshold, whether simulation or a real robot is available, the data that may not be used. When there are any, load the `grill` skill and ask, at most three questions a round. Record answers as facts in the plan.

## 3. Walk the six layers

For each layer in [references/layers.md](references/layers.md), decide whether the target touches it. For each layer it touches, write the checks: what is checked, how (script, golden set, judge, simulation, manual), the pass bar, the run count or seeds, and who or what runs it (CI on every PR, nightly, before release). A layer it does not touch gets one line saying why. Load the `glossary` skill when a term settles.

## 4. Rank

Order the checks by the cost of the failure they catch divided by the cost of running them. Mark the three to do first. Mark each check as existing, extend or new.

## 5. Write the file

Save it where the repo keeps test plans; with no convention, `docs/test-plans/<yyyy-mm-dd>-<slug>.md`. Shape:

```
# Test plan: <target>
Scope: <what is in, what is out>
Facts: <answers from step 2>
## First three
## Layer 1: Data in and curation
| Check | How | Bar | Runs | When | Status |
...
## Risks not covered
```

## Reply

The path to the plan, the first three checks in one line each, and the open questions. Suggest the user run `interrogate` on the plan before sharing it, and `eval-regression` once the golden set exists.
