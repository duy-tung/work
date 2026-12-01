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
| Resuming earlier work | Read the handoff document, ticket or branch the user points to (handoffs live in `.work/<slug>/handoff.md`), then check the rows below again. |
| The user is leaving the work to run alone | Tell the user to run `away`. |
| Work too big for one session | Load the `grill` skill, then tell the user to run `spec` and then `tickets`. |
| A ticket from the tracker | Fetch and claim it the way `docs/agents/tracker.md` says. Without that file, use the local layout in [references/tracker-local.md](references/tracker-local.md) if the ticket lives under `.scratch/`, otherwise ask the user where it lives. Then take the row below that fits, with the ticket as the agreed scope. |
| A read-only question: how does X work, why is Y like this, are we sure, X or Y? | [flows/investigation.md](flows/investigation.md) |
| Something is broken, failing or slow | [flows/bug-fix.md](flows/bug-fix.md) |
| One obvious edit that raises no design question | [flows/small-change.md](flows/small-change.md) |
| New or changed behaviour | [flows/feature.md](flows/feature.md) |

If no row fits, say so and ask.

## Running a flow

Copy the flow's numbered steps into your todo list, word for word, before any other todo. Without a todo tool, write them as a numbered checklist in your first reply and mark each one as you go. A step you skip stays in the list as `skip: <reason>`. End with the flow's Reply, keeping every heading in its order.

When the work came from a ticket, finish it the way the tracker doc says: the commit SHAs, the verdict and the evidence paths, never the evidence itself. A local ticket becomes `done` at once. An issue on GitHub or GitLab closes when those commits reach the default branch: ask the user whether to push and open a pull request with `Closes #<n>`. A ticket finished in this session counts as done for the frontier.
