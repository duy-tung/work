---
name: away
description: Run work unattended under a written contract, with a pass/fail done check, an append-only decision log and a morning report.
license: MIT
disable-model-invocation: true
argument-hint: "<goal, spec or tickets> [done: <check>]"
---

# Away

Run this skill only when the user asked for it by name, as a command or in words. If you loaded it on your own, stop and tell the user what it does and how to start it.

Make an unattended run auditable: a contract before it starts, a decision trail while it runs, and a report the user can read without opening the transcript.

Run state lives in `.work/<slug>/` in the main checkout, where `<slug>` is a short kebab-case name for the run: `contract.md`, `decisions.tsv`, `evidence/` and `report.md`. Before the first write there, run `git check-ignore -q .work/`; if it fails, add `.work/` to the file `git rev-parse --git-path info/exclude` names. Refer to these files by absolute path once work moves into the run worktree.

## 1. Check the run has earned trust

All four must hold. Check what you can, and ask only about the rest:

1. The task has been done once by hand, or watched while an agent did it, so what good looks like is known.
2. The agent has the tools and signals a person would use: the verify skill, the test command, the logs.
3. Every stage can prove its work and stop the line: done means is a check that runs, and the verify skill works.
4. Failures that repeated in earlier runs have become checks.

If one does not hold, say which, and offer to run the work with the user watching instead.

## 2. Write the contract while the user is here

Fill [references/contract.md](references/contract.md) into `.work/<slug>/contract.md`. Resolve missing terms now. For consequential choices, load the `grill` skill before the run and record each pick in the standing orders. Read back the contract and wait for an explicit go. A request to see the plan is not approval.

After the go, create the run branch in its own worktree beside the main checkout, `git worktree add ../<repo>-away-<slug> -b away/<slug> <base>`, so it never shows up as untracked files inside the repo. Write the worktree's absolute path into the contract.

## 3. Plan the units

- **From tickets**: take the frontier as `docs/agents/tracker.md` says, in edge order, skipping anything labelled `spec`. Without that file, read tickets in the layout of [references/tracker-local.md](references/tracker-local.md), editing those files in the main checkout. Before claiming a ticket or assigning it, read its parent spec when one exists. Follow the tracker parent, `Part of` or the local feature’s `spec.md`. Pass the agreed decisions, test seams and acceptance checks into the worker brief. A standalone ticket sets its own scope. For a missing linked spec or conflicting requirements, log and defer that unit and its dependants. Claim ready tickets before workers start. On GitHub or GitLab, only claim or comment with the explicit tracker permission in the contract.
- **From a goal**: split it into small units that each end in a check. Riskiest unknown first; the verification harness, and a baseline captured from the unchanged code, come before any feature.

Run the first unit through the whole loop as a pilot, and tighten the brief with what it teaches, before the rest.

## 4. Loop

Keep going without asking for confirmation: the contract already answers what you would ask. Begin every iteration by rereading the contract and the last rows of `decisions.tsv`, so the run survives compaction.

Run one unit at a time in the run worktree. Units that share no files may run in parallel only when each worker has its own worktree branched from the run branch, merged back one at a time.

1. **Brief a subagent with a fresh context window** for the unit with [references/brief.md](references/brief.md). A new unit always gets a new worker. Use a separate session only when authorized. If the parent implements, still require independent verification.
2. **Read the diff yourself.** Inspect the commits and checks. Retry only within the remaining budget. Narrow the scope after a context limit or replay the brief after a dropped connection. Report tool or permission failures without switching model or escalating privileges. After two retries at most, log and defer the unit.
3. **Prove it independently.** Load the `prove` skill, and run its check in a subagent with a fresh context window, never the worker, giving it the unit's absolute evidence path.
4. **Review.** Load the `code-review` skill on the unit's commits. Act-on findings go to a new worker with a full brief, and the unit is proved again: a verdict covers one commit. Each item on the review's Unasked list is a default you applied: log it.
5. **Keep or discard.** Keep the unit when its own check is VERIFIED and the done check is no worse than before; otherwise revert it. A change that "might help" stays only once a check proves it.
6. **Log** one row per unit, per pivot and per default you applied, each `choices made` line of a worker's report included: `<this skill's folder>/scripts/log.sh <absolute path to decisions.tsv> <phase> <decision> <why> <evidence> <result>`. Each cell is one plain line, and evidence is a pointer (a commit, a path, a `file:line`), never a paragraph. The log is append-only; a wrong call gets a new row that supersedes it.
7. **Finish the ticket** the way the tracker doc says: commit SHAs, verdict and evidence paths, never the evidence itself. A local ticket becomes `done`; on GitHub or GitLab, comment only if the contract grants tracker comments. A ticket finished in this run counts as done for the run's frontier. Issues close when the run's commits reach the default branch: the run's pull request, if the contract grants one, carries `Closes #<n>` for each; otherwise the report lists them. Then recompute the frontier.

Stay inside the contract. Log unrelated problems and their impact for later. For an unplanned reversible decision within the granted scope, choose a safe default and log how to reverse it. For hard-to-reverse, unauthorized or unresolved decisions with no safe default, defer the unit and its dependants. Report options and a recommendation. Continue only independent, authorized work. Always-stop actions require the user.

Before dispatch and retry, check the actual budget, including outstanding work. For time limits compare the clock to the deadline and reserve time for verification and reporting. For count limits reserve each unit or attempt before starting it. Never start work beyond the limit. Pass the remaining allowance to each worker and collect or cancel pending work on stop.

## 5. Stop

- **The done check passes**: load the `prove` skill and prove the whole against the contract on the real artifact.
- **Budget exhausted, escape hatch triggered or no eligible work left**: stop and report progress, evidence, remaining work and the reason. An unmet or unverified goal stays open.

A plateau is a reason to change approach, not to stop. The done check stays exactly as the contract wrote it.

## 6. Report

1. **Audit the log against the transcript.** Every row maps to something that happened, and every evidence pointer resolves and shows what the row claims. A missing fork or pivot gets a new row; a wrong row gets a superseding one.
2. **Second reader.** A fresh subagent or an authorized separate session reads the log against the transcript and lists what the user should look at first: weak evidence, skipped checks, risky calls, anything a skim would miss. Run it on another model family only if `docs/agents/review.md` allows that model to see transcripts. Without either, do the reading yourself and say so.
3. **Write `<main checkout>/.work/<slug>/report.md`** and reply with it:
   - the contract, and the done check's final state;
   - units verified, not verified, inconclusive and blocked, each with its evidence path;
   - commits, branches, the worktree path and pull requests, each pull request with its live state from the forge (`gh pr view` and `gh pr checks`, or their equivalents), not a worker's last report;
   - defaults applied, each with the word that reverses it;
   - open items, with the card of every choice waiting for the user, and the next action;
   - **Attention**: the second reader's list, headed by the model that wrote it. "No flags" is a valid list.
