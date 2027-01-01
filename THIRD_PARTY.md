# Credits and licenses

This repository contains no code and no passages copied from the projects below. Where a protocol uses somebody's idea, it is written in our own words, credited at the end of that protocol and listed here.

## Ideas that we adapted

| Project | Author | License | What we took | Where |
|---|---|---|---|---|
| [superpowers](https://github.com/obra/superpowers) | Copyright (c) 2025 Jesse Vincent | MIT | A process sized to the task, seeing the test fail first, and evidence next to each claim | `flow` |
| [agent-skills](https://github.com/addyosmani/agent-skills) | Copyright (c) 2025 Addy Osmani | MIT | Checking each review finding, the list of what was seen and not touched, and the way back before a launch | `flow` |
| [Matt Pocock's skills](https://github.com/mattpocock/skills) | Copyright (c) 2026 Matt Pocock | MIT | Claude looks up the facts and the developer decides, one failing command before any theory, and a handoff that links instead of copying | `flow`, `handoff` |
| [tstack](https://github.com/t3dotgg/tstack) | Copyright (c) 2026 Theo Browne | MIT | How to describe a pull request | `flow` |
| [Prompts for spare capacity](https://x.com/theo/status/2136193765660610755) | Theo Browne | None stated | Measuring before proposing, a second agent that tries to refute each finding, and stopping when a round finds nothing | `flow` |
| [100x Engineer](https://github.com/DeadInternetStudios/100x-engineer-skill) | Copyright (c) 2026 Dead Internet Studios | MIT | Trying every action in every state, also the forbidden ones | `flow` |
| [ECC](https://github.com/affaan-m/ECC) | Copyright (c) 2026 Affaan Mustafa | MIT | Auditing hooks, servers and skills before installing them | `security` |
| [ICM Architect](https://github.com/RinDig/icm-architect) | Copyright (c) 2026 Jake Van Clief | MIT | The state of a long task in one ordered file | `orchestration` |
| [autoresearch](https://github.com/karpathy/autoresearch) | Andrej Karpathy | MIT, stated in its README | The rules of a loop that runs without supervision | `orchestration` |
| [OpenSEO](https://github.com/every-app/open-seo) | Copyright (c) 2026 Ben Senescu | MIT | Starting from the searches between positions 5 and 20, and few changes with their evidence | `seo` |
| [bridge-anything](https://github.com/duozokker/bridge-anything) | Copyright (c) 2026 Artesiana GmbH | MIT | Comparing the data of a program before and after one action, and marking what is unknown | `tools` |
| [unslop](https://github.com/heydamir/unslop) | Damir Sokolovsky | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) | Judging a screen first and leaving it alone if it is fine. Reworded and shortened | `interface` |
| [design.md](https://github.com/google-labs-code/design.md) | Google Labs | Apache-2.0 | The section titles of a `DESIGN.md` and their order | `interface` |
| [llm-council](https://github.com/karpathy/llm-council) | Andrej Karpathy | None found | Independent answers and a review without names | `council` |
| [Council skill](https://github.com/aiwithremy/claude-skills-llm-council) | Ole Lehmann | None found | Five points of view that pull against each other | `council` |
| [A repo Claude Code can build and verify](https://www.linkedin.com/posts/juliocasal_a-repo-claude-code-can-build-and-verify-share-7527936598156677122-fzEc/) | Julio Casal | None stated | Trying the README from a fresh clone, describing the sample data, and CI before merging | `prepare-repo` |
| *Working Effectively with Legacy Code*, seen in [wondelai/skills](https://github.com/wondelai/skills) | Michael Feathers | The idea only | A test that records what old code does before changing it | `flow` |

The ones without a license are credited for their method only. Nothing of their text or code is here.

## Standards and documentation

Paraphrased and linked, not copied: the documentation of Claude Code by Anthropic, Google Search, WCAG 2.2 by the W3C, and the sources named at the end of each protocol. From OWASP ([Top 10:2025](https://top10.owasp.org/2025/) and [ASVS 5.0.0](https://github.com/OWASP/ASVS/tree/v5.0.0), both CC BY-SA 4.0) we only use the names of the risks and the identifiers of the requirements. The list of eighteen attacks comes from an image that circulates without an author: it gave only their names, and each check has its own source in the [research](docs/research.md#eighteen-attacks-on-generated-apps).

## Tools that we link to

The kit can recommend other tools and give the command that installs them. None is included here or is a dependency, and each has its own license. The [summary table of the research](docs/research.md#summary) has the license of each one, and its card has the date of the review.

## Is something wrong?

If you are the author of one of these projects and want a credit corrected or an idea removed, open an issue.
