# Contract: <slug>

1. **Goal**: <one sentence>.
2. **Done means**: <a pass/fail check every iteration can run, such as "zero callers of the old parser, all parser fixtures pass, the old API deleted">. A duration is not a done check.
3. **Isolation**: a fresh branch `away/<slug>` off `<base>`, in its own worktree beside the main checkout at `<absolute path, filled in after the go>`. Never the default branch.
4. **Granted in advance**: commit without asking: yes. Claim and comment on tracker tickets: <yes or no>. Push the run branch: <yes or no>. Open a pull request: <yes or no>. Merge: no, unless written here.
5. **Budget**: <deadline with time zone, number of units, or number of attempts including retries>. A budget is not a done check.
6. **Escape hatch**: stop and write up why when the same check still fails after three different attempts, or a call needs the user and has no safe default.
7. **Always stop for**: force-pushing a shared branch, deploying, deleting data, messaging people directly (chat, email), spending money, and <anything else the user names>. Nothing above grants these; tracker comments are governed by item 4 alone.
8. **Standing orders**: <the user's own preferences, numbered. Every brief carries them word for word.>
