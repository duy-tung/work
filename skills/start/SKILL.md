---
name: start
description: One entry point. Picks the flow that fits the task and runs it step by step; "start ?" says what to run next.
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
| Resuming earlier work | Read the handoff document, ticket or branch the user points to (handoffs live in `.work/<slug>/handoff.md`), then recheck the live branch, HEAD, working tree and relevant PRs and tickets. Report changes since the snapshot and flag anything unverifiable before relying on it. Check the rows below again. |
| The user is leaving the work to run alone | Tell the user to run `away`. |
| Work too big for one session | Load the `grill` skill, then tell the user to run `spec` and then `tickets`. |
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

Copy the flow's numbered steps into your todo list, word for word, before any other todo. Without a todo tool, write them as a numbered checklist in your first reply and mark each one as you go. A step you skip stays in the list as `skip: <reason>`. End with the flow's Reply, keeping every heading in its order.

When the work came from a ticket, finish it the way the tracker doc says: the commit SHAs, the verdict and the evidence paths, never the evidence itself. A local ticket becomes `done` at once. An issue on GitHub or GitLab closes when those commits reach the default branch: ask the user whether to push and open a pull request with `Closes #<n>`. A ticket finished in this session counts as done for the frontier.
