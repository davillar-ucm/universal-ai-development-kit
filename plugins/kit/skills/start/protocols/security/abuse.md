# Security: abuse and payments

Here the code works as written, and somebody uses it in a way that costs money. No scanner finds these, because they depend on rules that only the business knows.

## 1. Write down the rules

Ask about the ones that are open, each with the answer you recommend, before you write code:

- **Discounts and coupons:** percentage, fixed amount or prepaid balance. The most that one use can take off, because a percentage of an order without a maximum has no maximum either. Uses in total and per customer, start and end, how a leaked code is stopped, minimum amount, products and channels where it is valid, whether two can be combined and in what order.
- **Going back:** what a cancellation or a refund returns, and whether the coupon can be used again.
- **Scarce things:** how long a cart, a seat or a booking is held without payment, and how many one person can hold.
- **What costs you per use:** messages, exports, calls to a model. How many per person and per day, and who gets a warning.

## 2. Checks

| Check | Test that confirms it | Source |
|---|---|---|
| The server calculates price, discount and total. What the client sends is ignored or refused | Send your own `price`, `discount` and `total` | [CWE-602](https://cwe.mitre.org/data/definitions/602.html) |
| Checking a limit and using it up is one single operation in the database: a unique constraint, an update with the condition inside, or a transaction with a lock | Twenty identical requests at the same time for the last use: exactly one works. Repeat it several times, and with two processes if production has more than one | [CWE-362](https://cwe.mitre.org/data/definitions/362.html), [PortSwigger](https://portswigger.net/web-security/race-conditions) |
| The total never goes below zero, with coupons combined, repeated and in another order, and with quantities of zero or less | One test for each rule in section 1 | [CWE-837](https://cwe.mitre.org/data/definitions/837.html) |
| Repeating a request does not charge or create twice | The same request twice, with the same idempotency key | [Stripe](https://docs.stripe.com/api/idempotent_requests) |
| Attempts are limited for sign-in, codes, recovery and coupon guessing, per account and per origin, with the count on the server | Go over the limit and then send the right code: it is still refused | [NIST SP 800-63B](https://pages.nist.gov/800-63-4/sp800-63b.html), [CWE-307](https://cwe.mitre.org/data/definitions/307.html) |

## 3. Only if the project has the piece

| Only if | Check | Test that confirms it | Source |
|---|---|---|---|
| Payment webhooks | The signature is verified on the raw body, with the provider's library. Each event id is processed once. The amount, currency and order match your own record | No signature, a changed body, the same event twice, and a paid amount that does not match | [Stripe](https://docs.stripe.com/webhooks), [CWE-347](https://cwe.mitre.org/data/definitions/347.html) |
| A page that says "payment completed" | The order is marked as paid by the webhook or by asking the provider, never because the browser arrived at that page | Open the page's address without paying | [Stripe](https://docs.stripe.com/webhooks) |
| GraphQL | The limit counts operations, not requests | One request with a hundred renamed sign-ins reaches the limit | [GraphQL](https://cheatsheetseries.owasp.org/cheatsheets/GraphQL_Cheat_Sheet.html), `v5.0.0-4.3.1` |
| Limits or permissions by IP address | The address comes from your own proxy | Send `X-Forwarded-For` by hand: the count does not restart | [MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/X-Forwarded-For), `v5.0.0-15.3.4` |

## Common mistakes

- Testing a limit with one request after another. It passes, and fails with two at once.
- A lock in the program's memory when production runs several copies.
- Inventing a business rule in silence, such as a coupon without a limit of uses. It goes first in the spec, as a decision.

---
Our own wording. Reviewed on 2026-12-30.
