# Orchestration

For deciding who does the work: one agent or several, with which model, and what keeps a long task on course.

One agent, in this conversation, is the default. A subagent does not think better: it is the same model, or a smaller one, that starts without knowing anything. Every delegation has a fixed cost, so splitting the same work into more pieces makes it more expensive.

## 1. When to delegate

| Reason | How |
|---|---|
| A lot to read and a short answer: searches, logs, documentation | One subagent that returns the conclusion with its links or lines |
| Independent parts that can run at the same time | One subagent for each, launched together |
| A review by someone who has not seen the work | A new subagent with the requirement and the changes, without your explanation |
| A task that must not touch something | A subagent with fewer tools |

Do it yourself when the task is small, when the parts share context or files, or when it needs back and forth with the developer.

**For more than a handful of agents:** `/batch` for the same change across many files, and a [workflow](https://code.claude.com/docs/en/workflows) for an audit or a migration of a whole repository. Both show a plan first. On the Pro plan, workflows have to be turned on in `/config`. For independent tasks that the developer wants to follow separately, sessions of their own with `claude agents`. Avoid agent teams: they are experimental, and each member pays for its own context.

## 2. What a subagent needs

It does not see this conversation. Give it:

- the goal, and what it is for
- where to look: paths, links and what is already ruled out
- what to return, how long, and with what evidence
- what it must not do, and when to stop

Then check what it brings before you use it: open the line or the link behind each claim that matters.

**If it edits files,** give it its own copy with `isolation: worktree`. That copy starts from the default branch of the remote, not from your current work: commits that are not pushed there, and changes without a commit, will be missing. Set `worktree.baseRef` to `"head"` in the settings, or have only one agent writing.

## 3. Model and effort

| Task | Model | Effort |
|---|---|---|
| Searching, collecting, checking links | `haiku`, or `sonnet` if it needs judgment | The default |
| A bounded change with a clear spec | `sonnet` | Medium, then high |
| Everyday work, debugging, changes across files | `opus` | Medium |
| Unfamiliar code, architecture, security, migrations, many edge cases | `opus` | High |
| Directing many agents, or days of unattended work | `opus`. `fable` only if the developer says yes to it | Medium, then high |

Ask before every use of `fable`, also for a subagent: on some plans it is paid apart from the plan, and `claude -p` charges it without asking.

The names are aliases, so they follow each new version. The developer changes the session with `/model` and `/effort`. For a subagent, it goes in its `model` and `effort` fields.

**When a result is not good enough,** in this order:

1. Give Claude a check that it can run by itself: a test, a command, a screenshot. It is the change that helps most.
2. Raise the effort one level. It helps with forgotten cases, not with a wrong approach.
3. Move to a larger model with less effort.

**A large model that plans and small ones that read** pays off only when there is a lot of reading that nobody can avoid. If the plan starts from something the large model remembers, check that too.

**The built-in `Explore` subagent** uses the model of the session, or Opus if that is Fable and you sign in with a subscription. If `/usage` shows that it weighs a lot, propose one of the project's own in `.claude/agents/Explore.md`, with `model: haiku`. It replaces the built-in one.

## 4. Reviews

One review at the end of a large task, two rounds at most. Ask only for problems that affect the requirement or the correctness, with evidence. A reviewer asked for "improvements" always finds some. If the second round still finds serious problems, the approach is wrong: stop and tell the developer.

## 5. Long tasks

For work that will not fit in one conversation, or that will survive a compaction. One file, `docs/specs/<task>-state.md` or wherever the project keeps its plans:

```markdown
# <Task>
**Goal:** what will be true at the end.
**Final check:** the command and the result that prove it.

| # | Step | Needs | Leaves | Check | State | Evidence |
|---|---|---|---|---|---|---|
| 1 | … | … | … | `npm test -- orders` | done | 14 pass, commit abc123 |

**Decisions:** what, why, and who took it.
**Tried and failed:** what, and how it failed.
```

- A step is done when its check passes, not when the code is written.
- Update it at the end of each step. Read it again, with this protocol, after a compaction and at the start of each session.
- If something that a step needs is missing, stop at that step instead of inventing it.
- The goal and the checks change only if the developer agrees.

## 6. Loops without supervision

`/goal <condition>` keeps Claude working until another model sees that the condition is met. That model only reads the conversation, so each check has to print its result there. Before you start, agree with the developer on:

- **The goal,** as something that a command can prove.
- **What is not allowed** in order to get there: deleting or loosening tests, changing the check, touching other folders.
- **The limit:** turns or time, written in the condition, such as "or stop after 20 turns".
- **Where it runs:** a branch or a copy of its own, without access to production or to real keys. Never suggest turning off every permission check.

When it is about improving a number, change as little as possible in each attempt: one file, one number and the same time for each. Keep what improves it and undo the rest. The final result is scored with cases that the agent has never seen, and the error messages do not give away the right answer. Before starting, check that nothing else changes those files, such as a formatter.

## Common mistakes

- Delegating something small because it sounds more careful.
- Two agents writing in the same files.
- Taking a subagent's summary as proof.

---
Sources: Claude Code on [subagents](https://code.claude.com/docs/en/sub-agents), [parallel work](https://code.claude.com/docs/en/agents), [worktrees](https://code.claude.com/docs/en/worktrees), [goals](https://code.claude.com/docs/en/goal) and [models](https://code.claude.com/docs/en/model-config), and [Getting the most out of Opus 5.6](https://claude.dev/blog/getting-the-most-out-of-opus-5-6/). Ideas from [ICM Architect](https://github.com/RinDig/icm-architect) (MIT) and [autoresearch](https://github.com/karpathy/autoresearch). Table of models reviewed on 2026-12-30.
