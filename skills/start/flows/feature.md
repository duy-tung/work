# Feature

Agree on the outcome, material decisions and acceptance checks before building.

1. Load the `grill` skill and run it to its Done. A ticket with acceptance criteria and a `Verify:` line counts as agreed behaviour.
2. If the work will not fit this session, stop and tell the user to run `spec`, then `tickets`.
3. Load the `trade-offs` skill. Wait for unresolved choices that need the user. Follow local precedent for routine details.
4. Record the starting commit for review. Load the `tdd` skill and confirm only unresolved choices that affect coverage.
5. Build and test vertical slices. Use the project glossary when present. Commit green slices when authorized, with hooks enabled. Stop affected work for new material decisions.
6. Load the `prove` skill. Check the agreed outcome on the real artifact, reusing current evidence where sufficient.
7. Load the `code-review` skill with the starting commit. Use the review depth the change warrants. For Act-on findings, settle consequential choices through `trade-offs` before fixing. Recheck the affected behaviour and confirm evidence covers the final state.

Reply, evidence before summary:

- **Not asked**: every technical choice the build made without the user's pick, the costliest to undo first, each with the other way it could go, or "none". A behaviour you derived from an agreed rule counts when the rule allowed another reading. Use the review’s Unasked list when available, then read the name of every test you added: a behaviour a test pins that the user had not seen before you built it belongs here too.
- **Evidence**: the sanitized output or evidence paths, from the final commit; what was not checked; then the verdict.
- **Open**: decisions left for the user.
- **Changed**: what users will notice, then what the next maintainer inherits.
- **Choices**: each technical choice and the option picked.
- **Door**: one-way or two-way, and the blast radius.
