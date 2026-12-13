---
name: interrogate
description: Send several adversaries to break a design, test plan, measurement or code change. Keep only reproducible findings.
license: MIT
disable-model-invocation: true
argument-hint: "[what to attack, default the branch diff]"
---

# Interrogate

Run this skill only when the user asked for it by name, as a command or in words. If you loaded it on your own, stop and tell the user what it does and how to start it.

Adversaries try to break the target. A finding survives only when a run proves it. Report the findings; apply no fixes.

## 1. Frame

The target is what the user names: a design, a test plan, a measurement or code. Otherwise it is the branch diff from its merge base with the default branch, through the working tree. State the intent in your own words from the user's message, the commits and the description. Ask when the intent is unclear.

## 2. Fan out

Start 3 adversaries in parallel, each a subagent with a fresh context window and its own scratch copy or worktree. Use different models when the harness offers them, as `docs/agents/review.md` names; otherwise one model with different angles: one on correctness at the edges, one on whether the proof measures the real thing, one on what the target leaves out. Give each the target, the intent and this brief:

> Break this. Prove each finding with a run against the real thing: a failing test, a repro script, a probe of the data, a repeated measurement, or command output that shows the wrong behaviour. For a plan or design, run a prototype or probe the current tree. Report each finding with a title, the exact command, what it printed, and what the intent requires. Leave out anything you did not run: style, naming, and risks that need a future change to matter. No findings is a valid result.

## 3. Verify

Keep each scratch copy until verification. For a review of working changes, include the relevant staged, unstaged and untracked inputs in each copy. Keep secrets out of copies and reports. Check the command is safe to run, then reproduce the finding on the same inputs, including relevant uncommitted files. Record the revision and inputs. A changed or unavailable input leaves a gap to report. Keep only reproduced failures that break the intent. Merge findings that share a root cause.

## Reply

- **Intent**: the restatement.
- **Findings**: for each verified finding, the command, its output, how it breaks the intent, and which adversaries found it. Say "no verified findings" when none survive.
- **Dropped**: per adversary, how many findings were dropped and why. Report any unverified gaps separately.
