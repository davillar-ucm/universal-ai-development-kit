# Security: review

For auditing code that already exists: before publishing, before a merge that touches something sensitive, or when the developer asks. When you are building a feature, skip this file and use only the modules that fit it, as requirements and as tests.

A review ends in a report. It changes no project file until the developer chooses what to fix.

## 1. What the code does not say

Write these two lists first, and put them at the top of the report. Most serious findings are a difference between them and the code.

- **Sensitive data:** which fields, where they are stored, and who receives them.
- **Who may do what:** each role, including nobody signed in, partners and internal jobs, against each action, and on whose data.

Take them from the code and mark what you assumed. Where the intent is unclear, ask, and say which finding depends on the answer.

## 2. Modules

Read a module when the project has one of its signals. Inside a module, a row with "Only if" applies only when the project has that piece.

In the same message that opens the modules, tell the developer what you chose, in one short sentence and nothing else: "Modules: access, inputs and abuse. Not compliance, because you named no standard."

| Module | Signals |
|---|---|
| `access.md` | Accounts, roles, tokens, an admin area, ids in URLs, a database that the browser can reach |
| `secrets.md` | Keys, `.env`, random codes, encryption or comparison of secrets |
| `inputs.md` | Anything that arrives from outside: forms, APIs, files, messages |
| `abuse.md` | Money, coupons, stock, bookings, codes with attempts, anything that costs you per use |
| `operations.md` | It is going to run in production, or it has CI, dependencies or data that cannot be lost |
| `compliance.md` | The developer names a standard or a law, or asks about personal data |
| `third-party.md` | A plugin, skill or MCP server is about to be installed |

## 3. Check

Try each suspicion against a local copy with invented data. Reading the code tells you where to look, and the request that works is the evidence.

Active tests run only on the developer's own environment, or on one they name. Nothing that destroys data, no flooding, no real people's data, and payment providers only in test mode. If you find a real secret, name the file and the kind of secret, never its value.

## 4. Report

Open with the verdict in one sentence, then the two lists, then the findings from the most to the least severe. Every finding has all these parts:

> **High · Any customer can read another customer's invoices** (`api/invoices.py:40`, `v5.0.0-8.2.2`)
> **Evidence:** signed in as B, `GET /invoices/17` returned A's invoice.
> **Fix:** filter by the owner in the query.
> **Test that confirms it:** B asks for A's invoice and gets 404. It fails today.

| Severity | When |
|---|---|
| Critical | Someone without an account can reach other people's data, money, secrets or the server |
| High | Any ordinary user can do it, or it stops the service with little effort |
| Medium | It needs unusual conditions, or the damage is limited |
| Low | It makes another attack easier |

If you only read the code, write "read, not run" as the evidence. Cite an ASVS id only when you have one from a module or have looked it up.

Close with what you did not review, whether the backups and the checks on every push exist, and the fixes that need a decision. Say that nothing was found where you looked, never that the project is secure. Then ask which findings to fix. Each fix starts with its test failing. The last line names the modules you used and the ones you left out, with the reason.

## 5. The right tool for each moment

One per moment. They overlap, so adding them all costs more and finds little more.

| Moment | Tool | What it does not see |
|---|---|---|
| While Claude writes | `security-guidance`, with `ENABLE_CODE_SECURITY_REVIEW=0` to keep its fixed patterns and leave out the reviews that use a model | Logic, permissions, dependencies |
| Before merging something sensitive | `/security-review`. It needs a remote; if it fails with `ambiguous argument`, run `git remote set-head origin <branch>` | Older code, dependencies |
| Before publishing, with real users or sensitive data | `claude-security`, at low effort. Say first that it starts many agents and can take hours. It needs Python. Do not use its GitHub Action on a public repository: it can reveal a flaw before it is fixed | How the application behaves while running |
| The same project again, after many changes | [security-audit-skill](https://github.com/cloudflare/security-audit-skill), by Cloudflare, in its unit review mode, which runs none of the project's code. It keeps the previous result and reads only the files that changed. Say first how many agents it plans and the cost | One pass finds about half of what several find. How the application behaves while running |
| As an attack on a running copy, for a project with accounts or money | [Shannon](https://github.com/KeygraphHQ/shannon), only if the developer wants the running application attacked. It creates users and changes data: never in production. It needs Docker, WSL2 on Windows, and the approval of the model's provider for security work. Say the cost first | Dependencies, settings, business rules, and anything it does not manage to exploit |
| On every push | The CI checks in `operations.md` | Business logic |

The two plugins are in the official marketplace: `claude plugin install <name>@claude-plugins-official --scope local`. Turn `claude-security` off after using it, because it adds a fixed cost to every session.

For the one by Cloudflare: `npx skills add cloudflare/security-audit-skill@ff8913ca900023b4b50b7d0db54fb9c321d7d29f --skill security-audit -a claude-code`

---
Names of the risks from [OWASP Top 10:2025](https://top10.owasp.org/2025/) and ids from [ASVS 5.0.0](https://github.com/OWASP/ASVS/tree/v5.0.0), both CC BY-SA: cited, not copied. Tools: [security-guidance](https://code.claude.com/docs/en/security-guidance), [claude-security](https://code.claude.com/docs/en/claude-security). Reviewed on 2026-12-30.
