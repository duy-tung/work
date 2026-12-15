# AGENTS.md

## Where things are
- Project words: GLOSSARY.md. Read it before naming anything.
- Decisions already made: docs/adr/. Reopen one only with new evidence.
- Coding standards: CODING_STANDARDS.md. The reviewer enforces them.
- Tracker, review policy and the failure watch list: docs/agents/.
- Project skills, including verify-<app> for proving a change works: .agents/skills/, with pointer copies in .claude/skills/ for Claude Code.

## Decisions
Follow existing decisions and local conventions for reversible details. Before changing public behaviour, security, data, cost or dependencies, resolve any unapproved choice with the user. Pause only affected work.

## Answers
- Every claim carries its evidence, or a label in the same sentence: measured, inferred or guess.
- Verify the outcome on the final state. Reuse matching evidence and redact secrets and personal data before saving or sharing output.

## Context
At the end of a phase, in this order: continue if the next phase needs this one verbatim and fits in the room left; clear if nothing here matters any more; hand off if the work moves to another tool, folder or person; delegate when independent work justifies the handoff; otherwise compact, with a note on what the next phase needs.

## Rules and what enforces them
| Rule | Enforced by |
| --- | --- |
<!-- One row per rule. A rule with an empty right-hand cell counts as a repeat: build the check. -->
