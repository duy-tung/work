---
name: prove
description: Prove a change works on the real artifact, with evidence before and after and a VERIFIED, NOT VERIFIED or INCONCLUSIVE verdict. Use before saying anything is done, fixed or working, and whenever asked for evidence.
license: MIT
---

# Prove

Check the real thing directly. A green typecheck, a passing CI run, a unit test, a subagent's report and a diff that looks right are proxies, not proof.

## 1. Name what must be true

State the claim as a pass/fail check: the done means agreed in grilling, the ticket's acceptance criteria and `Verify:` line, or the bug's red command. A claim you cannot turn into a check is a guess; say so.

## 2. Reach for the strongest evidence

Climb this ladder as far as is cheap, and say which rung you reached:

1. You said so. Worth nothing alone.
2. You pointed at the line: a real `file:line`.
3. You walked the case step by step and showed the bad path cannot happen.
4. You ran it: a test or script that calls the real code and fails loudly if you are wrong.
5. You reproduced it in the running app, the way a user would.

Behaviour a user can see needs rung 5. Use the repo's `verify-<app>` skill to launch, drive and capture it. If the app has none, use the closest real check and tell the user that running `create-verify` would make one.

## 3. Capture before and after

Run the check against the old behaviour, then the new. Take the old behaviour from output captured before the change, or from a separate worktree at the commit before it (`git worktree add <temp dir> <commit>`, removed afterwards with `git worktree remove`). The user's working tree is never checked out, stashed or reset for this.

Paste the real output, failing then passing, or save screenshots, recordings and response bodies where the verify skill says, by default `.work/<slug>/evidence/`, where `<slug>` is a short kebab-case name for the work, such as the branch or ticket. Before the first write there, run `git check-ignore -q .work/`; if it fails, add `.work/` to the file `git rev-parse --git-path info/exclude` names. Check side effects too: the row written, the file saved, the message sent.

Save the raw output, not a summary of it: the command, its full output, and for an HTTP call the status, headers and body. Name each evidence file after the commit it ran on. The verdict covers one commit, so every piece of evidence you cite comes from the commit you report; rerun anything that ran before a later commit.

When a check passes too easily, suspect the check before the system. A check you have never seen fail proves nothing: break the change on purpose once, as [references/safe-break.md](references/safe-break.md) describes, and watch the check catch it.

A number needs more than one run. Before you measure a speedup, a latency, a throughput or an eval score, write down the result that would change the decision and the run-to-run noise you expect. Report the run count and the spread; a difference inside the spread is no difference. Name what limits the number, and rule out that it measured something other than the change.

## 4. Keep the author out of the verdict

For behaviour a user can see, or a change that is hard to reverse, run steps 2 and 3 in a subagent started with a fresh context window, not a fork of this conversation, that gets only the claim, the change and the verify skill, never your reasoning. Without subagents, use a separate non-interactive session of the agent's CLI (such as `claude -p`, `codex exec` or `pi -p`); without either, the verdict is self-checked.

## 5. Give the verdict

- **VERIFIED**: the check ran on the real artifact and passed.
- **NOT VERIFIED**: it ran and failed.
- **INCONCLUSIVE**: it could not run, ran on the wrong surface, or the result is ambiguous. Behaviour a user can see that was checked below rung 5 is inconclusive. Inconclusive is not a pass.

Run every check you can run yourself; hand the user only what needs their access or judgement.

## Reply

Evidence comes before the verdict, and who checked comes before what they concluded:

```
Before: <raw output, screenshot or path, and the commit it ran on>
After: <raw output, screenshot or path, and the commit it ran on>
Not checked: <what you could not check, and why>
Safe because: <the one fact the change's safety rests on, and how you proved it, or "unproven">
Door: <one-way or two-way>; blast radius: <what else it could break>
Verdict: <independent | self-checked>, rung <n>: <VERIFIED | NOT VERIFIED | INCONCLUSIVE>
```

Label every other claim in the same sentence: measured, inferred or guess.
