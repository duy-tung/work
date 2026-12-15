# Worker brief

Fill every field. A field you cannot fill means the unit is not scoped yet.

```
GOAL: <the unit's outcome, in one sentence>
WORKTREE: <absolute path of the worktree to work in; touch nothing outside it except the EVIDENCE folder>
SCOPE: <the files or areas it may change>
CONTEXT: <pointers only: ticket link, spec path, earlier commits, notes>
ACCEPTANCE: <the criteria that fail today and must pass, including the agreed test seams from the parent spec if present>
CHOICES: <the technical choices already picked for this unit>. For a reversible choice within the grant, use a safe default and report how to undo it. Otherwise block that unit and report the options.
BUDGET: <remaining units or attempts assigned to this worker, or deadline with time zone and current time. Stop and report unfinished work at the limit>
VERIFY: <the command or verify-skill drive that proves it>
EVIDENCE: <absolute path to .work/<slug>/evidence/<unit>/ in the main checkout>
FORBIDDEN: <what it must leave alone: other units' files, everything on the always-stop list>; skipping hooks with --no-verify
STANDING ORDERS: <copied word for word from the contract>
REPORT: return exactly these lines:
  status: done | blocked | failed   (your claim; the verdict comes from an independent check)
  commits: <shas>
  verify output: <sanitized, failing before and passing after>
  evidence: <paths>
  choices made: <each technical choice CHOICES did not settle, the option taken and why, or "none">
  unsure about: <anything, or "nothing">
```
