---
name: formal-verify
description: Formally verify one critical property of the code and leave a project skill that rechecks it, or bring an existing formal check back in line with the code.
license: MIT
disable-model-invocation: true
argument-hint: "[area, property or bug] | refresh"
---

# Formal verify

Run this skill only when the user asked for it by name, as a command or in words. If you loaded it on your own, stop and tell the user what it does and how to start it.

A test checks the cases someone thought to write. Formal verification checks every case in a stated scope: every order of steps in a model, every input up to a bound, or every input. Use it only where a bug costs the most and tests reach the least: concurrency, retries, state machines, parsers, unsafe code.

If a project skill named `formal-<area>` already exists and the user asked for a refresh, or the covered code changed since its sync commit, skip to [Refresh](#refresh).

## 1. Choose the target from the code

Find the promise whose break hurts users most and whose breaking case tests rarely reach: "a payment is captured at most once", "two writers never both hold the lock". If the user named an area or a bug, start there. Choose the strongest target, not the easiest to verify.

## 2. Let the question choose the tool

| The question | Tool |
|---|---|
| Can events happen in a bad order? | A model checker over a small model of the design; TLA+ is the default in any language. |
| Does the code itself hold for every input (memory safety, overflow, a data-structure invariant)? | A verifier that runs on the code, such as Kani for Rust, CBMC for C, or Dafny. |
| No verifier exists for the language | Property-based tests with generated inputs on the real code, not a hand model of it. |
| Must hold at every size, where a bound is not enough | A proof assistant. |

Prefer a tool the repo's developers can install and run. Propose the property, the tool and why in a few lines, and build only after the user agrees: installing a toolchain is their call.

## 3. Build the check to these standards

- **True to the code.** Every part of the model points to code a reviewer can open, uses the repo's names, and treats as one atomic step only what is one atomic step in the code.
- **Able to fail.** Break the code the property guards (remove a check, reorder two steps) and show the check catching it, as [references/safe-break.md](references/safe-break.md) describes. A check never seen failing proves nothing.
- **Findings stay findings.** When current code breaks the property, report the counterexample as steps in the code's own words. Keep the property and the model as strong as the promise, and leave product code alone unless the user asks.
- **Honest about scope.** State what is verified, under which bounds and assumptions, and what is left out.
- **Cheap to rerun.** One command, a pinned tool version, and a run short enough to use on every relevant change.

## 4. Leave a project skill

Write `.agents/skills/formal-<area>/SKILL.md` from [references/formal-skill-template.md](references/formal-skill-template.md), with the model, harness and property files beside it, and `agents/openai.yaml` with `interface.display_name` and `interface.short_description`. The skill records which files and functions each check covers and the commit at which the model last matched them: the **sync commit**.

If the repo uses Claude Code (AGENTS.md says so, there is a `.claude/` folder or a CLAUDE.md, or you are Claude Code), also write `.claude/skills/formal-<area>/SKILL.md` with the same name and description and this body: "This skill lives in `.agents/skills/formal-<area>/`. Read its SKILL.md from the repository root and follow it, resolving its paths from that folder."

Follow the new skill once, as the next agent would, on a scratch change that breaks the property, made and undone as [references/safe-break.md](references/safe-break.md) describes. It must catch the break, and pass again once the tree is back.

Tell the user what is verified, with which tool and why, the bounds, what the check found in plain words, how to run it, and what it does not cover.

## Refresh

When code changes and the model does not, the check keeps passing while describing code that no longer exists. That pass is the dangerous case. Edit only the verification (models, harnesses, properties, the project skill); report bugs instead of fixing them.

1. **Run it as it is**, and record the result before changing anything.
2. **Read every change** to the covered code since the sync commit, including renamed or moved functions and new code that touches the guarded state. Sort each change: no effect on what the model describes; the model no longer matches the code; the promise changed on purpose (cite the evidence: docs, tests, changelog); or the promise may be broken.
3. **Update from the code**, before rerunning, so the update is not shaped by what makes the check pass. Change a property only for a promise that changed on purpose, writing down the old wording, the new wording and the evidence.
4. **Rerun and judge.** A pass: break the new code the way the property guards, as [references/safe-break.md](references/safe-break.md) describes, and confirm the check still catches it. A failure: replay the counterexample step by step against the real code. A step the code cannot take means the model is wrong; fix the model. Every step possible means a bug: name the commit that introduced it and the harm in one sentence.
5. **Move the sync commit** to the commit you checked, only for checks that now match the code.

Report each check's outcome: in sync, updated, bug, or blocked (with exactly why). Keep verification updates in a change of their own, separate from any product fix.
