# Bug fix

You own the repro. The fix comes after it.

1. Reproduce the exact symptom on the real code path. Capture a failing check. For intermittent failures, narrow the conditions with logs, a trace or repeated runs. If evidence is still missing, report the gap and request only what is needed to reproduce it. Do not claim a fix without a failing case.
2. Reduce the case as needed to isolate the failure without losing the symptom.
3. Test the most likely cause with a probe that could disprove it. One confirmed cause is enough when it explains the evidence. If several causes fit, choose a probe that distinguishes them. Track any temporary logging for cleanup.
4. Load the `tdd` skill. Reuse the failing check as the regression test if it reaches the bug and can stay in the suite. Otherwise add a test and watch it fail, or record why no suitable boundary exists.
5. Before fixing, check the agreed contract. If viable fixes differ in public behaviour (such as HTTP 403 versus 404), failure modes or other material effects, load the `grill` skill for that one decision. Wait for the pick before changing the affected code.
6. Fix the cause and show the regression test passing. Rerun the original check if it covers a distinct path.
7. If users can see the bug, load the `prove` skill.
8. Remove temporary diagnostics. Commit when authorized, keeping hooks enabled. Report the confirmed cause and regression evidence against the final state.

Reply, evidence before summary:

- **Not asked**: every choice the fix made without the user's pick, each with the other way it could go, or "none".
- **Evidence**: the red output before and the green output after, with sensitive values removed, tied to the final revision or tested working tree.
- **Cause**: the root cause, and the hypothesis that confirmed it.
- **Guard**: the test that now catches it, or why no seam could.
