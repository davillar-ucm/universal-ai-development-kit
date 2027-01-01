---
name: handoff
description: Write a handoff so that another session, person or computer can continue the work, or continue from one.
disable-model-invocation: true
allowed-tools: Read(~/.claude/plugins/cache/universal-ai-development-kit/**)
argument-hint: "[what the next session is for, or the path of a handoff file]"
---

Read `${CLAUDE_PLUGIN_ROOT}/skills/start/protocols/handoff.md` and follow it.

If the argument is the path of a handoff file, receive it. Otherwise write a new one: the argument says what the next session is for. Reply in the developer's language.

Argument: $ARGUMENTS
