# formal-<area> template

Write this as `.agents/skills/formal-<area>/SKILL.md`, with the model, harness and property files beside it. Replace every `<...>` with this repo's real names, paths and commands.

```markdown
---
name: formal-<area>
description: Check that <the promise, in plain words> still holds after a change to <the covered code>. Use before merging any change to <files or functions>.
---

# Formal check: <area>

## The promise
<One plain sentence: what must always or never happen.>
Harm if broken: <one plain sentence>.

## Coverage
| Check | Covers (files and functions) | Bounds and assumptions |
|---|---|---|
| <property name> | <path: function> | <e.g. 3 workers, 2 retries; network modelled as lossy> |

Sync commit: <sha>. The model matched the covered code at this commit.

## When to run
Any change to the covered code, or to code that touches the guarded state.

## Run
<One command, with the pinned tool version and how to install it.>
Expected on a clean tree: <pass, or the known findings listed below>.

## Reading a result
- Pass: the promise holds within the bounds above, on the model as it stands.
- Counterexample: replay it step by step against the code. A step the code cannot take means the model is wrong; a fully possible path is a bug.

## Updating
When a change is intended to alter the covered code, update the model from the code first, rerun, then break the new code on purpose to confirm the check still fails: save `git diff` to a temp file, make the break as one small edit with your editing tool, run the check, reverse that edit with the same tool, and confirm `git diff` matches the saved file (never `git checkout`, `restore`, `stash` or `reset`, which also wipe uncommitted work). Then move the sync commit. Change the promise only when it changed on purpose, with the evidence in the commit message.

## Known findings
<Counterexamples reported and not yet fixed, or "none".>
```
