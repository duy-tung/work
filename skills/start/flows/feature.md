# Feature

Agree on the outcome, material decisions and acceptance checks before building.

1. Use agreed behaviour and acceptance checks from the ticket, spec or conversation. For unclear requirements, load the `grill` skill and complete the interview.
2. If the work will not fit this session, stop and tell the user to run `spec`, then `tickets`.
3. Follow local precedent for reversible implementation details. For a new consequential choice, including one found during implementation or review, load the `grill` skill for that decision only. Pause dependent work until it is settled.
4. Record the starting commit for review. Load the `tdd` skill and confirm only unresolved choices that affect coverage.
5. Build and test vertical slices. Use the project glossary when present. Commit green slices when authorized, with hooks enabled. Stop affected work for new material decisions.
6. Load the `prove` skill. Check the agreed outcome on the real artifact, reusing current evidence where sufficient.
7. Load the `code-review` skill with the starting commit. Match review depth to risk. Apply step 3 before addressing Act-on findings. Verify the affected behaviour on the final state.

Reply, evidence before summary:

- **Not asked**: every technical choice the build made without the user's pick, the costliest to undo first, each with the other way it could go, or "none". A behaviour you derived from an agreed rule counts when the rule allowed another reading. Use the review’s Unasked list when available, then read the name of every test you added: a behaviour a test pins that the user had not seen before you built it belongs here too.
- **Evidence**: the sanitized output or evidence paths, from the final commit; what was not checked; then the verdict.
- **Open**: decisions left for the user.
- **Changed**: what users will notice, then what the next maintainer inherits.
- **Choices**: each technical choice and the option picked.
- **Door**: one-way or two-way, and the blast radius.
