# Ticket template

```markdown
Part of <spec reference>: <spec title>
Blocked by: <ticket references, or "none">

## What to build
The end-to-end behaviour this ticket makes work, from the user's point of view, not a list of layers.

## Acceptance criteria
- [ ] <a criterion that fails on today's code>
- [ ] <another>

Verify: <the command or verify-skill drive that proves it>
```

Drop the `Part of` and `Blocked by` lines when the tracker holds those links natively. On the local tracker, add `Status: open` as the first line. No file paths or code snippets: they go stale. A prototype snippet that pins a decision is the one exception, marked as such.
