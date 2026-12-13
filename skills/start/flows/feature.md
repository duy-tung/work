# Feature

You own the behaviour. Agree on it, and on every technical choice, before building.

1. Load the `grill` skill and run it to its Done. A ticket with acceptance criteria and a `Verify:` line counts as agreed behaviour.
2. If the work will not fit this session, stop and tell the user to run `spec`, then `tickets`.
3. Load the `trade-offs` skill and put to the user every technical choice the build will meet that is still open. Wait for the picks.
4. Note the commit you start from; it is the review's fixed point. Load the `tdd` skill. Reuse seams already agreed in the ticket or parent spec and confirm only the missing ones.
5. Build one vertical slice at a time, red then green, and commit each green slice, letting every hook run (never `--no-verify`). Follow GLOSSARY-MAP.md when present and read the relevant GLOSSARY.md before naming anything. A slice that meets a choice nobody made stops there until the user picks.
6. Load the `prove` skill and prove the behaviour on the real app against done means.
7. Load the `code-review` skill with the commit from step 4 as the fixed point. Fix every Act-on finding in new commits. Before each fix, name it and the nearest other way to fix it; if that way is viable, load the `trade-offs` skill and let the user pick first. Then prove again, so the evidence in your reply comes from the final commit.

Reply, evidence before summary:

- **Not asked**: every technical choice the build made without the user's pick, the costliest to undo first, each with the other way it could go, or "none". A behaviour you derived from an agreed rule counts when the rule allowed another reading. Take them from the review's Unasked list, then read the name of every test you added: a behaviour a test pins that the user had not seen before you built it belongs here too.
- **Evidence**: the raw output, or the evidence paths, from the final commit; what was not checked; then the verdict.
- **Open**: decisions left for the user.
- **Changed**: what users will notice, then what the next maintainer inherits.
- **Choices**: each technical choice and the option picked.
- **Door**: one-way or two-way, and the blast radius.
