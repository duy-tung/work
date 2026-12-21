# Bug fix

You own the repro. The fix comes after it.

1. Reproduce the exact symptom on the real code path. Capture a failing check. For intermittent failures, narrow the conditions with logs, a trace or repeated runs. If evidence is still missing, report the gap and request only what is needed to reproduce it. Do not claim a fix without a failing case.
2. Reduce the case as needed to isolate the failure without losing the symptom.
3. Test the most likely cause with a probe that could disprove it. One confirmed cause is enough when it explains the evidence. If several causes fit, choose a probe that distinguishes them. Track any temporary logging for cleanup.
4. Before choosing the expected result for a regression test, check the agreed contract. If it leaves a material choice open (such as HTTP 403 versus 404 or different failure modes), load the `grill` skill for that one decision. Pause the affected work until the decision is settled.
5. Load the `tdd` skill. Reuse the failing check as the regression test if it reaches the bug and can stay in the suite. Otherwise add a test and watch it fail, or record why no suitable boundary exists.
6. Fix the cause and show the regression test passing. Rerun the original check if it covers a distinct path.
7. Remove temporary diagnostics. Commit when authorized, keeping hooks enabled. Apply the checks in the start flow before finishing.

Reply with the sanitized failure and passing evidence on the final state, confirmed cause and regression guard. Mention any remaining gap.
