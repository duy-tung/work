# Bug fix

You own the repro. The fix comes after it.

1. Build one command that goes **red** on this bug: it drives the real code path and asserts the user's exact symptom. Make it **tight**: deterministic, and seconds rather than minutes. Run it and paste the output. Form theories only once this command exists; if you cannot build one, stop and ask the user for access, a captured artifact or permission to add instrumentation.
2. Shrink the repro until every remaining part is needed to keep it red.
3. List 3 to 5 falsifiable hypotheses, most likely first, each with the prediction that would confirm it. Show the list, then test one at a time, changing one thing per probe. Tag every debug log with one unique prefix.
4. Load the `tdd` skill. Turn the repro into a regression test at a seam that reaches the real bug, and watch it fail. If no seam reaches the bug, record that as a finding instead of writing a shallow test.
5. Name the fix you would make and the nearest other way to fix it, with what a caller or a user would see differently. When that other way is viable, the fix is a choice: load the `trade-offs` skill, put it to the user, and wait for the pick before you change the code.
6. Fix the root cause, watch the test pass, and rerun the step 1 command.
7. If users can see the bug, load the `prove` skill.
8. Remove every tagged log and throwaway file. Commit the regression test and the fix, naming the confirmed hypothesis and pasting the red output in the message. Where the repo's hooks and CI accept a failing commit, commit the test first and the fix on top. Let every hook run; never pass `--no-verify`.

Reply, evidence before summary:

- **Not asked**: every choice the fix made without the user's pick, each with the other way it could go, or "none".
- **Evidence**: the red output before and the green output after, both raw, the green from the final commit.
- **Cause**: the root cause, and the hypothesis that confirmed it.
- **Guard**: the test that now catches it, or why no seam could.
