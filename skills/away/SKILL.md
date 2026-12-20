---
name: away
description: Run or resume unattended work against a written goal, budget and independent acceptance checks.
license: MIT
disable-model-invocation: true
argument-hint: "<goal, spec or tickets> [done: <check>] | resume <slug>"
---

# Away

Run this skill only when the user asked for it by name, as a command or in words. If you loaded it on your own, stop and tell the user what it does and how to start it.

Store the run in the main checkout at `.work/<slug>/`. Choose a short kebab-case slug. Use absolute paths across worktrees. For `resume <slug>` or existing state, go to step 2 before writing. Never replace another run.

## 1. Agree once

Before a new run, establish that the task has been done by hand or observed, the agent has the tools and signals to do it, each stage has a working check that can stop it, and repeated past failures have checks. Check the planned paths, available permissions and independent verification capability. If a prerequisite is missing, stop here and offer supervised work.

Run `git check-ignore -q .work/` before the first write. If needed, add `.work/` to the exclude file named by `git rev-parse --git-path info/exclude`. Confirm it is ignored. Write [contract.md](references/contract.md). For unresolved material choices, load the `grill` skill before the run. Read back the contract and wait for an explicit go. A request to review it grants no execution authority.

After approval, record the go, the resolved base commit and any absolute deadline with time zone in [progress.md](references/progress.md). Check the budget and permission to create local commits before setup. Create a sibling worktree with `git worktree add -b away/<slug> ../<repo>-away-<slug> <base-sha>`. Confirm the path, branch and permissions before any work. If local commits or the required paths are unavailable, report the blocker and stop. Capture a baseline from this unmodified tree. Keep the contract and done check fixed throughout the run.

For Pi, capture `pi-doctor --fingerprint` once at setup and on eligible resumes from the trusted installation if available. Record the compact runtime entry in progress. Use only valid schema 1 JSON. Otherwise mark the runtime unknown and discard raw output. Do not install anything or request more permissions for this check.

## 2. Resume safely

On explicit resume, after compaction or after an interruption, reread the approved contract and progress first. A missing or complete run is read-only. Report the recorded status and stop immediately, without remote calls or edits, even to the log. Ignore duplicate notifications for collected results. A draft with no work started needs approval in step 1.

Confirm the original approval and scope and check the deadline before any new action. Treat summaries as snapshots. Reconcile unit IDs, tested SHAs, check scope and receipts with the original records before relying on a summary. Check the registered worktree, branch, HEAD, working changes, evidence, open tickets and relevant PRs against live state. Resolve or defer drift without resetting branches or overwriting local edits.

After checking ownership and limits, compare the runtime entry to the previous snapshot. Preserve both observations on drift. Recheck only affected evidence. Defer work that would change approved providers, models, permissions or cost limits. A fingerprint cannot renew approval, restore budget or prove acceptance.

- Account for each running agent and shell job by ID before reassigning work. Collect existing results. An unknown or interrupted attempt stays charged. Investigate its diff and checks before deciding whether to retry. Never run two coordinators for one task. If another writer could still be active or the recorded branch is missing, stop and report the gap without changing the record. Once reconciled, resume only unfinished work and keep valid checkpoints.
- Reuse the original deadline, reservations and per-unit counts. Resume grants no extra budget or permissions. If expired, stop and report. Resume a stopped run only on an explicit request after clearing the recorded blocker. A completion notification alone cannot restart it.
- Older runs may have `decisions.tsv` instead of progress. Read the log, contract, report and Git history without editing the log. Carry forward only confirmed decisions, attempts and evidence into progress. If approval, budget or ownership cannot be established, report the gap and wait for clarification before continuing.

### Recover external actions

Only the coordinator may make granted tracker changes, push, open a PR or merge. Workers return proposals. Apply this protocol at every such step, including claims and final updates. Use the [receipts in progress.md](references/progress.md#external-actions) in the main checkout. For every snapshot change, write a complete temporary file beside it and rename it over the old file. Do not edit progress in place.

1. Before sending, check the grant and live state. For an exact existing result, record confirmation as below and skip sending. Otherwise save a `planned` row keyed by run, operation, target and approved purpose. Record the expected revision and SHA-256 of the approved payload separately. Compute it from the exact data, never from the command. If the snapshot fails, do not send. Wait for ownership, scope, deadline, budget and revision checks to pass before dispatch. Never batch those checks with the send. Pass the expected revision and same idempotency key where supported.
2. Read back the authoritative result after sending and on resume before any replay. Recompute the digest and check the exact target, actor, revision and payload. Include closed and merged PRs. For one exact match, atomically record `confirmed` with the remote ID, state and evidence before marking the run complete. Never repeat a confirmed action, even if later reverted. A separately authorized follow-up, such as pushing a reviewed fix to the same branch, needs a distinct purpose after the earlier intent is resolved. A receipt proves delivery only. Acceptance and issue closure still follow step 5.
3. A crash, timeout, missing receipt on an old run or empty search after a possible send can leave delivery unknown. Keep the intent, defer that action and its dependants, and report the gap. Block on a changed revision or payload, conflicting evidence or denied permission. Never create a new key to bypass uncertainty. Retry the identical request only within the original grant and budget, after proven non-delivery or while the server still guarantees deduplication for the key used on the original send. Persist the retry before sending. No refund or reset of implementation attempts.
4. Keep unresolved rows across every snapshot. Reconcile them before declaring completion. After a hard stop, report unresolved work without new external actions. When a local ticket needs both a status and a comment, check both and replace the file atomically once.

## 3. Select a unit

For a goal, group work into independently testable outcomes. Pilot the riskiest unknown first when the approach is uncertain. For tickets follow `docs/agents/tracker.md` or [the local tracker](references/tracker-local.md) in the main checkout. Skip spec cards. Read any linked parent spec before claiming or assigning, including decisions, test seams and acceptance criteria. A standalone ticket defines its own scope. Defer conflicting or missing linked requirements and their dependants.

Use `progress.md` for the run and the tracker for requirements. Check eligibility and the budget in step 4 before claiming work. A local checkpoint may feed later work inside this run unless the tracker requires an accepted dependency. It never closes a ticket. Claim eligible tickets only with the granted permissions. Keep local tracker writes in the main checkout. Check for an existing claim before making a new one. Claiming or commenting on remote issues requires explicit permission.

## 4. Work within the budget

Before starting work yourself, dispatching, retrying, resuming, claiming a ticket or starting a check, compare the clock and counters against every contract limit. Include in-flight work and reserve capacity for integration, verification and reporting. Charge each distinct unit once. Reserve and record each implementation attempt **before** starting it yourself or dispatching it. Retries and review fixes count. Changing the author never resets a limit. Honor both unit and attempt caps. When only acceptance capacity remains, proceed to step 5 within the reserve and remaining time. Time checks here are cooperative. Set actual worker limits and shell timeouts within the remaining allowance where supported.

1. Implement in the run worktree yourself by default, especially for small or dependent units. Honor explicit user and contract instructions about who implements. Otherwise delegate only a substantial independent unit with a clear interface and check when parallel work saves more time than coordination costs. Give each delegated unit a fresh worker and a [brief](references/brief.md). Keep one writer per worktree. Use background workers only for independent units in separate worktrees off the run branch when you can prepare integration or checks in parallel. Otherwise wait. Collect results, integrate one at a time and recheck the combined state. Track job and agent IDs as soon as issued. Disable completion triggers for passive servers and watchers where available.
2. The author runs the unit checks and saves sanitized evidence only under this run's `evidence/<unit>/` in the main checkout. Inspect the diff and results against baseline. Reuse passing unit checks for the same revision, inputs and environment. Run missing, stale or required checks. Independent acceptance still follows step 5. Reject regressions in the unit or the overall done check. Isolate a failed or ambiguous change before continuing independent work. Undo only changes known to belong to this attempt within the grant. If attribution is unclear, pause work in that tree.
3. For a passing, low-risk unit, record the commit and evidence under `checkpointed`. For high risk (auth, money, data migration or deletion, concurrency, public APIs, hard-to-reverse or very large changes), require the independent checks below immediately before dependants may proceed. Record a passing early check as `checkpointed` with its evidence. It stays provisional for final acceptance.
4. On failure, use the cause to change approach. After two unsuccessful attempts seek a fresh diagnosis if budget allows. Retry at most twice per unit altogether, including review fixes, and respect tighter contract limits. If permission is denied, block that unit and its dependants immediately. Do not retry the request, switch model or escalate access. Block exhausted units and their dependants. Continue only independent authorized work.

Choose only reversible defaults within the grant. Record consequential defaults and how to reverse them. Defer unresolved choices outside the grant or without a safe reversible default. Log unrelated problems without expanding scope. Honor all stop conditions. Repeat from step 3 while independent work is eligible within budget. When the last eligible unit finishes or remaining units need an accepted dependency, take pending checkpoints to step 5 within the reserve. If no work or acceptance is possible, go to step 6.

## 5. Accept the integrated result

When work is ready, no unit is eligible, or only acceptance capacity remains, check the integrated revision against the contract and each included unit. First collect or cancel the run's outstanding writers, including shell jobs that can change tested inputs. If the tree cannot be stabilized, stop without accepting it. Even a partial batch needs independent acceptance before any included ticket can finish. Never start acceptance past a hard limit.

- Load the `prove` skill. A fresh non-author must run the relevant acceptance checks on the real artifact. Self-checks alone leave the result INCONCLUSIVE, including when you wrote the change yourself.
- Load the `code-review` skill against the original base for final acceptance, or the unit base for an early review. For ordinary work one fresh reviewer may run the proof first and then review Standards and Spec. For high risk keep proof and the three review axes independent. Respect stricter project requirements. Reuse independent evidence only when its scope, inputs, environment and tested state still apply.
- A blocking finding or affected code change invalidates the relevant evidence, including dependants. Mark affected units pending or blocked. Return to step 4 only within each unit's original allowance. Review the fixes and recheck affected behaviour on the final state. Do not lower the done check.
- Mark a unit `verified` only when its integrated checks pass, independent review is complete and no relevant blocker remains. If a verified batch unlocks more tickets, use that result inside the run and return to step 3 within budget. Where the tracker requires formally closed dependencies, finalize the verified batch first. Otherwise finish tickets after the final tree check in step 6. Close remote issues only on merge to the default branch, using `Closes #<n>` in a PR if granted. Never mark the run complete until the whole done check passes, every required unit is verified and all required external actions are confirmed.

## 6. Stop and report

On success, exhausted budget, a stop request, an escape condition or no eligible work or acceptance left, record the stop reason before cleanup. Launch no further implementation. Collect or cancel only this run's agents and jobs. Record any unresolved activity and recheck the final tree for late changes. Invalidate stale verdicts and flag affected tickets. Leave unverified work open. For each still verified ticket, follow step 2 for final updates. Confirm the current state and finish it once with commit SHAs, verdict and evidence paths only within tracker grants, time and stop conditions. Report deferred updates, unresolved action keys and confirmed remote IDs. A required action with unknown delivery leaves the run stopped and incomplete.

Write `report.md` and reply with the outcome, stop reason, revision and worktree, checks and evidence paths, blockers, remaining budget and next action. Include material defaults and any PR's live status when relevant. Flag unavailable information. Keep secrets and personal data out of all records. No transcript audit or second reader is needed unless requested.
