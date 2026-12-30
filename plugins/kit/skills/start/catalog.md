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
