# Prepare a repo

The result: someone who has just cloned the project, Claude included, can start it, test it and check a change with commands that are written down and work. Whatever the code cannot tell is written down too. Valid for any stack.

Skip it when the task is a feature or a fix and the checks already run.

## 1. Diagnose, without touching the project

Clone the repository into a temporary folder and follow its README literally. Run each command: a documented command that nobody has tried is a guess. Then compare:

| Area | It is right when |
|---|---|
| Commands | Install, start, all tests, one test, types and lint are known and have been run |
| README | A fresh clone starts and passes its tests with nothing else. It says what the sample data is |
| Settings | `.env.example` names every variable the code reads, says which are required, and has no real values |
| One check command | The same script runs locally and in CI, and returns an error when a step fails. A pipe such as `test \| tail` hides the error |
| CI | It runs on every pull request, and merging requires it |
| `CLAUDE.md` | It holds only what Claude cannot find by reading the code, and nothing in it is out of date |
| `.claude/settings.json` | It has the permissions and hooks of the team. Personal ones are in `settings.local.json`, outside Git |
| Tests | They give a clear result, and each fixed bug left one behind |

Look also for secrets that are committed, now or in the history. Name the file and the kind of secret, never the value.

## 2. Propose, and wait for a yes

A short table: what is missing, how you know, the smallest change that solves it, and the file it touches. Separate what is needed from what is optional, with one or two automations of each kind at most. An area that is already right gets no change.

**`CLAUDE.md`**
- Without one, start from `/init` and cut. With one, `/doctor` proposes cuts, and `/doctor prompt-audit` finds instructions that are old or contradict each other.
- What belongs in it: exact commands, including how to run a single test. Places where the code is misleading. Decisions taken outside the code. Whatever had to be corrected twice. No folder map and no copy of the README.
- With an `AGENTS.md` and no `CLAUDE.md`, Claude already reads it. Creating a `CLAUDE.md` or a `CLAUDE.local.md` stops that, unless its first line is `@AGENTS.md`.
- Offer one more line, only if the team uses this kit: "For a new feature, a change to money, personal data or permissions, or a bug with no clear cause, start with `/kit:start`."

**Where the rest goes**
- A rule for one area: `.claude/rules/<area>.md` with `paths` in the frontmatter. Without `paths` it loads in every session.
- A procedure that is repeated: `.claude/skills/<name>/SKILL.md`. If it has side effects, add `disable-model-invocation: true`.
- A rule without exceptions: a hook, a deny rule or CI. Everything else is guidance.
- Type checking: a `Stop` hook, not one after every edit.
- Secrets: `"deny": ["Read(.env)", "Read(.env.*)", "Read(!.env.example)"]`, in that order. It stops the file tools, not a script that opens the file by itself.
- Starting the app: `/verify` works without setup and saves its own recipe. If the app needs a database, settings or several steps, `/run-skill-generator` records it. Do not write a skill called `verify` by hand: it replaces the built-in one.

**New projects only:** descriptive names, and code grouped by feature. An existing project keeps its own structure.

**Optional, with permission:**
- Typed languages: a code intelligence plugin, to see type errors after an edit and find every use of a symbol. It needs the language server installed. For example, `claude plugin install typescript-lsp@claude-plugins-official --scope local`.
- More ideas for automations: `claude plugin install claude-code-setup@claude-plugins-official --scope local`. Part of its advice is behind the documentation: when they differ, follow the documentation.

## 3. Apply

Only what was approved. Edit the files that exist instead of replacing them, and add keys to a JSON file without removing the others. Do not move or reformat code.

## 4. Check

- From another fresh clone with the changes, follow the README again and run the check command.
- Break something on purpose in that clone and see the check command fail.
- Show the commands and what they printed. Say what you could not check, such as CI before the first push.
- The developer can run `/context all` in a new session to see which instruction files load.

## Common mistakes

- Documenting a command from its configuration file without running it.
- Filling `CLAUDE.md` with what the code already says.
- Preparing hooks, skills and rules that nobody has needed yet.

---
Sources: [best practices](https://code.claude.com/docs/en/best-practices), [memory](https://code.claude.com/docs/en/memory), [skills](https://code.claude.com/docs/en/skills) and [permissions](https://code.claude.com/docs/en/permissions) in the Claude Code documentation. The fresh clone, the sample data and CI before merging come from [a post by Julio Casal](https://www.linkedin.com/posts/juliocasal_a-repo-claude-code-can-build-and-verify-share-7527936598156677122-fzEc/), in our own words. Reviewed on 2026-12-29.
