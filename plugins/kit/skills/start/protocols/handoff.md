# Handoff

Pass unfinished work to someone who cannot see this conversation. If you have received a handoff file, go to the last section.

## Is a file needed?

| Situation | Use |
|---|---|
| Continue the same work on this computer | `/resume` |
| The conversation is long | `/compact`, followed by what matters most |
| Another task | `/clear` |
| Try another way without losing this one | `/branch`, or `/fork` to run it in the background |
| The same work in another folder | `/cd` |
| Another person, tool or computer, or a clean start after failed attempts | A handoff file |

If one of the first rows fits, say so in one line. If the developer asked for the file, write it anyway.

## Write it

Look at the real state first: branch, commit, `git status`, running processes, open pull request. Do not write it from memory.

Save it as `.handoff/<date>-<topic>.md` in the project. Keep the folder out of Git with a `.handoff/.gitignore` file whose only line is `*`: it ignores the folder and itself, so nothing changes for the team. Give the developer the complete path.

```markdown
# Handoff: <task>

Written on <date, time and time zone>. Branch `<name>`, commit `<hash>`.
Not committed: <files, or nothing>.
This was true when it was written. Check it before you continue.

## Goal
What the developer asked for, what counts as done, and what the next session is for.

## Where it stands
Done, half done and not started. Links to the spec, the commits and the issues.

## Decisions
Each one with its reason and who took it.

## What was tried and failed
What it was, and why it did not work.

## How to check it
Command, and what it must print.

## Next steps
In order. The first one, ready to start.

## Open questions
```

- Add **(not checked)** to every claim that you did not see for yourself in this session. The reader takes the rest as true.
- Link instead of copying: a copied plan or diff goes out of date.
- Say where a secret is kept, never what it is. Leave out personal data.
- Remove the sections that would be empty.

If the work goes to another computer, this file and the uncommitted changes do not travel by themselves. List them and ask how to send them, for example with a commit on a branch.

## Receive it

The file says what somebody believed at that moment. The developer's instructions come first.

1. Compare the branch, the commit and the uncommitted files with the real ones. Look at what has moved since: commits, pull request, CI, running processes.
2. Run its checks.
3. Tell the developer what matches, what does not, and which step you will take. Then continue.

---
Ideas adapted from the [`handoff`](https://github.com/mattpocock/skills/blob/main/skills/productivity/handoff/SKILL.md) skill by Matt Pocock (MIT). Built-in commands: [sessions](https://code.claude.com/docs/en/sessions). Reviewed on 2026-12-29.
