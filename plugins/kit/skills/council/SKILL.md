---
name: council
description: Get five independent opinions and an anonymous review on a decision that is costly to undo.
disable-model-invocation: true
allowed-tools: Read(~/.claude/plugins/cache/universal-ai-development-kit/**)
argument-hint: "[the decision you have to take]"
---

Read `${CLAUDE_PLUGIN_ROOT}/skills/start/protocols/council.md` and follow it.

Reply in the developer's language. The developer has asked for a council, so prepare it: send the question, the facts and the cost, and wait for their yes, because calling this command is not yet a yes to the cost. If you think that it adds little here, say so in that same message with what you would choose, and leave the choice to them.

Decision: $ARGUMENTS
