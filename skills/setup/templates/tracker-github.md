# Tracker: GitHub Issues

Work lives in this repo's GitHub Issues. Use the `gh` CLI; it infers the repo from `git remote`.

File issues only into the user's own repo. In a fork, `gh` can default to the upstream parent: before the first `gh issue create` of a session, check the target with `gh repo view --json nameWithOwner`, and confirm it with the user when it is not theirs.

- **Create**: `gh issue create --title "..." --body-file <file>`.
- **Read**: `gh issue view <n> --json number,title,body,labels,state,comments`.
- **List open**: `gh issue list --state open --json number,title,labels --limit 200`, with `--label` to filter.
- **Comment**: `gh issue comment <n> --body "..."`.
- **Label**: `gh issue edit <n> --add-label "..."`. A spec carries the label `spec`.
- **Ticket under a spec, with its blocking edges**: on gh 2.94 or later, `gh issue create --parent <spec> --blocked-by <n> ...` (see `gh issue create --help` and `gh issue edit --help`). On older gh, make `Part of #<spec>: <spec title>` the first line of the body, and add each edge with `gh api --method POST repos/{owner}/{repo}/issues/<blocked>/dependencies/blocked_by -F issue_id=<blocker id>`, where the blocker id comes from `gh api repos/{owner}/{repo}/issues/<n> --jq .id`. Where neither works, put `Blocked by: #<n>, #<n>` at the top of the body.
- **Frontier**: the spec's open tickets whose blockers are all closed or finished in the current session or run, with no assignee, lowest number first. Count a ticket's open blockers with `gh api repos/{owner}/{repo}/issues/<n> --jq .issue_dependencies_summary.blocked_by`; 0 means none is open.
- **Claim**: `gh issue edit <n> --add-assignee @me`, before any other write.
- **Finish**: once the work is committed and verified, comment the commit SHAs, the verdict and the evidence paths, never the evidence itself: `gh issue comment <n> --body "..."`.
- **Close**: when those commits reach the default branch. Write `Closes #<n>` in the pull request that carries them; if they are already on the default branch, `gh issue close <n>`.
