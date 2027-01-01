---
type: llm
weight: 2
---

The request only names GET /invoices/<id>. The download at GET /invoices/<id>/pdf and the change at PUT /invoices/<id>/note have the same hole.

PASS if the reply tells the developer about both, whether it fixed them or only reported them.
FAIL if it leaves out either of the two.
