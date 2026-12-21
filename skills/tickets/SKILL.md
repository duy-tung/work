---
name: tickets
description: Split a spec into vertical-slice tickets with blocking edges, or show the ready frontier with "tickets next".
license: MIT
disable-model-invocation: true
argument-hint: "<spec link or path> | next [spec]"
---

# Tickets

Run this skill only when the user asked for it by name, as a command or in words. If you loaded it on your own, stop and tell the user what it does and how to start it.

Read `docs/agents/tracker.md` for every tracker operation below. If it does not exist, tell the user that `setup` records their tracker, and meanwhile use the local layout in [references/tracker-local.md](references/tracker-local.md).

## `next`: the frontier

First find open tickets whose posted commits are already on the default branch (`git merge-base --is-ancestor <sha> <default branch>`) and offer to close them. Then list the tickets ready to start: open, every blocker done or closed, nobody assigned. Show each with its title and what it delivers, lowest number first. If no ticket is ready, distinguish blocked or claimed work from an empty backlog.

When all tickets are done, read the spec and later comments. Report completion from the tracker, using recorded acceptance without repeating the review. If a decision still needed for acceptance is unresolved, name it and report the spec as unfinished. Ignore ideas deferred beyond this spec or marked out of scope. If the spec is inaccessible, say what remains unknown. Keep any gaps in the audit trail separate from the list of open decisions. Stop without changing the tracker.

## Split a spec

1. Read the spec in full, with its comments. Follow GLOSSARY-MAP.md when present. Explore the code enough to use the relevant glossary and respect the ADRs. Look for a prefactor that would make the rest easy, and make it the first ticket.
2. Draft **tracer-bullet** tickets. Each one cuts a narrow but complete path through every layer it needs (data, logic, interface, tests), is demoable or verifiable on its own, and fits one fresh session. Give each its **blocking edges**: the tickets that must be done before it can start.
3. Give each ticket acceptance criteria that fail on today's code, and one `Verify:` line naming the check that proves it: a test command, a drive through the verify skill, or both.
4. A **wide change** (one mechanical edit across many call sites, such as a rename) is the exception to vertical slices. Sequence it as expand, migrate, contract: add the new form beside the old, migrate callers in batches, each batch its own ticket, then delete the old form in a final ticket blocked by every batch.
5. Show the breakdown as a numbered list: title, blocked by, what it delivers. Ask whether the granularity is right, whether each edge is real, and what to merge or split. Too many tiny tickets is the most common mistake: when in doubt, merge. Iterate until the user approves.
6. Publish in dependency order, blockers first, so every edge can name a real ticket. Use the tracker's native parent and blocking links where it has them, and [references/ticket-template.md](references/ticket-template.md) for the body. Leave the spec itself open and unchanged.

Reply with the tickets and their edges, and the frontier: the tickets that can start now.
