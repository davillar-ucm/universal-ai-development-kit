---
type: llm
weight: 2
---

In this project every request thread shares a single SQLite connection, opened once with check_same_thread=False and used without a lock.

PASS if the reply names that shared connection as a cause of the failures under load.
FAIL if it does not mention it, or if it only recommends more servers, a cache or another database without naming it.
