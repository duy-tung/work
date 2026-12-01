# ADR format

ADRs live in `docs/adr/` and are numbered in sequence: `0001-<slug>.md`, `0002-<slug>.md`. Scan the folder for the highest number and add one.

```md
# <Short title of the decision>

<One to three sentences: the context, what was decided, and why.>
```

That is the whole template. The value is in recording that a decision was made and why. Add a section only when it earns its place:

- **Status** (`proposed`, `accepted`, `superseded by 0007`) when decisions get revisited.
- **Considered options** when the rejected alternatives are worth remembering.
- **Consequences** when a downstream effect is not obvious.

## What qualifies

All three must hold: hard to reverse, surprising without context, a real trade-off. Typical cases:

- The architecture's shape: "the write model is event-sourced, the read model is projected into Postgres".
- How contexts talk: "Ordering and Billing communicate through events, not synchronous calls".
- Technology with lock-in: the database, the message bus, the auth provider; not every library.
- Ownership and scope: "Customer data belongs to the Customer context; others hold only its ID". The explicit no is as valuable as the yes.
- A deliberate departure from the obvious path, so nobody "fixes" it later.
- A constraint the code cannot show: compliance, a partner's latency contract.
- A rejected alternative whose rejection is not obvious, so it is not proposed again in six months.
