# Changelog

Each version of the plugin and what changes for the people who use it. The version is the one in `plugins/kit/.claude-plugin/plugin.json`.

## 0.1.0 (2027-01-01)

First public version.

- The router, `/kit:start`. It sizes the task, chooses the protocols, prepares the context and checks the result. Claude can start it by itself.
- Twelve protocols: `flow`, `security`, `scalability`, `interface`, `mobile`, `seo`, `orchestration`, `tokens`, `tools`, `council`, `prepare-repo` and `handoff`.
- Three shortcuts that only you can start: `/kit:audit`, `/kit:council` and `/kit:handoff`.
- The [research](docs/research.md) behind it, with a card for each resource.
- 21 evals, with what they do not show.
