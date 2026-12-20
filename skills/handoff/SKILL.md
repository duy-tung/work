---
name: handoff
description: Write a handoff document so a fresh session, another tool or a colleague can pick up the work.
license: MIT
disable-model-invocation: true
argument-hint: "[what the next session is for]"
---

# Handoff

Run this skill only when the user asked for it by name, as a command or in words. If you loaded it on your own, stop and tell the user what it does and how to start it.

A handoff turns this session into a file that travels. Use it when the work moves to another harness, another folder or repo, or another person, or to fork off a side task without derailing this one. Staying in the same tool and folder, the cheaper moves come first: continue, clear, or a subagent.

When a run record exists, read `contract.md` and `progress.md` (or legacy `decisions.tsv`) first. Reconcile with Git, outstanding agents and jobs. Link the record and note the remaining budget, stop reason and any drift. Leave the original state and budget intact. Handoff grants no new permissions or restart.

Write `.work/<slug>/handoff.md`, where `<slug>` is a short kebab-case name for the work, such as the branch or ticket. Before the first write there, run `git check-ignore -q .work/`; if it fails, add `.work/` to the file `git rev-parse --git-path info/exclude` names. When the next reader is on another machine or is another person, ask the user where the document should go instead: a ticket comment, a shared doc.

Start the document with the current date, time and UTC offset in ISO 8601. Add a warning that this is a snapshot. Tell the next reader to check the live branch, HEAD, working tree, pull requests and tickets before acting. Record the observed commit and any uncommitted work. Mark unavailable state as unknown.

- **Goal**: what the work is for, and done means if it was agreed.
- **State**: List completed and ongoing work with exact IDs, tested SHAs and recorded states. Link each unit to its source or sanitized evidence. Keep test scope, environment, conditions and uncertainty. Preserve each external action's logical key and receipt status. A timeout alone leaves delivery unknown. Reconcile before any retry.
- **Decisions**: what was decided and why, including approaches tried and rejected, so the next session does not retry them.
- **Open**: questions not yet settled, and who settles them.
- **Next**: the next steps, in order.
- **Skills**: the skills the next session should load or run, by name.

Point at specs, tickets, ADRs, commits and diffs by path or link instead of copying them. Replace secrets, tokens and personal data with `<redacted>`. If the user said what the next session is for, shape the document around that.

Reply with the document's location and a one-line prompt to read it and recheck live state before resuming.
