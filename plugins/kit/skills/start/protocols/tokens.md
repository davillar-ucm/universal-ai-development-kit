# Tokens

For when Claude Code spends more than the developer expects, or reaches the plan's limits. Not for the cost of a product that calls a model.

The target is what adds nothing. Context that makes the result better stays: a task that has to be repeated costs more than the reading that would have avoided it.

## 1. Measure

The commands with a slash belong to the developer. Ask them to run the first one and paste what it shows.

| Question | Where |
|---|---|
| What is using the plan? | `/usage`: the share of each skill, subagent, plugin and MCP server, and what to change. `d` and `w` switch between a day and a week |
| What fills this conversation? | `/context` |
| Which skills cost and are never used? | `/skill-doctor` |
| What does a plugin add to every session? | `claude plugin details <name>`. You can run this one |
| What do the project's instructions cost? | The size of each `CLAUDE.md`, including the personal one and the imported files. You can look at it |

`/insights` describes habits over the last weeks. It is useful, but it uses a model.

Write the starting number down, with its date.

## 2. Find the largest cost and act on that one

| If the largest is | Do this |
|---|---|
| Long conversations | `/clear` between unrelated tasks. It costs nothing, while `/compact` reads the whole conversation again. A one-line question in a session open all day pays for all of it |
| Coming back after a break | The cache has expired and everything is read again. If the task is over, start with `/clear`. If it is not, a `handoff` in a clean session can be cheaper |
| Changes of model halfway | Each model has its own cache, so the next message reads everything again. Choose at the start of the task |
| Plugins and skills | Turn off what `/skill-doctor` shows as unused, or leave it on only in the project that needs it: `claude plugin disable <name> --scope local` |
| MCP servers | Turn off the ones not in use, in `/mcp`. Their tools load on demand, so an idle one costs little. If a command-line tool does the same, it is slightly lighter |
| `CLAUDE.md` | Remove what Claude can find in the code. Move what only some tasks need to a skill, or to a rule for certain paths |
| Long output from tests or logs | A quieter option of the command first. If it repeats every day, a hook that keeps only the failures. See the [example in the documentation](https://code.claude.com/docs/en/costs#offload-processing-to-hooks-and-skills) |
| Subagents | `orchestration.md`: when they are worth it, and which model they use |
| Reviews that repeat | A plugin that reviews each turn plus a review at the end pay twice for the same reading. Keep one |
| Scheduled tasks and loops | Each run sends the whole conversation. Move them to a session of their own, or make them less frequent |
| Model and effort too high for the task | The table in `orchestration.md` |

Propose one or two changes, with what each one should save. Apply the ones the developer accepts, in this project before the whole computer.

## 3. Measure again

Compare the same period or the same kind of task. If the number did not move, undo the change: it only added a restriction. If the result got worse, undo it too, even if it saves.

## Common mistakes

- Telling Claude to use few tokens, or giving it a visible budget. It finishes early and the work comes out incomplete.
- Shortening requests. A precise one, with the file and what counts as done, saves more than it costs.
- Delegating to save. A subagent keeps the main conversation small, but its own reading is paid as well.
- Installing a code intelligence plugin to spend less. It gives type errors and finds every use of a symbol, which is a good reason to have it, but independent tests do not show a clear saving.
- Cutting the check at the end.

---
Sources: Claude Code on [costs](https://code.claude.com/docs/en/costs), [prompt caching](https://code.claude.com/docs/en/prompt-caching) and [measuring a plugin](https://code.claude.com/docs/en/plugins/measure). Reviewed on 2026-12-30.
