# GLOSSARY.md format

```md
# <Context name>

<One or two sentences: what this part of the system is and why it exists.>

## Language

**Order**:
A request from a **Customer** to buy one or more products.
_Avoid_: purchase, transaction

**Invoice**:
A request for payment for an **Order**, sent to its **Customer** after delivery.
_Avoid_: bill, payment request

**Customer**:
A person or organization that places an **Order**.
_Avoid_: client, buyer, account
```

Rules:

- **Be opinionated.** When several words name one concept, pick the best and list the rest under `_Avoid_`.
- **Keep definitions tight.** One or two sentences on what the thing is, not what it does.
- **Bold other glossary terms inside a definition.** Write a term the definition mentions as `**Order**`, and let the sentence say how the two relate.
- **Only this project's terms.** General programming ideas (timeouts, retries, error types) stay out, however often the project uses them.
- **Group under subheadings** when clusters appear; a flat list is fine otherwise.

## Several contexts

When the repo has genuinely separate contexts, a `GLOSSARY-MAP.md` at the root lists them and how they relate:

```md
# Glossary map

## Contexts
- [Ordering](./src/ordering/GLOSSARY.md): receives and tracks customer orders
- [Billing](./src/billing/GLOSSARY.md): invoices and payments

## Relationships
- **Ordering → Billing**: Ordering emits OrderPlaced; Billing turns it into an Invoice.
```

Each context keeps its own `GLOSSARY.md` and `docs/adr/`; decisions that span contexts stay in the root `docs/adr/`.
