# Catalog

Paths are relative to this file. Read only what the task needs.

## flow

- **For:** taking a change from the idea to delivery.
- **Requires:** nothing.
- **Path:** `protocols/flow/`, one module per situation. Most tasks need one or two.

| Module | Use it if | Skip it if |
|---|---|---|
| `define.md` | An open decision would change the result: what the developer wants, how something external behaves, which design works, or how to split the work | The request already says what counts as done |
| `build.md` | You are going to write or change code and the task is not trivial | The change is trivial, or it is only a diagnosis |
| `debug.md` | Something fails and a first look does not show why | The cause is already clear, or nobody has seen a failure |
| `deliver.md` | The work goes to a branch, a pull request or production | It stays on the developer's computer for now |

## security

- **For:** building something sensitive without the usual holes, and reviewing what already exists.
- **Skip it if:** the change touches no accounts, secrets, outside input, money or personal data.
- **Requires:** nothing. It names optional tools, which need the developer's yes.
- **Path:** `protocols/security/`. When building, read only the modules of the pieces you touch: they become requirements and tests of the spec. For a review, start with `review.md`, which says how to choose the rest.

| Module | Use it if |
|---|---|
| `review.md` | They ask for a review, or the project is about to be published |
| `access.md` | Accounts, roles, admin areas, ids in URLs, sign-in, tables that the browser can reach |
| `secrets.md` | Keys, `.env`, encryption, or anything the code generates that nobody should guess: tokens, links, coupon codes |
| `inputs.md` | New input from outside: forms, uploads, imports, addresses, templates |
| `abuse.md` | Payments, coupons, stock, bookings, codes with attempts, anything with a limit or a cost per use |
| `operations.md` | Production settings, logs, dependencies, backups, CI checks |
| `compliance.md` | SOC 2, ISO 27001, ISO 27701, GDPR, or what to do with personal data |
| `third-party.md` | Before installing a plugin, a skill or an MCP server |

## scalability

- **For:** an application that slows down or fails with many users or much data.
- **Use it if:** there is a load problem, or a known volume to prepare for. Together with `flow` (debug) when it already fails.
- **Skip it if:** it fails with one user too, or nobody expects more load. Do not add it "just in case".
- **Requires:** nothing. k6 is optional.
- **Path:** `protocols/scalability.md`

## orchestration

- **For:** deciding between one agent and several, which model and effort, and how to keep a long task on course.
- **Use it if:** the work has large independent parts, will last more than one conversation, or will run without supervision. Also when they ask which model to use.
- **Skip it if:** it fits in this conversation. Most tasks do.
- **Requires:** nothing.
- **Path:** `protocols/orchestration.md`

## tokens

- **For:** finding what spends the most in Claude Code and reducing it.
- **Use it if:** they complain about the limits or the cost, or ask for less usage.
- **Skip it if:** the cost is that of a product that calls a model.
- **Requires:** nothing.
- **Path:** `protocols/tokens.md`

## council

- **For:** five independent opinions and an anonymous review on one decision.
- **Use it if:** undoing the decision is costly, and the developer has said yes to the cost: six subagents and several minutes. Offer it even when you are sure of your recommendation, because that is when an objection is easiest to miss.
- **Skip it if:** the choice is easy to undo, or a fact or a quick test would settle it.
- **Requires:** nothing.
- **Path:** `protocols/council.md`. They can also start it with `/kit:council`.

## prepare-repo

- **For:** leaving a repository ready for Claude to build, test and check its own work.
- **Use it if:** the developer asks for it, a new project is starting, or Claude cannot find or run the project's checks.
- **Skip it if:** the task is a feature or a fix and the test command already works.
- **Requires:** nothing.
- **Path:** `protocols/prepare-repo.md`

## handoff

- **For:** passing unfinished work to another person, tool or computer, or to a clean session.
- **Use it if:** whoever continues cannot open this conversation, or should start without its failed attempts. Also when you receive a handoff file.
- **Skip it if:** the developer continues on this computer. `/resume` or `/compact` is enough.
- **Requires:** nothing.
- **Path:** `protocols/handoff.md`

## Once you have chosen

Say in one short sentence what you picked and what you left out, and read it together with the code it affects. Right before the first change, say in two short sentences what you will change and what you decided.
