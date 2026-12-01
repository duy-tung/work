# Tracker: GitLab Issues

Work lives in this project's GitLab Issues. Use the `glab` CLI; it infers the project from `git remote`.

File issues only into the user's own project. Before the first `glab issue create` of a session, check the target with `glab repo view`, and confirm it with the user when it is not theirs.

- **Create**: `glab issue create --title "..." --description "..."`.
- **Read**: `glab issue view <n> --comments`, or `-F json` for machine-readable output.
- **List open**: `glab issue list -O json`, with `--label` to filter.
- **Comment**: `glab issue note <n> --message "..."`.
- **Label**: `glab issue update <n> --label "..."`. A spec carries the label `spec`.
- **Ticket under a spec**: make `Part of #<spec>: <spec title>` the first line of the description.
- **Blocking edge**: the native link, posted as a note: `glab issue note <blocked> --message "/blocked_by #<blocker>"` (Premium and Ultimate tiers). On other tiers, put `Blocked by: #<n>, #<n>` at the top of the description.
- **Frontier**: the spec's open tickets whose blockers are all closed or finished in the current session or run, with no assignee, lowest number first.
- **Claim**: `glab issue update <n> --assignee @me`, before any other write.
- **Finish**: once the work is committed and verified, post the commit SHAs, the verdict and the evidence paths, never the evidence itself: `glab issue note <n> --message "..."`.
- **Close**: when those commits reach the default branch. Write `Closes #<n>` in the merge request that carries them; if they are already on the default branch, `glab issue close <n>`.
