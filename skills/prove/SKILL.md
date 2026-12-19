---
name: prove
description: Verify a change on the real artifact when asked for proof, when the outcome is uncertain, or for user-facing or high-risk behaviour. Report evidence and a verdict.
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

For a changed behaviour, compare the old and new results. Reuse a result from another step if you can confirm the same claim, inputs, environment, final state and required independence. When the revision changes, rerun affected checks. Carry forward unaffected evidence only if you can show the tested artifact and its inputs are unchanged. Keep the original revision on that evidence. Take the old behaviour from output captured before the change, or from a separate worktree at the commit before it (`git worktree add <temp dir> <commit>`, removed afterwards with `git worktree remove`). The user's working tree is never checked out, stashed or reset for this.

After redaction, paste the failing and passing output or save the relevant captures where the verify skill says, by default `.work/<slug>/evidence/`, where `<slug>` is a short kebab-case name for the work, such as the branch or ticket. Before the first write there, run `git check-ignore -q .work/`; if it fails, add `.work/` to the file `git rev-parse --git-path info/exclude` names. Check side effects too: the row written, the file saved, the message sent.

Before writing, pasting or forwarding any evidence, redact credentials, cookies, tokens, personal data and sensitive content, including in screenshots. Retain only relevant, sanitized output, the reproducible command and HTTP status where applicable. Record the tested commit and any working-tree changes by diff digest and relevant untracked inputs. Never attribute a dirty run to a clean commit. After a review fix, verify the affected behaviour on the final artifact.

When a check passes too easily, suspect the check before the system. A check you have never seen fail proves nothing: break the change on purpose once, as [references/safe-break.md](references/safe-break.md) describes, and watch the check catch it.

A number needs more than one run. Before you measure a speedup, a latency, a throughput or an eval score, write down the result that would change the decision and the run-to-run noise you expect. Report the run count and the spread; a difference inside the spread is no difference. Name what limits the number, and rule out that it measured something other than the change.

## 4. Keep the author out of the verdict

For high risk (auth, money, concurrency, public APIs, data migrations, destructive changes, irreversible choices or a diff too large for one sitting), unattended acceptance or an explicit independence requirement, have a fresh agent verify steps 2 and 3 with only the claim, change and verify instructions. For a routine change one independent reviewer can also verify by running the checks before reading the author's evidence. Separate verification from review when risk is high or project rules require it. Use an authorized separate session if needed. For other low-risk interactive work the author may check directly. State who actually checked. If required independence is unavailable, report INCONCLUSIVE and the gap. A fresh reader of the author's output alone does not establish independent execution.

## 5. Give the verdict

- **VERIFIED**: the check ran on the real artifact and passed.
- **NOT VERIFIED**: it ran and failed.
- **INCONCLUSIVE**: it could not run, ran on the wrong surface, or the result is ambiguous. Behaviour a user can see that was checked below rung 5 is inconclusive. Inconclusive is not a pass.

Run missing checks that can change the verdict. Hand the user only what needs their access or judgement.

## Reply

Give sanitized before and after evidence with the tested revision, missing checks and the material risks, if any. End with who ran the checks (independent or self-checked), the evidence rung and the verdict. Distinguish observed results from inferences.
