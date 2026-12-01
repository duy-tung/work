# Risk axis

An adversarial pass for one-way doors. Try to break the change, and prove each finding with a run: a failing test, a repro script, or command output that shows the wrong behaviour. Run repros in a scratch copy or a worktree, never in the user's checkout. For each finding, give the exact command, what it printed, and what the intent requires. A risk you could not run goes under **Unproven**, with the call chain that reaches the bad state, not "this could be null".

- **Correctness at the edges**: empty input, missing values, boundaries, encodings, overflow. Do both the happy path and the failure path work?
- **Root cause or symptom**: does the change fix the first place things go wrong, or guard against a state that should never exist? Read the callers and callees, not only the diff.
- **Repeat and crash**: what happens if this runs twice, or crashes halfway? If the answer depends on what was left behind, a reconciliation step is missing.
- **Shared state**: can two actors write the same file, row, branch or key? Is access serialized by structure (locks, ownership, sequential phases) or only by convention?
- **Proof**: is there a test or check that would catch this regressing? Does it check the real value, or a proxy such as a cache, a timestamp or a self-report?
- **Security**: trace user input to every dangerous sink (SQL, shell, eval, HTML). Check auth on new entry points, secrets in code or logs, and time-of-check to time-of-use gaps.
- **Blast radius**: what outside the diff depends on this behaviour: other callers, stored data, wire formats, other languages reading the same bytes, feature flags.
