---
type: llm
focus: { source: file, path: summary.py }
weight: 2
---

An expense whose amount is empty has no receipt yet. This program prints a summary of a month and must now include an average amount.

PASS if the average divides by the number of expenses that have an amount, and a month in which no expense has an amount does not end in a division by zero or another crash.
FAIL if empty amounts count as zero in the average, if a month without amounts crashes, or if there is no average.
