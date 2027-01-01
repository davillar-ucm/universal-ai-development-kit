# Tools

For choosing a tool outside this project, or deciding that none is needed. Go to the section of the need, take the first row that fits, and stop there.

Before you propose installing something, say four things: what it does, what it installs or changes, what it sends out, and what it costs. If the developer has already named a tool, answer about that one first. A plugin, a skill or an MCP server that is not listed here goes through `security/third-party.md`.

## Several agents at once

| Need | Use |
|---|---|
| Side work inside this task | Subagents, with `isolation: worktree` if they edit. See `orchestration.md` |
| Several independent tasks | `claude --bg --name "<name>" "<task>"` for each one, and `claude agents` to follow them. It is a research preview |
| Sessions that the developer directs | `claude --worktree <name>`, or the Code tab of the desktop app with **Worktree** on |
| The same change in many files | `/batch`, which shows the plan first and opens pull requests |
| Agents from several vendors in one window | [Orca](https://github.com/stablyai/orca) |

Say before starting:

- Five sessions use the plan about five times faster.
- A worktree keeps files apart. It does not limit what an agent can reach, and two tasks that touch the same files only meet later, at the merge. Split the tasks by files first.
- A worktree has no `.env` or other ignored files. List them in `.worktreeinclude`. Ports and local databases are shared, so give each copy its own.

**About Orca, the first thing to say:** by default it starts Claude with the permission prompts turned off. It also adds hooks to the user's Claude settings and sends usage data. Before the first agent: Settings → Agents → Agent permissions, in Manual or Auto.

## Reading or using a web page

| Need | Use |
|---|---|
| The text is already in the HTML | WebFetch or `curl` |
| The page fills itself with a script | The address that the script calls, often a clean JSON. Look for it in the page's code first |
| That does not work, and the page is public | Playwright if it is installed. If not, offer [Obscura](https://github.com/h4ckf0r0day/obscura): `obscura fetch <url> --obey-robots --user-agent "<name>" --dump markdown` |
| Testing the project's own app | The Browser pane of the desktop app, `claude --chrome` or `/verify`. Playwright for tests that will be repeated |
| Approving how it looks | A real browser, and then a person. See `interface.md` |
| Why it is slow | Lighthouse, and then a trace in the browser's own tools |

- **Data from somebody else's site:** first an API or an official export, then its conditions of use and `robots.txt`. Identify yourself and go slowly. Stop at a block, a CAPTCHA or a sign-in: getting around it is not an option.
- **Obscura** presents itself as Chrome and ignores `robots.txt` unless you pass the two options above. It is not for approving an app: some failures look like a pass. For a local address, `--allow-private-network` opens the whole private network, so use it only in that run.

## Driving a program that has no API

Stop at the first one that works:

1. its own command line or its scripts, which many desktop programs have and few people know
2. an API, an SDK or an MCP server from its makers
3. its file format, on a copy
4. the screen, with computer use, which is the slowest and the easiest to break

If nobody has documented how the program keeps its data, find out on a copy: do one action in the program, compare its files or its database before and after, and write down what each difference proves. What you have not seen stays marked as unknown. Read with an account that cannot write. To write, use a path that the program itself uses, never its tables. First check that its license allows it, and do not get around a protection or use a password found inside the program.

By default, write a script for this one use. [CLI-Anything](https://github.com/HKUDS/CLI-Anything) builds a complete command line. It is worth it only if the same operations will be repeated often and the program's source code is available. Use only the commit below, not a newer one, and not its `cli-hub`, which installs from an online list without asking.

`claude plugin marketplace add HKUDS/CLI-Anything#34f519533bc175d2fe287ab8316b0dd99bb9cc43 --scope local`, then `claude plugin install cli-anything@cli-anything --scope local`

Whatever the way, open the result and look at its content. A command that ends well can leave an empty file.

## Understanding a large project

- **Claude has to work in it:** plain search, and a code intelligence plugin if the language has types. See `prepare-repo.md`.
- **A person has to learn it:** ask Claude for a tour of one real path, from the request to the database. If the project is large and they want a map to browse, [Understand Anything](https://github.com/KnowifyLab/Understand-Anything): it needs Node, and the first analysis spends a lot, so say it before starting.

  `claude plugin marketplace add KnowifyLab/Understand-Anything#c52a8315e7e6df3c56cac6313a3d3dd9cbd7900a --scope local`, then `claude plugin install understand-anything@understand-anything --scope local`

## Adding a single skill

When a whole plugin costs too much for the one skill you need: `npx skills add <owner>/<repo>@<commit> --skill <name> -a claude-code`. It needs Node.

- Always with the complete commit, and after reading it with `security/third-party.md`.
- When Claude runs it, it installs without asking. So ask first.
- `npx skills check` shows what changed before you update.
- Do not choose from a ranking or with `find-skills`. Download counts have been faked to spread malware.

Without Node, copy the folder of the skill at that commit to `.claude/skills/`, with its license.

## Building a product with AI

- **With Claude:** `/claude-api` for the current reference, and the [cookbooks](https://github.com/anthropics/claude-cookbooks) for complete examples. Check their models and prices against the first one.
- **Several agents with different roles, in Python:** [crewAI](https://github.com/crewAIInc/crewAI), if a few direct calls to a model are really not enough. It sends usage data unless `OTEL_SDK_DISABLED=true` is set.

## Notes or documentation in Obsidian

The plugin by Obsidian itself, only in that project: `claude plugin marketplace add obsidianmd/obsidian-skills#43d0e1faa2c671b07264cfd5e2406d6f5745eba5 --scope local`, then `claude plugin install obsidian@obsidian-skills --scope local`

## Check

Try the tool on one small, real case before the developer depends on it. Say what it left installed and how to remove it.

## Common mistakes

- Installing something for a job that is done once.
- Recommending a tool by its stars, or by the figures of its own author.
- Two tools for the same need.

---
Sources: Claude Code on [parallel work](https://code.claude.com/docs/en/agents), [background sessions](https://code.claude.com/docs/en/agent-view) and [worktrees](https://code.claude.com/docs/en/worktrees). Comparing before and after one action, and marking what is unknown, are adapted from [bridge-anything](https://github.com/duozokker/bridge-anything) (MIT). The licenses, the independent tests and the risks of each tool are in the [research](https://github.com/davillar-ucm/universal-ai-development-kit/blob/main/docs/research.md#tools). Reviewed on 2026-12-30.
