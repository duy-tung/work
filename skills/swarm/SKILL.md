---
name: swarm
description: Split work across independent agents for coverage, a fair race or competing drafts within the available concurrency.
license: MIT
disable-model-invocation: true
argument-hint: "<task> [coverage | race | arena] [N]"
---

# Swarm

Run this skill only when the user asked for it by name, as a command or in words. If you loaded it on your own, stop and tell the user what it does and how to start it.

Track the goal, independent outputs, aggregation rule and final check. Use the concurrency, tool permissions and budget the host actually provides.

## 1. Frame

1. State the done predicate and what the swarm returns: a report or one artifact.
2. Pick the shape and say it:
   - **coverage**: split the work into slices (files, scenarios, platforms, modules); every slice needs a result.
   - **race**: N workers on the same brief; declare the rule first: `first pass`, `rank all` or `best-of`.
   - **arena**: N workers draft the same artifact (a test plan, a harness, a design); you pick a base and graft the best of the rest. Write a rubric of 3 to 6 gradeable criteria before spawning; workers see only the task.
3. Pick N (default 3 for arena and race, one per slice for coverage). Use only permitted models and respect pinned roles. If a budget exists, pass the remaining limit to each worker.
4. Separate outputs using worktrees or `.work/<slug>/swarm/<n>/`. Read-only agents return results to the parent. Check Git ignores `.work/` before writing there, adding it to the file returned by `git rev-parse --git-path info/exclude` if needed. For measurements, specify SHAs, sample count, unit and order.

## 2. Fan out

Use fresh contexts and disjoint outputs. Run independent arms concurrently up to host limits, in foreground if required. Batch coverage or arena when needed. A first-pass race requires equal starts and comparable resources. If that is impossible, ask to reduce N or change the rule before launching. Never rank staggered arms by finish time.

Give each worker the goal, scope, arm, verification method and report format. Collect PASS, ISSUES or BLOCKED with evidence. Record missing arms. Finish or cancel outstanding work before returning.

## 3. Aggregate

- Drop a result that lacks the SHAs or method its brief named, and retry once within the remaining budget; a second miss is a gap, and a gap is not a pass.
- coverage and race: apply the declared rule. Do not paste raw worker output.
- arena: read every draft end to end and score each against the rubric, criterion by criterion. Pick as base the one a maintainer could extend most easily. Walk each losing draft once for the one or two things worth porting, and fold them in by hand so the result reads as one piece. Drafts that converge are strong agreement: ship that shape. Drafts that wildly diverge mean the frame was vague: reframe and rerun rather than averaging.

## 4. Report

Load the `prove` skill and check the merged result like any other output. Then reply with one table (slice or arm, verdict, evidence), the issues in one line each, gaps and dropouts, and the rule you applied. For arena, add the base and why, each graft with its source, and what was rejected.
