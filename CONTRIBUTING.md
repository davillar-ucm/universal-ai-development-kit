# Contributing

Suggestions, corrections and reports of something out of date are welcome. For a small correction, open a pull request. For a new resource or a change in how the kit behaves, open an issue first.

## Propose a resource

Tell us in an issue:

- the link, and the need that it covers
- the exact case in which it does better than what the kit uses today
- tests by people unrelated to the project, if you know of any
- whether you have a relation with it

Your own projects are welcome. Just say that they are yours.

### What gets in

A resource is added when it meets all of these:

1. **It covers a need of developers that the kit does not cover,** or it clearly does better in a specific case. Each protocol names one default, and another one only for the case in which it wins. "Also good" is not enough.
2. **Claude Code does not already do it.** If it does, the protocol uses the built-in function.
3. **It can be read.** Its code is public, and its hooks, servers, scripts, permissions and network use can be reviewed at one commit.
4. **Its license is clear.** Without one, we can only mention the idea, in our own words and with credit.
5. **It can be limited to one project** and removed afterwards.
6. **Its cost is in proportion:** the context that it adds to every session, its price, and the data that it sends out.

Stars, downloads and the author's own figures do not count as evidence. They go in the card as claims.

### What does not get in

- Code or text copied from other projects. We link to them, or write a short rule in our own words.
- Plugins by other authors in this marketplace. Each new version would need another review from us.
- Protocols as skills. The description of every skill costs context in every session.
- General advice that Claude already follows without being told.

Each resource ends with a card in [`docs/research.md`](docs/research.md) and one of four verdicts: integrate, external, adapt or discard. Discarded ones stay there with the reason, so that nobody reviews them twice.

## Change a protocol

- Write in English, with short sentences and concrete facts: what to do, how to know that it is done, and what Claude could not work out by itself.
- Keep the shape of the others: when it applies and when it does not, steps, how to check, common mistakes, sources and date.
- Prices, versions and figures of tests go in the card, not in the protocol.
- Credit the idea at the end of the protocol and in [THIRD_PARTY.md](THIRD_PARTY.md).
- Show that it helps: the same request with the change and without it, and what was different. A rule that does not improve the result is removed, even if it sounds right.

## Before you open a pull request

```bash
bash scripts/check.sh
```

It checks the JSON files, the plugin, the links, and that there are no secrets or personal paths, also in the history. It needs Git and Python 3.9 or later. On Windows, run it in Git Bash. CI runs the same script.

The [evals](plugins/kit/evals/README.md) are not part of it, because each run spends the plan of whoever launches it. You do not have to run them.

Your contribution is published under the [MIT license](LICENSE) of this repository.
