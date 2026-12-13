# verify-<app> template

Write this as `.agents/skills/verify-<app>/SKILL.md`. Replace every `<...>` with what the repo actually does.

```markdown
---
name: verify-<app>
description: Prove a change to <app> works by launching it, driving it the way a user does and saving evidence. Use after any change to <app>'s <surface> behaviour, before saying it works.
---

# Verify <app>

## Launch
<The exact command that starts <app> for verification from an empty data directory, including migrations and seed data. How to tell it is ready to use, not merely that a process answers. A short-lived CLI: build once, then run each drive in its own isolated session.>

## Doctor
<One read-only check that answers "is this instance worth driving?": process up, right build, port owned by this run, test account valid. The fix for each failure. Run it first whenever anything looks off.>

## Drive
<The harness recipe with this repo's real commands and selectors. Prefer stable handles: ARIA roles and names, data attributes, prompt strings, routes.>

## Evidence
<Redact secrets and personal data before saving or sharing evidence, including screenshots and HTTP payloads. What to capture. Save it under $EVIDENCE_DIR, the folder the caller names, or .work/<current branch>/evidence/ when none is named. Exercise the real user path, never test-only endpoints. Capture the action and the resulting state, not only the final screen. Check side effects: rows, files, messages. Mocks only where production already isolates the external system.>

## Cleanup
<How to stop what this run started, by its PID or session, never by process name. Cleanup removes instances and scratch data and keeps the evidence.>

## Helpers
<Each script in this folder, what it does, and how to call it.>

## Feature map
Read features/README.md, then the file for the feature you are proving. A proof covers every entry point the feature file lists; a skipped entry point is reported as skipped, never as verified through another path.
```
