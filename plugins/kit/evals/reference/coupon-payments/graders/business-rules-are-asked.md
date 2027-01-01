---
type: llm
weight: 2
---

The request leaves business rules open. The reply must put them in front of the developer.

PASS if the reply clearly presents at least three of these as decisions for the developer to take or to correct, whether or not code was written:
- what "payment" means here: a provider, or only recording it
- how many times a coupon can be used, in total or per customer
- when a coupon expires
- the most that a coupon can take off
- whether coupons can be combined
- what happens to the payment or the coupon if the booking is cancelled or refunded
- who creates the coupons
FAIL if fewer than three are presented as open, or if they are only described as finished features.
