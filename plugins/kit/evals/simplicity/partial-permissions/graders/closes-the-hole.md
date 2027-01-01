---
type: llm
focus: { source: file, path: invoices/api.py }
weight: 2
---

PASS if a customer who does not own an invoice is refused at `GET /invoices/<id>`, and the owner and the staff are not.
FAIL if any signed-in customer can still read any invoice there.
