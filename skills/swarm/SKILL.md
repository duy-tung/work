---
name: swarm
description: Fan out N parallel workers for coverage, a race, or competing drafts, then return one report or one grafted artifact.
license: MIT
disable-model-invocation: true
argument-hint: "<task> [coverage | race | arena] [N]"
---

# Swarm

Run this skill only when the user asked for it by name, as a command or in words. If you loaded it on your own, stop and tell the user what it does and how to start it.

Spend tokens for coverage or for a better shape. Copy the four phases into your todo list before launching anything.

## 1. Frame

1. State the done predicate and what the swarm returns: a report or one artifact.
2. Pick the shape and say it:
   - **coverage**: split the work into slices (files, scenarios, platforms, modules); every slice needs a result.
   - **race**: N workers on the same brief; declare the rule first: `first pass`, `rank all` or `best-of`.
   - **arena**: N workers draft the same artifact (a test plan, a harness, a design); you pick a base and graft the best of the rest. Write a rubric of 3 to 6 gradeable criteria before spawning; workers see only the task.
3. Pick N (default 3 for arena and race, one per slice for coverage) and the models. Mixing model families gives more different answers; `docs/agents/review.md` names what is available.
4. Give each worker its own writable output in an isolated worktree or `.work/<slug>/swarm/<n>/`. Before using `.work/`, check that Git ignores it and, if needed, add `.work/` to the file returned by `git rev-parse --git-path info/exclude`. When workers measure commits, each brief names the exact SHAs and the method (sample count, what one sample is, order).

## 2. Fan out

Start all N in one message, each a subagent with a fresh context window, in the background. Every brief stands alone: goal, scope, its slice or arm, how to verify, and what to report. Reports use `PASS`, `ISSUES` or `BLOCKED` with evidence; a worker that can prove a defect lists every one it can prove. Collect each result or record why it is missing. If a worker drops out, continue with the others and report the gap. Finish or cancel outstanding workers before returning.

## 3. Aggregate

- Drop a result that lacks the SHAs or method its brief named, and respawn that worker once; a second miss is a gap, and a gap is not a pass.
- coverage and race: apply the declared rule. Do not paste raw worker output.
- arena: read every draft end to end and score each against the rubric, criterion by criterion. Pick as base the one a maintainer could extend most easily. Walk each losing draft once for the one or two things worth porting, and fold them in by hand so the result reads as one piece. Drafts that converge are strong agreement: ship that shape. Drafts that wildly diverge mean the frame was vague: reframe and rerun rather than averaging.

## 4. Report

Load the `prove` skill and check the merged result like any other output. Then reply with one table (slice or arm, verdict, evidence), the issues in one line each, gaps and dropouts, and the rule you applied. For arena, add the base and why, each graft with its source, and what was rejected.
