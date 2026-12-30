---
name: audit
description: Review the security of the project, or of the part you name, and report what to fix.
disable-model-invocation: true
allowed-tools: Read(~/.claude/plugins/cache/universal-ai-development-kit/**)
argument-hint: "[a path, a branch, a topic such as payments, or a plugin to review]"
---

Read `${CLAUDE_PLUGIN_ROOT}/skills/start/protocols/security/review.md` and follow it. Its modules are in the same folder.

Reply in the developer's language. Start by saying in one short sentence what you will review. Without an argument, review the whole project. If the argument is a plugin, a skill or an MCP server, use only `third-party.md`.

Scope: $ARGUMENTS
