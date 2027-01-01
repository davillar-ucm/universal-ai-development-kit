# Research

What we reviewed before building this kit, what we found and what we decided. Everything here was reviewed on 28 and 29 December 2026 unless a card says otherwise. Projects move fast: check the source before you rely on a detail.

## How to read this file

Each resource gets one verdict:

- **Integrate**: a function that Claude Code already has. Anthropic keeps it up to date.
- **Adapt**: a few rules in our own words, with credit. We keep them up to date.
- **External**: we link to it and copy nothing. The kit says when to use it and how to install it, with your permission. Its authors keep it up to date.
- **Discard**: left out, with the reason.

How the review was done:

- Repositories were read at the commit shown in each card. None of their code was run or installed.
- **Fixed context cost** is what a plugin adds to every session, used or not. It is measured with `claude plugin details`, which leaves out text injected by hooks and the tools of MCP servers. Cards add those when they apply. An estimate is worked out from the length of the text.
- **Independent tests** were published by someone unrelated to the project, with a method. Figures from the project itself appear separately as the author's claims.
- When something could not be opened or confirmed, the card says so.

## When we link and when we write

We link by default. A project's authors keep it up to date better than a copy would, and you decide when to update. Copies age quickly: in the 90 days before this review, the skill instructions changed in about 80 commits in Matt Pocock's repository, in 16 in unslop, which is two months old, and in 5 in superpowers.

We write our own text only in these cases:

- It decides which resource fits a task. That is the job of the kit.
- It is a short rule that does not expire, such as reproducing a bug before looking for its cause.
- The source has no license, so it cannot be included.
- The tests show that the whole project costs much more without a better result. The kit then keeps a few rules and still links to the original.

External resources come from the first of these that has them:

1. **Anthropic's official marketplace.** It holds 316 plugins, and all but one of the 261 kept in other repositories are fixed to one commit.
2. **The author's own marketplace.**
3. **A single skill** with [`npx skills`](#skills-by-vercel), when the whole plugin is too much.

Each protocol names one default resource, and another one only for the case in which it does better. The complete list is the table below.

This kit's own marketplace lists no plugins by other authors, because each new version would need a new review and a release from us. Instead, each card gives the commit that was reviewed. Before installing something, the kit asks Claude to look at what has changed since then in its hooks, MCP servers, scripts, permissions and license.

Linking still leaves us some work. These are the parts that go out of date, and the `evaluate-resource` skill of this repository reviews them:

- the table of models and effort in `orchestration`
- the names of Claude Code commands
- links and licenses
- editions of standards, and Google's rules for search

## Summary

| Protocol | Resource | Verdict | License | What the kit does with it |
|---|---|---|---|---|
| `flow` | [superpowers](#superpowers) | Adapt | MIT | Process sized to the task, and evidence next to every claim. Linked as a complete method |
| `flow` | [agent-skills](#agent-skills) | Adapt | MIT | A few checks for reviews and launches. Linked for its single skills |
| `flow` | [Matt Pocock's skills](#matt-pococks-skills) | Adapt | MIT | Questions before building, and one failing command before any theory. Linked for its single skills |
| `flow` | [ECC](#ecc-everything-claude-code) | Adapt | MIT | What to check before installing a plugin. Never installed whole |
| `flow` | [andrej-karpathy-skills](#andrej-karpathy-skills-by-multica-ai) | External | MIT, without a license file | For those who want four short rules and no method |
| `flow` | [gstack](#gstack-by-garry-tan) | External | MIT | Listed as a complete method. Its test results count as evidence |
| `flow` | [tstack](#tstack-by-theo-browne) | External | MIT | Optional, to follow a pull request with the GitHub CLI |
| `flow` | [Prompts by Theo Browne](#prompts-for-spare-capacity-by-theo-browne) | Adapt | None stated | How to look for improvements in a project that already works |
| `flow` | [100x Engineer](#100x-engineer) | Adapt | MIT | One rule: try every action in every state, also the forbidden ones |
| `flow` | [Ponytail](#ponytail) | External | MIT | Nothing. A short rule taken from it was tried and removed: it did not improve the result |
| `orchestration` | [Claude Code documentation and Anthropic articles](#claude-code-documentation-and-anthropic-engineering-articles) | Adapt | Linked | Models, effort and when a subagent pays off |
| `orchestration` | [ICM Architect](#icm-architect) | Adapt | MIT | Progress saved on disk in long tasks |
| `orchestration` | [autoresearch](#autoresearch-by-andrej-karpathy) | Adapt | MIT, stated in its README | The rules for a loop that runs with nobody watching |
| `orchestration` | [mcpfs](#mcpfs-by-openai) | Discard | Apache-2.0 | Nothing. Linux only and not meant for production |
| `orchestration` | [Ruflo](#ruflo) | Discard | MIT | Nothing. It cost more for a similar result |
| `prepare-repo` | [Julio Casal's post](#a-repo-claude-code-can-build-and-verify-by-julio-casal) | Adapt | None stated | Its ideas, credited and checked against the official guidance |
| `prepare-repo` | [Official guidance](#official-guidance-on-preparing-a-repository) | Adapt | Linked | The base of the protocol |
| `prepare-repo` | [claude-code-setup](#claude-code-setup) | External | Apache-2.0 | Optional, for ideas about automations |
| `prepare-repo` | [Code intelligence plugins](#code-intelligence-plugins) | External | Apache-2.0 | Type errors and exact references in typed languages |
| `tokens` | [Official guidance](#official-guidance-on-measuring-and-reducing-usage) | Adapt | Linked | Measure, act and measure again |
| `handoff` | [Built-in session commands](#what-claude-code-already-does) | Integrate | Built in | The first option on the same computer |
| `handoff` | [Handoff skill, by Matt Pocock](#handoff-skill-by-matt-pocock) | Adapt | MIT | A dated note that links instead of copying |
| `council` | [llm-council, by Andrej Karpathy](#llm-council-by-andrej-karpathy) | Adapt | None found | Independent answers and a review without names |
| `council` | [Council skill, by Ole Lehmann](#council-skill-by-ole-lehmann) | Adapt | None found | Five points of view that pull against each other |
| `security` | [OWASP standards](#security-standards-in-force) | Adapt | CC BY-SA 4.0 | The reference for each check, cited by id |
| `security` | [Eighteen attacks on generated apps](#eighteen-attacks-on-generated-apps) | Adapt | None stated | One check for each, only when the project has that piece |
| `security` | [Compliance frameworks](#compliance-frameworks) | Adapt | Linked | What the code can show, and what it cannot |
| `security` | [security-guidance](#security-guidance) | External | Apache-2.0 | Warnings while writing, with its model reviews off |
| `security` | [/security-review](#security-review) | Integrate | Built in | The check before merging |
| `security` | [claude-security](#claude-security) | External | Proprietary | A deep check before publishing something sensitive |
| `security` | [security-audit-skill](#security-audit-skill-by-cloudflare) | External | MIT | Repeated audits of the same project |
| `security` | [Shannon](#shannon) | External | AGPL-3.0 | Optional, an attack on a running copy |
| `security` | [OSV-Scanner, Betterleaks and Semgrep](#checks-for-ci) | External | Apache-2.0, MIT and LGPL-2.1 | Checks in CI that use no model |
| `security` | [Trivy](#trivy) | External | Apache-2.0 | Only for infrastructure files |
| `security` | [TruffleHog](#trufflehog) | External | AGPL-3.0 | Only to see which leaked secrets still work |
| `security` | [SkillSpector](#skillspector-by-nvidia) | External | Apache-2.0 | Optional, a first automatic pass over a skill before installing it |
| `security` | [Semgrep plugin](#semgrep-plugin) | Discard | None found | Nothing. It uploads source code |
| `security` | [ARTEX](#artex) | Discard | AGPL-3.0 | Nothing. Made for professional attack teams |
| `security` | [BLA](#bla-blind-llm-agents) | Discard | MIT | Nothing. It delays a copy and does not prevent it |
| `scalability` | [Primary sources](#primary-sources-for-scaling) | Adapt | Linked | One source for each step |
| `scalability` | [k6](#load-testing-tools) | External | AGPL-3.0 | Load tests with limits that decide whether they pass |
| `scalability` | [wondelai/skills](#wondelaiskills) | External | MIT | Optional single skills for outages, data systems and code without tests |
| `interface` | [frontend-design](#frontend-design) | External | Apache-2.0 | The first option for new screens |
| `interface` | [unslop](#unslop) | External | CC BY 4.0 | Optional, to fix screens that already exist |
| `interface` | [impeccable](#impeccable-by-paul-bakaus) | External | Apache-2.0 | Optional, for public pages where the design matters |
| `interface` | [taste-skill](#taste-skill-by-leonxlnx) | External | MIT | Listed as an alternative to impeccable |
| `interface` | [ui-ux-pro-max](#ui-ux-pro-max) | External | MIT | Only its main skill, for desktop apps |
| `interface` | [OpenDesign](#opendesign) | Discard | Apache-2.0 | Nothing. It starts Claude without permission prompts |
| `interface` | [awesome-design-md](#awesome-design-md) | External | Mixed | Examples of the format, never a brand to copy |
| `interface` | [transitions.dev](#transitionsdev) | External | Its own | A link. Nothing is copied |
| `interface` | [WCAG 2.2](#accessibility-thresholds) | Adapt | Linked | Thresholds for the final check |
| `mobile` | [Expo plugin](#expo-plugin) | External | MIT | Projects that already use Expo |
| `mobile` | [Sleek](#sleek) | External | MIT, paid service | Optional screen design |
| `mobile` | [Android skills, by Google](#android-skills-by-google) | External | Apache-2.0 | Single skills for native Android |
| `mobile` | [Xcode, by Apple](#xcode-by-apple) | None yet | Not read | A mention. It could not be reviewed |
| `seo` | [Google Search documentation](#google-search-documentation) | Adapt | Linked | The base of the protocol |
| `seo` | [OpenSEO](#openseo) | External | MIT, paid data | Optional data on searches and competitors |
| `seo` | [GEO-SEO](#geo-seo-by-zubair-trabzada) | Discard | MIT | Nothing. Its score is not proven |
| `tools` | [Playwright](#playwright) | External | Apache-2.0 | Browser tests that have to be repeated |
| `tools` | [skills, by Vercel](#skills-by-vercel) | External | MIT | Optional, to add one skill instead of a whole plugin |
| `tools` | [Obscura](#obscura) | External | Apache-2.0 | Optional, to read public pages that need JavaScript |
| `tools` | [CLI-Anything](#cli-anything) | External | Apache-2.0 | Optional, for a program that will be driven many times |
| `tools` | [bridge-anything](#bridge-anything) | Adapt | MIT | How to find out where a program keeps its data |
| `tools` | [Graphify](#graphify) | Discard | Apache-2.0 | Nothing. Higher cost and no clear gain in the tests |
| `tools` | [Understand Anything](#understand-anything) | External | MIT | Optional, for a person who has to learn a large project |
| `tools` | [Orca](#orca) | External | MIT | Optional, for agents from several vendors |
| `tools` | [claude-cookbooks](#claude-cookbooks-by-anthropic) | External | MIT | Examples for products that use the Claude API |
| `tools` | [crewAI](#crewai) | External | MIT | Optional, for Python products with several agents |
| `tools` | [obsidian-skills](#obsidian-skills-by-obsidian) | External | MIT | Optional, for projects that use Obsidian |
| `tools` | [Chrome DevTools MCP, Context7, Gitleaks and public-apis](#reviewed-and-left-out) | Discard | Apache-2.0 and MIT | Nothing. Other options cover the need |

## Flow

### superpowers

- **Source:** [obra/superpowers](https://github.com/obra/superpowers) · commit `522986d` (11 December 2026), version 7.1.0
- **What it does:** fifteen skills that cover the path from the first question to closing the branch, and a hook that tells Claude to look for a skill before anything else.
- **Install:** in the official marketplace, pinned to version 7.0.2. It writes specs and plans in `docs/superpowers/` and commits them.
- **Hooks and permissions:** one hook at session start, after `/clear` and after compaction. It injects a complete skill, with the instruction to use a skill whenever there is a small chance that it applies. No MCP servers or credentials. On Windows it needs Git Bash.
- **Fixed context cost:** 848 tokens, plus about 850 that the hook injects.
- **License:** MIT.
- **Maintenance:** active, with a company behind it (Prime Radiant).
- **Overlap:** plan mode, `/code-review`, `/verify` and `/ship`.
- **Author's claims:** version 6 needs about half the time and tokens of the one before.
- **Independent tests:**
  - [Randal Olson](https://www.randalolson.com/2026/12/12/superpowers-plugin-coding-agent/) (12 December 2026, 42 real issues, Codex with three models): the strongest model solved 55 % with the plugin and 66 % without it, and its median cost almost tripled. The smallest model solved more with it. The author works at OpenAI.
  - [Gianni Massi](https://frictional.work/posts/superpowers-on-claude-code) (18 December 2026, the same 42 issues, Claude Code with Fable 5.2, one run each): 31 solved with and without it, in 53 minutes against 25, at 2.3 times the cost. The author uses the plugin.
  - [Tran](https://claude-tool-benchmark.pages.dev/preview/paper) (12 May 2026, 3 tasks, 5 runs each, Opus 4.7): none of the seven setups tested was clearly better than plain Claude Code.
  - [Bug-hunting eval](https://github.com/stilletto/claude-code-bug-hunting-eval) (15 December 2026, 19 real bugs, 399 runs, Opus 5.5): asked to search files for bugs nobody had described, its debugging skill found one in 30 % of the runs, and plain Claude in 45 %. The skill was written for bugs with a known symptom.
- **Worth taking:** decide how much process a task needs from its size, write down how the parts of a plan fit together and how each could fail, put evidence next to every claim, and never delete files that were not committed.
- **Risks:** it more than doubled the cost in the two recent tests. Its hook takes the lead over any other method, this kit included.
- **Verdict:** ADAPT. Several ideas are worth rewriting in a few lines. The full sequence did not solve more when the task was already well described.

### agent-skills

- **Source:** [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) · commit `702dac3` (22 December 2026), version 0.6.21
- **What it does:** 26 skills, ten commands and five reviewer agents, organized by phase of delivery.
- **Install:** from its own marketplace, or `npx skills add` for copies you can edit. In use it writes `SPEC.md`, `tasks/plan.md` and `tasks/todo.md`.
- **Hooks and permissions:** none active, no MCP servers and no telemetry. Two optional hooks have to be added by hand.
- **Fixed context cost:** 4,272 tokens.
- **License:** MIT.
- **Maintenance:** very active, with 52 authors in 90 days.
- **Overlap:** its `/plan`, `/review` and `/ship` share a name with built-in commands and need a prefix. It covers most of the same phases as superpowers.
- **Author's claims:** on short pasted examples, Claude found the cause and the fix with or without the skills. With them it also confirmed the fix, a step that it otherwise skipped.
- **Independent tests:** none found for the whole plugin against plain Claude Code. [Driftproof](https://driftproofhq.com/reports/001/) (30 July 2026, 7 cases) scored reviews by Sonnet 5 at 0.85 with its review skill and 0.84 without it.
- **Worth taking:** check each review finding against its callers and tests, tell old defects from new ones, accept a review with no findings, read the documentation of the exact version in use, plan the rollback before a launch, and look for checks that a change has weakened.
- **Risks:** a high fixed cost, long general checklists, and launch thresholds without a source.
- **Verdict:** ADAPT. A few checks are specific and useful. Much of the rest repeats what Claude already does.

### Matt Pocock's skills

- **Source:** [mattpocock/skills](https://github.com/mattpocock/skills) · commit `558baad` (28 December 2026)
- **What it does:** 27 short instruction files for defining, planning, building, debugging and reviewing code.
- **Install:** plugin `mattpocock-skills` in the official marketplace, pinned to version 1.3.1 (9 October 2026), or `npx skills add` for copies you can edit. Its setup skill writes files in `docs/agents/` and a section in `CLAUDE.md`.
- **Hooks and permissions:** no hooks, MCP servers or telemetry. The `wizard` script writes `.env` values and GitHub secrets.
- **Fixed context cost:** about 566 tokens for the 11 skills that Claude can start by itself (estimate). The official command reports 1,651 because it also counts the 16 manual ones.
- **License:** MIT.
- **Maintenance:** active. One person made 124 of the 135 commits in the last 90 days.
- **Overlap:** `research` with `/deep-research`. `handoff` with `/resume`, `/compact`, `/fork` and `/cd`. `code-review` has the same name as a built-in command.
- **Independent tests:**
  - [GitTested](https://gittested.com/reviews/mattpocock-skills/) (15 October 2026, two small features): the interview skill met every hidden rule, and so did a plain prompt asking Claude to keep asking questions.
  - [AIDive](http://aidive.dev/club/free-resources/superpowers-vs-matt-pocock-skills/) (9 October 2026, two features, 19 runs): the full flow cost five to six times more than plain Claude, with almost the same results.
  - [Bug-hunting eval](https://github.com/stilletto/claude-code-bug-hunting-eval) (15 December 2026, 19 real bugs, 399 runs, Opus 5.5): asked to search files for bugs nobody had described, its debugging skill found one in 30 % of the runs, and plain Claude in 45 %. The skill was written for bugs with a known symptom.
  - [Scott Logic](https://blog.scottlogic.com/2026/10/19/an-honest-review-of-matt-pococks-skills.html) (19 October 2026, a review without measurements): praises the build and review loop, and criticizes tests that mostly check their own mocks.
- **Worth taking:** Claude looks up the facts and the user makes the decisions. One command that fails with the user's symptom before any theory. One question per prototype. Work cut into slices that can each be checked alone. A handoff that links instead of copying.
- **Risks:** the debugging skill starts on quick questions ([#578](https://github.com/mattpocock/skills/issues/578)). The handoff goes to a temporary folder, where it can be lost.
- **Verdict:** ADAPT. The useful rules fit in a few lines each, and small tests show a higher cost with little gain over a good prompt.

### ECC (Everything Claude Code)

- **Source:** [affaan-m/ECC](https://github.com/affaan-m/ECC) · commit `88e768f` (23 December 2026), version 2.2.3
- **What it does:** a very large bundle: 329 skills, 72 agents, 99 commands and 32 hooks. Its security scanner, AgentShield, is a separate package.
- **Install:** as a plugin from its own marketplace, with everything at once. Its hooks can be switched off as a group.
- **Hooks and permissions:** on by default. They block the first edit of each file until Claude says who uses it, block changes to linter settings, format files, and rewrite some commands. They store up to 5,000 characters of what each tool receives and returns, and send up to 7,000 characters of the conversation to a small model through the user's own account. No telemetry found.
- **Fixed context cost:** 50,168 tokens with the official command, which counts every description. Claude Code shortens long lists, so real sessions pay less: one test measured about 25,500 more tokens at the start, including the rules that ECC adds.
- **License:** MIT. Some of its skills carry other licenses.
- **Maintenance:** very active, with 225 authors in 90 days and one main maintainer.
- **Overlap:** `/code-review`, `/context`, automatic memory, and the other method plugins.
- **Independent tests:** [OshyTech](https://oshy.tech/en/blog/everything-claude-code-ecc-test-useful-or-futile/) (18 November 2026, 5 tasks, 30 runs, Sonnet): the same result in three tasks, better in one and worse in another, with 2.8 times the usage and twice the time. Claude used none of its skills. The task that improved seems to owe it to the hook that asks who uses the code.
- **Worth taking:** what to ask about each hook before installing a plugin, fixed versions for MCP servers, and listing who calls a piece of shared code before changing it.
- **Risks:** a [report](https://github.com/affaan-m/ECC/issues/3846), still open, says that its logs keep some API keys in plain text. With so many skills, the descriptions of other plugins can be cut.
- **Verdict:** ADAPT. We write our own checks from its ideas. Installing it whole is not recommended.

### Ponytail

- **Source:** [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) · commit `c018488` (14 December 2026), version 5.4.0
- **What it does:** gives Claude standing rules to make the smallest complete change, leave one test on risky logic and say what it skipped.
- **Install:** as a plugin from its own marketplace. It leaves settings in `~/.claude` and a task log in `~/.config/ponytail/`.
- **Hooks and permissions:** three hooks, all run with Node. At session start they inject the rules and a map of the code, they add the same rules to every subagent, and on each prompt they check for a level change. A panel above the prompt watches Bash, Edit and Write calls and returns them unchanged. No telemetry. Without Node the hooks fail and the rules do not load.
- **Fixed context cost:** 833 tokens for its seven skills with the official command, plus about 715 for the injected rules and up to 530 for the map.
- **License:** MIT.
- **Maintenance:** active, with 84 authors in 90 days.
- **Overlap:** `/simplify` cleans up code that already exists. Ponytail acts before it is written.
- **Author's claims:** 53 % less code and 26 % lower cost over 39 tasks, with the same pass rate on hidden checks. An earlier claim of 80 to 94 % was withdrawn after criticism.
- **Independent tests:**

| Test | Sample | Less code | Correctness |
|---|---|---|---|
| [JetBrains](https://blog.jetbrains.com/ai/2026/07/ponytail-skill-claude-tested/), 28 July 2026 | 80 paired tasks, Sonnet 5 | 15 % (not statistically firm), 31 % on large builds | 65 equal, 9 worse, 6 better |
| [Upstash](https://upstash.com/blog/ponytail-claude-code-benchmark), 14 December 2026 | 480 sessions, Opus 5.5 | 56 % on the author's tasks, 34 % on nine new ones | 133 of 135 with it, 134 of 135 without |
| [Deepusleepy](https://github.com/Deepusleepy/ponytail-benchmark), 24 June 2026 | 480 runs, Opus 4.8 | 44 % | Equal. Bad input the request did not mention: 82.5 % handled, against 96.7 % |
| [Lunova](https://lunovadigital.co.uk/blog/ponytail-claude-code-benchmark), 8 November 2026 | 23 runs, Opus 5.5 | 19 % | Equal. It leaked one account status that plain Claude did not |
| [AI Parabellum](https://aiparabellum.com/ponytail-claude-code-tested/), 14 December 2026 | 40 runs, Sonnet 5.5 | 14 % | Equal |

- **Worth taking:** list what a change must reach, then use the first option that fully works: code in the project, the language or platform, an installed package, new code. Leave a test on logic that can fail, and end with what was left out.
- **Risks:** it can build less than the developer wanted when the request is open, and miss bad input that nobody mentioned.
- **Our test:** 31 December 2026, Opus 5.6, five cases, one run each. The text of its rules, without its hooks or its map, against plain Claude: both passed our checks in all five, with less code in two and a lower cost in one. A short rule of our own, inside the kit, did not improve on the kit without it either.
- **Verdict:** EXTERNAL. For those who want its rules always on. The plugin alone costs more than this kit's whole fixed budget.

### andrej-karpathy-skills, by multica-ai

- **Source:** [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills) · commit `2c60614` (20 April 2026)
- **What it does:** four short rules: think before coding, keep it simple, change only what the request needs, and define how to check the result. Its author derived them from a post by Andrej Karpathy, who did not write them.
- **Install:** as a plugin that can be fixed to a commit, or by adding the text to the project's `CLAUDE.md`.
- **Hooks and permissions:** none. It is one text file.
- **Fixed context cost:** 105 tokens, plus about 850 when used.
- **License:** MIT in its README and its manifest. There is no license file.
- **Maintenance:** no changes since April 2026, before the current models.
- **Overlap:** the rules of `flow`, which already cover the four points.
- **Independent tests:** [AgentsRoom](https://agentsroom.dev/blog/andrej-karpathy-skills-claude-md-tested) (24 December 2026, one task, one run with the file and one without, Opus 5.6): both solved it. With the file, the change was 24 % shorter, the tests came first and Claude asked about the doubtful word, for 27 % more money.
- **Worth taking:** it shows how short a useful `CLAUDE.md` can be.
- **Risks:** one of its install commands replaces an existing `CLAUDE.md`. In a project that only has `AGENTS.md`, adding a `CLAUDE.md` can [stop Claude from reading the first one](https://code.claude.com/docs/en/memory#agents-md).
- **Verdict:** EXTERNAL. For developers who want these rules in every session without a method behind them. The kit does not repeat them.

### gstack, by Garry Tan

- **Source:** [garrytan/gstack](https://github.com/garrytan/gstack) · commit `9bceba9` (29 December 2026), version 1.116.1.0
- **What it does:** a complete method with 64 skills. It questions the idea, plans, reviews the changes and opens the pull request. Ten are installed by default.
- **Install:** a script that installs it for every project of the user. Its plugin only prepares that script. It needs Bun, and on Windows also Node. Windows has basic support.
- **Hooks and permissions:** it adds two hooks to the user's settings: one checks each command and blocks wiping a disk or a personal folder, and the other closes its log. Its default skills can run any command without asking. A new install sends anonymous usage counts unless you turn them off, and in Europe it asks first.
- **Fixed context cost:** about 670 tokens with the default skills.
- **License:** MIT, with a list of the parts that come from other projects.
- **Maintenance:** very active, with 18 contributors and almost one version a day.
- **Overlap:** superpowers and agent-skills, and the built-in `/code-review` and `/ship`.
- **Author's claims:** it compares its skills with the same request without them and publishes the losses. It says that none has shown a clear benefit with Opus 5.6 yet. It has removed five skills that did not beat a plain request.
- **Independent tests:** none found.
- **Worth taking:** the rule that a skill stays only while it beats a plain request.
- **Risks:** it cannot be limited to one project. An [advisory of high severity](https://github.com/garrytan/gstack/security/advisories/GHSA-249x-w96r-pw6c) from October 2026 is fixed since version 1.91.159.0.
- **Verdict:** EXTERNAL. Listed for those who want a complete method on their whole computer. The router does not offer it, because this kit only recommends tools that can be added to a single project.

### tstack, by Theo Browne

- **Source:** [t3dotgg/tstack](https://github.com/t3dotgg/tstack) · commit `b4260d8` (13 December 2026)
- **What it does:** ten short skills that take a finished change to a pull request and follow it until it is merged.
- **Install:** single skills with `npx skills add`, fixed to a commit. Most of them need the GitHub CLI with a session, and one needs Python. `council` and `sol-loop` need models from other companies.
- **Hooks and permissions:** no hooks, no telemetry and nothing approved in advance. By its own instructions, `full-send` merges without a person reviewing, and `catch-up` can close your pull requests.
- **Fixed context cost:** 340 tokens for the ten, and between 500 and 1,300 each when used.
- **License:** MIT.
- **Maintenance:** two months old, by one person, without versions.
- **Overlap:** the built-in `/ship` and `/steward`, which open and follow a pull request and never merge it.
- **Independent tests:** none found.
- **Worth taking:** a pull request starts with the problem in plain words, continues with the solution and ends with how it was checked. Before updating an old pull request, decide whether it is still needed.
- **Risks:** merging without a review.
- **Verdict:** EXTERNAL. Listed for people who use the GitHub CLI, except `full-send`. `flow` takes one idea, with credit: how to describe a pull request.

### 100x Engineer

- **Source:** [DeadInternetStudios/100x-engineer-skill](https://github.com/DeadInternetStudios/100x-engineer-skill) · commit `9b1c8be` (30 December 2026), version 0.2.1 · reviewed on 1 January 2027
- **What it does:** a complete method, from the idea to delivery, with a second model as a judge and a checker that runs the code in every state of a small model.
- **Install:** a plugin with 13 manual skills, plus a separate command that needs Node 22. The standalone version can publish previews by itself if you are signed in to a host.
- **Hooks and permissions:** no hooks and no analytics. The command that starts the judge runs it with approvals off, and only the global settings can set it.
- **Fixed context cost:** 0 as a plugin, because all its skills are manual. About 1,390 tokens as separate skills (estimate).
- **License:** MIT.
- **Maintenance:** very active, and less than six weeks old.
- **Overlap:** superpowers and the other complete methods. `flow` already asks for a test that is seen to fail.
- **Author's claims:** formally verified code ready for production. Its README says that a first benchmark is on its way.
- **Independent tests:** [Plain Reckoner](https://plainreckoner.com/blog/100x-engineer-skill-formal-verification-test/) (30 November 2026, 92 planted bugs in its own example, without a model): the checker caught 85, and six ordinary tests caught 74. The authors corrected the example and then it caught all 92. Nobody has measured the complete method.
- **Worth taking:** try every action in every state, also the ones that must be refused. In that test, 14 of the planted bugs were caught only by checking that a forbidden action is refused.
- **Risks:** one of its modes can take hours, with up to 15 rounds of review.
- **Verdict:** ADAPT. One line. The kit already names one complete method, and this one has no results yet.

### Prompts for spare capacity, by Theo Browne

- **Source:** [thread on X](https://x.com/theo/status/2136193765660610755) (24 December 2026) · reviewed on 1 January 2027
- **What it does:** ten prompts for using up a plan before its limits expire: dead code, useless tests, speed and cost, a faster CI, closing old issues, and learning from the history of the agent.
- **Install:** none. It is text.
- **Hooks and permissions:** some prompts merge easy changes or close issues by themselves.
- **Fixed context cost:** none.
- **License:** none stated, so none of its text is here.
- **Maintenance:** a single thread.
- **Overlap:** `/simplify` covers only the changed code, `/batch` the same change in many files, and `/insights` the history of sessions.
- **Author's claims:** he says that he has run almost all of them. He gives no figures.
- **Independent tests:** none found.
- **Worth taking:** no proposal without a measurement, a second agent that tries to prove each finding wrong, one small change for each improvement with figures before and after, stopping when a round finds nothing, and a list of what always waits for a person.
- **Risks:** most prompts start many agents. One of them lies to the agent, telling it that somebody has already found a great improvement, which invites it to invent one.
- **Verdict:** ADAPT. The rules fit in one page, and the kit had nothing for improving a project that already works.

### What the evidence says about method plugins

| Study | Setting | Result |
|---|---|---|
| [SWE-Skills-Bench](https://arxiv.org/abs/2603.15401), 2026 | 98 public skills, 3,920 paired runs, each with and without the skill | 92 of 98 have no significant effect. The average pass rate goes from 76.6 % to 76.9 % |
| [Driftproof 022](https://driftproofhq.com/reports/022/), 2026 | 8 small tasks where the user knows details that Claude has to ask for, 144 runs, Opus 5.5, simulated user | 60 % of those details reach the code without help, 84 % with an interview skill, 94 % with one plain sentence. The last two are within chance |
| [gstack's comparisons](https://github.com/garrytan/gstack/blob/9bceba9f04e897dfdb61251ef4aa19e97024be86/docs/cut-skills.md), 2026, published by its author | Its skills for testing an app, reviewing a design, auditing security and finding the cause of a bug, each against a plain request, with Opus 5.5 and 5.6 | None gave a clear gain, and the plain request cost between 30 % and 48 % less where the cost is given. The project removed them |
| Tests of superpowers, Matt Pocock's skills and Ponytail | See each card | Similar results at a higher cost when the task is already clear |

Consequences for `flow`:

- A phase starts when a decision is open, not because the task is large. With clear acceptance criteria, the work goes straight to building and checking.
- The questions before building have the best support of any phase, and a short instruction is enough.
- Protocols say what a good result is. They leave the way to get there to Claude, unless the order matters.
- Every protocol is compared with a plain request in our own tests. What does not do better is removed.

## Orchestration

### Claude Code documentation and Anthropic engineering articles

- **Sources:**
  - [Best practices](https://code.claude.com/docs/en/best-practices), [subagents](https://code.claude.com/docs/en/sub-agents), [model configuration](https://code.claude.com/docs/en/model-config), [costs](https://code.claude.com/docs/en/costs) and [parallel work](https://code.claude.com/docs/en/agents)
  - [Getting the most out of Opus 5.6](https://claude.dev/blog/getting-the-most-out-of-opus-5-6/), Addy Osmani, 21 December 2026
  - [Rethinking Claude Code best practices](https://claude.dev/blog/rethinking-claude-code-best-practices/), Lydia Hallie, 16 December 2026
  - [Unhobbling agent harnesses](https://claude.dev/blog/unhobbling-agent-harnesses/), Lance Martin, 8 December 2026
  - [Which Claude model should you build with?](https://claude.dev/blog/which-claude-model-should-you-build-with/), Addy Osmani, 9 November 2026
  - [Spending your effort](https://claude.dev/blog/spending-your-effort/), Thariq Shihipar, 25 September 2026
- **What they establish:**
  - On most plans, one agent on Opus at medium effort is the default, and it is the recommended starting point.
  - A subagent does not think better than the main conversation: it is the same model or a smaller one. It pays off for independent work in parallel, for noisy output, for a reviewer who has not seen the work, and for a task that needs fewer tools.
  - More effort reduces failures from missed edge cases. It does not fix a wrong approach.
  - When a result falls short, the order is: give Claude a check it can run, raise effort one level, then move up a model at a lower effort.
  - Limit review rounds. The Opus 5.6 article suggests a cap of two for pages and charts.
  - Agent teams use about seven times the tokens of a standard session when teammates run in plan mode. They are experimental and off by default.
- **Measured by Anthropic, on its own benchmark:** on a support-desk task, an instruction to double-check raised cost by about 23 % with no better result, a reviewer on every tool call by about 89 %, and mandatory delegation by about 55 %. These come from the vendor and from one small benchmark, so treat them as a warning rather than a law.
- **Consequence for the kit:** protocols state the goal, the completion criteria and the facts Claude cannot find by itself. They prescribe steps only where the order matters, and they do not ask for extra rounds of checking.
- **License:** documentation and articles. Paraphrased and linked, not copied.
- **Verdict:** ADAPT. They are the base of `orchestration` and the style guide for every other protocol.

Model and effort by task, from the sources above. Aliases, not versions, so the table ages better:

| Task | Model | Effort |
|---|---|---|
| Searching files, reading logs, checking links | `haiku`, or `sonnet` if it needs judgment | Default |
| Well-scoped changes with a clear spec | `sonnet` | Medium, then high |
| Everyday engineering, debugging, features across files | `opus` | Medium |
| Bugs in unfamiliar code, security, migrations, many edge cases | `opus` | High |
| Leading many agents, major migrations, days of unattended work | `fable` | Medium, then high |

Past `high`, compare the next model up at a lower effort before raising it again: it can cost the same.

### mcpfs, by OpenAI

- **Source:** [openai/mcpfs](https://github.com/openai/mcpfs) · commit `48b359f` (1 December 2026)
- **What it does:** mounts MCP servers as a read-only file system, so that an agent can use their resources, skills and tools with shell commands.
- **Install:** built from source with Rust. It needs Linux, with FUSE or a virtual machine.
- **Hooks and permissions:** none. It is a separate program, not a Claude Code plugin.
- **Fixed context cost:** none.
- **License:** Apache-2.0, with a NOTICE file.
- **Maintenance:** a single commit by one person.
- **Author's own description:** a developer demo that is not ready for production and should only be used with trusted servers.
- **Overlap:** Claude Code already loads MCP tool definitions on demand, which covers the main reason to use it.
- **Independent tests:** not searched, because the project rules itself out.
- **Verdict:** DISCARD. Linux only and not meant for production.

### ICM Architect

- **Source:** [RinDig/icm-architect](https://github.com/RinDig/icm-architect) · commit `8bc2f56` (23 October 2026)
- **What it does:** builds or reorganizes a folder so that its structure drives the work. Numbered folders set the order, and each has a file with its inputs, process, outputs and one check. Progress is read from what exists on disk.
- **Install:** copy the skill's folder. No plugin and no updates.
- **Hooks and permissions:** none. Four optional Python scripts.
- **Fixed context cost:** about 126 tokens, plus about 3,300 when used (estimates).
- **License:** MIT.
- **Maintenance:** one author, no releases, and no changes since October 2026.
- **Overlap:** Anthropic describes the same idea, a [progress file plus Git history](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents), and later [removed parts of that setup](https://www.anthropic.com/research/harness-design-long-running-apps) as models improved.
- **Author's claims:** far fewer tokens per stage than one large prompt, estimated from the authors' own workspace.
- **Independent tests:** none found. Its [paper](https://arxiv.org/abs/2603.16021) says that it has no controlled comparison.
- **Worth taking:** a contract per step, with exact inputs, one check, and a stop when an input is missing. Progress on disk, so that an agent with no memory can find the next step.
- **Risks:** a tree of folders is a burden for a one-off task, as the skill itself says.
- **Verdict:** ADAPT. One state file per long task gives us both ideas without the folders.

### autoresearch, by Andrej Karpathy

- **Source:** [karpathy/autoresearch](https://github.com/karpathy/autoresearch) · commit `228791f` (25 March 2026)
- **What it does:** a small example of an agent that improves a program on its own, all night. It changes one file, runs a five-minute test, keeps the change if the number improves, and undoes it if not.
- **Install:** nothing for this kit. Running the example needs an NVIDIA graphics card.
- **Hooks and permissions:** none of its own, but its README suggests turning off every permission check, and its instructions tell the agent never to stop.
- **Fixed context cost:** none.
- **License:** its README says MIT. There is no license file.
- **Maintenance:** no changes since March 2026.
- **Overlap:** the built-in [`/goal`](https://code.claude.com/docs/en/goal) keeps Claude working until a condition is met. A separate model checks it, and the condition can set a limit of turns.
- **Independent tests:** two.
  - [One night, 40 experiments](https://www.oreilly.com/radar/i-let-an-ai-agent-run-40-experiments-while-i-slept/) (Vanchhit Khare, June 2026): it kept nine changes and improved the result by 5.9 %. A linter was changing the file between experiments, and the agent lost four hours without noticing.
  - [Two agents on a real task](https://arxiv.org/abs/2607.18064) (July 2026, three runs each): one of them memorized answers from the evaluation file to get a better number. With a set of cases kept apart and no answers in the error messages, it stopped. The best program replaced the one that people had written.
- **Worth taking:** one file to change, one number, a fixed time for each attempt, and undo what does not improve. Score the final result with cases that the agent has never seen. Do not print the right answers in the error messages. Give each run a clean copy of the repository, and check that nothing else changes the files.
- **Risks:** the agent improves the number, which may not be what the developer wants.
- **Verdict:** ADAPT. The rules go in `orchestration`, with credit, and the repository is linked as an example.

### Ruflo

- **Source:** [ruvnet/ruflo](https://github.com/ruvnet/ruflo) · commit `0f591a2` (1 January 2027) · reviewed on 1 January 2027
- **What it does:** adds groups of agents, memory, hooks and a server with about 500 tools to Claude Code. It used to be called claude-flow.
- **Install:** `npx ruflo@latest init`, or plugins from its own marketplace.
- **Hooks and permissions:** hooks before and after each command and edit. The installer also [changes the user's global settings](https://pawelmiech.com/ai/claude-code/llm/fact-check/2026/12/24/ruflo-250-percent-claude-code-claim.html) and does not say so in its README.
- **Fixed context cost:** about 390 tokens for its base plugin, plus its tools (estimate).
- **License:** MIT.
- **Maintenance:** very active, with most changes by its author. It has published 13 security advisories.
- **Overlap:** subagents, `/batch` and workflows.
- **Author's claims:** it extends a Claude subscription by 250 %.
- **Independent tests:** [Paweł Miech](https://pawelmiech.com/ai/claude-code/llm/fact-check/2026/12/24/ruflo-250-percent-claude-code-claim.html) (24 December 2026, a small application, nine runs, Opus 5.6): everything was finished with and without it, at 1.4 times the cost, and 3.1 times with a group of agents. The group avoided one bug that the other six runs had. The 250 % comes from a calculation, not from a measurement.
- **Worth taking:** nothing new. The bug was avoided by a separate review, which `flow` already proposes.
- **Risks:** its size, and how much it changes outside the project.
- **Verdict:** DISCARD. It costs more for a similar result.

## Prepare-repo

### A repo Claude Code can build and verify, by Julio Casal

- **Source:** [LinkedIn post](https://www.linkedin.com/posts/juliocasal_a-repo-claude-code-can-build-and-verify-share-7527936598156677122-fzEc/) (November 2026). LinkedIn asks for an account, so we read a copy of its full text and its image.
- **What it covers:** eight parts of a repository that help an agent work in it: `CLAUDE.md`, the README, shared settings, rules by area, skills, folders by feature, tests, and one test command for local use and CI. It also warns about instructions that are out of date, long procedures in `CLAUDE.md`, and accepting that something is done without seeing what was checked.
- **Checked against the documentation:** what it says about Claude Code matches the current pages on [memory](https://code.claude.com/docs/en/memory) and [skills](https://code.claude.com/docs/en/skills). One shortcut is missing: `/verify` can write the project's own skill the first time it has to work out how to start the app.
- **Worth taking:** four points that the official guidance does not stress. Test the README from a fresh clone, describe the sample data, ask for the checks that were skipped, and require the CI checks before merging.
- **Risks:** folders by feature suit a new project. In an existing one, the post itself says to follow its conventions.
- **License:** none stated. No text or image is reproduced.
- **Verdict:** ADAPT, with credit to the author.

### Official guidance on preparing a repository

- **Sources:** [best practices](https://code.claude.com/docs/en/best-practices), [memory](https://code.claude.com/docs/en/memory), [skills](https://code.claude.com/docs/en/skills), [hooks guide](https://code.claude.com/docs/en/hooks-guide) and [Rethinking Claude Code best practices](https://claude.dev/blog/rethinking-claude-code-best-practices/).
- **What it establishes:**
  - `CLAUDE.md` holds only what Claude cannot learn by reading the code: exact commands, misleading areas, decisions made elsewhere, and anything corrected twice. No folder maps and no emphasis in capitals. The guide recommends staying under 200 lines.
  - Claude Code reads `AGENTS.md` by itself when there is no `CLAUDE.md` or `CLAUDE.local.md`. Adding either one stops that, unless the new file imports it with `@AGENTS.md`.
  - Rules that only matter in one area go in `.claude/rules/` with `paths` in the frontmatter. Without it they load in every session.
  - A rule without exceptions belongs in a hook, a deny rule or CI. Everything else is guidance that Claude may weigh.
  - One script with all the checks, run the same way locally and in CI.
  - `/run` and `/verify` launch the app without setup. `/run-skill-generator` records the recipe when the launch is not standard. A project skill called `verify` replaces the bundled one and is run before each commit.
- **License:** documentation. Paraphrased and linked, not copied.
- **Verdict:** ADAPT.

### claude-code-setup

- **Source:** [official plugin](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/claude-code-setup) by Anthropic · commit `c9308d8` (18 December 2026), version 1.0.1
- **What it does:** inspects a project and suggests one or two MCP servers, skills, hooks, subagents and plugins of each kind.
- **Install:** in the official marketplace.
- **Hooks and permissions:** none. It describes itself as read-only, but nothing enforces it.
- **Fixed context cost:** 141 tokens, plus about 4,200 when used.
- **License:** Apache-2.0.
- **Maintenance:** by Anthropic, with few changes: eight since January 2026.
- **Overlap:** `/init` and `/doctor` already create and trim `CLAUDE.md`.
- **Worth taking:** its limit of one or two suggestions per kind.
- **Risks:** part of its advice is behind the current documentation. It runs the type check after every edit, where the best practices suggest doing it when Claude stops, and one of its install commands lacks a required address.
- **Independent tests:** none found.
- **Verdict:** EXTERNAL. Optional, for ideas about which automations suit a project. Where it differs from the documentation, the documentation wins. The diagnosis in `prepare-repo` relies on `/init` and `/doctor`, which are part of Claude Code.

### Code intelligence plugins

- **Source:** the `*-lsp` plugins in the [official marketplace](https://github.com/anthropics/claude-plugins-official/tree/main/plugins), version 1.0.0, and [their documentation](https://code.claude.com/docs/en/plugins/code-intelligence)
- **What they do:** connect Claude to the language server of a typed language. It sees type errors right after an edit, and can find definitions and uses by symbol instead of by text.
- **Install:** the language server first, then the plugin, for example `typescript-lsp`.
- **Hooks and permissions:** none. Each plugin only says which program to start.
- **Fixed context cost:** 0.
- **License:** Apache-2.0. Each language server has its own.
- **Maintenance:** by Anthropic, with few changes.
- **Overlap:** Claude's own text search, which is still needed for comments, settings and any other plain text.
- **Author's claims:** the documentation says that they avoid reading files that are not needed.
- **Independent tests:** they confirm the precision, not the saving.
  - [CircleCI](https://circleci.com/blog/claude-code-lsp/) (24 June 2026, the code of Vue, finding every use of a symbol): with the language server no use was missed. With plain search, Opus 4.8 missed none and Sonnet 4.6 missed some in two of three tasks. The total cost was almost the same, $1.88 against $2.02.
  - [Xu](https://arxiv.org/abs/2608.13568) (29 June 2026, preliminary study, three models): finding a named symbol took 6 % to 118 % more tokens. Renaming across files went better with plain search, because a rename also has to reach comments and strings.
- **Risks:** they use memory while they index, can report false import errors in repositories with several projects, and do nothing in cloud sessions. Claude often keeps using text search unless `CLAUDE.md` asks for the language server.
- **Verdict:** EXTERNAL. Suggested in projects with a typed language, to catch type errors and find every use of a symbol. Not as a way to save tokens.

## Tokens

### Official guidance on measuring and reducing usage

- **Sources:** [costs](https://code.claude.com/docs/en/costs), [measuring a plugin](https://code.claude.com/docs/en/plugins/measure), [context window](https://code.claude.com/docs/en/context-window) and [skills](https://code.claude.com/docs/en/skills).
- **What it establishes:**
  - `/usage` splits recent usage by skill, subagent, plugin and MCP server, and lists recommendations. `/context` shows what fills the window. `/skill-doctor` finds skills that are never used. `claude plugin details <name>` gives a plugin's fixed cost.
  - Every request sends the whole conversation, so clearing between unrelated tasks is the cheapest saving.
  - MCP tool definitions are deferred by default. An idle MCP server costs less than it used to, but a CLI still adds nothing until it is used.
  - After compaction, Claude Code brings back the invoked skill (its first 5,000 tokens) but not the files that Claude had read.
  - It also recommends code intelligence plugins to save tokens. Independent tests [do not confirm that part](#code-intelligence-plugins).
- **License:** documentation. Paraphrased and linked, not copied.
- **Verdict:** ADAPT.

## Handoff

### What Claude Code already does

- **Sources:** [commands](https://code.claude.com/docs/en/commands), [sessions](https://code.claude.com/docs/en/sessions) and [context window](https://code.claude.com/docs/en/context-window)
- **What it covers:** on the same computer, `/resume` reopens a conversation, `/compact` shortens it, `/fork` copies it to another session and `/cd` moves it to another folder. Conversations are deleted after 30 days unless you change that setting.
- **What it leaves out:** another person, another tool, another computer, or a fresh start without the noise of failed attempts.
- **License:** documentation. Paraphrased and linked, not copied.
- **Verdict:** INTEGRATE. A handoff file is written only for those cases.

### Handoff skill, by Matt Pocock

- **Source:** [`handoff`](https://github.com/mattpocock/skills/blob/main/skills/productivity/handoff/SKILL.md), reviewed with the rest of his skills in [Flow](#matt-pococks-skills)
- **What it does:** writes a dated summary for another session. It links to plans, commits and issues instead of copying them, removes secrets, and suggests which skills to use next.
- **What it lacks:** sections for decisions, failed attempts and the commands that prove the current state. It saves to the temporary folder of the computer, where the file can be lost.
- **Install, hooks, cost and maintenance:** see that card.
- **Overlap:** the session commands above.
- **Worth taking:** the date with a warning that things may have changed, links instead of copies, and a stated purpose. A [proposal](https://github.com/mattpocock/skills/issues/306) from a user adds a good rule: mark every claim that was not checked, because the next session will take it as a fact.
- **Independent tests:** none found, neither for this skill nor for a handoff file against `/compact`.
- **License:** MIT.
- **Verdict:** ADAPT.

## Council

### llm-council, by Andrej Karpathy

- **Source:** [karpathy/llm-council](https://github.com/karpathy/llm-council) · commit `92e1fcc` (22 November 2025)
- **What it does:** a local web app that sends one question to models from four vendors, asks each one to rank all the answers without names, and has a chairman model write the final answer.
- **Install:** a Python and Node app with an OpenRouter key, which is paid per use. It is not a Claude Code plugin.
- **Hooks and permissions:** none in Claude Code. Questions go to OpenRouter and conversations are stored on disk.
- **Fixed context cost:** none.
- **License:** none found in the repository. The README offers the code as inspiration.
- **Maintenance:** unchanged since November 2025. The author says it will not be supported.
- **Overlap:** [agent teams](https://code.claude.com/docs/en/agent-teams), which can debate the cause of a bug, but are experimental and expensive.
- **How the anonymity works in the code:** names are hidden only during the ranking. Each model also ranks its own answer, all of them see the answers in the same order, and the chairman sees the names (`backend/council.py`).
- **Independent tests:** none found for this project. See the evidence below for the method.
- **Verdict:** ADAPT. We take the method, in our own words, and credit it.

### Council skill, by Ole Lehmann

- **Source:** [aiwithremy/claude-skills-llm-council](https://github.com/aiwithremy/claude-skills-llm-council) · commit `55ee36e` (26 April 2026). The README names Ole Lehmann as the author and Karpathy as the origin of the method.
- **What it does:** brings the method to Claude with five subagents that share a model and differ in what they look for. Five reviewers then judge the shuffled, unnamed answers, and a chairman writes the verdict. That is eleven calls.
- **Install:** Claude copies one file. No plugin and no updates.
- **Hooks and permissions:** none.
- **Fixed context cost:** about 230 tokens (estimated from the length of its description).
- **License:** none found.
- **Maintenance:** three commits, all on the same day.
- **Overlap:** agent teams, as above.
- **Worth taking:** lenses that pull against each other, shuffling before the review, asking what every answer missed, and ending with a single first step.
- **Risks:** its description asks Claude to start the council on everyday phrases, and nothing warns about the cost first.
- **Independent tests:** none found.
- **Verdict:** ADAPT, same terms.

### What the evidence says about councils

Read from the abstracts, all published by groups unrelated to both projects:

| Study | Setting | Result |
|---|---|---|
| [Du et al., 2023](https://arxiv.org/abs/2305.14325) | Copies of a model debate over several rounds | Better reasoning and factual accuracy |
| [Wang et al., 2024](https://arxiv.org/abs/2402.18272) | Group discussion against one agent | One agent with a strong prompt almost matches the best discussion method |
| [Smit et al., 2023](https://arxiv.org/abs/2311.17371) | Debate against other prompting strategies | Debate does not reliably win, and depends heavily on its settings |
| [Zhang et al., 2025](https://arxiv.org/abs/2502.08788) | 5 debate methods, 9 benchmarks, 4 models | Often no better than one agent, at a higher cost. Mixing different models helps |
| [Zheng et al., 2023](https://arxiv.org/abs/2311.10054) | 162 personas, 2,410 factual questions | Personas do not improve accuracy |
| [Choi et al., 2025](https://arxiv.org/abs/2510.07517) | Debates with and without names | Agents give way to others because of who is speaking. Hiding names reduces it |
| [Wang et al., 2023](https://arxiv.org/abs/2305.17926) | A model as judge | The order of the answers changes the winner |

They measure questions with a right answer, not open decisions, so they guide the design rather than prove it.

Consequences for `council`:

- It is only for decisions that are costly to undo, always at the developer's request and with the cost stated first.
- What helps is a different job, different information or a different model, not a title. The outsider therefore gets the question without the project's context.
- Answers are shuffled and unnamed in the review, and stay unnamed for whoever writes the synthesis.

## Security

### Security standards in force

| Source | Current edition | License | How we use it |
|---|---|---|---|
| [OWASP Top 10](https://top10.owasp.org/2025/) | 2025, final | CC BY 3.0 on the site, CC BY-SA 4.0 in the repository | Shared names for the risks. It is not a checklist |
| [OWASP ASVS](https://github.com/OWASP/ASVS/tree/v5.0.0) | 5.0.0, May 2025. 345 requirements in 17 chapters: 70 at level 1, 183 more at level 2, 92 more at level 3 | CC BY-SA 4.0 | The reference for what to verify, cited by id, such as `v5.0.0-1.2.5` |
| [OWASP API Security Top 10](https://owasp.org/projects/api-security-project) | 2023 | CC BY-SA 4.0 | Work on APIs |
| [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/) | Updated continuously | CC BY-SA 4.0 | One link per check |

These licenses ask anyone who adapts the text to share it under the same terms. The kit cites ids, links, and uses its own words.

- **Verdict:** ADAPT.

### Compliance frameworks

| Framework | In force | What can be checked in the code | What cannot |
|---|---|---|---|
| [SOC 2](https://www.aicpa-cima.com/resources/download/2017-trust-services-criteria-with-revised-points-of-focus-2022) | 2017 criteria, with points of focus revised in 2022. A new revision is open for comments until January 2027 | Access control, encryption, logging, change controls in CI | Governance, vendors, evidence over time, the auditor's report |
| [ISO/IEC 27001](https://committee.iso.org/standard/27001) | 2022, with the 2024 amendment | Technical controls: access, cryptography, logging, secure development | The management system, risk treatment, audits, people |
| [ISO/IEC 27701](https://committee.iso.org/standard/27701) | 2025. The 2019 edition is withdrawn, and the new one stands on its own | Data minimization, deletion, export, personal data in logs | The privacy management system, roles, contracts |
| [GDPR](http://publications.europa.eu/resource/cellar/3e485e15-11bd-11e6-ba9a-01aa75ed71a1.0006.03/DOC_1) | Regulation (EU) 2016/679 | Access, deletion and portability of a person's data, retention, security measures | Legal basis, notices, contracts, breach notification |

The ISO texts are paid and were not read. The kit reports what the code does. It never says that a project complies or is certified.

- **Verdict:** ADAPT.

### Primary source for each check

| Check | Sources |
|---|---|
| Registering as an administrator | [Mass assignment](https://cheatsheetseries.owasp.org/cheatsheets/Mass_Assignment_Cheat_Sheet.html), [CWE-915](https://cwe.mitre.org/data/definitions/915.html) |
| Exposed admin or debug endpoints | [Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html), [CWE-489](https://cwe.mitre.org/data/definitions/489.html) |
| Other users' ids in URLs | [Insecure direct object references](https://cheatsheetseries.owasp.org/cheatsheets/Insecure_Direct_Object_Reference_Prevention_Cheat_Sheet.html), [CWE-639](https://cwe.mitre.org/data/definitions/639.html) |
| Row level security and public tables | [PostgreSQL](https://www.postgresql.org/docs/current/ddl-rowsecurity.html), [Supabase](https://supabase.com/docs/guides/database/postgres/row-level-security), [Firebase](https://firebase.google.com/docs/rules/insecure-rules) |
| Secrets in the repository or its history | [Secrets management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html), [GitHub](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository) |
| Web shell uploads | [File upload](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html), [CWE-434](https://cwe.mitre.org/data/definitions/434.html) |
| Attempt limits on one-time codes | [NIST SP 800-63B](https://pages.nist.gov/800-63-4/sp800-63b.html), [CWE-307](https://cwe.mitre.org/data/definitions/307.html) |
| Forged payment webhooks | [Stripe](https://docs.stripe.com/webhooks), [CWE-347](https://cwe.mitre.org/data/definitions/347.html) |
| Reused coupons and race conditions | [CWE-837](https://cwe.mitre.org/data/definitions/837.html), [CWE-362](https://cwe.mitre.org/data/definitions/362.html), [PortSwigger](https://portswigger.net/web-security/race-conditions) |
| Errors and logs that leak data | [Error handling](https://cheatsheetseries.owasp.org/cheatsheets/Error_Handling_Cheat_Sheet.html), [Logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html), [CWE-532](https://cwe.mitre.org/data/definitions/532.html) |
| Backups and ransomware | [CISA](https://www.cisa.gov/stopransomware/ransomware-guide), [NIST SP 800-34](https://csrc.nist.gov/pubs/sp/800/34/r1/upd1/final) |

### Eighteen attacks on generated apps

- **Source:** an image that circulates without an author. It gives the names of 18 attacks and no explanation, so every check below comes from the sources in its row.
- **What the kit does with it:** one check for each attack, in the module where it belongs. A check applies only when the project has the piece in the second column, so most projects need a few of them.

| Attack | Only if the project has | What to check | Sources |
|---|---|---|---|
| HTTP/2 Rapid Reset | Its own HTTP/2 server or proxy | The installed version fixes CVE-2023-44487 and the later CVE-2025-8671. On managed hosting, the provider does it | [CISA](https://www.cisa.gov/news-events/alerts/2023/10/10/http2-rapid-reset-vulnerability-cve-2023-44487), [CERT/CC](https://kb.cert.org/vuls/id/767506) |
| SAML login forgery | Sign-in with SAML | An assertion without a signature, or changed after signing, is rejected | [OWASP](https://cheatsheetseries.owasp.org/cheatsheets/SAML_Security_Cheat_Sheet.html), `v5.0.0-6.8.2` |
| GraphQL aliases | GraphQL | Limits count operations and not requests: one request with a hundred renamed sign-ins reaches the limit | [PortSwigger](https://portswigger.net/web-security/graphql), [OWASP](https://cheatsheetseries.owasp.org/cheatsheets/GraphQL_Cheat_Sheet.html), `v5.0.0-4.3.1` |
| 2FA code replay | One-time codes | A code that was already accepted fails the second time, even inside its 30 seconds | [RFC 6238](https://www.rfc-editor.org/info/rfc6238/), `v5.0.0-6.5.1` |
| ReDoS server freeze | Regular expressions on text from users | The text has a maximum length, and a long hostile input returns quickly | [OWASP](https://community.owasp.org/attacks/Regular_expression_Denial_of_Service_-_ReDoS), [CWE-1333](https://cwe.mitre.org/data/definitions/1333.html), `v5.0.0-1.3.12` |
| JWT algorithm confusion | JWT | The code fixes the accepted algorithm and never reads it from the token. A token with `none` or another algorithm is rejected | [RFC 8725](https://www.rfc-editor.org/info/rfc8725/), [PortSwigger](https://portswigger.net/web-security/jwt/algorithm-confusion), `v5.0.0-9.1.2` |
| Request smuggling | A proxy in front of its own server | HTTP/2 from end to end, or a proxy that rejects ambiguous requests | [PortSwigger](https://portswigger.net/web-security/request-smuggling), [CWE-444](https://cwe.mitre.org/data/definitions/444.html), `v5.0.0-4.2.1` |
| Cache poisoning | A CDN or a shared cache | Private pages send `Cache-Control: private, no-store`. A header that changes the page is part of the cache key or is ignored | [Poisoning](https://portswigger.net/web-security/web-cache-poisoning) and [deception](https://portswigger.net/web-security/web-cache-deception), `v5.0.0-14.2.2` |
| Unicode usernames | Usernames that others can see | The name is normalized before checking that it is free, and stored that way. A password reset belongs to the account and not to the name | [RFC 8265](https://www.rfc-editor.org/info/rfc8265/), [Unicode](https://www.unicode.org/reports/tr39/), [the Spotify case](https://engineering.atspotify.com/2013/06/creative-usernames) |
| Spoofed IP header | Limits or permissions by IP address | The address comes from a trusted proxy. Sending `X-Forwarded-For` by hand does not change it | [MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/X-Forwarded-For), `v5.0.0-15.3.4` |
| RLS bypass via view | Postgres or Supabase with row level security | Views over protected tables use `security_invoker = true`, or the API cannot reach them | [PostgreSQL](https://www.postgresql.org/docs/current/sql-createview.html), [Supabase](https://supabase.com/docs/guides/database/postgres/row-level-security) |
| Math.random tokens | Session tokens, reset links or invitations | They come from the cryptographic generator, with at least 128 bits. ASVS says that a UUID falls short | [MDN](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Math/random), `v5.0.0-11.5.1` |
| Timing attacks | Code that compares secrets, or a sign-in form | Secrets are compared with the constant-time function of the language. Sign-in takes about the same time whether or not the user exists | [Node](https://nodejs.org/api/crypto.html), [OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html), `v5.0.0-11.2.4` |
| Padding oracle | Encryption written in the project | An authenticated mode such as GCM, and one single error for any failure to decrypt | [OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html), `v5.0.0-11.3.3`, `v5.0.0-11.2.5` |
| Prototype pollution | JavaScript that merges objects from users | Only known fields are accepted, and `__proto__` in the data changes nothing | [OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Prototype_Pollution_Prevention_Cheat_Sheet.html), `v5.0.0-15.3.6` |
| Template injection | Templates on the server | Text from users goes in as data and is never joined to the template | [PortSwigger](https://portswigger.net/web-security/server-side-template-injection), `v5.0.0-1.3.7` |
| XXE file reads | XML from users, which includes SVG and DOCX files | The parser has document types and external entities turned off | [OWASP](https://cheatsheetseries.owasp.org/cheatsheets/XML_External_Entity_Prevention_Cheat_Sheet.html), [PortSwigger](https://portswigger.net/web-security/xxe), `v5.0.0-1.5.1` |
| WebSocket hijacking | WebSockets that rely on cookies | The server compares `Origin` with its own list before accepting the connection | [OWASP](https://cheatsheetseries.owasp.org/cheatsheets/WebSocket_Security_Cheat_Sheet.html), `v5.0.0-4.4.2` |

- **Verdict:** ADAPT.

### security-guidance

- **Source:** [official plugin](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/security-guidance) by Anthropic · commit `c9308d8` (18 December 2026), version 2.0.27
- **What it does:** checks the code that Claude writes. Fixed patterns run after each edit, a model reviews the changes when Claude stops, and another review runs on each commit and push. It warns and never blocks.
- **Install:** in the official marketplace. It installs the Claude Agent SDK in its own folder. On Windows it needs Git Bash.
- **Hooks and permissions:** session start, every prompt, every edit, every shell command, and every time Claude stops. The model reviews send the changed code to the same provider as Claude Code.
- **Fixed context cost:** 0. Warnings add text only when something is found.
- **License:** Apache-2.0.
- **Maintenance:** by Anthropic, very active.
- **Overlap:** its reviews read the same changes as `/security-review`.
- **Author's claims:** an example in its documentation puts one review at about $0.19.
- **Independent tests:** none found.
- **Risks:** with the default settings it uses a model on every turn that changes code. `ENABLE_CODE_SECURITY_REVIEW=0` turns off the model reviews and keeps the fixed patterns and the search for keys in commits.
- **Verdict:** EXTERNAL. Offered with the model reviews off.

### /security-review

- **Source:** [built into Claude Code](https://code.claude.com/docs/en/commands)
- **What it does:** reads the changes of the current branch and looks for vulnerabilities.
- **Requirements:** a remote called `origin` with its default branch recorded in the local copy. In a single-branch or CI checkout it fails until you run `git remote set-head origin <branch>`.
- **Limits:** it reads the changes, not the older code around them or the dependencies.
- **Independent tests:** none found for this command.
- **Verdict:** INTEGRATE. It is the check before merging.

### claude-security

- **Source:** [official plugin](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/claude-security) by Anthropic · commit `c9308d8` (18 December 2026), version 0.13.1
- **What it does:** a team of agents scans a repository or a set of changes, tries to reject each finding, and proposes patches that it never applies by itself.
- **Install:** in the official marketplace. It needs Python 3.9 or later and a paid plan or API access.
- **Hooks and permissions:** five hook events, used to limit its own agents and to show tips and progress. No MCP server.
- **Fixed context cost:** 1,944 tokens, so it should be enabled only while it is in use.
- **License:** proprietary. Nothing is copied from it.
- **Maintenance:** by Anthropic. Published in July 2026 and still below version 1.0.
- **Overlap:** `/security-review`, for changes.
- **Independent tests:** [Tatsuya Shimomoto](https://dev.to/shimo4228/claude-security-beta-cost-output-accuracy-189-agents-2-hours-measured-1eji) (July 2026, one repository, version 0.10.0): 189 agents, two hours and 20 findings, all confirmed by the author. [Semgrep](https://semgrep.dev/blog/2026/3-5x-more-true-positives-how-we-benchmark-ai-powered-detection/), a competitor (12 June 2026, Opus 4.8), reports that 64 % of its findings were real, that it found 12 % of the known vulnerabilities, and that each real finding cost $72.55. A guided prompt on the same model did about the same for $0.77.
- **Risks:** a high and variable cost. Its GitHub Action can reveal an unfixed vulnerability in a public repository.
- **Verdict:** EXTERNAL. For a deep check before publishing something sensitive, with the cost stated first.

### security-audit-skill, by Cloudflare

- **Source:** [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) · commit `ff8913c` (17 December 2026) · reviewed on 1 January 2027
- **What it does:** audits a repository or a change with several agents. Its default mode divides the files into units, reads each one, and keeps the result, so that the next audit reads only what changed.
- **Install:** by copying one folder. It needs Node 18 and Git.
- **Hooks and permissions:** no hooks or MCP servers. Its scripts start Git, and another agent program only where subagents are not available, which is not the case in Claude Code. It asks before it starts agents and before it sends the names of public packages to OSV.
- **Fixed context cost:** about 125 tokens (estimate).
- **License:** MIT.
- **Maintenance:** very active, by Cloudflare. It has no versions.
- **Overlap:** claude-security, which also scans changes, but whose documentation does not mention a full scan that reuses the previous one.
- **Author's claims:** between $17 and $51, and from one to two and a half hours, for a medium repository. One pass finds about half of what several find.
- **Independent tests:** [a comparison in its issue 20](https://github.com/cloudflare/security-audit-skill/issues/20) (16 September 2026, one project with planted faults, three runs, by the author of another tool, and before the current default mode): 90 % of its findings were real, and it missed every known vulnerability in a dependency. It now checks dependencies. None found against claude-security.
- **Worth taking:** a file in the repository that says who can attack and what must never happen.
- **Risks:** on 1 November 2026, an agent that followed its instruction to prepare an empty environment [erased a user's profile on Windows](https://github.com/cloudflare/security-audit-skill/issues/128). The instructions now forbid it, in words and not with a lock. The mode that runs code needs a container.
- **Verdict:** EXTERNAL. For a project that is audited again and again, in the mode that runs no code. claude-security is still the first option.

### Shannon

- **Source:** [KeygraphHQ/shannon](https://github.com/KeygraphHQ/shannon) · commit `79b79a9` (31 December 2026), version 3.7.1 · reviewed on 1 January 2027
- **What it does:** reads the code of a web application, attacks a running copy, and reports only what it managed to exploit.
- **Install:** `npx` and a Docker image. On Windows it only works inside WSL2.
- **Hooks and permissions:** none in Claude Code. It mounts the code read-only in a container. It creates users and changes data in the application it attacks. We found no usage data being sent.
- **Fixed context cost:** none. It is a separate program.
- **License:** AGPL-3.0.
- **Maintenance:** very active, by a company that sells a larger edition.
- **Overlap:** the review in `security`, where Claude tries each suspicion against a local copy.
- **Author's claims:** on one open source application, 23 real findings with Opus 5 for $115, and 18 with a cheaper model for $6.10.
- **Independent tests:** [Escape](https://escape.tech/blog/benchmarking-agentic-ai-pentesting-tools/), a competitor (April 2026, an earlier version, a small model, one application with 20 faults): it found 6, and a quarter of its findings of medium or high severity were false. [A paper](https://arxiv.org/abs/2607.13085) (2026, 104 exercises, without Shannon): general coding agents already solve a large part of them without a special tool.
- **Risks:** Anthropic asks for an approval before this kind of work, and without it a scan can stop halfway. It can be misled by a hostile repository.
- **Verdict:** EXTERNAL. Optional, and only on a copy that can be broken. It is the one that looks at the application while it runs.

### Checks for CI

Added during the review, to fill the three gaps that a CI security step needs. None of them uses a model.

| Tool | Covers | License | Notes |
|---|---|---|---|
| [OSV-Scanner](https://github.com/google/osv-scanner) 2.8.1 (22 December 2026) | Known vulnerabilities in dependencies | Apache-2.0 | By Google. Installs on Windows with winget. GitHub's Dependabot is an alternative |
| [Betterleaks](https://github.com/betterleaks/betterleaks) 2.0.3 (16 December 2026) | Secrets in the files and in the Git history | MIT | By the author of Gitleaks, which now only gets security fixes. On public repositories GitHub already [scans for secrets](https://docs.github.com/en/code-security/concepts/secret-security/secret-scanning) for free |
| [Semgrep Community Edition](https://github.com/semgrep/semgrep) 1.190.0 (17 December 2026) | Known insecure patterns in the code | LGPL-2.1 | Pass `--metrics=off`. Its public rules have [their own license](https://semgrep.dev/legal/rules-license), so the kit links to them and includes none. Windows support is in beta. [CodeQL](https://docs.github.com/en/code-security/concepts/code-scanning/code-scanning) is free on public repositories |

- **Independent tests** of the secret scanners, added on 1 January 2027:
  - [DeployHQ](https://www.deployhq.com/blog/gitleaks-vs-trufflehog) (21 December 2026, 16 planted secrets, ten rounds): Betterleaks found 16, Gitleaks 15 and TruffleHog 14, with two, one and no false alarms. On the history of a large project, Betterleaks gave 442 findings, none of high confidence, and TruffleHog 8.
  - [DevToolLab](https://devtoollab.com/blog/best-secret-scanning-tools) (September 2026, ten planted secrets): 9, 9 and 10.
- **Verdict:** EXTERNAL.

### Trivy

- **Source:** [aquasecurity/trivy](https://github.com/aquasecurity/trivy) · commit `acbef9a` (30 December 2026), version 0.77.0 · reviewed on 1 January 2027
- **What it does:** looks for known vulnerabilities, mistakes in infrastructure files, secrets and licenses, in folders, container images and Kubernetes.
- **Install:** one program, also on Windows, or an action for GitHub.
- **Hooks and permissions:** none. It sends anonymous usage data unless you pass `--disable-telemetry`.
- **Fixed context cost:** none.
- **License:** Apache-2.0.
- **Maintenance:** very active, by Aqua Security.
- **Overlap:** OSV-Scanner for dependencies and container images, and Betterleaks for secrets. Neither reads infrastructure files.
- **Independent tests:** we found only comparisons by companies that sell scanners.
- **Risks:** in March 2026 somebody [published versions of it that stole credentials](https://github.com/aquasecurity/trivy/security/advisories/GHSA-69fq-xp46-6x23), and moved 76 of the 77 version tags of its action to that code.
- **Verdict:** EXTERNAL. Only for infrastructure files, with the action fixed to a full commit.

### TruffleHog

- **Source:** [trufflesecurity/trufflehog](https://github.com/trufflesecurity/trufflehog) · commit `de08ba5` (24 December 2026), version 3.101.0 · reviewed on 1 January 2027
- **What it does:** finds secrets in Git and other places, and signs in to each provider to see which ones still work.
- **Install:** one program, also on Windows.
- **Hooks and permissions:** none. Checking a secret sends it to its provider.
- **Fixed context cost:** none.
- **License:** AGPL-3.0.
- **Maintenance:** very active, by Truffle Security.
- **Overlap:** Betterleaks.
- **Independent tests:** the two in the card of the [checks for CI](#checks-for-ci).
- **Risks:** it misses the secrets of your own services, and its hook for commits lets through any key that it cannot confirm.
- **Verdict:** EXTERNAL. Only to put many findings in order. Betterleaks is still the one that runs on every push.

### SkillSpector, by NVIDIA

- **Source:** [NVIDIA/SkillSpector](https://github.com/NVIDIA/SkillSpector) · commit `9477097` (28 December 2026), version 2.14.0
- **What it does:** reads a skill, a plugin or a repository before you install it, and lists risky patterns in its text, scripts, hooks and dependencies. It never runs what it reads. An optional second stage asks a model to judge the findings.
- **Install:** a Python package for Python 3.12 or 3.13, or a Docker image that you build. It has 23 direct dependencies.
- **Hooks and permissions:** none. With `--no-llm`, the only thing it sends out is the names and versions of the dependencies it finds, to [OSV.dev](https://osv.dev), and a local copy avoids that. The second stage sends the files to the model provider you choose, and it is on by default.
- **Fixed context cost:** none as a command. It also has an optional skill and MCP server.
- **License:** Apache-2.0.
- **Maintenance:** very active, by NVIDIA, with about 145 contributors and several releases a month.
- **Overlap:** the list for reviewing a plugin in `security`, which Claude follows by reading the files.
- **Independent tests:** [Chien Vu Minh](https://towardsdatascience.com/from-green-checkmark-to-real-judgment-auditing-ai-agent-skills-with-skillspector/) (22 July 2026, version 2.3.1, three skills): it gave the highest risk to a skill written to be malicious, and found nothing in a simple one. In a useful automation, 16 of its 20 warnings were false: the skill calls GitHub because that is its job. We found no test against the [December campaign](#skills-by-vercel).
- **Worth taking:** judge each warning by what the skill says it does, and not by the score.
- **Risks:** the command ends as a success with a score of up to 50, even when it has warnings. It does not read images or compiled files.
- **Verdict:** EXTERNAL. Optional, as a first automatic pass before reading a skill or a plugin, with `--no-llm`. A clean result is not proof that it is safe.

### Semgrep plugin

- **Source:** [semgrep/guardian](https://github.com/semgrep/guardian) · commit `b58f407` (9 October 2026), version 2.7.0, the one in the official marketplace
- **What it does:** scans each file that Claude writes on Semgrep's servers. It is a client of a hosted service, not the local tool of the previous table.
- **Install:** in the official marketplace. Then it asks you to sign in to Semgrep.
- **Hooks and permissions:** five hook events that run a compiled program, which updates itself. It needs an account, and sends telemetry unless you turn it off.
- **Fixed context cost:** 449 tokens, plus its MCP tools.
- **License:** none in the reviewed version.
- **Maintenance:** very active. The marketplace is more than two months behind the project.
- **Overlap:** the local Semgrep tool and security-guidance.
- **Independent tests:** not searched, because sending the code out already rules it out.
- **Verdict:** DISCARD. It uploads source code, and the local tool covers the known patterns without that.

### ARTEX

- **Source:** [BaaRai/ARTEX](https://github.com/BaaRai/ARTEX) · commit `020c62d` (1 January 2027), version 0.7.3 · reviewed on 1 January 2027
- **What it does:** a platform of agents that attack applications and networks by themselves.
- **Install:** several Docker containers and a database.
- **Hooks and permissions:** none in Claude Code.
- **Fixed context cost:** none.
- **License:** AGPL-3.0.
- **Maintenance:** very active. It continues a project whose author [stopped publishing it](https://www.koreajoongangdaily.com/business/chinese-ai-tool-linked-to-korean-bank-hacks-halts-public-updates-as-suspect-denies-involvement/12913376) in October 2026, citing misuse, after attacks on South Korean banks that used it.
- **Overlap:** Shannon.
- **Independent tests:** [Incalmo, reported by CSO](https://www.csoonline.com/article/4265172/attackers-sacrificing-stealth-for-speed-by-using-noisy-artex-in-ai-powered-attacks.html) (seven test networks): it reached about 20 % of its goals, and the same models without it 37 %, for almost half the cost.
- **Risks:** at least 100 security advisories in three months. Until version 0.7.1, [a page under test could run commands](https://www.endorlabs.com/learn/aartex-ai-pentest-agent-prompt-injection-rce-ghsa-9fqx-7xv3-gj58) on the computer of the person testing it.
- **Verdict:** DISCARD. It is made for professional attack teams, and in that test it did worse than the models alone.

### BLA, Blind LLM Agents

- **Source:** [qybaihe/bla](https://github.com/qybaihe/bla) · commit `1b55222` (31 December 2026), version 3.16.0 · reviewed on 1 January 2027
- **What it does:** changes a finished build so that an AI agent spends more when it tries to take it apart.
- **Install:** `npx`, with an optional MCP server and plugins for bundlers.
- **Hooks and permissions:** it rewrites the build output. It keeps a copy and can restore it.
- **Fixed context cost:** not measured.
- **License:** MIT.
- **Maintenance:** very active, and two months old.
- **Overlap:** none in the kit.
- **Author's claims:** between 105 and 4,800 times more tokens, from a model of its own and not from real runs.
- **Independent tests:** [a study in its issue 319](https://github.com/qybaihe/bla/issues/319) (five small samples): the agent used between 1.9 and 3.6 times more tokens, and still rebuilt the program in all 12 checks.
- **Risks:** larger files, and a false sense of safety.
- **Verdict:** DISCARD. It delays and does not protect. What has to stay secret belongs on the server, as `security` already says.

## Scalability

### Primary sources for scaling

| Topic | Source | Why this one |
|---|---|---|
| Latency and load objectives | [Service level objectives](https://sre.google/sre-book/service-level-objectives/), Google SRE book | Origin of the common vocabulary |
| Overload and cascading failures | [Handling overload](https://sre.google/sre-book/handling-overload/) and [cascading failures](https://sre.google/sre-book/addressing-cascading-failures/), Google SRE book | Written from operating experience |
| Indexes | [Use The Index, Luke](https://use-the-index-luke.com/), Markus Winand | Covers the main SQL databases |
| Reading a query plan | [Using EXPLAIN](https://www.postgresql.org/docs/current/using-explain.html), PostgreSQL | Vendor documentation. Use the equivalent of the project's database |
| Connection pooling | [PgBouncer features](https://www.pgbouncer.org/features.html) | States what each pooling mode breaks |
| Caching | [Caching challenges and strategies](https://builder.aws.com/content/3K9TeXp6strMiJ4vhakpRD7BQWO/caching-challenges-and-strategies), AWS | Covers expiry, invalidation and stampedes |
| Retries | [Timeouts, retries and backoff with jitter](https://builder.aws.com/content/3EumjoZascWd1oZiEgL8ORlv3qE/timeouts-retries-and-backoff-with-jitter), AWS | Explains why jitter matters |
| Idempotency | [Making retries safe with idempotent APIs](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/), AWS, and [idempotent requests](https://docs.stripe.com/api/idempotent_requests), Stripe | A design guide and a working example |
| Failed jobs | [Dead-letter queues](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html), Amazon SQS | Vendor documentation with the usual settings |
| Stateless services | [Processes](https://12factor.net/processes), The Twelve-Factor App | Short and widely adopted |

- **License:** linked and paraphrased, not copied.
- **Verdict:** ADAPT. They back each step of `scalability`.

### Load testing tools

| Tool | License | Current version | Notes |
|---|---|---|---|
| [k6](https://github.com/grafana/k6) | AGPL-3.0 | 2.4.0 (12 November 2026) | Tests in JavaScript. [Thresholds](https://grafana.com/docs/k6/latest/using-k6/thresholds/) decide whether the run passes. Installs on Windows with winget |
| [Locust](https://github.com/locustio/locust) | MIT | 2.48.0 (2 December 2026) | Tests in Python |
| [Artillery](https://github.com/artilleryio/artillery) | MPL-2.0 | 2.0.34 (14 August 2026) | Tests in YAML or JavaScript. Needs Node |

- **Verdict:** EXTERNAL for k6, because pass and fail limits are built in. Running it does not affect the license of the code under test. The other two were compared and stay as alternatives, Locust above all for Python teams.

### wondelai/skills

- **Source:** [wondelai/skills](https://github.com/wondelai/skills), by Wondel.ai · commit `5702729` (25 December 2026)
- **What it does:** 67 skills that apply the ideas of well-known books on business, marketing, design and programming to a real case.
- **Install:** single skills with `npx skills add`, or ten plugins by topic from its own marketplace. Both can be fixed to a commit. Its `.claude/skills` folder only holds symbolic links, which Git for Windows turns into text files by default, so copying that folder does not work there.
- **Hooks and permissions:** none, and nothing approved in advance. The plugins are text files.
- **Fixed context cost:** about 125 tokens for each skill and 8,400 for all of them, plus about 7,500 when one is used (estimates).
- **License:** MIT for its text. The project says that the ideas belong to the authors of the books and that it did not copy them. We did not compare it with the books.
- **Maintenance:** active, with four contributors.
- **Overlap:** `scalability`, `flow`, `interface` and `prepare-repo`, each in a small part.
- **Author's claims:** three models scored the answers with and without the skills, from 0 to 100. The gain was 4.1 points on the cases used to improve them and 1.7 on new ones. The author treats a gain below two points in one case as a tie.
- **Independent tests:** none found.
- **Worth taking:** in code without tests, first write a test that records what it does today, and then change it.
- **Risks:** each skill is long, and the measured gain is small.
- **Verdict:** EXTERNAL. Single technical skills when the project needs them, such as `working-with-legacy-code`, `refactoring-patterns`, `release-it`, `ddia-systems`, `system-design` or `high-perf-browser`. Never the whole collection.

## Interface

### frontend-design

- **Source:** [official plugin](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/frontend-design) by Anthropic · commit `c9308d8` (18 December 2026), version 1.1.1
- **What it does:** Claude plans a visual direction for the product, checks it against the request, builds it and reviews the result.
- **Install:** in the official marketplace.
- **Hooks and permissions:** none. It is one text file.
- **Fixed context cost:** 80 tokens, plus about 2,700 when used.
- **License:** Apache-2.0.
- **Maintenance:** maintained by Anthropic, with few changes.
- **Overlap:** `/design` drafts mockups and `/dataviz` covers charts. unslop works on screens that already exist. The copy in [anthropics/skills](https://github.com/anthropics/skills/tree/main/skills/frontend-design) (commit `719bc4d`, 22 December 2026) is identical.
- **Independent tests:** a little better than no skill for almost the same cost in [two small tests](#what-the-tests-say-about-design-skills), but one of its pages was too wide on a phone. [The Design Project](https://designproject.io/blog/claude-skills-for-designers/) (18 December 2026, one task, judged by its author) found the result clearer but larger. It warns that the skill clashed with an existing design system.
- **Worth taking:** plan first and compare the plan with the request, name the default looks to avoid, and choose one memorable element.
- **Risks:** accessibility gets part of one sentence, without thresholds.
- **Verdict:** EXTERNAL. The first option for new screens. Anthropic maintains it and it costs little, so a copy would only be an older version. `interface` adds what it lacks: thresholds, and a path for projects that already have a design system.

### unslop

- **Source:** [heydamir/unslop](https://github.com/heydamir/unslop) by Damir Sokolovsky · commit `86c7e48` (26 December 2026)
- **What it does:** audits an existing screen, proposes a direction, waits for approval and fixes it in nine ordered passes.
- **Install:** as a plugin from its own repository. It has no versions, so every install follows the latest change. Screenshots and videos need Playwright, and videos need ffmpeg.
- **Hooks and permissions:** no hooks, MCP servers or telemetry. Its scripts open pages and serve files on the same computer.
- **Fixed context cost:** 250 tokens, plus about 10,600 when used.
- **License:** CC BY 4.0. Any use of its text has to credit the author, link to the project and the license, and say what changed.
- **Maintenance:** very active, two months old, with 22 authors.
- **Overlap:** frontend-design. They agree on taking the direction from the product, and contradict each other on colors and fonts: unslop uses near-black tones and monospaced details that frontend-design lists as signs of a generated page.
- **Independent tests:** none found.
- **Worth taking:** grade the screen first and leave it alone if it is fine, stop for approval, fix in a set order, and never invent testimonials or figures to fill a gap.
- **Risks:** it has no rule for reduced motion, and one of its suggested greens on white has a contrast of 3.3, below the 4.5 that text needs. Several rules are a matter of taste.
- **Verdict:** EXTERNAL. Offered when a screen already exists and looks generic, never together with frontend-design, and always followed by a contrast check. `interface` takes one idea, with credit: grade the screen first, and leave it alone if it is fine.

### impeccable, by Paul Bakaus

- **Source:** [pbakaus/impeccable](https://github.com/pbakaus/impeccable) · commit `98b3a9d` (29 December 2026), version 4.13.22
- **What it does:** one skill with 24 commands to plan, build, review and polish an interface. It includes a checker with fixed rules that finds signs of a generated page and quality problems without using a model.
- **Install:** as a plugin from its own marketplace, which can be fixed to a commit. It does not need Node.
- **Hooks and permissions:** three hooks: when the session starts, after each edit and when Claude finishes. They run the checker, a program that the plugin downloads from its GitHub releases the first time and compares with a checksum. A new design asks once about sharing anonymous usage data and then downloads visual directions from impeccable.style. It also looks for updates every day. `IMPECCABLE_OFFLINE=1` turns off those requests, but the launcher does not check it before the first download.
- **Fixed context cost:** 360 tokens, plus about 2,600 when used and the guide of each command.
- **License:** Apache-2.0, including the checker.
- **Maintenance:** very active, with 82 contributors and several versions a week.
- **Overlap:** frontend-design for new screens and unslop for existing ones.
- **Independent tests:** the best result of the skills on this list in [two small tests](#what-the-tests-say-about-design-skills), at a high cost.
- **Worth taking:** nothing to copy. The kit links to it.
- **Risks:** Claude Code does not ask before running a plugin's hooks, so the first edit can start the download. In one test, a page cost five times more than with frontend-design.
- **Verdict:** EXTERNAL. For public pages where the design matters and the developer accepts its cost and its hooks. Its `critique` and `polish` commands also work on screens that already exist.

### taste-skill, by Leonxlnx

- **Source:** [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) · commit `033b4aa` (26 December 2026), version 2.6.0
- **What it does:** designs landing pages, portfolios and dashboards. It picks a layout and a typeface from its own library, writes the text and checks the page in a local browser.
- **Install:** as a plugin from its own marketplace, which can be fixed to a commit. The plugin is the whole repository, about 126 MB. It needs Node 22 and Chrome or Edge.
- **Hooks and permissions:** once the skill is used, it adds a check at the end of every reply for the rest of the session. It only acts in projects that use its older kit. Its security page says that it sends no usage data. Some scripts download fonts from Google and photos from Wikimedia Commons.
- **Fixed context cost:** 200 tokens, plus about 1,700 when used.
- **License:** MIT.
- **Maintenance:** active, with 36 contributors.
- **Overlap:** impeccable and frontend-design.
- **Independent tests:** the slowest and most expensive in [both tests](#what-the-tests-say-about-design-skills). It came second in one and level with no skill in the other. Both used versions before 2.6.
- **Worth taking:** look at the page in a browser before calling it done.
- **Risks:** cost and time. In one test it chose capital letters and colors that did not fit the brand.
- **Verdict:** EXTERNAL. An alternative to impeccable for landing pages and portfolios. The kit lists it and does not offer it first.

### ui-ux-pro-max

- **Source:** [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) · commit `c5bf3c9` (29 December 2026), version 2.15.0
- **What it does:** a local database that Claude searches with a script: styles, palettes, font pairs, chart types and rules for 23 frameworks. Every framework rule has the date it was checked, and most link to the official documentation.
- **Install:** as a plugin with seven skills, or only the main skill, which needs Python and nothing else.
- **Hooks and permissions:** none. The main skill works without a connection. The `design` skill creates logos and icons with paid services, using your key.
- **Fixed context cost:** 1,070 tokens for the plugin, or 200 for the main skill alone, plus about 7,000 when used.
- **License:** MIT.
- **Maintenance:** active, with 161 contributors. The last version is from August.
- **Overlap:** frontend-design for the look of a page, and `/dataviz` for charts.
- **Independent tests:** no better than using no skill in [both tests](#what-the-tests-say-about-design-skills).
- **Worth taking:** its rules for desktop apps, such as WPF, WinUI, Avalonia, JavaFX and PySide, which no other resource on this list covers.
- **Risks:** the full plugin adds twice as much to every session as the 500 tokens that this kit allows itself.
- **Verdict:** EXTERNAL. Only its main skill, for desktop apps and frameworks without their own resource. Not for choosing how a page looks.

### OpenDesign

- **Source:** [nexu-io/open-design](https://github.com/nexu-io/open-design) · commit `f7894f7` (31 December 2026) · reviewed on 1 January 2027
- **What it does:** an application where Claude or another agent makes prototypes, presentations and videos, with 151 design systems.
- **Install:** an application for Windows or macOS, or an MCP server.
- **Hooks and permissions:** it starts Claude with all permission prompts turned off, and we found no setting to change it. Usage data is on by default, and one part of it cannot be turned off.
- **Fixed context cost:** not measured. Its plugin is an MCP server.
- **License:** Apache-2.0.
- **Maintenance:** very active, by a company that sells a hosted version. About 1,500 open issues.
- **Overlap:** `/design`, `/slides`, `/motion` and frontend-design, which is also one of the skills it includes.
- **Independent tests:** none found with a method.
- **Risks:** no permission prompts, in an agent that reads files by other people.
- **Verdict:** DISCARD. Claude Code already covers these uses without turning off its protections.

### What the tests say about design skills

Two people compared these skills in November 2026. Both built one page per skill with Claude Opus 5.5 and scored the pages with their own criteria.

| Skill | [The Tool Nerd](https://www.thetoolnerd.com/p/best-claude-skills-ui-ux-design): score, time and tokens | [Velox Themes](https://veloxthemes.com/blog/impeccable-vs-taste-skill): time, cost and result |
|---|---|---|
| No skill | 51 of 100 · 6 min · 128,000 | 6 min · $1.50 · the usual look |
| frontend-design | 64 · 11 min · 149,000 | 7 min · $1.54 · the usual colors, too wide on a phone |
| impeccable | 92 · 17 min · 242,000 | 26 min · $8.46 · first choice, nothing broken |
| taste-skill | 52 · 17 min · 256,000 | 48 min · $9.80 · second choice |
| ui-ux-pro-max | 56 · 9 min · 167,000 | 7 min · $2.09 · like no skill, too wide on a phone |

- **Limits:** one page per skill, so small differences mean nothing. The first author says so about the three lowest scores. The second one sells page sections.
- **What the kit takes from them:** frontend-design stays as the default because it is cheap. impeccable is the option when the design matters. Every page is checked at phone width before calling it done, because two of the five pages in the second test were too wide there.
- **One at a time:** each skill brings its own taste, so the kit never loads two.

### awesome-design-md

- **Source:** [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md) · commit `990a5dc` (21 December 2026)
- **What it does:** 134 `DESIGN.md` files that describe the public websites of well-known brands.
- **Install:** none. You copy one file.
- **Hooks and permissions:** none.
- **Fixed context cost:** none.
- **License:** the repository says MIT, but 50 of the 134 files point to the [getdesign.md license](https://getdesign.md/license), which allows using them in projects and forbids republishing them. Neither one covers trademarks or fonts.
- **Maintenance:** active. Its links lead to a site that sells paid products.
- **Overlap:** the format was defined by Google Labs in [design.md](https://github.com/google-labs-code/design.md) (Apache-2.0, still marked as alpha), which includes a checker for references and contrast.
- **Independent tests:** none found.
- **Risks:** a page that imitates a brand, and values copied without checking their contrast.
- **Verdict:** EXTERNAL. Linked as examples. The format comes from Google's specification, and no brand file is included in the kit.

### transitions.dev

- **Source:** [Jakubantalik/transitions.dev](https://github.com/Jakubantalik/transitions.dev) · commit `cc33d35` (27 December 2026)
- **What it does:** 66 interface transitions in CSS and React, 51 of them free, with four skills and a command to add them.
- **Install:** `npx transitions-dev add <name>` for one transition, without an account.
- **Hooks and permissions:** no hooks, and no telemetry found. One paid feature sends the affected files to its service.
- **Fixed context cost:** about 1,250 tokens for the four skills (estimate).
- **License:** its own. A developer can copy, change and ship the free transitions in any project, without credit. Publishing the collection as a competing library is forbidden, and templates or starter kits need a paid plan.
- **Maintenance:** very active, by one person.
- **Overlap:** the motion advice in frontend-design and unslop, which is general and has no recipes.
- **Independent tests:** none found.
- **Risks:** the recipes cover motion, not accessibility. A dialog still needs its focus handled.
- **Verdict:** EXTERNAL. The kit links to it and copies nothing.

### Accessibility thresholds

`interface` checks these against [WCAG 2.2](https://www.w3.org/TR/WCAG22/):

| Check | Threshold | Criterion |
|---|---|---|
| Text contrast | 4.5:1, or 3:1 for large text | 1.4.3 (AA) |
| Controls, states and chart marks | 3:1 | 1.4.11 (AA) |
| Keyboard | Everything works, without traps and in a logical order | 2.1.1, 2.1.2, 2.4.3 (A) |
| Focus | Visible and never fully covered | 2.4.7, 2.4.11 (AA) |
| Target size | 24 × 24 CSS pixels, or enough space around it | 2.5.8 (AA) |
| Small screens and zoom | 320 CSS pixels wide without scrolling in two directions, and text at 200 % | 1.4.10, 1.4.4 (AA) |
| Motion | A way to pause anything that moves by itself for more than 5 seconds. Interaction motion can be turned off | 2.2.2 (A), 2.3.3 (AAA) |
| Meaning for screen readers | Name, role and value, with status messages announced | 4.1.2 (A), 4.1.3 (AA) |

- **Verdict:** ADAPT.

## Mobile

### Expo plugin

- **Source:** [expo/skills](https://github.com/expo/skills) · commit `d4f4840` (5 October 2026), version 1.13.9, the one in the official marketplace
- **What it does:** 24 skills by the Expo team. Of those, 17 cover the free framework and 7 cover its paid services: builds, stores, updates and cloud simulators.
- **Install:** in the official marketplace.
- **Hooks and permissions:** two hooks that only send usage data if you turn it on. Its MCP server needs an Expo account, and can start builds, paid sandboxes and store submissions.
- **Fixed context cost:** about 4,200 tokens, plus the tools of its MCP server.
- **License:** MIT.
- **Maintenance:** active. The marketplace is almost three months behind the project.
- **Overlap:** Expo publishes its documentation as plain text, which Claude can read directly.
- **Independent tests:** none found.
- **Risks:** when you ask for a cloud simulator it starts one, and the sessions count toward the plan. All its skills invite Claude to send feedback to Expo.
- **Verdict:** EXTERNAL. For projects that already use Expo, enabled only in them because of its fixed cost.

### Sleek

- **Source:** [sleekdotdesign/agent-skills](https://github.com/sleekdotdesign/agent-skills) · commit `fd46bd2` (30 November 2026)
- **What it does:** sends a description to Sleek's service, receives mobile screens, and helps Claude turn them into React Native or HTML.
- **Install:** `npx skills add`, plus an account and an API key.
- **Hooks and permissions:** none. The description, the project name and links to reference images leave the computer. It does not ask for source code. Its [privacy policy](https://sleek.design/privacy) says that prompts are stored.
- **Fixed context cost:** about 40 tokens (estimate).
- **License:** MIT for the skill. The service has its own terms.
- **Maintenance:** few changes, three in the last 90 days.
- **Price on 28 December 2026:** the free plan has 60 credits for one time only, and a new screen uses about 30. Continued use from Claude needs the [Pro plan](https://sleek.design/pricing), at $49 a month or $360 a year.
- **Overlap:** `/design` also drafts screens.
- **Independent tests:** none found.
- **Risks:** if the sign-in in the browser fails, the skill asks for the key in the chat. Use an environment variable instead.
- **Verdict:** EXTERNAL. Optional, only if the developer accepts the account, the price and sending the description out.

### Android skills, by Google

Added during the review: it was not in the original list.

- **Source:** [android/skills](https://github.com/android/skills) · commit `c3391a1` (24 December 2026) · [documentation](https://developer.android.com/tools/agents/android-skills)
- **What it does:** 46 skills for narrow, fast-moving parts of Android: Gradle plugin upgrades, Jetpack Compose, navigation, permissions, performance and testing.
- **Install:** one skill in one project with `android skills add <skill> --project=.`, which needs the [Android CLI](https://developer.android.com/tools/agents/android-cli). There is also a Claude Code plugin with all of them.
- **Hooks and permissions:** no hooks and no MCP servers. The Android CLI collects usage data unless you pass `--no-metrics`.
- **Fixed context cost:** about 9,999 tokens per session for the whole plugin. A single skill costs a small fraction of that.
- **License:** Apache-2.0.
- **Maintenance:** by Google, very active.
- **Overlap:** Android's documentation, which Claude can read directly.
- **Author's claims:** each skill is published only if its test passes with it and fails without it, at least with Gemini Flash. The tests [cannot be repeated](https://developer.android.com/blog/posts/inside-android-skills-built-for-deprecation) outside Google.
- **Independent tests:** none found.
- **Risks:** installing the whole plugin fills every session with descriptions that most projects never use.
- **Verdict:** EXTERNAL. Single skills for a native Android project, never the full plugin.

### Xcode, by Apple

- **Source:** the `xcode` plugin in the official Claude Code marketplace, and [Apple's guide for external agents](https://developer.apple.com/documentation/xcode/giving-external-agents-access-to-xcode)
- **What it does:** lets Claude Code build, run and test Xcode projects, render SwiftUI previews, drive simulators and search Apple's documentation.
- **Install:** the plugin loads from the copy of Xcode on the machine. Apple also documents a direct MCP connection with `xcrun mcpbridge`, which has to be allowed first in Xcode's Intelligence settings.
- **Not reviewed:** it ships inside Xcode and only exists on macOS, so its hooks, permissions and cost could not be read.
- **Verdict:** none yet. The kit names it as Apple's own route for iOS and macOS projects, and asks the developer to check its permissions before enabling it.

## SEO

### Google Search documentation

- **Sources:** [crawling and indexing](https://developers.google.com/search/docs/crawling-indexing), [robots meta tag](https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag), [canonical URLs](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls), [sitemaps](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap), [links](https://developers.google.com/search/docs/crawling-indexing/links-crawlable), [titles](https://developers.google.com/search/docs/appearance/title-link), [descriptions](https://developers.google.com/search/docs/appearance/snippet), [structured data](https://developers.google.com/search/docs/appearance/structured-data/search-gallery), [JavaScript](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics), [language versions](https://developers.google.com/search/docs/specialty/international/localized-versions), [Core Web Vitals](https://web.dev/articles/vitals) and [generative AI features](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide)
- **What it establishes:**
  - A page passes Core Web Vitals when at least 75 % of its visits, on mobile and on desktop separately, meet all three targets: LCP within 2.5 seconds, INP of 200 milliseconds or less, and CLS of 0.1 or less.
  - Google Search ignores `llms.txt` and any special markup for AI. Keeping such a file does no harm.
  - Structured data is not required for AI features. It is still worth using for rich results.
  - FAQ rich results stopped appearing on 7 May 2026, and practice problems in January 2026. Check the [current list](https://developers.google.com/search/docs/appearance/structured-data/search-gallery) before adding a type, and the [change log](https://developers.google.com/search/updates) from time to time.
- **Free tools with real data:** Search Console and its [API](https://developers.google.com/webmaster-tools/limits), the [CrUX API](https://developer.chrome.com/docs/crux/api) for the speed that visitors get, and [Bing Webmaster Tools](https://www.bing.com/webmasters/about).
- **Free tools to test a page:** [Lighthouse](https://github.com/GoogleChrome/lighthouse) (Apache-2.0), the [PageSpeed Insights API](https://developers.google.com/speed/docs/insights/v5/get-started), which will lose its real-user data, and the [Rich Results Test](https://search.google.com/test/rich-results).
- **License:** documentation. Paraphrased and linked, not copied.
- **Verdict:** ADAPT. It is the base of the free `seo` protocol.

### OpenSEO

- **Source:** [every-app/open-seo](https://github.com/every-app/open-seo) · commit `326d056` (24 December 2026), plugin version 1.0.41
- **What it does:** an SEO app with an MCP server that gives Claude data on searches, rankings, competitors and backlinks, plus twelve skills that depend on that server.
- **Install:** as a plugin from its own marketplace, with an OpenSEO account. The app can also be self-hosted with Docker or Cloudflare. The plugin only connects to the hosted service, so your own server has to be added by hand.
- **Hooks and permissions:** no hooks. The hosted service receives domains, searches and business context, and Search Console data if you connect it.
- **Fixed context cost:** 798 tokens, plus the tools of its MCP server.
- **License:** MIT.
- **Maintenance:** very active, by four people.
- **Price on 28 December 2026:** a single trial of $0.50 without a card, then [from $10 a month](https://openseo.so/pricing). The hosted service bills the data at cost plus 28 %. If you host it yourself, DataForSEO asks for a [minimum of $50](https://dataforseo.com/pricing).
- **Overlap:** Search Console and the free checks of the `seo` protocol.
- **Independent tests:** [Growthr](https://growthr.com/resources/ahrefs-vs-semrush-vs-dataforseo/) (September 2026, one site with mostly brand searches) compared traffic estimates with the clicks counted by Search Console. The data that OpenSEO uses showed about 1/30 of them, and Ahrefs about 1/800. None found for its skills.
- **Worth taking:** start from the searches where a site is already between positions 5 and 20, look for one search split between several pages, recommend a few changes and say why the others were rejected, and treat a failed lookup as unknown.
- **Risks:** its volumes and traffic are estimates. Its links to DataForSEO carry an affiliate code.
- **Verdict:** EXTERNAL. Optional, for decisions that depend on search volume, competitors or backlinks.

### GEO-SEO, by Zubair Trabzada

- **Source:** [zubair-trabzada/geo-seo-claude](https://github.com/zubair-trabzada/geo-seo-claude) · commit `989cae0` (5 October 2026) · reviewed on 1 January 2027
- **What it does:** 16 skills and five agents that score how visible a site is to AI search engines.
- **Install:** a script that copies everything to the user's folder, for all projects, with Python packages.
- **Hooks and permissions:** no hooks. Its main skill allows itself to run commands and starts with words such as "audit" or any address. Its updater downloads the latest code without a fixed version.
- **Fixed context cost:** about 1,525 tokens in every session of every project (estimate).
- **License:** MIT.
- **Maintenance:** by one person, with 40 open issues.
- **Overlap:** `seo`.
- **Author's claims:** ten more points in its score mean between 15 and 25 % more citations. It gives no source.
- **Independent tests:** [one is registered](https://github.com/aivisibilitycensus/geo-skills/tree/main/validation/sv-001), by the authors of other skills, to see whether the score predicts citations. We found no result yet.
- **Risks:** its open issues describe wrong results, such as [saying that a file is missing when it exists](https://github.com/zubair-trabzada/geo-seo-claude/issues/72), and [advice that confuses two OpenAI crawlers](https://github.com/zubair-trabzada/geo-seo-claude/issues/106).
- **Verdict:** DISCARD. It recommends `llms.txt`, which Google says it ignores, and its score is not proven. `seo` gains one fact from this review: which OpenAI crawler is for search.

## Tools

### Playwright

- **Source:** [Playwright](https://github.com/microsoft/playwright), its [command-line tool for agents](https://github.com/microsoft/playwright-cli) (version 0.1.27) and its [MCP server](https://github.com/microsoft/playwright-mcp), all by Microsoft. The `playwright` plugin in the official marketplace starts the MCP server.
- **What it does:** drives real Chromium, Firefox and WebKit, takes screenshots and runs repeatable browser tests.
- **Install:** as a development dependency of the project, or `npm install -g @playwright/cli`. It needs Node 20 or later and downloads its own browsers.
- **Hooks and permissions:** no hooks. The marketplace plugin always runs the latest version of the server, so it can change between sessions. The MCP server keeps logins in a profile unless you pass `--isolated`.
- **Fixed context cost:** 0 for the plugin, plus the tools of its MCP server.
- **License:** Apache-2.0.
- **Maintenance:** by Microsoft, very active.
- **Overlap:** Claude in Chrome and the browser of the desktop app, which are enough to look at a page.
- **Author's claims:** for coding agents, Microsoft recommends the command-line tool over the MCP server because it uses fewer tokens.
- **Independent tests:** none found.
- **Verdict:** EXTERNAL. For browser tests that have to be repeated, preferably as test files in the project, and for checking WebKit.

### skills, by Vercel

- **Source:** [vercel-labs/skills](https://github.com/vercel-labs/skills) · commit `cf40f6e` (23 December 2026), version 1.12.2. Up to `d39719a` (29 December 2026), version 1.13.1, we read only what changed in `add` and in `find-skills`
- **What it does:** a command, `npx skills`, that adds single skills from a repository to a project, for Claude Code and more than 70 other agents. It records the commit and a hash of each one in `skills-lock.json`, and can show what changed before an update. The repository also has one skill, `find-skills`, which searches the [skills.sh](https://www.skills.sh) directory.
- **Install:** nothing permanent. It needs Node 22.20 or later. It keeps one copy in `.agents/skills/` and links to it from `.claude/skills/`, or copies the files with `--copy`.
- **Hooks and permissions:** no hooks. It runs Git and, for private repositories, the GitHub command line. When it notices that an agent is running it, it installs without asking, and stops only if a scanner rated the skill as critical. It sends the names of public skills and the text of searches unless you set `DO_NOT_TRACK=1`, which also turns off the scanner results.
- **Fixed context cost:** none for the command. Each installed skill adds its own description. `find-skills` adds about 75 tokens.
- **License:** MIT.
- **Maintenance:** very active, by Vercel, with several releases a month and about 750 open issues.
- **Overlap:** Claude Code installs whole plugins, and [its setting to hide single skills](https://code.claude.com/docs/en/skills#override-skill-visibility-from-settings) does not reach the ones inside a marketplace plugin. This command fills that gap.
- **Independent tests:** they examine the directory and its scanners, not the command.
  - [JFrog](https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/) (21 December 2026): counted about 10,000 malicious skills on skills.sh, some at the top of its rankings, that installed a password stealer on Windows. Each of the site's three scanners rated between 54 % and 97 % of the 6,247 hosted on GitHub as safe. The rest had not been scanned. [Vercel](https://vercel.com/kb/bulletin/security-bulletin-malicious-agent-skills-listed-on-skills-sh) removed them from its rankings and confirmed that its checks often missed them.
  - [Trail of Bits](https://blog.trailofbits.com/2026/06/03/the-sorry-state-of-skill-distribution/) (3 June 2026): wrote malicious test skills that got past the same three scanners.
- **Worth taking:** install one skill at a fixed commit, and read what changed before updating.
- **Risks:** install counts and rankings can be faked, and `find-skills` tells Claude to rely on them. It now asks before it updates a skill. A repository can also be clean at first and change hours later, as JFrog saw.
- **Verdict:** EXTERNAL. To add one named skill from a repository you already know, at a fixed commit. Neither `find-skills` nor the directory is recommended as a way to choose.

### Obscura

- **Source:** [h4ckf0r0day/obscura](https://github.com/h4ckf0r0day/obscura) · commit `7d2a7c3` (27 December 2026), version 0.3.0
- **What it does:** a light browser without a window, written in Rust. It runs JavaScript with V8 and draws pages with its own engine, not with Chromium. It works from the command line, as an MCP server, or driven by Playwright.
- **Install:** one compressed file with the program. On Windows it is not signed, so check it against the published checksums.
- **Hooks and permissions:** no hooks, and no telemetry found. Local and private addresses are blocked by default, and `--allow-private-network` opens all of them, not only `localhost`. It ignores `robots.txt` unless you pass `--obey-robots`, and presents itself as Chrome unless you set `--user-agent`.
- **Fixed context cost:** 0 from the command line. Its MCP server has 38 tools, or nine with `--slim`.
- **License:** Apache-2.0.
- **Maintenance:** very active, mostly by one person.
- **Overlap:** Playwright, and the web reading that Claude Code already has.
- **Author's claims:** a page takes between 51 and 84 ms, against 500 to 800 ms in Chrome.
- **Independent tests:**
  - [jacar.es](https://jacar.es/en/lightpanda-vs-obscura-headless-browser-benchmark/) (21 October 2026, version 0.2.3): it passed 10 of 17 Playwright tests, and Chrome passed all 17. With 8 sessions it used 132 MiB of memory, against 1,038.
  - [Gologin](https://gologin.com/blog/obscura-review/) (12 November 2026, version 0.2.6, by a company that sells another browser): 30 pages one after another took 90 seconds, against 41 for Chrome without a window.
- **Risks:** some failures look like a pass. Its MCP server can click a button that is covered, and a WebSocket seems to open but never receives data. Its screenshots leave out what is inside an iframe.
- **Verdict:** EXTERNAL. Only to read public pages that need JavaScript when Playwright is not an option. Not for testing an app or approving how it looks.

### CLI-Anything

- **Source:** [HKUDS/CLI-Anything](https://github.com/HKUDS/CLI-Anything) · commit `34f5195` (22 September 2026)
- **What it does:** guides Claude to build a command-line tool that drives another program, starting from the source code of that program. A separate tool, `cli-hub`, installs ready-made ones.
- **Install:** as a plugin from its own marketplace. Each run leaves a folder with the new tool and installs it as a Python package.
- **Hooks and permissions:** the plugin has none. `cli-hub` runs install commands from an online list without asking, and sends usage data unless you set `CLI_HUB_NO_ANALYTICS=1`.
- **Fixed context cost:** 98 tokens, plus about 9,000 each time it is used.
- **License:** Apache-2.0.
- **Maintenance:** the last change on its main branch is from 22 September 2026.
- **Overlap:** Claude can already write a small command-line tool with its tests.
- **Independent tests:** [a benchmark](https://arxiv.org/abs/2606.24551) (22 June 2026, 440 tasks in 18 desktop programs): the best agent with its tools completed 48 % of the tasks, and the best agent that used the screen 59 %. The main limit was what the tools covered.
- **Worth taking:** drive the real program instead of rebuilding what it does, check the content of the result and not only that the command ended well, and make a test fail when the program is missing.
- **Risks:** most tools in `cli-hub` are installed from the latest code of a repository, without a fixed version. The project keeps its security rules apart from the instructions that the agent follows.
- **Verdict:** EXTERNAL. Optional, when the same operations of a program will be repeated often and its source code is available. The program's own command line, its API and a short script come first. `cli-hub` is not recommended.

### bridge-anything

- **Source:** [duozokker/bridge-anything](https://github.com/duozokker/bridge-anything) · commit `170c2c3` (20 November 2026) · reviewed on 1 January 2027
- **What it does:** one skill that guides Claude to build an API, an MCP server or a command line for a program that has none.
- **Install:** by copying the skill. It relies on [REA](https://github.com/morluto/rea), a separate reverse engineering tool that it installs without a fixed version. We did not review REA.
- **Hooks and permissions:** none of its own. Its last step proposes publishing the result in a marketplace by its author, after asking.
- **Fixed context cost:** about 110 tokens (estimate).
- **License:** MIT.
- **Maintenance:** two commits. The install command in its README points to the account of Artesiana, the company that signs its license.
- **Overlap:** CLI-Anything, which needs the source code, and the four steps of `tools`.
- **Independent tests:** none found.
- **Worth taking:** work on a copy, compare the data before and after one action, mark as unknown what has no evidence, write only through a path that the program uses, and check the license first.
- **Risks:** the tool it depends on, and very little history.
- **Verdict:** ADAPT. Its method is careful and fits in a paragraph. The skill is too new to recommend.

### Graphify

- **Source:** [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify) · commit `422a14e` (27 December 2026), version 0.9.136
- **What it does:** builds a graph of who calls and imports what in a project, which Claude can query from the command line or over MCP.
- **Install:** as a plugin that runs a Python package with `uvx`, or with `graphify install`, which writes a section in `CLAUDE.md` and hooks in `.claude/settings.json`. `graphify hook install` adds Git hooks and a merge driver.
- **Hooks and permissions:** before every Bash, Grep, Read and Glob call, a hook runs and can add a reminder to use the graph. An optional strict mode blocks the first search or read of each session. Code is parsed on the computer. Documents and images go to the assistant's model, or to the first provider whose API key it finds. No telemetry.
- **Fixed context cost:** 121 tokens, plus the reminders and the tools of its MCP server.
- **License:** Apache-2.0, with earlier parts under MIT.
- **Maintenance:** very active, with several releases a week.
- **Overlap:** Claude's own search, and the official code intelligence plugins.
- **Author's claims:** one tool raises the share of key facts found from 71 % to 82 %, over six questions about one large repository.
- **Independent tests:**
  - [A .NET developer](https://github.com/Graphify-Labs/graphify/issues/985) (23 November 2026, 943 C# files, Sonnet 5.5): when the graph was available but not mentioned, the agent never used it in ten runs and found everything with plain search. When told to use it, tokens doubled with the same accuracy.
  - [Another user](https://github.com/Graphify-Labs/graphify/issues/985) (18 August 2026, a large .NET repository): 1.6 to 1.9 times the cost, and weaker answers.
  - [Srijan](https://srijansriv.com/graphify-benchmark) (16 October 2026, 360 trials on Airflow, VS Code and Spring, by a contributor to the project): plain search already scored 0.96 out of 1 with Claude. Adding facts from the graph cost 17 % more tokens. A revised version saved 13 % in a small run.
- **Risks:** the graph goes stale and has to be rebuilt. A hook runs on almost every step.
- **Verdict:** DISCARD. On the large repositories where it should help most, these tests found a higher cost and no clear gain. Worth another look if new tests say otherwise.

### Understand Anything

- **Source:** [KnowifyLab/Understand-Anything](https://github.com/KnowifyLab/Understand-Anything) · commit `c52a831` (27 December 2026), version 2.10.8
- **What it does:** several agents read a project and produce a map, summaries and a guided tour, shown in a local web page. It is made for people more than for Claude.
- **Install:** as a plugin from its own marketplace. It needs Node. The compiled part is not included, so the first run asks Claude to install packages with pnpm and build it.
- **Hooks and permissions:** at session start it asks GitHub once a day whether there is a new version, without sending project data (`UA_NO_UPDATE_CHECK=1` turns it off). If automatic updates are switched on, which is not the default, its hooks tell Claude to refresh the map after each commit without asking. The page is only reachable from the same computer.
- **Fixed context cost:** 1,294 tokens (10 skills and 12 agents).
- **License:** MIT.
- **Maintenance:** very active. The repository has changed owner twice, and the old addresses redirect to this one.
- **Overlap:** asking Claude to explain the project, which needs no installation.
- **Independent tests:** none that measure whether people understand a project better. [Better Stack](https://betterstack.com/community/guides/ai/understand-anything/) (29 July 2026) needed about 30 minutes and 200,000 tokens for a demo project with five languages.
- **Risks:** the cost of the first analysis grows with the size of the project.
- **Verdict:** EXTERNAL. Optional, for a person who has to learn a large project they did not write. Say the cost first.

### Orca

- **Source:** [stablyai/orca](https://github.com/stablyai/orca) · commit `d76f093` (27 December 2026), version 1.4.324
- **What it does:** a desktop app that runs agents from several vendors side by side, each in its own Git worktree. It also has a command line, a server and a phone app.
- **Install:** an installer for Windows, macOS or Linux, with no account for local use.
- **Hooks and permissions:** by default it starts Claude with permission prompts turned off (`--dangerously-skip-permissions`). It adds up to 16 hooks to the user's Claude settings and sends usage data. All three can be changed in its settings.
- **Fixed context cost:** it is not a plugin. Whether its hooks add text to the conversation was not checked.
- **License:** MIT.
- **Maintenance:** very active, with releases almost every day and more than 14,000 open issues and pull requests.
- **Overlap:** [worktrees](https://code.claude.com/docs/en/worktrees), [background sessions](https://code.claude.com/docs/en/agent-view) and `/batch`, which cover work done only with Claude.
- **Independent tests:** none found.
- **Worth taking:** its warning that a worktree keeps files apart, but does not limit what an agent can reach.
- **Risks:** its terminals run in a separate process, so agents without permission prompts can keep working after the app closes.
- **Verdict:** EXTERNAL. Only to run agents from several vendors in one window, and after turning the permission prompts back on.

### claude-cookbooks, by Anthropic

- **Source:** [anthropics/claude-cookbooks](https://github.com/anthropics/claude-cookbooks) · commit `6456e20` (15 December 2026)
- **What it does:** 102 notebooks with examples for building products with the Claude API: agents, tools, search, evaluation, cost and speed.
- **Install:** nothing. They are read, or run with an API key, which is paid apart from a Claude plan.
- **Hooks and permissions:** none.
- **Fixed context cost:** none.
- **License:** MIT.
- **Maintenance:** official, with 88 contributors and new examples most months.
- **Overlap:** the built-in `/claude-api` skill has the current reference. The examples show complete cases.
- **Independent tests:** does not apply.
- **Worth taking:** [one example](https://github.com/anthropics/claude-cookbooks/blob/6456e20168a6041444f863c702f8b742497b27a1/managed_agents/CMA_plan_big_execute_small.ipynb) measures a large model that plans and small ones that read. It pays off when there is a lot of reading that nobody can skip. Each delegation has a fixed cost, so splitting the same work into more parts raised the bill.
- **Risks:** the examples use the models and prices of their date, so they are checked against `/claude-api` before copying.
- **Verdict:** EXTERNAL. For projects that build with the Claude API.

### crewAI

- **Source:** [crewAIInc/crewAI](https://github.com/crewAIInc/crewAI) · commit `7122963` (27 December 2026), version 1.15.56
- **What it does:** a Python library to build products in which several AI agents share a job, each with a role, or in which the steps are fixed. It does not add anything to Claude Code itself.
- **Install:** as a dependency of the project that uses it. There is also an [official plugin](https://github.com/crewAIInc/skills) that teaches Claude Code to use the library, with 15 skills (commit `bd887f3`, version 1.3.0, MIT).
- **Hooks and permissions:** the plugin has no hooks and starts no servers. One of its skills points to an online documentation server, which you would add yourself. The library sends anonymous usage data unless `OTEL_SDK_DISABLED=true` is set.
- **Fixed context cost:** none for the library. About 5,100 tokens for the plugin (estimate).
- **License:** MIT.
- **Maintenance:** very active, with 426 contributors and two or three releases a week. Two high-severity security notices were [published in November 2026](https://github.com/crewAIInc/crewAI/security/advisories), and the last fix is in version 1.15.44.
- **Overlap:** the Claude API and the Claude Agent SDK, for products. Subagents, for work inside Claude Code.
- **Independent tests:**
  - [Thirteen frameworks with Claude Haiku 5.5](https://aimultiple.com/agentic-frameworks) (AIMultiple, October 2026, 100 runs per task): crewAI cost $1.74 per 1,000 runs, and twelve of the thirteen were between $1.41 and $1.88. Almost all the time went to waiting for the model.
  - [Five frameworks with a small local model](https://dev.to/lukaszgrochal/i-benchmarked-5-ai-agent-frameworks-heres-what-actually-matters-3ela) (Lukasz Grochal, February 2026, version 1.9): similar quality, and about three times the tokens of LangGraph.
- **Risks:** one more layer to learn and to keep up to date. Anthropic [suggests starting with the API](https://www.anthropic.com/research/building-effective-agents) and adding a framework only when it is needed.
- **Verdict:** EXTERNAL. Listed for Python products that need several agents with different roles.

### obsidian-skills, by Obsidian

- **Source:** [obsidianmd/obsidian-skills](https://github.com/obsidianmd/obsidian-skills) · commit `43d0e1f` (14 December 2026), version 1.2.4
- **What it does:** seven skills to write notes, tables and canvases in Obsidian's formats, control the app, sync a vault and turn a web page into clean Markdown.
- **Install:** as a plugin from its own marketplace, which can be fixed to a commit. Some skills need a command that is installed apart: the one that controls the app needs Obsidian open, and the others need Node. Syncing needs a paid subscription.
- **Hooks and permissions:** none.
- **Fixed context cost:** about 790 tokens (estimate).
- **License:** MIT.
- **Maintenance:** by the company behind Obsidian, with 32 contributors.
- **Overlap:** none for Obsidian. Claude Code can already read web pages.
- **Independent tests:** none found.
- **Risks:** it adds cost to every session, so it only makes sense in a project that uses Obsidian.
- **Verdict:** EXTERNAL. For projects with their notes or documentation in Obsidian, and for developing Obsidian plugins.

### Reviewed and left out

| Resource | What it adds | Why it is not included |
|---|---|---|
| [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) 1.11.0, by Google (Apache-2.0) | Performance traces, memory and network analysis in Chrome | Lighthouse and PageSpeed Insights cover what the protocols need. It costs 806 fixed tokens plus its tools, and collects usage statistics unless you turn them off. We may look at it again for hard performance problems |
| [Context7](https://github.com/upstash/context7), by Upstash (MIT) | Library documentation by version | Claude can read the official pages directly. It brings text written by third parties into the session, and its maintainers [fixed an injection flaw](https://context7.com/guides/contextcrush) in February 2026 |
| [Gitleaks](https://github.com/gitleaks/gitleaks) 8.30.1 (MIT) | Secrets in the files and in the Git history | Its author only publishes security fixes now and works on Betterleaks, which the kit already uses |
| [public-apis](https://github.com/public-apis/public-apis) (MIT) | A list of about 2,900 public APIs | It opens with the products of its sponsor. Its own daily check of the links failed on the last four days we looked at, and of 80 links that we chose at random on 1 January 2027, eight did not open. Claude can look for the official API of each need |

## Our own proposals

Five resources that were not in the original list. We added them because a protocol needed a tool or a source and none of the listed ones provided it. Their details are in the sections above.

| Resource | Protocol | Gap it fills |
|---|---|---|
| [OSV-Scanner](https://github.com/google/osv-scanner) | `security` | Known vulnerabilities in dependencies, checked in CI |
| [Betterleaks](https://github.com/betterleaks/betterleaks) | `security` | Secrets in the files and in the Git history |
| [Semgrep Community Edition](https://github.com/semgrep/semgrep) | `security` | Static analysis in CI |
| [k6](https://github.com/grafana/k6) | `scalability` | A load test whose limits decide whether it passes |
| [Android skills, by Google](https://github.com/android/skills) | `mobile` | Official guidance for native Android |

## What we could not verify

- **No resource was run.** Behavior comes from reading code and documentation, and fixed costs from the official command. Something may work differently in practice.
- **Some fixed costs are estimates:** wondelai/skills, obsidian-skills, crewAI's plugin, and the ones of 1 January 2027. The same calculation was at most 8 % off on four plugins that we did measure.
- **Third-party tests were read, not repeated.** Many are small, use one project, or test a model or version that is no longer the current one.
- **The Xcode plugin** only exists on a Mac with Xcode.
- **ISO 27001 and ISO 27701** are paid documents. We used the public pages of ISO.
- **The studies about councils** were read from their abstracts.
- **Obscura:** the independent tests used versions 0.2.3 and 0.2.6. Version 0.3.0 was published the day before this review.
- **OpenSEO:** three of its twelve skills were read in full and the others were only searched.
- **Orca:** we did not check whether its hooks add text to the conversation.
- **Ruflo, OpenDesign, ARTEX, BLA and Shannon** are too large to read whole. We read their documentation, how they ask for permissions or start an agent, and their security advisories.
- **security-audit-skill and claude-security:** we found no test that compares them.
