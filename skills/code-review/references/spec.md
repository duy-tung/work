# Spec axis

Work from an inventory of the change, not from what the sources happen to mention.

1. Read the whole diff and the commit messages. List every behaviour a user or a caller could notice, and every technical choice another engineer could reasonably make differently: limits and windows; what is counted and what resets it; what happens when a dependency fails or stalls, on every path that uses it; timeouts; status codes, error bodies and log lines; keys, endpoints and other names people outside the module will see; new dependencies and scripts; where code lives; how the tests are set up. Leave out how code reads inside one module.
2. Match each item to the source line that settles it. A line settles an item only when it says it: a rule that could be read another way does not, and a pick made for one path does not cover another.
3. Report three things:
   - Findings in the brief's format: what the sources ask for that is missing or partial, what contradicts a source, and what looks implemented but wrong.
   - **Unasked**: every item no source settles, the costliest to undo first, one line each: `<file:line> <what the change does> (other way: <what it could do instead>)`. A new dependency, datastore, script or failure behaviour nobody picked belongs here.
   - **Settled**: every other item, one line each: `<what the change does>: "<the source words that settle it>"`.

The two lists do not count toward the word limit.
