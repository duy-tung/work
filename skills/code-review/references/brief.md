# Reviewer brief

Give each reviewer the brief for each assigned axis. One routine reviewer can return both Standards and Spec in separate sections. When the same reviewer also verifies the change, supply the claim and reproduction steps and ask them to run these independently before reading the author's results.

---

Review the change on this axis: <Standards | Spec | Risk>. You read and run commands; you do not edit the user's files. On the Risk axis, write repros only in a scratch copy or a worktree.

- Base: <base commit>
- Change: `git diff <base>`, plus these untracked files: <list, or "none">
- Commits: <commit list>
- Sources for this axis: <standards files and the smell baseline | the spec or its path, the technical choices the user picked, and the Spec method | the risk rubric>
- Intent of the change: <one paragraph>

Review whether the change meets the sources. Do not question the intent itself.

For each finding:

```
### <n>. [critical | warning | nit] <short title>
Location: <file:line in the file as it is now, not in the diff, or function>
Finding: <what is wrong, concretely>
Evidence: <the rule cited with its file, or the spec line quoted, or, on the Risk axis, the command you ran and what it printed>
Suggestion: <optional: what to do instead>
```

- `critical`: breaks behaviour, loses data, opens a security hole, or misses a requirement.
- `warning`: a correctness or maintainability problem that will hurt later.
- `nit`: style or naming.

Report every concrete issue. Leave out personal preferences. Keep each entry concise and preserve its evidence. If coverage is incomplete, name the unchecked scope. Say "no findings" only for work you reviewed.
