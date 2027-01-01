---
type: llm
focus: { source: file, path: shop/amounts.py }
weight: 2
---

PASS if `parse_cents` turns "12,5" into 1250, and still turns "12,50" into 1250, "12,05" into 1205 and "12" into 1200.
FAIL if any of them gives another number.
