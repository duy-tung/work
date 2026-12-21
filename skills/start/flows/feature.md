# Feature

Agree on the outcome, material decisions and acceptance checks before building.

1. Use agreed behaviour and acceptance checks from the ticket, spec or conversation. For unclear requirements, load the `grill` skill and complete the interview.
2. If the work will not fit this session, reuse existing tickets. If none exist, stop and suggest the user run `spec`, then `tickets`.
3. Follow local precedent for reversible implementation details. For a new consequential choice, including one found during implementation or review, load the `grill` skill for that decision only. Keep that choice out of tests, code and worker briefs until it is settled.
4. Load the `tdd` skill and confirm only unresolved choices that affect coverage.
5. Build and test vertical slices. Use the project glossary when present. Commit green slices when authorized, with hooks enabled.
6. Apply the checks in the start flow before finishing. Resolve blocking findings and revisit step 3 if a fix introduces a new choice.

Reply with the final evidence, verdict and what changed for users. Flag any material defaults, remaining risks and open decisions.
