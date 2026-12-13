# Good and bad tests

## Through the interface

```ts
// Good: observable behaviour through the public API
test("user can check out a valid cart", async () => {
  const cart = createCart();
  cart.add(product);
  const result = await checkout(cart, paymentMethod);
  expect(result.status).toBe("confirmed");
});

// Bad: coupled to an internal collaborator
test("checkout calls paymentService.process", async () => {
  const pay = mock(paymentService);
  await checkout(cart, paymentMethod);
  expect(pay.process).toHaveBeenCalledWith(cart.total);
});
```

```ts
// Bad: verifies through a side channel
test("createUser saves to the database", async () => {
  await createUser({ name: "Alice" });
  expect(await db.query("SELECT * FROM users WHERE name = ?", ["Alice"])).toBeDefined();
});

// Good: verifies through the interface
test("a created user can be fetched", async () => {
  const user = await createUser({ name: "Alice" });
  expect((await getUser(user.id)).name).toBe("Alice");
});
```

Signs of an implementation-coupled test: it mocks your own modules, tests private methods, asserts call counts or order, breaks on a refactor that keeps behaviour, or its name says how instead of what.

## Independent expected values

```ts
// Bad: recomputes the answer the way the code does, so it passes by construction
test("total sums line items", () => {
  const items = [{ price: 10 }, { price: 5 }];
  expect(total(items)).toBe(items.reduce((s, i) => s + i.price, 0));
});

// Good: a known literal
test("total sums line items", () => {
  expect(total([{ price: 10 }, { price: 5 }])).toBe(15);
});
```

## Mocking at boundaries

Mock only what you do not control: external APIs, time, randomness, and sometimes the database or file system (prefer a test database). Design those boundaries to be easy to replace:

- **Pass dependencies in.** `processPayment(order, paymentClient)` is easy to test; a function that builds its own client from environment variables is not.
- **One function per external operation.** `api.getUser(id)` and `api.createOrder(data)` each return one shape; a generic `api.fetch(endpoint, options)` forces conditional logic into every mock.

## Mock drift

A shipping API documents an empty result as HTTP 200 with `{"items":[]}`. A mock returning HTTP 404 for that case exercises a different branch. Take the fixture from the documented version or a sanitized response, include the status and body, and confirm the client shows an empty list. Exercise the error branch separately with a documented error. Refresh the fixture when the contract changes.
