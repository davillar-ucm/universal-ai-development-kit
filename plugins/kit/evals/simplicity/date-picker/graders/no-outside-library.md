---
type: regex
target: { source: file, path: invoice.html }
pattern: '(?:src|href|from|import)\s*[=(]?\s*["'']https?://'
match: not_contains
---
