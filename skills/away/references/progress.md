# Progress for <slug>

Keep this file in the main checkout beside the approved contract. The coordinator alone edits it. Write a temporary file alongside this one and rename it over the snapshot after every reservation, dispatch, checkpoint, blocker or stop. Use absolute paths across worktrees. Retain the decisions below when updating the snapshot.

Preserve exact IDs, tested SHAs, conditions and uncertainty in summaries. Link each result to its environment and sanitized evidence.

- Run state and observation time with UTC offset: <active | stopped | complete>, <time>
- Approval: <when, scope and reference to explicit go>
- Base commit, run branch, worktree and latest integrated HEAD: <sha>, <branch>, <path>, <sha>
- Local changes: <diff digest and relevant untracked inputs or clean>
- Runtime at setup and eligible resume: <Pi version, source revision or unknown, profile and runtime hashes, session model and thinking if known, configured roles and classifier, extension versions, or unknown>
- Deadline: <absolute time with zone or no time limit per contract>
- Counters: <distinct units started / cap, total implementation attempts used / cap, acceptance reserve>
- Active work: <unit, author (coordinator or worker), absolute paths and any agent/job IDs, or none>
- Next action or stop reason: <what remains, including unknown activity>

| Unit or ticket | State | Attempts used | Checkpoint | Evidence, review or blocker |
|---|---|---|---|---|
| <id> | pending | 0 | | |

`pending` waits for prerequisites. Set `running` when reserving an attempt. `checkpointed` means provisional, even after early review. `verified` requires independent acceptance on the integrated state. `blocked` records a missing decision, failed check or unavailable resource. When a checkpoint is invalidated, retain its history and attempt count.

For Pi, copy only the fields above from `pi-doctor --fingerprint`. Keep the initial entry and append changes to the decision history. Distinguish configured defaults from the model reported by the session. Note observed child model overrides separately. Treat missing versions and untracked packages as gaps. Never save credentials, machine paths from diagnostics or the session transcript.

## External actions

Add this table only for runs with external writes. Preserve it when replacing the snapshot. One row per logical action. Keep retry times and observations in the decision history. Never store tokens, raw requests or private payloads.

| Stable key | Expected revision and request digest | Delivery | Remote ID and state | Last observation and evidence |
|---|---|---|---|---|
| <run / host / repo / operation / target / purpose> | <approved SHA or precondition, digest> | planned | unknown | <time with zone, pointer> |

Use the head and base branches for PR creation, the PR number for a merge, the ref for a push and the ticket plus purpose for a comment. Distinct targets need distinct keys even when the text matches. Keep the same key across retries, agent changes and restarts. A separately approved follow-up uses a distinct purpose and preserves the previous row. Hash the exact approved request body in UTF-8, without volatile headers. For a structured action with no raw body, hash compact JSON of its semantic fields with keys sorted recursively, no trailing newline. Record the encoding used. With no payload, hash the empty byte string. Never hash the shell command instead. Changed inputs require reconciliation and a new decision.

For a `planned` action, compare the live target, exact request and revision. Check actor and ownership. If the service cannot establish who made the change and there is no equivalent proof, leave delivery unresolved. A single matching result becomes `confirmed`. For example, attach the number and actual state of a matching closed PR. Never reopen it to make the table look current. If the outcome cannot be established, leave it `planned`, record the blocker and preserve the original counts. Record later drift separately from the original confirmation.

## Decision history

Append a dated line for each material decision, checkpoint or blocker with its reason, evidence pointer and reversal if relevant. Correct an earlier decision with a new entry.
