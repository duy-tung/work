---
name: start
description: Pick a flow and track the outcomes needed for the task. Use "start ?" to find the next step.
license: MIT
disable-model-invocation: true
argument-hint: "<task> | ?"
---

# Start

Run this skill only when the user asked for it by name, as a command or in words. If you loaded it on your own, stop and tell the user what it does and how to start it.

## `?` or no task: what next

Look at where the work stands (the conversation so far, git status and branch, the open tickets on the frontier) and name the one skill to run next, with the reason, in two lines. Read a skill's SKILL.md before describing it: the skills of this set sit beside this one, at `../<name>/SKILL.md` from this file. A missing file means that skill is not installed; say so. Then stop.

## A task: pick a flow

Check the rows in order and take the first that fits; say which in one line. In the next line, state the user's goal in your own words and, when the task changes code, the smallest change you expect to meet it. Do not wait for a confirmation. The first four rows describe the situation, so they win over the kind of work.

| The task | Do |
|---|---|
| Resuming earlier work | Read the handoff, ticket or task record. Recheck branch, HEAD, worktree, relevant checks, PRs and tickets. Flag drift and unknown state. For an unattended contract in `.work/<slug>/`, read `progress.md` or legacy `decisions.tsv`, account for active work and remaining budget, then tell the user to run `away resume <slug>` if eligible. Stop there. For other work check the rows below again. |
| The user is leaving the work to run alone | Tell the user to run `away`. |
| Work too big for one session | Reuse an existing plan or tickets. For unresolved requirements load the `grill` skill. If a breakdown is still needed, tell the user to run `spec` and then `tickets`. |
| A ticket from the tracker | Read the ticket and its parent spec as described below before claiming it. Choose the flow that fits the ticket. |
| A read-only question: how does X work, why is Y like this, are we sure, X or Y? | [flows/investigation.md](flows/investigation.md) |
| Something is broken, failing or slow | [flows/bug-fix.md](flows/bug-fix.md) |
| One obvious edit that raises no design question | [flows/small-change.md](flows/small-change.md) |
| New or changed behaviour | [flows/feature.md](flows/feature.md) |

If no row fits, say so and ask.

## When starting a ticket

Resolve the ticket through `docs/agents/tracker.md` or the [local tracker](references/tracker-local.md) for `.scratch/`. State its title. Ask if the reference is ambiguous. Follow the tracker's parent link, a `Part of` reference or the local feature's `spec.md`. Read the parent spec for decisions, test seams and acceptance checks. Keep the work within the ticket.

A standalone ticket can proceed on its own. If a linked spec is inaccessible or conflicts with the ticket, resolve the gap before claiming or changing anything. Claim through the tracker once the scope is clear.

## Running a flow

Do small, clear work directly. Delegate for parallel work, a separate context or an independent check. Give each agent the goal, scope, constraints, acceptance checks and relevant evidence paths. Keep a single writer in each working tree. Parallel changes need separate trees and a check of the combined result.

Track multi-step work with a short todo or the existing task record. Keep one list of outcomes, unresolved decisions and checks. Skip the list for a single edit.

## Before finishing a change

High risk takes precedence over flow type and change size. Assess risk before work and again when the scope changes. Record the starting commit and existing local edits for changes that may need review. Honor project checks and explicit requirements throughout.

| Change | Checks |
|---|---|
| Routine, reversible edit or refactor | Run the narrowest check that can catch a regression. Self-check unless review is requested or required. |
| Ordinary bug fix | Reproduce the failure and protect the fix. Add review for a material unresolved risk. |
| Feature | Check the agreed behaviour and use one fresh reviewer for Standards and Spec. Without one, report incomplete review and keep the feature open. |
| Auth, money, concurrency, public APIs, deletion or migration of data, a diff too large for one sitting or other high risk | Require independent verification and separate review contexts for Standards, Spec and Risk, even for a tiny bug fix. |

For features, user-visible changes, high risk or an explicit proof request, load the `prove` skill. If the table, user or project calls for review, load the `code-review` skill with the starting commit. Reuse evidence only while it covers the same claim, inputs, environment, final state and independence requirement. After a fix, recheck affected behaviour and review affected findings on the final revision.

When the ticket passes acceptance and all required reviews and verification pass, finish it per the tracker instructions with commit SHAs, verdict and evidence paths. Keep unresolved tickets open. A verified local ticket becomes `done`. For a remote issue, respect tracker permissions and ask before pushing or opening a PR unless already authorized. Use `Closes #<n>` for closure on merge. Count verified work once when selecting the next ticket.

## Reply

Use the flow's short reply. Include any missing checks and why. Report material defaults or choices outside the agreement, the effects and how to reverse them. Check new test names and review findings for assumptions about behaviour. Resolve open consequential choices before doing dependent work. Omit empty sections and routine local details.
