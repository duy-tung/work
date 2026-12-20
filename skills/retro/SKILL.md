---
name: retro
description: Look back at a session and propose the cheapest change to the agent's environment for each mistake it made.
license: MIT
disable-model-invocation: true
argument-hint: "[session to review, default this one]"
---

# Retro

Run this skill only when the user asked for it by name, as a command or in words. If you loaded it on your own, stop and tell the user what it does and how to start it.

Improve the agent's environment, not the code, so the next session does not repeat this one's mistakes.

1. Load the `write-skill` skill for the writing rules.
2. Read the session as it happened: the transcript, not a summary of it. Default to the current session. [references/transcripts.md](references/transcripts.md) says where each harness keeps them; if you cannot find it, ask the user for the file.
3. List every place the agent lost time, made a mistake, or needed the user to correct it or hand it something it could have found itself. Give each a short class name, such as `wrong-test-command`. Identify the first action that went wrong, its consequence and the evidence.
4. For each, read the watch list `docs/agents/failures.md` (it may not exist yet) and the "Rules and what enforces them" table in AGENTS.md (if there is one). A class seen for the first time becomes a new watch-list line. A class already on the list is a **repeat**, and so is every rule in the table whose enforcement cell is empty; a repeat earns a fix. The watch list is append-only, one line per failure: `- <date>: <what went wrong, in one line> (class: <class>)`.
5. For each repeat, find the cheapest change that removes the whole class of error. Try the rungs in order and stop at the first that works:
   1. **Architecture or types** that make the wrong code impossible to write.
   2. **A deterministic check** (lint rule, pre-commit hook, CI job) whose error message says how to fix it. Read the repo's existing checks and CI first: a check that exists but is not wired up is the finding, and a repo where no check runs automatically is a finding of its own.
   3. **A test** at an agreed seam.
   4. **A line in CODING_STANDARDS.md**, only for a judgement call the reviewer must apply.
   5. **A pointer** in AGENTS.md or a doc to something the agent could not find, or better access to information: logs, read-only access to a service.
   6. **A skill change**, written by the `write-skill` rules.
6. Audit relevant instructions in AGENTS.md, CLAUDE.md and skills. For each redundant line, point to the existing check. For a possible no-op, propose a blind trial with just that line removed, following `write-skill`. Keep unverified guardrails intact. Also flag unnecessarily expensive tool calls.
7. In one table, show each failure, its location in the transcript, first time or repeat, the proposed change and its rung. Rank by severity, then recurrence. Then stop. Change nothing until the user picks.
8. Apply only what the user picks, and append the new watch-list lines, creating the file if needed. For an approved repeat fix, reuse the closest test or evaluation. Keep a minimal sanitized example of the failure and a nearby valid case the fix must allow. Record the starting conditions, expected effects and how to check them. Use a simulation for external writes.
9. For each approved repeat, show the original failure and verify both cases on the revised state. A new check must go red for the intended reason. If needed, [break the code safely](references/safe-break.md). Report missing evidence and leave unproven fixes open. Only remove a reminder once the replacement check works or the approved blind trial supports the cut. Then fill its rule's enforcement cell in the AGENTS.md table.

A check that keeps firing on good code is a candidate for deletion, not for an exception.
