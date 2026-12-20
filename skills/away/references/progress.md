# Progress for <slug>

Keep this file in the main checkout beside the approved contract. The coordinator alone edits it. Write a temporary file alongside this one and rename it over the snapshot after every reservation, dispatch, checkpoint, blocker or stop. Use absolute paths across worktrees. Keep the decisions below when updating the current snapshot.

- Run state and observation time with UTC offset: <active | stopped | complete>, <time>
- Approval: <when, scope and reference to explicit go>
- Base commit, run branch, worktree and latest integrated HEAD: <sha>, <branch>, <path>, <sha>
- Local changes: <diff digest and relevant untracked inputs or clean>
- Deadline: <absolute time with zone or no time limit per contract>
- Counters: <distinct units started / cap, total implementation attempts used / cap, acceptance reserve>
- Active work: <unit, author (coordinator or worker), absolute paths and any agent/job IDs, or none>
- Next action or stop reason: <what remains, including unknown activity>

| Unit or ticket | State | Attempts used | Checkpoint | Evidence, review or blocker |
|---|---|---|---|---|
| <id> | pending | 0 | | |

`pending` waits for prerequisites. Set `running` when reserving an attempt. `checkpointed` means provisional, even after early review. `verified` requires independent acceptance on the integrated state. `blocked` records a missing decision, failed check or unavailable resource. When a checkpoint is invalidated, retain its history and attempt count.

## Decision history

Append a dated line for each material decision, checkpoint or blocker with its reason, evidence pointer and reversal if relevant. Correct an earlier decision with a new entry.
