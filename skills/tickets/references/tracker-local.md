# Tracker: local markdown

Work lives as markdown files under `.scratch/` in the main checkout, one folder per feature.

- **Spec**: `.scratch/<feature>/spec.md`.
- **Tickets**: `.scratch/<feature>/issues/<NN>-<slug>.md`, numbered from `01` in dependency order, one ticket per file.
- **Header lines** at the top of each ticket: `Status: open`, `claimed` or `done`, and `Blocked by: <NN>, <NN>` or `Blocked by: none`.
- **Frontier**: tickets with `Status: open` whose blockers are all `done`, lowest number first.
- **Claim**: set `Status: claimed` and save, before any other write.
- **Comment**: append under a `## Comments` heading at the bottom.
- **Done**: once the work is committed and verified, set `Status: done` and append the commit SHAs, the verdict and the evidence paths under `## Comments`.
