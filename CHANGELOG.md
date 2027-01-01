# Changelog

Each version of the plugin and what changes for the people who use it. The version is the one in `plugins/kit/.claude-plugin/plugin.json`.

## 0.2.0 (2027-01-01)

- `flow` has a new module, `improve`, for finding what to improve in a project that already works: unused code, tests that prove nothing, slow paths and a slow CI. It ends in a list and changes nothing until you choose.
- `flow` (build) asks for tests of every action in every state, also the forbidden ones, when something has states.
- `security` names four more tools, each for one case: security-audit-skill for repeated audits, Shannon for attacking a running copy, Trivy for infrastructure files and TruffleHog to see which leaked secrets still work. It also checks container images with OSV-Scanner.
- `tools` explains how to find out where a program without documentation keeps its data.
- `seo` tells apart the two OpenAI crawlers.
- The [research](docs/research.md) has 12 new cards, five of them for resources that were left out.

## 0.1.0 (2027-01-01)

First public version.

- The router, `/kit:start`. It sizes the task, chooses the protocols, prepares the context and checks the result. Claude can start it by itself.
- Twelve protocols: `flow`, `security`, `scalability`, `interface`, `mobile`, `seo`, `orchestration`, `tokens`, `tools`, `council`, `prepare-repo` and `handoff`.
- Three shortcuts that only you can start: `/kit:audit`, `/kit:council` and `/kit:handoff`.
- The [research](docs/research.md) behind it, with a card for each resource.
- 21 evals, with what they do not show.
